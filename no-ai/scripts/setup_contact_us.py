"""Level 12.1: the Inquiry Types picklist and the Contact Us object, with its permissions.

1. Picklist "Inquiry Types" (ERC INQUIRY_TYPES): Sales, Support, Partnership, General (keys sales,
   support, partnership, general), named in Spanish too. Created when the ERC answers 404; on a
   re-run, a missing item is added and the names are brought back to these.
2. Object "Contact Us" (name ContactUs, ERC CONTACT_US): site-scoped, under Content & Data, entry
   history on, not a widget, the seven fields below. Created as a draft and published. Liferay
   saves enableObjectEntryHistory as false on create, so it's switched on before publishing. On a
   re-run, a missing field is added; nothing is removed.
3. Permissions, company scope: Web Developer gets every action on the object's entries, on adding
   entries and on its admin screen; Guest gets ADD_OBJECT_ENTRY only (visitors submit, never read).

Usage: python3 -I scripts/setup_contact_us.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from liferay_client import ApiError, Liferay
import role_grants

LIST_TYPE = "/o/headless-admin-list-type/v1.0"
OBJECT_ADMIN = "/o/object-admin/v1.0"

PICKLIST = {
	"externalReferenceCode": "INQUIRY_TYPES",
	"name": "Inquiry Types",
	"name_i18n": {"en-US": "Inquiry Types"},
	"listTypeEntries": [
		{"externalReferenceCode": f"INQUIRY_TYPES_{key.upper()}", "key": key, "name": en, "name_i18n": {"en-US": en, "es-ES": es}}
		for key, en, es in [
			("sales", "Sales", "Ventas"),
			("support", "Support", "Soporte"),
			("partnership", "Partnership", "Asociación"),
			("general", "General", "General"),
		]
	],
}


def text(name, label, required=False, localized=False, business="Text", db="String"):
	return {
		"DBType": db,
		"businessType": business,
		"indexed": True,
		"indexedAsKeyword": False,
		"indexedLanguageId": "en_US",
		"label": {"en_US": label},
		"localized": localized,
		"name": name,
		"required": required,
	}


FIELDS = [
	text("fullName", "Full Name", required=True),
	text("emailAddress", "Email Address", required=True),
	text("phone", "Phone", required=True),
	{
		"DBType": "String",
		"businessType": "Picklist",
		"indexed": True,
		"indexedAsKeyword": True,
		"indexedLanguageId": "",
		"label": {"en_US": "Inquiry Type"},
		"listTypeDefinitionExternalReferenceCode": "INQUIRY_TYPES",
		"localized": True,
		"name": "inquiryType",
		"required": True,
	},
	text("stateOrProvince", "State or Province"),
	text("city", "City"),
	text("comment", "Comment", localized=True, business="LongText", db="Clob"),
]

SETTINGS = {
	"enableLocalization": True,
	"enableObjectEntryHistory": True,
	"panelCategoryKey": "site_administration.content",
	"portlet": False,
}

DEFINITION = {
	"externalReferenceCode": "CONTACT_US",
	"label": {"en_US": "Contact Us"},
	"name": "ContactUs",
	"objectFields": FIELDS,
	"pluralLabel": {"en_US": "Contact Us"},
	"scope": "site",
	"titleObjectFieldName": "fullName",
	**SETTINGS,
}

ENTRY_ACTIONS = ["DELETE", "OBJECT_ENTRY_HISTORY", "PERMISSIONS", "UPDATE", "VIEW"]
ADMIN_ACTIONS = ["ACCESS_IN_CONTROL_PANEL", "ADD_TO_PAGE", "CONFIGURATION", "PERMISSIONS", "PREFERENCES", "VIEW"]


def ensure_picklist(lr):
	status, picklist = lr.request(
		"GET", f"{LIST_TYPE}/list-type-definitions/by-external-reference-code/{PICKLIST['externalReferenceCode']}",
		raise_errors=False)

	if status == 404:
		picklist = lr.post(f"{LIST_TYPE}/list-type-definitions", PICKLIST)
		print(f"Picklist {PICKLIST['name']}: created (id {picklist['id']})")
	else:
		print(f"Picklist {PICKLIST['name']}: exists (id {picklist['id']})")
		have = {e["key"]: e for e in picklist.get("listTypeEntries") or []}

		for entry in PICKLIST["listTypeEntries"]:
			current = have.get(entry["key"])

			if current is None:
				lr.post(f"{LIST_TYPE}/list-type-definitions/{picklist['id']}/list-type-entries", entry)
				print(f"  added {entry['key']}")
			elif current.get("name_i18n") != entry["name_i18n"]:
				lr.put(f"{LIST_TYPE}/list-type-entries/{current['id']}", {**entry, "id": current["id"]})
				print(f"  renamed {entry['key']}")

	picklist = lr.get(f"{LIST_TYPE}/list-type-definitions/by-external-reference-code/{PICKLIST['externalReferenceCode']}")

	for entry in picklist["listTypeEntries"]:
		print(f"  {entry['key']:12} {entry['name_i18n']}")


def ensure_object(lr):
	status, definition = lr.request(
		"GET", f"{OBJECT_ADMIN}/object-definitions/by-external-reference-code/{DEFINITION['externalReferenceCode']}",
		raise_errors=False)

	if status == 404:
		definition = lr.post(f"{OBJECT_ADMIN}/object-definitions", DEFINITION)
		print(f"Object {DEFINITION['name']}: created as a draft (id {definition['id']})")
	else:
		print(f"Object {DEFINITION['name']}: exists (id {definition['id']}, {definition['status']['label']})")
		names = {f["name"] for f in definition["objectFields"]}

		for field in FIELDS:
			if field["name"] not in names:
				lr.post(f"{OBJECT_ADMIN}/object-definitions/{definition['id']}/object-fields", field)
				print(f"  added field {field['name']}")

	changed = {k: v for k, v in SETTINGS.items() if definition.get(k) != v}

	if changed:
		lr.patch(f"{OBJECT_ADMIN}/object-definitions/{definition['id']}", changed)
		print(f"  set {', '.join(f'{k}={v}' for k, v in changed.items())}")

	definition = lr.get(f"{OBJECT_ADMIN}/object-definitions/{definition['id']}")

	if definition["status"]["code"] != 0:
		lr.post(f"{OBJECT_ADMIN}/object-definitions/{definition['id']}/publish")
		definition = lr.get(f"{OBJECT_ADMIN}/object-definitions/{definition['id']}")
		print("  published")

	print(
		f"  {definition['name']}: {definition['status']['label']}, scope {definition['scope']}, "
		f"REST {definition['restContextPath']}, history {definition['enableObjectEntryHistory']}, "
		f"widget {definition['portlet']}")

	for field in definition["objectFields"]:
		if not field.get("system"):
			print(f"    {field['name']:16} {field['businessType']:9} required={field['required']} translatable={field['localized']}")

	return definition


def main():
	lr = Liferay()
	print(f"Liferay at {lr.base_url}")
	ensure_picklist(lr)
	definition = ensure_object(lr)

	code = definition["className"].split("#")[1]
	entries = definition["className"]
	adding = f"com.liferay.object#{definition['id']}"
	admin = f"com_liferay_object_web_internal_object_definitions_portlet_ObjectDefinitionsPortlet_{code}"

	print("Permissions (company scope):")
	role_grants.grant(lr, "Web Developer", [
		(entries, ENTRY_ACTIONS),
		(adding, ["ADD_OBJECT_ENTRY", "PERMISSIONS"]),
		(admin, ADMIN_ACTIONS),
	])
	role_grants.grant(lr, "Guest", [(adding, ["ADD_OBJECT_ENTRY"])])

	print()
	print(f"Done. Entries are at {definition['restContextPath']}/scopes/clarity-public.")


if __name__ == "__main__":
	try:
		sys.exit(main())
	except ApiError as e:
		print(f"\nFAILED: {e}", file=sys.stderr)
		sys.exit(1)
