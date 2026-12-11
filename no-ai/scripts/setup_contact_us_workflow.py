"""Level 12.3: the Contact Us Follow Up workflow, linked to Contact Us on clarity-public.

The definition is data/contact-us-follow-up.workflow.json: start -> "Review"
(review_contact_us_entry) -> task "Follow Up" (followUp), assigned to the Distributor
Representative role, with a user notification to that role -> "Approve" (approve_contact_us_entry)
-> end, which sets the status to approved. It is deployed (ERC CONTACT_US_FOLLOW_UP) only when the
deployed version differs: every deploy adds a version.

Then the link: Contact Us, on the site clarity-public, uses the latest version.

Usage: python3 -I scripts/setup_contact_us_workflow.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from liferay_client import ApiError, Liferay

W = "/o/headless-admin-workflow/v1.0"
NAME = "Contact Us Follow Up"
ERC = "CONTACT_US_FOLLOW_UP"
SITE = "clarity-public"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "contact-us-follow-up.workflow.json")


def comparable(content):
	"""The definition without its version number, which Liferay rewrites on deploy."""

	return [c for c in content.get("#child-nodes", []) if c.get("#tag-name") != "version"]


def main():
	lr = Liferay()
	print(f"Liferay at {lr.base_url}")

	with open(DATA, encoding="utf8") as f:
		wanted = json.load(f)

	current = {d["name"]: d for d in lr.items(f"{W}/workflow-definitions")}.get(NAME)

	if current and comparable(json.loads(current["content"])) == comparable(wanted):
		target = current
		print(f"{NAME} is up to date (version {current['version']})")
	else:
		target = lr.post(f"{W}/workflow-definitions/deploy", {
			"active": True,
			"content": json.dumps(wanted),
			"description": "Contact Us submissions are verified by a Distributor Representative.",
			"externalReferenceCode": ERC,
			"name": NAME,
			"title": NAME,
			"title_i18n": {"en_US": NAME},
		})
		print(f"{NAME} deployed (id {target['id']}, version {target['version']})")

	status, definition = lr.request(
		"GET", "/o/object-admin/v1.0/object-definitions/by-external-reference-code/CONTACT_US", raise_errors=False)

	if status != 200:
		raise SystemExit("No Contact Us object: do exercise 12.1 first (python3 no-ai/solve.py 12.1).")

	lr.put(f"{W}/workflow-definition-links/by-external-reference-code/{ERC}-{SITE}", {
		"className": definition["className"],
		"groupExternalReferenceCode": SITE,
		"workflowDefinitionName": NAME,
		"workflowDefinitionVersion": int(target["version"]),
	})

	erc = target.get("externalReferenceCode") or ERC

	for link in lr.items(f"{W}/workflow-definitions/by-external-reference-code/{erc}/workflow-definition-links"):
		print(
			f"Link: {definition['name']} on {link.get('groupExternalReferenceCode')} -> "
			f"{link['workflowDefinitionName']} v{link.get('workflowDefinitionVersion')}")


if __name__ == "__main__":
	try:
		sys.exit(main())
	except ApiError as e:
		print(f"\nFAILED: {e}", file=sys.stderr)
		sys.exit(1)
