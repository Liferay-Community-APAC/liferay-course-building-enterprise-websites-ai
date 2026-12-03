#!/usr/bin/env python3
"""
Build a client extension project into dist/<project>.zip without Gradle or Blade,
and optionally deploy it. Needs only Python 3 (no packages to install).

    python3 scripts/build_cx.py client-extensions/clarity-site --deploy
    python3 scripts/build_cx.py client-extensions/clarity-theme --deploy

--deploy copies the zip to bundles/osgi/client-extensions/, where Liferay picks it up
(Option B reads that folder directly; Option A's container mounts it). It writes the same
zip layout as the workspace's Gradle plugin (`blade gw deploy`) for the types this course
uses:

- siteInitializer and batch, with their oAuthApplicationHeadlessServer
- oAuthApplicationHeadlessServer and oAuthApplicationUserAgent on their own
- frontend types: themeCSS, themeFavicon, themeSpritemap, globalCSS, globalJS,
  customElement, iframe, staticContent, jsImportMapsEntry, editorConfigContributor,
  fdsCellRenderer, fdsFilter

themeCSS needs compiled CSS (clay.css, main.css and their _rtl twins), which only the
Gradle theme build produces from src/css. This script takes it from the project's last
Gradle build (build/liferay-client-extension-build/static/css) if there is one, otherwise
from scripts/prebuilt/<project>/css. Changes to src/css SCSS are not compiled here: put
extra CSS in a globalCSS client extension instead, which needs no compiling.

Microservice types (objectAction, workflowAction, notificationType, ...) need their own
runtime and are not supported: use Gradle for those.
"""

import argparse
import fnmatch
import json
import os
import re
import shutil
import sys
import time
import zipfile

FRONTEND = {
	"customElement", "editorConfigContributor", "fdsCellRenderer", "fdsFilter",
	"globalCSS", "globalJS", "iframe", "jsImportMapsEntry", "staticContent",
	"themeCSS", "themeFavicon", "themeSpritemap", "commerceCheckoutStep",
}
OAUTH = {
	"oAuthApplicationHeadlessServer": "com.liferay.oauth2.provider.configuration.OAuth2ProviderApplicationHeadlessServerConfiguration",
	"oAuthApplicationUserAgent": "com.liferay.oauth2.provider.configuration.OAuth2ProviderApplicationUserAgentConfiguration",
}
BATCH = {"batch", "siteInitializer"}
CET_PID = "com.liferay.client.extension.type.configuration.CETConfiguration"
NOT_TYPE_SETTINGS = {"description", "name", "properties", "sourceCodeURL", "type"}
THEME_CSS = ("clay.css", "clay_rtl.css", "main.css", "main_rtl.css")


def fail(message):
	print("build_cx: " + message, file=sys.stderr)
	sys.exit(1)


# --- A small YAML reader for client-extension.yaml (maps, lists, scalars, comments) ---

def _scalar(text):
	text = text.strip()

	if not text:
		return None

	if text[0] in "\"'" and text[-1] == text[0] and len(text) > 1:
		inner = text[1:-1]
		return inner.replace("\\\"", "\"") if text[0] == "\"" else inner.replace("''", "'")

	if text in ("true", "True"):
		return True

	if text in ("false", "False"):
		return False

	if re.fullmatch(r"-?\d+", text):
		return int(text)

	if re.fullmatch(r"-?\d+\.\d+", text):
		return float(text)

	if text.startswith("[") and text.endswith("]"):
		return [_scalar(item) for item in text[1:-1].split(",") if item.strip()]

	return text


def _strip_comment(line):
	quote = None

	for i, ch in enumerate(line):
		if quote:
			if ch == quote:
				quote = None
		elif ch in "\"'":
			quote = ch
		elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
			return line[:i]

	return line


def parse_yaml(text):
	lines = []

	for raw in text.splitlines():
		line = _strip_comment(raw.replace("\t", "    ")).rstrip()

		if line.strip() and line.strip() != "---":
			lines.append((len(line) - len(line.lstrip()), line.strip()))

	def block(i, indent):
		if lines[i][1].startswith("- "):
			result = []

			while i < len(lines) and lines[i][0] == indent and lines[i][1].startswith("- "):
				item = lines[i][1][2:]

				if re.match(r"^[^\"'\s][^:]*:(\s|$)", item):
					sub = indent + 2
					lines[i] = (sub, item)
					value, i = mapping(i, sub)
					result.append(value)
				else:
					result.append(_scalar(item))
					i += 1

			return result, i

		return mapping(i, indent)

	def mapping(i, indent):
		result = {}

		while i < len(lines) and lines[i][0] == indent and not lines[i][1].startswith("- "):
			key, _, rest = lines[i][1].partition(":")
			key = _scalar(key)
			rest = rest.strip()
			i += 1

			if rest in ("|", ">", "|-", ">-"):
				parts = []

				while i < len(lines) and lines[i][0] > indent:
					parts.append(lines[i][1])
					i += 1

				result[key] = ("\n" if rest.startswith("|") else " ").join(parts)
			elif rest:
				result[key] = _scalar(rest)
			elif i < len(lines) and (lines[i][0] > indent or (lines[i][0] == indent and lines[i][1].startswith("- "))):
				result[key], i = block(i, lines[i][0])
			else:
				result[key] = None

		return result, i

	if not lines:
		return {}

	value, i = block(0, lines[0][0])

	if i != len(lines):
		fail("couldn't read client-extension.yaml near: " + lines[i][1])

	return value


# --- Building ---

def project_id(name):
	return re.sub(r"[^a-z0-9]", "", name.lower())


def workspace_root(start):
	path = os.path.abspath(start)

	while True:
		if os.path.exists(os.path.join(path, "gradle.properties")) or os.path.isdir(os.path.join(path, "configs")):
			return path

		parent = os.path.dirname(path)

		if parent == path:
			fail("couldn't find the workspace root (the folder with gradle.properties) above " + start)

		path = parent


def type_setting_value(key, value, project_dir, static_dir):
	if isinstance(value, bool):
		return "true" if value else "false"

	if isinstance(value, list):
		return "\n".join(type_setting_value(key, v, project_dir, static_dir) for v in value)

	if isinstance(value, dict):
		return json.dumps(value, separators=(",", ":"))

	value = str(value)

	if static_dir and any(ch in value for ch in "*?[") and not value.startswith("http"):
		matches = []

		for root, _, files in os.walk(static_dir):
			for name in files:
				rel = os.path.relpath(os.path.join(root, name), static_dir).replace(os.sep, "/")

				if fnmatch.fnmatch(rel, value):
					matches.append(rel)

		if not matches:
			fail("%s: no file in static/ matches %s" % (key, value))

		return sorted(matches)[0]

	return value


def build(project_dir, deploy):
	project_dir = os.path.abspath(project_dir.rstrip("/"))
	yaml_path = os.path.join(project_dir, "client-extension.yaml")

	if not os.path.isfile(yaml_path):
		fail("no client-extension.yaml in " + project_dir)

	with open(yaml_path, encoding="utf-8") as f:
		spec = parse_yaml(f.read())

	project = os.path.basename(project_dir)
	pid = project_id(project)
	root = workspace_root(project_dir)
	assemble = spec.pop("assemble", None) or []
	entries = {k: v for k, v in spec.items() if isinstance(v, dict) and "type" in v}

	if not entries:
		fail("client-extension.yaml defines no client extension")

	types = {e["type"] for e in entries.values()}
	unknown = types - FRONTEND - set(OAUTH) - BATCH

	if unknown:
		fail("type %s needs Gradle (microservices need their own runtime, or the type isn't supported here)" % ", ".join(sorted(unknown)))

	if types & FRONTEND and types & BATCH:
		fail("a project can't combine frontend and batch/siteInitializer types")

	stage = os.path.join(project_dir, "build", "no-gradle")
	shutil.rmtree(stage, ignore_errors=True)
	os.makedirs(stage)

	stamp = int(time.time() * 1000)
	header = None

	# Frontend: copy the assemble blocks, then the compiled theme CSS.
	static_dir = None

	if types & FRONTEND:
		static_dir = os.path.join(stage, "static")
		os.makedirs(static_dir)
		header = ("Liferay-Client-Extension-Frontend", "static/")

		for block in assemble:
			src = os.path.join(project_dir, block.get("from", ""))
			dest = os.path.join(stage, block.get("into", "static"))

			if os.path.isdir(src):
				shutil.copytree(src, dest, dirs_exist_ok=True)
			elif os.path.isfile(src):
				os.makedirs(dest, exist_ok=True)
				shutil.copy2(src, dest)
			else:
				print("build_cx: warning: assemble source %s doesn't exist" % block.get("from"), file=sys.stderr)

		if "themeCSS" in types:
			candidates = [
				os.path.join(project_dir, "build", "liferay-client-extension-build", "static", "css"),
				os.path.join(project_dir, "build", "buildTheme", "css"),
				os.path.join(root, "scripts", "prebuilt", project, "css"),
			]
			css_from = next((c for c in candidates if all(os.path.isfile(os.path.join(c, n)) for n in THEME_CSS)), None)

			if not css_from:
				fail("themeCSS needs compiled CSS (%s), which only the Gradle theme build makes. None in %s" % (", ".join(THEME_CSS), ", ".join(os.path.relpath(c, root) for c in candidates)))

			os.makedirs(os.path.join(static_dir, "css"), exist_ok=True)

			for name in THEME_CSS:
				shutil.copy2(os.path.join(css_from, name), os.path.join(static_dir, "css", name))

			print("build_cx: theme CSS from %s (SCSS in src/css isn't compiled without Gradle)" % os.path.relpath(css_from, root))

	# Batch and site initializer.
	batch_oauth = None

	for key, entry in entries.items():
		if entry["type"] == "siteInitializer":
			src = os.path.join(project_dir, "site-initializer")

			if not os.path.isdir(src):
				fail("siteInitializer needs a site-initializer/ folder")

			out = os.path.join(stage, "site-initializer")
			os.makedirs(out)

			with zipfile.ZipFile(os.path.join(out, "site-initializer.zip"), "w", zipfile.ZIP_DEFLATED) as z:
				z.write(src, "site-initializer/")

				for dirpath, dirnames, filenames in os.walk(src):
					dirnames.sort()

					for d in dirnames:
						z.write(os.path.join(dirpath, d), os.path.relpath(os.path.join(dirpath, d), project_dir).replace(os.sep, "/") + "/")

					for name in sorted(filenames):
						if name == ".DS_Store":
							continue

						full = os.path.join(dirpath, name)
						z.write(full, os.path.relpath(full, project_dir).replace(os.sep, "/"))

			with open(os.path.join(out, "site-initializer.json"), "w", encoding="utf-8") as f:
				json.dump({"externalReferenceCode": entry.get("siteExternalReferenceCode", ""), "name": entry.get("siteName", "")}, f, indent=2)

			header = ("Liferay-Client-Extension-Site-Initializer", "site-initializer/")
			batch_oauth = entry.get("oAuthApplicationHeadlessServer")
		elif entry["type"] == "batch":
			src = os.path.join(project_dir, "batch")

			if os.path.isdir(src):
				shutil.copytree(src, os.path.join(stage, "batch"))

			header = ("Liferay-Client-Extension-Batch", "batch/")
			batch_oauth = entry.get("oAuthApplicationHeadlessServer")

	# The configuration file: one OSGi configuration per entry, as Gradle writes it.
	config = {}

	for key in sorted(entries):
		entry = entries[key]
		etype = entry["type"]

		if etype in BATCH:
			continue

		common = {
			":configurator:policy": "force",
			"baseURL": "${portalURL}/o/" + project,
			"buildTimestamp": stamp,
			"description": entry.get("description", "") or "",
			"dxp.lxc.liferay.com.virtualInstanceId": "default",
			"name": entry.get("name", key),
			"projectId": pid,
			"projectName": project,
			"properties": [],
			"sourceCodeURL": entry.get("sourceCodeURL", "") or "",
			"type": etype,
			"webContextPath": "/" + project,
		}

		if etype in OAUTH:
			scopes = entry.get("scopes") or []
			settings = []

			for k in sorted(k for k in entry if k.startswith(".")):
				common[k] = entry[k]
				settings.append("%s=%s" % (k, entry[k]))

			for k, v in entry.items():
				if k.startswith(".") or k in NOT_TYPE_SETTINGS:
					continue

				settings.append("%s=%s" % (k, type_setting_value(k, v, project_dir, None)))

			common["homePageURL"] = "$[conf:.serviceScheme]://$[conf:.serviceAddress]"
			common["scopes"] = scopes
			common["typeSettings"] = settings
			config["%s~%s" % (OAUTH[etype], key)] = dict(sorted(common.items()))
			continue

		settings = []

		for k, v in entry.items():
			if k in NOT_TYPE_SETTINGS or k.startswith("."):
				continue

			if k == "frontendTokenDefinitionJSON":
				with open(os.path.join(project_dir, v), encoding="utf-8") as f:
					settings.append(k + "=" + json.dumps(json.load(f), separators=(",", ":"), ensure_ascii=False))
			elif k == "scriptElementAttributes":
				settings.append("scriptElementAttributesJSON=" + json.dumps(v, separators=(",", ":")))
			else:
				settings.append("%s=%s" % (k, type_setting_value(k, v, project_dir, static_dir)))

		common["typeSettings"] = settings
		config["%s~%s" % (CET_PID, key)] = dict(sorted(common.items()))

	with open(os.path.join(stage, project + ".client-extension-config.json"), "w", encoding="utf-8") as f:
		json.dump(config, f, indent=2, ensure_ascii=False)

	# LCP.json, Dockerfile and the plugin package properties, as Gradle writes them.
	env = {"LIFERAY_ROUTES_CLIENT_EXTENSION": "/etc/liferay/lxc/ext-init-metadata", "LIFERAY_ROUTES_DXP": "/etc/liferay/lxc/dxp-metadata"}

	if types & FRONTEND:
		probe = {"httpGet": {"path": "/", "port": 80}}
		lcp = {"cpu": 0.05, "env": env, "environments": {"dev": {"loadBalancer": {"cdn": False, "targetPort": 80}}, "infra": {"deploy": False}}, "id": pid, "kind": "Deployment", "livenessProbe": probe, "loadBalancer": {"cdn": True, "targetPort": 80}, "memory": 50, "readinessProbe": probe, "scale": 1}
		docker = "FROM liferay/caddy:latest\n\nCOPY static/ /public_html/"
	elif types & BATCH:
		lcp = {"cpu": 0.2, "env": dict({"LIFERAY_BATCH_OAUTH_APP_ERC": batch_oauth} if batch_oauth else {}, **env), "environments": {"infra": {"deploy": False}}, "id": pid, "kind": "Job", "memory": 300, "scale": 1}
		folder = "site-initializer" if header[0].endswith("Site-Initializer") else "batch"
		docker = "FROM liferay/batch:latest\n\n#ENV LIFERAY_BATCH_CURL_OPTIONS=\"-v\"\n\nCOPY --chown=liferay:liferay /%s /opt/liferay/%s" % (folder, folder)
	else:
		lcp = {"cpu": 0.1, "env": env, "environments": {"infra": {"deploy": False}}, "id": pid, "kind": "Job", "memory": 10, "scale": 1}
		docker = "# TODO: LPS-176095\n\nFROM liferay/noop"

	with open(os.path.join(stage, "LCP.json"), "w", encoding="utf-8") as f:
		json.dump(lcp, f, indent="\t")

	with open(os.path.join(stage, "Dockerfile"), "w", encoding="utf-8") as f:
		f.write(docker)

	os.makedirs(os.path.join(stage, "WEB-INF"))
	props = ["#" + time.strftime("%a %b %d %H:%M:%S %Z %Y"), "Bundle-SymbolicName=" + pid]

	if header:
		props.append("%s=%s" % header)

	props += ["module-group-id=liferay", "name=" + project]

	with open(os.path.join(stage, "WEB-INF", "liferay-plugin-package.properties"), "w", encoding="utf-8") as f:
		f.write("\n".join(props) + "\n")

	# Zip it.
	dist = os.path.join(project_dir, "dist")
	os.makedirs(dist, exist_ok=True)
	zip_path = os.path.join(dist, project + ".zip")

	with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
		for dirpath, dirnames, filenames in os.walk(stage):
			dirnames.sort()

			for d in dirnames:
				z.write(os.path.join(dirpath, d), os.path.relpath(os.path.join(dirpath, d), stage).replace(os.sep, "/") + "/")

			for name in sorted(filenames):
				if name == ".DS_Store":
					continue

				full = os.path.join(dirpath, name)
				z.write(full, os.path.relpath(full, stage).replace(os.sep, "/"))

	print("build_cx: built %s (%s)" % (os.path.relpath(zip_path, root), ", ".join(sorted(types))))

	if deploy:
		target = os.path.join(root, "bundles", "osgi", "client-extensions")
		os.makedirs(target, exist_ok=True)
		tmp = os.path.join(os.path.dirname(target), "." + project + ".zip.tmp")
		shutil.copy2(zip_path, tmp)
		os.replace(tmp, os.path.join(target, project + ".zip"))
		print("build_cx: deployed to %s" % os.path.relpath(os.path.join(target, project + ".zip"), root))


def main():
	parser = argparse.ArgumentParser(description="Build (and deploy) a client extension without Gradle.")
	parser.add_argument("projects", nargs="+", help="client extension project folders, e.g. client-extensions/clarity-site")
	parser.add_argument("--deploy", action="store_true", help="copy the zip to bundles/osgi/client-extensions/")
	args = parser.parse_args()

	for project in args.projects:
		build(project, args.deploy)


if __name__ == "__main__":
	main()
