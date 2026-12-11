"""Add company-scope permissions to a role, keeping the ones it has (headless-admin-user PATCH).

PATCH /roles/{id} with rolePermissions replaces the role's rows, so the role's current rows are
read first and sent back with the new actions added. Nothing is ever removed.
"""

USER_API = "/o/headless-admin-user/v1.0"


def find_role(lr, name):
	match = [r for r in lr.items(f"{USER_API}/roles") if r["name"] == name]

	if not match:
		raise SystemExit(f"No role named {name!r}: do exercise 1.1 first (python3 no-ai/solve.py 1.1).")

	return lr.get(f"{USER_API}/roles/{match[0]['id']}")


def grant(lr, role_name, grants):
	"""grants: [(resourceName, [actionIds])], all at company scope (scope 1)."""

	role = find_role(lr, role_name)
	rows = {}

	for p in role.get("rolePermissions") or []:
		rows[(p["resourceName"], p["scope"], str(p.get("primaryKey")))] = set(p.get("actionIds") or [])

	def company_row(resource):
		for key in rows:
			if key[0] == resource and key[1] == 1:
				return key

		return (resource, 1, "0")

	added = []

	for resource, actions in grants:
		key = company_row(resource)
		have = rows.setdefault(key, set())
		absent = [a for a in actions if a not in have]

		if absent:
			have.update(absent)
			added.append((resource, absent))

	if added:
		body = [
			{"actionIds": sorted(actions), "primaryKey": key[2], "resourceName": key[0], "scope": key[1]}
			for key, actions in rows.items()]
		lr.patch(f"{USER_API}/roles/{role['id']}", {"rolePermissions": body})

	stored = {
		p["resourceName"]: set(p.get("actionIds") or [])
		for p in lr.get(f"{USER_API}/roles/{role['id']}").get("rolePermissions") or [] if p["scope"] == 1}

	for resource, actions in grants:
		lacking = [a for a in actions if a not in stored.get(resource, set())]

		if lacking:
			raise SystemExit(f"{role_name}: {resource} still lacks {', '.join(lacking)} after the update")

		print(f"  {role_name:28} {resource}: {', '.join(sorted(stored[resource]))}")

	return added
