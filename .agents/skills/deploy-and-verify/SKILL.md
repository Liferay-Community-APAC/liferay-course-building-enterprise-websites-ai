---

description: Deploy a client extension, module, or theme to the running Liferay server (Tomcat or Docker) and verify it started. Use at the end of any skill that produces deployable artifacts, when the user asks to deploy, when verifying that a previous deployment took effect, or when troubleshooting a bundle that does not appear in Liferay.
name: deploy-and-verify

---

# Deploy and Verify

Package a target, push it to the running Liferay runtime, and confirm OSGi started the bundle.

## When to Invoke

- A build skill (`scaffold-client-extension`, `scaffold-fragment`, `theme-and-design`, etc.) finishes producing source files.
- The user says "deploy", "redeploy", "push to Liferay".
- A previously deployed bundle is missing or in an inconsistent state.

## Hybrid Execution Paths

Pick the path that matches your current capabilities.

### Path A: CLI Capable Agent

Run the deploy command and verify via logs and HTTP. Continue with the Workflow below.

### Path B: Text Only Agent

Provide the user with the exact command (`blade gw deploy`, for this course's Docker container and the Tomcat bundle alike, or `python3 scripts/build_cx.py client-extensions/<name> --deploy` without Gradle; other Docker workspaces: `./gradlew deploy "-Ddeploy.docker.container.id=$(docker compose ps --quiet liferay)"`). Ask them to paste back any lines containing `STARTED` or `Error`. For UI verification, instruct them to check the "Client Extensions" or "App Manager" Control Panel.

## Workflow

### Identify the Target

Target type drives the command:

| Target type | Detection | Command (this course: Docker or Tomcat) | Other Docker workspaces |
| --- | --- | --- | --- |
| Client extension | `client-extension.yaml` under `client-extensions/<name>/` | `cd client-extensions/<name> && blade gw deploy` | `./gradlew deploy "-Ddeploy.docker.container.id=$(docker compose ps --quiet liferay)"` |
| OSGi module | `bnd.bnd` and `build.gradle` under `modules/<name>/` | `cd modules/<name> && blade gw deploy` | Same as client extension (run from module dir) |
| Theme | `liferay-theme.json` under `themes/<name>/` | `cd themes/<name> && blade gw deploy` | Same as client extension (run from theme dir) |
| Fragment collection (file based) | `fragments/group/<collection>/` under a site initializer | Deploys via the parent `siteInitializer` client extension | Same |

When the target lives across multiple modules (siteInitializer with batch + layouts + fragments), deploy from the client extension root.

**This course's Docker container** bind-mounts `bundles/osgi/client-extensions`, `bundles/osgi/modules` and `bundles/osgi/configs` at `/opt/liferay/osgi/…`, so `blade gw deploy` writes the artifact where the running container picks it up, exactly as for a Tomcat bundle. No `-Ddeploy.docker.container.id`, no image build, no `docker cp`. `rm bundles/osgi/client-extensions/<name>.zip` before a clean deploy works the same way (verified 2026.q3.10: a `siteInitializer` zip deployed into the mount ran `Initialized … in 1400 ms`).

**Other Docker workspaces**: do NOT use `docker cp` or `docker exec` for deployment. The Gradle deploy targets the running container directly via `-Ddeploy.docker.container.id`. The container must be running and healthy first. Before the first `docker compose up`, run `./gradlew deploy` so artifacts are present when the container initializes.

### Without Gradle or Blade

On a locked-down computer Gradle often can't run: it downloads its plugins on the first build, and a blocked network or a blocked `blade` stops it. This course's `scripts/build_cx.py` builds the same zip with Python alone (no packages, no network) and copies it to `bundles/osgi/client-extensions/`, which both Option A and Option B read:

```bash
python3 scripts/build_cx.py client-extensions/<name> --deploy
```

Use it whenever `blade gw deploy` fails to start the build (no `blade`, Gradle download or plugin resolution errors, `Could not resolve`, proxy or certificate errors), or when the user says Gradle isn't available. Don't spend turns repairing Gradle. It covers `siteInitializer`, `batch`, both OAuth application types, and every frontend type. Two limits:

- **`themeCSS`** needs compiled CSS. The script takes it from the project's last Gradle build, or from `scripts/prebuilt/<project>/css` (the course ships the Clarity theme's there). SCSS changes in `src/css` are not compiled: put extra CSS in a `globalCSS` client extension, which needs no compiling, and say so to the user.
- **Microservice types** (`objectAction`, `workflowAction`, `notificationType`, …) aren't supported: they need their own runtime.

Verify exactly as below: the zip is the same one Gradle writes (compared file by file on 2026.Q3.10).

### Run the Deploy

Invoke through Blade (`blade gw deploy`); in other Docker workspaces, Gradle with the container id. If Gradle can't run, use `scripts/build_cx.py` (above) instead. Capture the build output. A failure here is a build problem; surface the message and stop.

**Parallel execution**: run the deploy command as a nonblocking background process so log watching can happen concurrently. Use whatever background execution mechanism your tool provides.

### Tail for STARTED

Watch the log until either of these markers appears:

- `STARTED <bundle-symbolic-name>_<version>` — success
- `Error processing <path>` or stack trace mentioning the bundle — failure

The log is `bundles/logs/liferay.<YYYY-MM-DD>.log` (date in GMT) for this course's Docker container and the Tomcat bundle alike; `docker compose logs --follow liferay` shows the same lines plus Tomcat's own output.

**catalina.out caveat (Tomcat only)**: `bundles/tomcat*/logs/catalina.out` is append only across reboots — a previous boot's `Server startup in` line will false positive on a naive grep. Bookmark the line count before booting and check only lines added after:

```bash
START_LINE=$(wc --lines < bundles/tomcat*/logs/catalina.out 2>/dev/null || echo 0)
blade server start
until tail --lines +$(( ${START_LINE} + 1 )) bundles/tomcat*/logs/catalina.out 2>/dev/null \
      | grep --quiet "Server startup in"; do sleep 3; done
```

Use `until grep` rather than `tail --follow=name --retry` polling.

The bundle symbolic name comes from `Bundle-SymbolicName` in `bnd.bnd`, or from `client-extension.yaml` `id` (prefixed by the workspace project ID).

### Smoke Check

After STARTED:

- **Custom element / iframe / globalCSS / globalJS**: hit a page that hosts the resource and confirm three things — the network panel loads the asset (HTTP `200 OK`), the page HTML actually contains a `<script>` or `<link>` tag referencing the CE asset, and API calls from the widget still succeed when the page is viewed as a nonadmin user (catches Guest visibility gaps).
- **Theme**: visit a site using the theme and confirm the styles applied.
- **Object action / workflow action / notification type / object validation rule / object entry manager**: visit Control Panel and confirm the entry appears in the relevant admin panel (Objects → Actions, Workflow → Definitions, etc.).
- **Batch / site initializer**: verify the configured site or data exists by listing it via REST (e.g. `GET /o/headless-admin-site/v1.0/sites`).

For Headless APIs and Client Extension assets, success means HTTP `200 OK` on the resource URL — not just a successful deploy exit code.

### Troubleshoot

When STARTED never appears:

- **Liferay down**: probe `http://localhost:${PORT}` and check `docker compose ps`. If it is down, ask the user to start it (`docker compose up -d`, or `blade server start` for the bundle).
- **Bundle in `INSTALLED` state but not `ACTIVE`**: open a Gogo shell with `telnet localhost 11311` and run `lb | grep <bsn>` to see the wired state, then `diag <id>` to read the resolution error.
- **Stale cache**: Docker: `docker compose up -d --force-recreate liferay` (a new container starts with a clean OSGi state; data and mounts are kept). Tomcat: stop it, delete `bundles/osgi/state/` and `work/`, start it. Either is a restart under `CLAUDE.md` → "Server Restarts".
- **Missing dependency**: read `bnd.bnd` `Import-Package` against the OSGi registry.

## MultiCET Deployment Sequencing

When deploying multiple client extensions in the same cycle, deploy in this order so each later layer can resolve everything it depends on:

1. **Branding / CSS CETs** (`themeCSS`, `themeFavicon`, `globalCSS`) — must be live before any markup references them.

1. **Data layer Batch CETs** (`batch`) — Object Definitions and seed data must exist before pages or widgets reference them.

1. **Custom Element CETs** (`customElement`) — must be `STARTED` before a Site Initializer tries to place them on a page.

1. **Site Initializers** (`siteInitializer`) — last, after every CET they depend on is verified active.

**Site Initializer timing pitfall.** Site Initializers place Custom Element widgets onto pages during deploy. If a Custom Element CET is not yet `STARTED` when the Site Initializer runs, the widget placement is **silently skipped**: the log shows a `Cannot invoke` warning and the initializer reports success anyway. If widgets are missing on the provisioned site, redeploy the Site Initializer once every referenced CE shows `STARTED` in the log. Treat any `Cannot invoke` line in the log during initializer deploy as a hard failure even when the overall task reports success.

## Starting and Stopping the Liferay Server

**Tomcat only**: `blade server run` (foreground, real time logs) or `blade server start` (background). Prefer `blade server run` when debugging — `blade server start` can silently exit without console output. These commands do **not** work for Docker.

**Docker** (this course's default): the user runs `docker compose up -d` at the workspace root, and `docker compose stop` to stop. `docker compose restart liferay` restarts Liferay alone. Never `docker compose down -v`: it deletes the database and Liferay's data.

## Environment Specifics

- **Tomcat**: if `configs/local/portal-ext.properties` changed, copy it to `bundles/portal-ext.properties` and restart the server, following `CLAUDE.md` → "Server Restarts". Do NOT use `blade gw initBundle` — it deletes the entire bundle directory.
- **Docker (this course)**: edit `configs/local/portal-ext.properties` or `configs/local/osgi/configs`; they are copied into the container at every start, so `docker compose restart liferay` applies them (a `.config` file also applies live when written to `bundles/osgi/configs`). Environment variables in `docker-compose.yml` override properties.
- **Docker (prebuilt image, other workspaces)**: configure via `liferay.env` environment variables. Changes require a container restart (`docker compose down && docker compose up`), under the same restart policy.
- **Docker (custom image)**: if `docker-compose.yaml` uses `build:` instead of `image:`, configuration files in `configs/docker/` are baked into the image by the workspace Gradle plugin. Rebuild the image to apply changes.

## portal-ext.properties Sync (Tomcat)

Copying `configs/local/portal-ext.properties` to `bundles/portal-ext.properties` is destructive. If any property exists only in `bundles/portal-ext.properties` (e.g. added via the portal UI or a manual runtime edit), a blind copy silently deletes it. Diff the two files before syncing and migrate any `bundles/`-only properties to `configs/local/` first. Verify the property is honored at runtime after restart — matching file contents is not the same as runtime activation.

## Success Signal

TODO / inferred — verify against a running bundle. The Tail for STARTED and Smoke Check steps above are the observable completion checks; confirm on a live bundle.

## References

- Blade CLI: `https://learn.liferay.com/w/dxp/development/tooling/blade-cli`
- Client extensions: `https://learn.liferay.com/w/dxp/development/client-extensions`