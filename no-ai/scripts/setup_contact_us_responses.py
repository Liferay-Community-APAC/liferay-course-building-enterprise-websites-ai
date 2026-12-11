"""Level 12.4: the Contact Us Responses data set, and who may see the entries.

1. The data set CONTACT_US_RESPONSES (data/contact-us-responses.data-set.json) on Contact Us's
   site-scoped endpoint, pending entries only: list view (fullName, comment), a date filter on
   dateCreated and an Inquiry Type selection filter, sorts Name (default), Create Date and City,
   and the View and Delete actions. View opens the entry's admin page by its ERC: the admin
   screen's id carries the object's code, which differs per instance, so it is filled in here.
   Created as one nested item when the ERC answers 404; an existing data set is left as it is
   (to rebuild it, delete it in Data Sets first).
2. Distributor Representative gets VIEW and DELETE on Contact Us entries, company scope. Guest
   keeps ADD_OBJECT_ENTRY only.

The page that shows it, Contact Us Responses (/contact-us-responses), is in the site initializer.

Usage: python3 -I scripts/setup_contact_us_responses.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from liferay_client import ApiError, Liferay
import role_grants

DS = "/o/data-set-admin/data-sets"
ERC = "CONTACT_US_RESPONSES"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "contact-us-responses.data-set.json")
CHILDREN = [
	"dataSetToDataSetActions", "dataSetToDataSetDateFilters", "dataSetToDataSetListSections",
	"dataSetToDataSetSelectionFilters", "dataSetToDataSetSorts"]


def main():
	lr = Liferay()
	print(f"Liferay at {lr.base_url}")

	status, definition = lr.request(
		"GET", "/o/object-admin/v1.0/object-definitions/by-external-reference-code/CONTACT_US", raise_errors=False)

	if status != 200:
		raise SystemExit("No Contact Us object: do exercise 12.1 first (python3 no-ai/solve.py 12.1).")

	code = definition["className"].split("#")[1]
	status, _ = lr.request("GET", f"{DS}/by-external-reference-code/{ERC}", raise_errors=False)

	if status == 404:
		with open(DATA, encoding="utf8") as f:
			body = json.loads(f.read().replace("{OBJECT_CODE}", code))

		created = lr.post(DS, body)
		print(f"Data set {ERC}: created (id {created['id']})")
	else:
		print(f"Data set {ERC}: exists, left as it is")

	data_set = lr.get(f"{DS}/by-external-reference-code/{ERC}?nestedFields={','.join(CHILDREN)}")
	print(f"  {data_set['label']}: {data_set['restApplication']}{data_set['restEndpoint']}?{data_set['additionalAPIURLParameters']}")

	for child in CHILDREN:
		names = [c.get("label") or c.get("name") or c.get("fieldName") for c in data_set.get(child) or []]
		print(f"  {child[len('dataSetToDataSet'):]:18} {', '.join(names)}")

	print("Permissions (company scope):")
	role_grants.grant(lr, "Distributor Representative", [(definition["className"], ["DELETE", "VIEW"])])


if __name__ == "__main__":
	try:
		sys.exit(main())
	except ApiError as e:
		print(f"\nFAILED: {e}", file=sys.stderr)
		sys.exit(1)
