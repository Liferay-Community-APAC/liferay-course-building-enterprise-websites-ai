#!/usr/bin/env bash
#
# Deploy client-extensions/clarity-site, wait for the site initializer to finish,
# check that every master page of the tree exists (deploying once more if not), then
# re-apply the Level 2.3 site settings that every deploy resets (languages; membership
# stays Open through site-configuration.json) with scripts/site_settings.py.
# Run from the workspace root: bash scripts/deploy_site.sh
#
set -o errexit -o nounset -o pipefail

cd "$(dirname "$0")/.."

SITE="Clarity Public Enterprise Website"
LOG="bundles/logs/liferay.$(date -u +%Y-%m-%d).log"

count() {
	local n
	n=$(grep --count "Initialized ${SITE}" "${LOG}" 2>/dev/null || true)
	echo "${n:-0}"
}

before=$(count)
start_line=$(wc -l < "${LOG}" 2>/dev/null || echo 0)

# The master pages bind the Clarity Theme CSS client extension. If the site initializer runs
# before Liferay has registered it ("No CET found for external reference code
# LXC:clarity-theme-css" in the log), every page renders without the brand until the next
# deploy. Deploying the theme just before this script isn't enough: Liferay can pick both zips
# up in the same scan and start the site first. So when the theme is deployed, wait until
# Liferay serves its CSS.
if [[ -f bundles/osgi/client-extensions/clarity-theme.zip ]]; then
	port=$(cd scripts && python3 -c "import liferay_client; print(liferay_client.read_port())" 2>/dev/null || echo 8080)
	for _ in $(seq 1 60); do
		[[ $(curl --silent --output /dev/null --write-out '%{http_code}' "http://localhost:${port}/o/clarity-theme/css/main.css" || true) == 200 ]] && break
		sleep 2
	done
fi

deploy_started=$(date -u +%s)

rm -f bundles/osgi/client-extensions/clarity-site.zip
# Built with scripts/build_cx.py, which needs only Python: no Gradle, Blade or network.
# Set DEPLOY_WITH=gradle to build with Blade instead.
if [[ "${DEPLOY_WITH:-python}" == "gradle" ]]; then
	(cd client-extensions/clarity-site && blade gw clean deploy)
else
	python3 scripts/build_cx.py client-extensions/clarity-site --deploy
fi

now=${before}

for _ in $(seq 1 100); do
	now=$(count)
	[[ ${now} -gt ${before} ]] && break
	sleep 3
done

if [[ ${now} -le ${before} ]]; then
	echo "The site initializer didn't report Initialized within 5 minutes: check ${LOG}" >&2
	tail -n +$((start_line + 1)) "${LOG}" | grep -E "ERROR|Exception" | cut -c1-400 | head -20 >&2 || true
	exit 1
fi

echo "Site initializer ran:"
tail -n +$((start_line + 1)) "${LOG}" | grep -E "Initialized ${SITE}|WARN|ERROR" | cut -c1-300 | head -20 || true

# The site initializer's handlers run in no fixed order, and the order changes from run to
# run. The pages and master pages refer to their collections with [#ASSET_LIST_ENTRY_ID:...#]
# tokens, which resolve only when the collections were created earlier in the same run.
# When they weren't, a page keeps a collection that finds nothing ("No Results Found"),
# and a master page that shows one (the Primary Master Page's announcement bar) is skipped,
# without an error. On a site built by an earlier kit, the skipped master stays the old one.
# So check that this run updated every master page of the tree and that every collection
# of the tree's pages landed; if not, deploy again, up to four runs in all.
problems=$(DEPLOY_STARTED="${deploy_started}" python3 -I - <<'PY'
import glob, json, os, re, sys, time
from datetime import datetime, timezone
sys.path.insert(0, "scripts")
from liferay_client import Liferay

root = "client-extensions/clarity-site/site-initializer"
started = int(os.environ["DEPLOY_STARTED"]) - 5
token = re.compile(r"\[#ASSET_LIST_ENTRY_ID:[^#]+#\]")
lr = Liferay()
site_id = lr.get("/o/headless-admin-site/v1.0/sites/clarity-public")["id"]

masters = sorted(json.load(open(p))["name"] for p in glob.glob(os.path.join(root, "layout-page-templates", "master-pages", "*", "master-page.json")))
pages = []

for path in sorted(glob.glob(os.path.join(root, "layouts", "**", "page-definition.json"), recursive=True)):
	n = len(token.findall(open(path).read()))

	if n:
		pages.append((json.load(open(os.path.join(os.path.dirname(path), "page.json")))["friendlyURL"], n))

def epoch(value):
	return datetime.strptime(value[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc).timestamp()

def collections(node, found):
	if isinstance(node, dict):
		ref = node.get("collectionReference")

		if isinstance(ref, dict) and ref.get("className") == "com.liferay.asset.list.model.AssetListEntry":
			found.append(ref.get("classPK"))

		for value in node.values():
			collections(value, found)
	elif isinstance(node, list):
		for value in node:
			collections(value, found)

	return found

def problems():
	out = []
	have = {m["name"]: m for m in lr.items("/o/headless-admin-site/v1.0/sites/clarity-public/master-pages")}

	for name in masters:
		if name not in have:
			out.append(f"master page {name} missing")
		elif epoch(have[name]["dateModified"]) < started:
			out.append(f"master page {name} not updated")

	for url, n in pages:
		page = lr.get(f"/o/headless-delivery/v1.0/sites/{site_id}/site-pages{url}?fields=pageDefinition")
		landed = [c for c in collections(page.get("pageDefinition") or {}, []) if str(c).isdigit() and int(c) > 0]

		if len(landed) < n:
			out.append(f"page {url} has {len(landed)} of its {n} collections")

	return out

# The Initialized line comes before the run's transaction commits: give it half a minute.
for _ in range(10):
	found = problems()

	if not found:
		break

	time.sleep(3)

print("; ".join(found))
PY
)

attempt=${CLARITY_DEPLOY_ATTEMPT:-1}

if [[ -n "${problems}" ]]; then
	if (( attempt >= 4 )); then
		echo "After ${attempt} deploys, the site initializer still missed: ${problems}. Check ${LOG}" >&2
		exit 1
	fi

	echo "This run missed: ${problems}. Deploying again (run $((attempt + 1)) of 4)..."
	CLARITY_DEPLOY_ATTEMPT=$((attempt + 1)) exec bash "$0"
fi

echo "Re-applying the site settings..."
python3 -I scripts/site_settings.py
