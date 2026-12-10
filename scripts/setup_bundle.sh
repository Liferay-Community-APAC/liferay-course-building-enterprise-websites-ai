#!/usr/bin/env bash

#
# Option B (workbook Setup S.2): prepares the Liferay DXP Tomcat bundle in bundles/ for its
# first start. It doesn't start Liferay: you do that, with `blade server start --tail`.
#
#   bash scripts/setup_bundle.sh                 PostgreSQL on your computer (the default)
#   bash scripts/setup_bundle.sh --hypersonic    Hypersonic, the last resort
#
# 1. blade server init: unpacks the bundle into bundles/ and copies configs/common and
#    configs/local (portal-ext.properties, the activation key, the OSGi configs) into it.
# 2. Removes the bundle's sample database and search index (bundles/data, bundles/osgi/state).
#    Left in place, Liferay starts with Liferay's sample admin instead of Clarity's.
# 3. With --hypersonic, copies configs/hypersonic/portal-setup-wizard.properties into bundles/.
#
# Step 2 is safe only before Liferay's first start, so the script runs only when bundles/ has
# no Tomcat bundle yet, and never touches one that exists.
#

set -o errexit
set -o nounset
set -o pipefail

cd "$(dirname "${0}")/.."

hypersonic=false

case "${1:-}" in
	"")
		;;
	--hypersonic)
		hypersonic=true
		;;
	*)
		echo "Usage: bash scripts/setup_bundle.sh [--hypersonic]" >&2

		exit 2
		;;
esac

if compgen -G "bundles/tomcat*" > /dev/null
then
	echo "Stopped: bundles/ already has a Tomcat bundle, so nothing was changed." >&2
	echo "If Liferay has never started from it, delete bundles/ and run this again." >&2
	echo "If it has, keep it: start it with blade server start --tail." >&2

	exit 1
fi

if ! compgen -G "configs/local/deploy/*.xml" > /dev/null
then
	echo "Stopped: no activation key (.xml) in configs/local/deploy/. Copy it there first:" >&2
	echo "blade server init copies it into the bundle." >&2

	exit 1
fi

if ! command -v blade > /dev/null
then
	echo "Stopped: blade isn't on your PATH. See the workbook, Setup S.2, if Blade is blocked." >&2

	exit 1
fi

echo "Unpacking the bundle with blade server init (a few minutes)..."

blade server init

if ! compgen -G "bundles/tomcat*" > /dev/null
then
	echo "Stopped: blade server init didn't create bundles/tomcat. Read its output above." >&2

	exit 1
fi

echo "Removing the bundle's sample data (bundles/data, bundles/osgi/state)..."

rm -rf bundles/data bundles/osgi/state

if [[ "${hypersonic}" == "true" ]]
then
	cp configs/hypersonic/portal-setup-wizard.properties bundles/

	echo "Database: Hypersonic (bundles/portal-setup-wizard.properties)."
else
	echo "Database: PostgreSQL at localhost:5432 (configs/local/portal-ext.properties)."
fi

echo "Done. Start Liferay yourself with: blade server start --tail"
