#!/usr/bin/env python3
"""Apply a workbook exercise without an AI agent.

Every exercise of Levels 1 to 14 that an agent would build, this builds the same way: it copies
the exercise's finished files into your workspace, runs the exercise's scripts against your
Liferay, and deploys what changed. Then you do the exercise's Verify steps in the workbook, as
everyone else does. See no-ai/README.md.

    python3 no-ai/solve.py --list          what each exercise does, and what's still yours to do
    python3 no-ai/solve.py 6.2             one exercise
    python3 no-ai/solve.py --level 6       every exercise of a level, in order
    python3 no-ai/solve.py --through 6.4   every exercise from 1.1 to 6.4 (catching up)
    python3 no-ai/solve.py 6.2 --dry-run   show what it would do, change nothing

Run it from the workspace root, with Liferay running and configs/local/admin.properties in place
(Setup S.2 and S.3). Run the exercises in order: each one expects the ones before it, whoever did
them (you, your agent or this script).

A file it replaces is copied first to .no-ai-backup/<date-time>/, so nothing you wrote is lost.
"""

import argparse
import filecmp
import os
import shutil
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXERCISES_DIR = os.path.join(HERE, "exercises")
SCRIPTS_SRC = os.path.join(HERE, "scripts")
SCRIPTS_DST = os.path.join(ROOT, "scripts")
STAMP = time.strftime("%Y%m%d-%H%M%S")
BACKUP = os.path.join(ROOT, ".no-ai-backup", STAMP)


def py(script, *args):
	return [sys.executable, "-I", os.path.join("scripts", script), *args]


def sh(script, *args):
	return ["bash", os.path.join("scripts", script), *args]


class Exercise:
	def __init__(self, id, title, run=(), deploy=(), after=(), manual=(), note=None):
		self.id = id
		self.title = title
		self.run = list(run)  # commands before the deploy
		self.deploy = list(deploy)  # "theme" and/or "site"
		self.after = list(after)  # commands after the deploy
		self.manual = list(manual)  # what's still yours to do, by hand
		self.note = note
		self.key = tuple(int(part) for part in id.split("."))

	@property
	def files(self):
		return os.path.join(EXERCISES_DIR, self.id)


VIRTUAL_HOST = (
	"Set the virtual host www.clarityvisionsolutions.com yourself: Site Menu > Configuration > "
	"Site Settings > Site Configuration > Site URL > Pages > Virtual Host (it has no API).")

INSTANCE_PAGES = (
	"Set the instance's Home URL, Default Landing Page and Default Logout Page to /web/clarity "
	"yourself: Global Menu > Control Panel > Instance Settings > Platform > Instance "
	"Configuration > General (they have no API).")

EXERCISES = [
	Exercise("1.1", "Clarity's user groups, roles and personas", run=[py("setup_people.py")]),
	Exercise("2.1", "Clarity's two sites", run=[py("setup_sites.py", "--step", "2.1")]),
	Exercise("2.2", "Members and site roles", run=[py("setup_sites.py", "--step", "2.2")]),
	Exercise("2.3", "The public site's settings", run=[py("setup_sites.py", "--step", "2.3")], manual=[VIRTUAL_HOST]),
	Exercise("2.4", "The Marketing Coordinator role's permissions", run=[py("setup_sites.py", "--step", "2.4")]),
	Exercise("2.5", "The instance points at the public site", manual=[INSTANCE_PAGES]),
	Exercise("3.1", "The site initializer and the page hierarchy", deploy=["site"]),
	Exercise("3.2", "The Primary and Secondary master pages", deploy=["site"]),
	Exercise("3.3", "The navigation menus", deploy=["site"]),
	Exercise("4.1", "The Clarity Components fragments", deploy=["site"]),
	Exercise("4.2", "The custom fragments in the master pages", deploy=["site"]),
	Exercise("4.3", "The Home and FAQ wireframes", deploy=["site"]),
	Exercise("5.1", "The Clarity Style Book", deploy=["site"]),
	Exercise("5.2", "Clarity's Theme CSS and favicon", deploy=["theme"]),
	Exercise("5.3", "The brand on the site and its master pages", deploy=["theme", "site"]),
	Exercise("6.1", "The Spaces and their members", run=[py("setup_spaces.py")]),
	Exercise("6.2", "Clarity's content structures", run=[py("setup_structures.py")]),
	Exercise("6.3", "The vocabularies", run=[py("setup_vocabularies.py")]),
	Exercise("6.4", "Clarity's content and files", run=[py("load_cms_content.py")]),
	Exercise("7.1", "The Home page images, from Marketing files", deploy=["site"]),
	Exercise("7.2", "Display page templates for articles and leadership profiles", deploy=["site"]),
	Exercise("7.3", "Helpful Articles on Home", deploy=["site"]),
	Exercise("7.4", "The FAQ page from collections", deploy=["site"]),
	Exercise("7.5", "The announcement bar", deploy=["site"]),
	Exercise("8.1", "The Clarity Eyewear catalog and its specifications", run=[py("setup_catalog.py")]),
	Exercise("8.2", "The products", run=[py("load_products.py")]),
	Exercise("8.3", "The Clarity Public channel", run=[py("setup_channel.py")], deploy=["site"]),
	Exercise("8.4", "Category cards on the Products page", deploy=["site"]),
	Exercise("8.5", "The Product List page and the product display page", deploy=["site"]),
	Exercise(
		"9.1", "Explore the API", note=(
			"Nothing to apply: this exercise is about finding endpoints. Do its steps in the API "
			"Explorer (http://localhost:8080/o/api) yourself, and read the scripts that 9.2 and 9.3 "
			"run: they call the batch endpoints it asks you to find.")),
	Exercise("9.2", "The legacy blog post and articles", run=[py("import_legacy_content.py")], deploy=["site"]),
	Exercise("9.3", "The legacy products and office locations", run=[py("import_legacy_data.py")]),
	Exercise("10.1", "The approval workflow for Marketing articles", run=[py("setup_article_workflow.py", "--structures", "Article")]),
	Exercise("10.2", "Christian submits an article, Clara approves it", run=[py("publish_through_workflow.py", "--item", "10.2")]),
	Exercise(
		"10.3", "A site-wide change through workflow",
		run=[py("setup_article_workflow.py", "--structures", "Article,Announcement"), py("publish_through_workflow.py", "--item", "10.3")]),
	Exercise("11.1", "The Open Positions job search", deploy=["site"]),
	Exercise("11.2", "A blueprint for job listings", run=[py("setup_job_blueprint.py")], deploy=["site"]),
	Exercise(
		"11.3", "The Events page of upcoming hiring events",
		run=[py("load_hiring_events.py"), py("setup_future_events.py")], deploy=["site"]),
	Exercise("12.1", "The Inquiry Types picklist and the Contact Us object", run=[py("setup_contact_us.py")]),
	Exercise("12.2", "The Contact Us form", deploy=["site"]),
	Exercise("12.3", "The follow-up workflow", run=[py("setup_contact_us_workflow.py")]),
	Exercise("12.4", "The Contact Us Responses dashboard", run=[py("setup_contact_us_responses.py")], deploy=["site"]),
	Exercise("13.1", "The Clarity Audience Container fragment", deploy=["site"]),
	Exercise("13.2", "A distributor variant of Home", deploy=["site"]),
	Exercise(
		"14.1", "Start the AI Hub mock", note=(
			"Nothing to apply: start the mock yourself, as the workbook says (node bonus/ai-hub/server.mjs "
			"in a second terminal), and keep it running for 14.2 to 14.5.")),
	Exercise(
		"14.2", "Connect the mock", run=[py("setup_ai_hub.py", "--step", "14.2")], manual=[
			"Allow Guest to search (Service Access Policies have no API): Control Panel > Security > "
			"Service Access Policy > New. Name CLARITY_GUEST_SEARCH, Enabled and Default on, Title "
			"Clarity Guest Search, Service Class "
			"com.liferay.portal.search.rest.internal.resource.v1_0.SearchResultResourceImpl, Method "
			"Name getSearchPage. Save, then run python3 no-ai/solve.py 14.2 again: the connection "
			"test passes."]),
	Exercise("14.3", "The two agents", run=[py("setup_ai_hub.py", "--step", "14.3")]),
	Exercise("14.4", "The chatbot", run=[py("setup_ai_hub.py", "--step", "14.4")]),
	Exercise("14.5", "The chatbot on every page, with Click to Chat", deploy=["site"]),
]

# Before each deploy of clarity-site, these fit the tree to your instance: the page definitions
# name files, fields and categories by numeric ids, which differ on every instance. Each runs once
# its exercise is reached (the first item), so they also run after later exercises replace a page.
FITS = [
	("11.2", py("free_key_search.py")),
	("7.1", py("map_cms_images.py", "--skip-missing")),
	("7.2", py("map_attachment_fields.py")),
	("7.3", None),  # build_collections.py, with --through: see fit_commands()
	("8.4", py("setup_category_cards.py")),
]

# After each deploy of clarity-site, from this exercise on.
AFTER_DEPLOY = [
	("8.5", py("set_category_display_page.py")),
]


def key(id):
	return tuple(int(part) for part in id.split("."))


def fit_commands(exercise):
	commands = []

	for since, command in FITS:
		if exercise.key < key(since):
			continue

		if command is None:
			command = py("build_collections.py", "--through", exercise.id)

		commands.append(command)

	return commands


def after_deploy_commands(exercise):
	return [command for since, command in AFTER_DEPLOY if exercise.key >= key(since)]


def say(text=""):
	print(text, flush=True)


def show(command):
	return " ".join(os.path.relpath(c, ROOT) if os.path.isabs(c) and c.startswith(ROOT) else c for c in command).replace(sys.executable, "python3")


def backup(path):
	target = os.path.join(BACKUP, os.path.relpath(path, ROOT))
	os.makedirs(os.path.dirname(target), exist_ok=True)
	shutil.copy2(path, target)


WRITTEN = set()  # files this run wrote: an earlier exercise's copy needs no backup


def copy_file(source, target, dry_run):
	if os.path.exists(target):
		if filecmp.cmp(source, target, shallow=False):
			return False

		if not dry_run and target not in WRITTEN:
			backup(target)

	if not dry_run:
		os.makedirs(os.path.dirname(target), exist_ok=True)
		shutil.copy2(source, target)

	WRITTEN.add(target)

	return True


def sync_scripts(dry_run):
	changed = []

	for folder, dirs, names in os.walk(SCRIPTS_SRC):
		dirs[:] = sorted(d for d in dirs if d != "__pycache__")

		for name in sorted(names):
			source = os.path.join(folder, name)
			relative = os.path.relpath(source, SCRIPTS_SRC)

			if name != ".DS_Store" and copy_file(source, os.path.join(SCRIPTS_DST, relative), dry_run):
				changed.append(relative)

	if changed:
		say(f"  scripts/: {', '.join(changed)}")


def copy_exercise_files(exercise, dry_run):
	if not os.path.isdir(exercise.files):
		return []

	written = []

	for folder, _, names in os.walk(exercise.files):
		for name in sorted(names):
			if name == ".DS_Store":
				continue

			source = os.path.join(folder, name)
			relative = os.path.relpath(source, exercise.files)

			if copy_file(source, os.path.join(ROOT, relative), dry_run):
				written.append(relative)

	return written


def run(command, dry_run):
	say(f"  $ {show(command)}")

	if dry_run:
		return

	result = subprocess.run(command, cwd=ROOT)

	if result.returncode != 0:
		raise SystemExit(f"\nStopped: {show(command)} failed (exit {result.returncode}). Fix what it says, then run solve.py again: every step is safe to repeat.")


def deploy(what, exercise, dry_run):
	if "theme" in what:
		run(py("build_cx.py", "client-extensions/clarity-theme", "--deploy"), dry_run)

	if "site" in what:
		for command in fit_commands(exercise):
			run(command, dry_run)

		run(sh("deploy_site.sh"), dry_run)

		for command in after_deploy_commands(exercise):
			run(command, dry_run)


def check_ready():
	if not os.path.exists(os.path.join(ROOT, "configs", "local", "admin.properties")):
		raise SystemExit("No configs/local/admin.properties: do Setup S.3 first (copy configs/local/admin.properties.example).")

	sys.path.insert(0, SCRIPTS_DST)

	try:
		import liferay_client
		port = liferay_client.read_port()
	except Exception:
		port = 8080

	try:
		urllib.request.urlopen(f"http://localhost:{port}/c/portal/login", timeout=20)
	except urllib.error.HTTPError:
		pass
	except Exception:
		raise SystemExit(f"Liferay doesn't answer at http://localhost:{port}: start it first (Setup S.2).")


def apply(exercises, dry_run):
	say("Updating scripts/ from no-ai/scripts/" + (" (dry run)" if dry_run else ""))
	sync_scripts(dry_run)

	if not dry_run:
		check_ready()

	manual = []
	pending_deploy = set()

	for index, exercise in enumerate(exercises):
		say()
		say(f"== {exercise.id} {exercise.title}")

		if exercise.note:
			say(f"  {exercise.note}")

		for relative in copy_exercise_files(exercise, dry_run):
			say(f"  wrote {relative}")

		for command in exercise.run:
			run(command, dry_run)

		pending_deploy |= set(exercise.deploy)
		last = index == len(exercises) - 1

		# The theme deploys at once: the site's master pages need it registered first.
		if "theme" in exercise.deploy and not last:
			deploy(["theme"], exercise, dry_run)
			pending_deploy.discard("theme")

		# Several exercises in a row deploy the site once, at the end, like a catch-up kit: the
		# site initializer builds everything from the final files in one run.
		if pending_deploy and last:
			deploy(sorted(pending_deploy), exercise, dry_run)
			pending_deploy.clear()

		for step in exercise.manual:
			manual.append((exercise.id, step))

	say()

	if dry_run:
		say("Dry run: nothing was changed.")
	else:
		say(f"Done. Now do the Verify steps of {exercises[-1].id} in the workbook.")

		if os.path.isdir(BACKUP):
			say(f"Files that were replaced are in {os.path.relpath(BACKUP, ROOT)}/.")

	if manual:
		say()
		say("Still yours to do, by hand:")

		for id, step in manual:
			say(f"  {id}: {step}")


def list_exercises():
	for exercise in EXERCISES:
		parts = []

		if os.path.isdir(exercise.files):
			parts.append("copies files")

		parts += [show(c)[len("python3 -I scripts/"):] if "scripts/" in show(c) else show(c) for c in exercise.run]

		if exercise.deploy:
			parts.append("deploys " + " and ".join(exercise.deploy))

		if not parts:
			parts.append("nothing to apply" if exercise.note else "nothing to run: by hand only")

		say(f"{exercise.id:>5}  {exercise.title}")
		say(f"       {'; '.join(parts)}")

		for step in exercise.manual:
			say(f"       by hand: {step}")


def find(id):
	for exercise in EXERCISES:
		if exercise.id == id:
			return exercise

	raise SystemExit(f"No exercise {id}. See python3 no-ai/solve.py --list")


def main():
	parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	parser.add_argument("exercise", nargs="?", help="an exercise id, for example 6.2")
	parser.add_argument("--level", type=int, help="every exercise of a level")
	parser.add_argument("--through", help="every exercise from 1.1 to this one")
	parser.add_argument("--list", action="store_true", help="list the exercises")
	parser.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
	args = parser.parse_args()

	if args.list:
		list_exercises()
		return

	if args.exercise:
		exercises = [find(args.exercise)]
	elif args.level is not None:
		exercises = [e for e in EXERCISES if e.key[0] == args.level]
	elif args.through:
		last = find(args.through)
		exercises = [e for e in EXERCISES if e.key <= last.key]
	else:
		parser.print_help()
		return

	if not exercises:
		raise SystemExit("No exercises match.")

	os.chdir(ROOT)
	apply(exercises, args.dry_run)


if __name__ == "__main__":
	main()
