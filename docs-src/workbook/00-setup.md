# Setup — Your workspace, Liferay DXP and the MCP server

⏱ **About 60 minutes**, with the talk · **Builds on:** the prerequisites

**What you'll build:** the course repository open in VS Code, Liferay DXP running on PostgreSQL, your AI agent connected to Liferay's MCP server, and the two context files every later session reads. Do this once, on the first morning.

▶ **Watch first:** [Setup with Option A (Docker)](../walkthroughs/setup-option-a.html) ([日本語](../walkthroughs/setup-option-a.ja.html)), a 4-minute narrated walkthrough. It was recorded before Setup was shortened: there you create `admin.properties` by hand and turn on MCP in a separate step, both of which S.3 now does in one prompt.

**Key terms**
- **Workspace root:** the `bewl-ai` folder you open in VS Code. Its terminal opens there, and every command runs there unless a step says otherwise.
- **Context files:** `solution-context.md` (what Clarity is building) and `solution-index.yaml` (what's done and what's left). A new agent session picks the project up from them.
- **Requirements R1 to R13:** Clarity's requirements, listed in section 8 of `context-source/clarity-brief.md`.
- **Option A or B:** how you run PostgreSQL and Liferay DXP (S.2). **Option A**, Docker: both as containers, from `docker-compose.yml`. **Option B**, without Docker: PostgreSQL installed on your computer, and Liferay as a Tomcat bundle in `bundles/`. Both are fine, and you start and stop Liferay yourself either way.
- **Blade:** Liferay's command-line tool. Your agent uses it to build and deploy client extensions.
- **MCP server:** Liferay's Model Context Protocol server at `/o/mcp`. It lets your agent call Liferay's APIs as tools instead of hand-writing `curl` commands.

ℹ️ **Note:** before you start, finish the [prerequisites](https://liferay-community-apac.github.io/resources/bewl-ai-prerequisites/): Git, JDK 21 and Blade (they build your client extensions), VS Code and your AI agent installed and signed in, and what your option for running Liferay needs: for Option A, Docker running with 8 GB of memory and the Liferay DXP and PostgreSQL images pulled; for Option B, PostgreSQL 16 installed and the Liferay DXP bundle downloaded. Have your DXP activation key file at hand: the free key from the [Liferay DXP Free Tier](https://one.liferay.com/p/liferay-dxp-free-tier), or a developer key issued to you on one.liferay.com. The free key has one limitation in this course: no Search Blueprints (see S.2). S.0's prompt checks all of this for you.

### S.0 — Get the course repository and open it in VS Code

🎯 **Goal:** the course repository on your computer, open as a folder in VS Code, and your agent confirming that it reads the course's instructions and that your computer is ready to start Liferay.

**Skills:** none, the prompt is self-contained

💡 **Can't install or run Docker, Java or Blade on your computer, or does it have less than 16 GB of memory?** Run the course in **GitHub Codespaces** instead, a cloud machine with everything installed: follow [*Running the course in GitHub Codespaces*](#running-the-course-in-github-codespaces) at the end of this chapter instead of steps 1 to 5, then come back for step 6.

📋 **Before the prompt:**
1. **Pick a short folder for your courses.** Use a path with no spaces, outside any folder synced by OneDrive, iCloud Drive or Dropbox: sync tools lock the files the build writes. We use `~/courses` on macOS and Linux, and `C:\courses` on Windows.
2. **Open a terminal**: the *Terminal* app on macOS or Linux, *PowerShell* on Windows. Create the folder and go into it.

   macOS and Linux:
   ```bash
   mkdir -p ~/courses
   cd ~/courses
   ```

   Windows (PowerShell):
   ```powershell
   New-Item -ItemType Directory -Force C:\courses
   Set-Location C:\courses
   git config --global core.longpaths true
   ```
   The last line lets Git on Windows handle the long paths a Liferay workspace creates.
3. **Clone the repository** into a folder named `bewl-ai`. You don't need a GitHub account:
   ```bash
   git clone https://github.com/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai.git bewl-ai
   ```
   It takes a minute and ends with `Resolving deltas: 100%` (or `done`).
4. **Open the folder in VS Code.** Start VS Code, choose *File* → *Open Folder…* (on macOS, *File* → *Open…*), select `courses/bewl-ai` and click *Open* (*Select Folder* on Windows). Open the **folder**, not a file inside it: that's how your agent finds the course's instructions and skills.

   If you've installed VS Code's `code` command, `cd bewl-ai` then `code .` does the same.
5. **Trust the folder.** VS Code asks *Do you trust the authors of the files in this folder?* Click **Yes, I trust the authors**. In Restricted Mode, agents and the terminal can't work in the folder.
6. **Open VS Code's terminal**: *Terminal* → *New Terminal*. It opens at the folder's root, which the workbook calls the **workspace root**. From now on, run every command in this terminal unless a step says otherwise.
7. **Open your agent's chat**, as you did for the prerequisites check:
   - *Claude Code:* click the Claude icon, or run *Claude Code: Open* from the Command Palette (*View* → *Command Palette…*).
   - *OpenAI Codex:* click the Codex icon in the left bar.
   - *GitHub Copilot:* open the Chat view (*View* → *Chat*), switch the mode to **Agent**, and pick the newest **Claude Sonnet** (or newest GPT) model instead of *Auto*. On the free Copilot plan the other models need an upgrade, and the picker offers only *Auto* (shown as *Copilot Fusion*): keep it, Setup works with it. The workbook's *Making GitHub Copilot faster* has the rest.

   Sign in if it asks.
8. Send the prompt below. When your agent asks for permission to read files or run a command, read what it wants to do, then allow it. By default your agent asks before it changes files or runs commands; keep it that way for this course.

💬 **Prompt:**
```
Read this workspace's instructions (.claude/CLAUDE.md, or AGENTS.md if
that's the file you read). Don't install, start, stop or change anything.

1. Answer in four short lines: what this workspace is for, the Liferay DXP
   version named in gradle.properties, the folder your skills come from, and
   the absolute path of the workspace root.
2. Check that this computer is ready to start Liferay (workbook Setup S.2):
   my operating system; Java 21 and Blade on the PATH; whether ports 8080
   and 5432 are free; an activation key (.xml) in configs/local/deploy/;
   if Docker is running, how much memory it has (Liferay needs 8 GB); if
   it isn't, whether PostgreSQL's psql is installed. If there's no key,
   list the activation key files (.xml) in my Downloads folder and offer to
   copy the one I pick.
3. Finish with a table: each check, its result, and for each one that
   failed, the fix for my operating system.
```

📋 **After the prompt:** if your key isn't in `configs/local/deploy/` yet, tell the agent which file to copy, or drag your key file from your Downloads folder onto that folder in VS Code's Explorer yourself. It's the free key (`Liferay Free Activation Key.xml`) or a developer key you downloaded from one.liferay.com; the [prerequisites](https://liferay-community-apac.github.io/resources/bewl-ai-prerequisites/#bw-key) show how to get either. Every `.xml` file in that folder is git-ignored: it never leaves your computer.

✅ **Verify** (look, don't change anything):
1. The agent's answer: it names a Liferay Workspace for Clarity Vision Solutions, `dxp-2026.q3.10`, and `.claude/skills` (Claude Code) or `.agents/skills` (other agents). The workspace root is the `bewl-ai` folder you opened.
2. The agent's table: every check passes, or the failed ones come with a fix. Fix them before S.2. For Option B (S.2), Docker doesn't need to run, but PostgreSQL does.
3. VS Code's status bar (bottom left): it shows the branch **main**.

⚠️ **If it doesn't match:**
- The agent says it can't find these files: VS Code has a file open instead of the folder, or a different folder. Repeat step 4.
- Docker has less than 8 GB of memory: S.2, Option A, *If it doesn't match*, has the setting for your system.
- Port 8080 or 5432 is in use: another Liferay or PostgreSQL is running. Stop it first, or use it for Option B if it's a PostgreSQL 16 you installed for the course.
- The agent offers to start Liferay or install something at this point: say no. You do that yourself in S.2.

### S.1 — Seed the context files

🎯 **Goal:** two files at the workspace root that let any new agent session pick up the project: `solution-context.md` (what Clarity is building) and `solution-index.yaml` (what's done and what's left).

**Skills:** none, the prompt is self-contained

💬 **Prompt:**
```
We're building Clarity Vision Solutions' public enterprise website on Liferay
DXP during a two-day course. Seed two files at the workspace root:
solution-context.md and solution-index.yaml.

First confirm that context-source/clarity-brief.md and context-source/README.md
exist. Stop and tell me if either is missing; don't invent content.

solution-context.md: read the brief and write a short summary (one page, not
a copy): who Clarity is, the site's five goals, the personas with their
responsibilities, the two sites, and where the content lives (CMS Spaces).
Cite context-source files by path instead of copying them.

solution-index.yaml: a top-level "requirements" list with one entry per
requirement R1-R13 in section 8 of the brief, each with: id, title, level
(the number in the brief's "Built in" column), status: todo, and an empty
artifacts list.

Don't create or change anything else. Read both files back to me.
```

✅ **Verify** (look, don't change anything):
1. `solution-context.md` in VS Code: it fits on a screen or two and names the personas.
2. `solution-index.yaml` in VS Code: 13 entries, all `status: todo`.

🧪 **Acceptance criteria** (Level 1's Playwright bonus, 1.3, tests these):

- **AC S.1-1** · *Files:* `solution-context.md` and `solution-index.yaml` exist at the workspace root.
- **AC S.1-2** · *Files:* `solution-index.yaml` has a `requirements` list of 13 entries, R1 to R13, each with an `id`, `title`, `level` and `status`.

⚠️ **If it doesn't match:** if `solution-context.md` is much longer than a screen or two, ask the agent to shorten it. Every new session reads it, so a long file costs tokens on every prompt for the rest of the course.

### S.2 — Start PostgreSQL and Liferay DXP

🎯 **Goal:** PostgreSQL and Liferay DXP 2026.Q3.10 running on your computer, with Liferay at `http://localhost:8080`.

**Skills:** none, you do this yourself

There are two ways to run them. **Both are fine:** pick the one that suits your computer. It's the same Liferay, reading the same `configs/local/portal-ext.properties` and the same `bundles/` folders, so every later exercise, script and prompt works the same with either, and your agent finds out which one you use by itself (S.4).

| | Option A: Docker | Option B: without Docker |
| --- | --- | --- |
| PostgreSQL | A container | Installed on your computer |
| Liferay | A container | A Tomcat bundle, unpacked by Blade into `bundles/` |
| You start and stop it with | `docker compose up -d --wait` / `docker compose stop` | `blade server start --tail` / `blade server stop` |
| Needs | Docker, with 8 GB of memory for it | PostgreSQL 16, and the Liferay DXP bundle (downloaded in the prerequisites) |
| Choose it when | You have Docker, or can install it | You can't or don't want to run Docker (a managed laptop, for example), or Docker can't give Liferay enough memory |

Both options need your activation key in `configs/local/deploy/` first (S.0 checked it). The free key is issued for `localhost`, so open Liferay at `http://localhost:8080`, as the workbook does.

⚠️ **Before you start:** you start and stop Liferay, not the agent. Never ask the agent to run `docker compose up`, `stop`, `restart` or `down`, or `blade server start` or `stop`: restarting Liferay drops the agent's MCP connection, and a server started inside an agent session stops when that session ends.

🔑 **On the free key?** The DXP Free Tier doesn't include **Liferay Enterprise Search** (Search Blueprints, search elements, semantic search and search tuning), and it can't be added to a free key. In this course that affects only Level 11, which has a free-key path for each exercise it affects, and bonus 14.6, which you skip. To check your key once Liferay is up: *Global Menu* → *Applications*. If there's no **Blueprints**, follow Level 11's free-key paths. A developer key runs everything as written.

#### Option A: Docker

📋 **Steps** (there's no prompt in this exercise):
1. **Make sure Docker is running** (Colima: `colima start`; Rancher Desktop or Docker Desktop: the app is open), with the 8 GB of memory S.0 checked.
2. **Start PostgreSQL and Liferay**, in VS Code's terminal, at the workspace root:
   ```bash
   docker compose up -d --wait
   ```
   It creates three containers: `clarity-postgres`, `clarity-liferay-init` (it prepares the `bundles/` folders, then exits) and `clarity-liferay`. Then it waits until Liferay answers. The first start creates the database and takes several minutes (more if it downloads the images, a few GB, because you didn't pull them before the course). It ends with `Container clarity-liferay Healthy`.

   To watch Liferay start meanwhile, run `docker compose logs -f liferay` in a second terminal (*Terminal* → *New Terminal*). `Ctrl+C` stops following the log, not Liferay.

Then go to *Verify* below. Stop Liferay and PostgreSQL with `docker compose stop`, and start them again with `docker compose up -d --wait`. Your data stays in Docker volumes when you stop them or restart your computer; only `docker compose down -v` deletes it.

#### Option B: without Docker

📋 **Steps:**
1. **Run PostgreSQL 16 on your computer**, with a user `liferay` (password `liferay`) and a database `lportal`, on port 5432. That's what `configs/local/portal-ext.properties` already expects, so nothing in the workspace changes. Pick your system:

   **macOS (Homebrew):**
   ```bash
   brew install postgresql@16
   brew services start postgresql@16
   "$(brew --prefix postgresql@16)/bin/psql" -d postgres -c "CREATE ROLE liferay LOGIN PASSWORD 'liferay';" -c "CREATE DATABASE lportal OWNER liferay;"
   ```
   No Homebrew? [Postgres.app](https://postgresapp.com/) works too: put it in *Applications*, open it, create and start a PostgreSQL 16 server, then run the last command with `/Applications/Postgres.app/Contents/Versions/16/bin/psql`.

   **Windows, without admin rights** (the zip, no installer): download the **PostgreSQL 16** zip for Windows x86-64 from [EDB's binaries page](https://www.enterprisedb.com/download-postgresql-binaries) and extract it to `C:\courses`, which gives `C:\courses\pgsql`. Then, in PowerShell:
   ```powershell
   C:\courses\pgsql\bin\initdb.exe -D C:\courses\pgsql-data -U postgres -A trust -E UTF8 --no-locale
   C:\courses\pgsql\bin\pg_ctl.exe -D C:\courses\pgsql-data -l C:\courses\pgsql-data\server.log start
   C:\courses\pgsql\bin\psql.exe -U postgres -d postgres -c "CREATE ROLE liferay LOGIN PASSWORD 'liferay';" -c "CREATE DATABASE lportal OWNER liferay;"
   ```
   This PostgreSQL listens on your computer only (`localhost`), and doesn't start with Windows: run the `pg_ctl.exe … start` line again after each restart of your computer, before Liferay. If you have admin rights, EDB's PostgreSQL 16 installer works too: give the `postgres` user a password you'll remember, then run the `psql.exe` line from its `bin` folder, with that password.

   **Linux (Ubuntu or Debian):**
   ```bash
   sudo apt install postgresql
   sudo -u postgres psql -c "CREATE ROLE liferay LOGIN PASSWORD 'liferay';" -c "CREATE DATABASE lportal OWNER liferay;"
   ```
   `apt` installs your distribution's PostgreSQL, which may be older than 16 (Ubuntu 22.04 has 14). Check with `psql --version`; if it's older, install `postgresql-16` from [PostgreSQL's own apt repository](https://www.postgresql.org/download/linux/ubuntu/) instead.

   Each `psql` line answers `CREATE ROLE` and `CREATE DATABASE`. If it says *already exists*, it was done before: carry on.
2. **Prepare the bundle**, at the workspace root. On macOS and Linux:
   ```bash
   bash scripts/setup_bundle.sh
   ```
   On Windows (PowerShell):
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\setup_bundle.ps1
   ```
   The script runs `blade server init`, which unpacks DXP 2026.Q3.10 into `bundles/` and copies `configs/common` and `configs/local` (your `portal-ext.properties`, activation key and OSGi configuration) into it. It uses the bundle you downloaded to `~/.liferay/bundles` in the prerequisites; without one, it downloads it first (over 1 GB). Then it removes the bundle's sample database and search index: left in place, Liferay would start with Liferay's sample admin instead of Clarity's. It ends with `Done. Start Liferay yourself with: blade server start --tail`.

   The script runs only once: if `bundles/` already has a Tomcat bundle, it stops without changing anything, so it can't delete a Liferay that has started.
3. **Start Liferay:**
   ```bash
   blade server start --tail
   ```
   The first start creates the database and takes several minutes. Wait for `Server startup in [...] milliseconds`, then press `Ctrl+C`: that stops following the log, not Liferay.

**If Blade or Gradle is blocked on your computer**, do step 2 by hand: download and unpack the bundle, copy the workspace's settings into it, and remove the sample data. On macOS and Linux:
```bash
curl -fLO https://releases-cdn.liferay.com/dxp/2026.q3.10/liferay-dxp-tomcat-2026.q3.10-1793707249.tar.gz
mkdir -p bundles
tar -xzf liferay-dxp-tomcat-2026.q3.10-1793707249.tar.gz -C bundles --strip-components 1
cp -R configs/common/. configs/local/. bundles/
rm -rf bundles/data bundles/osgi/state
```
On Windows (PowerShell):
```powershell
curl.exe -fLO https://releases-cdn.liferay.com/dxp/2026.q3.10/liferay-dxp-tomcat-2026.q3.10-1793707249.zip
New-Item -ItemType Directory -Force bundles
tar -xf liferay-dxp-tomcat-2026.q3.10-1793707249.zip -C bundles --strip-components 1
robocopy configs\common bundles /E
robocopy configs\local bundles /E
Remove-Item -Recurse -Force bundles\data, bundles\osgi\state
```
If the download is blocked too, get the file from your instructor (on a USB stick, for example) and run the rest from where it is. Never run the last line once Liferay has started: it deletes Liferay's files. Instead of step 3, start Liferay with `bundles/tomcat/bin/catalina.sh run` (Windows: `bundles\tomcat\bin\catalina.bat run`). Leave that terminal open: `Ctrl+C` in it stops Liferay. Deploys don't need Gradle either: the agent uses `scripts/build_cx.py` (the workbook's *Working rules*).

Then go to *Verify* below. Stop Liferay with `blade server stop`, and start it again with `blade server start --tail`. Start PostgreSQL first if it isn't running (on Windows with the zip, after every restart of your computer).

##### Option B, last resort: Hypersonic instead of PostgreSQL

If you can't run PostgreSQL either, Liferay can use **Hypersonic**, the small database built into the bundle, as the original BEWL course did. Liferay doesn't recommend it beyond trying things out, and two problems are known on this release in parts of this course: **deleting a CMS structure can hang** (Level 6), and **two notification actions on the same trigger can deadlock Liferay** (Level 12). Either one needs a restart (`blade server stop`, then `blade server start --tail`). Use PostgreSQL if you can.

Skip Option B's step 1, and in step 2 add `--hypersonic` (Windows: `-Hypersonic`):
```bash
bash scripts/setup_bundle.sh --hypersonic
```
The script also copies `configs/hypersonic/portal-setup-wizard.properties` into `bundles/`. Then start Liferay (step 3). In *Portal Properties*, `jdbc.default.url` now starts with `jdbc:hsqldb:`, and the database is in `bundles/data/hypersonic`. If you ever run `blade server init` yourself, it overwrites that file: copy it again (`cp configs/hypersonic/portal-setup-wizard.properties bundles/`) before you start Liferay.

#### Verify, for both options

✅ **Verify** (look, don't change anything):
1. Open `http://localhost:8080`: the Liferay home page shows.
2. Sign in as `admin@clarityvisionsolutions.com` with password `learn`. The first sign-in shows a *Terms of Use* notice about Liferay Enterprise Search: read it and close it with **Done**, after the page has finished loading. Until it's closed it covers every admin screen, and the Playwright bonus tests that read admin screens fail.
3. *Global Menu* → *Control Panel* → *Server Administration* → *Properties* → *Portal Properties*: `jdbc.default.url` contains `postgresql` (`jdbc:hsqldb:` on Hypersonic).

🧪 **Acceptance criteria** (Level 1's Playwright bonus, 1.3, tests these):

- **AC S.2-1** · *Browser, as Guest:* `http://localhost:8080/` answers with a Liferay page, not an error.
- **AC S.2-2** · *Browser, as the admin:* signing in through `/c/portal/login` with the credentials in `configs/local/admin.properties` succeeds.

⚠️ **If it doesn't match:**
- **Port 8080 or 5432 is already in use:** stop the other program first. Never run Options A and B at the same time: both use port 8080, and their PostgreSQL both use 5432.
- **Option A: `docker compose up -d --wait` ends with `clarity-liferay is unhealthy`, or Liferay restarts in a loop or stops with exit code 137:** Docker doesn't have enough memory, most often. Read the end of `docker compose logs liferay`, then give Docker 8 GB and run `docker compose up -d --wait` again:

  **macOS with Colima:** restart Colima with 8 GB:
  ```bash
  colima stop
  colima start --cpu 4 --memory 8 --vm-type vz --mount-type virtiofs
  ```

  **macOS with Docker Desktop:** *Settings* (the gear icon) → *Resources* → *Advanced*, set **Memory** to 8 GB or more, then click **Apply & restart**.

  **Windows (Rancher Desktop or Docker Desktop):** both run their containers in WSL 2, which sets the limit. In PowerShell, write it to `.wslconfig` in your user folder, then restart WSL:
  ```powershell
  Set-Content -Path "$env:USERPROFILE\.wslconfig" -Value "[wsl2]`nmemory=8GB"
  wsl --shutdown
  ```
  If you already have a `.wslconfig`, open it in VS Code instead and set `memory=8GB` under `[wsl2]`. Then quit and start Rancher Desktop or Docker Desktop again.

  **Linux (Docker Engine):** Docker uses your computer's memory directly, so this only fails if the computer has less than 8 GB. Make sure your user can run `docker` without `sudo` (`docker ps` works). If it can't, run `sudo usermod -aG docker $USER`, then log out and back in.
- **Option A, Linux only:** Liferay's container runs as user ID 1000 and writes its log files readable by that user only. If `id -u` doesn't print `1000` (it does for the first user on most Linux installs), your agent can't read `bundles/logs`: use Option B. If you still want PostgreSQL in Docker, skip Option B's step 1 and run `docker compose up -d postgres` instead.
- **Option B: `Connection refused` to `localhost:5432` in the log:** PostgreSQL isn't running. Start it (Windows: the `pg_ctl.exe … start` line; macOS: `brew services start postgresql@16`), then `blade server stop` and `blade server start --tail`.
- **Option B: `password authentication failed for user "liferay"`:** the `liferay` user has another password. Run `ALTER ROLE liferay PASSWORD 'liferay';` with `psql`, as in Option B's step 1.
- **Option B: every API call answers 403, or you can't sign in as the Clarity admin:** Liferay started once with the bundle's sample data. Stop it, delete `bundles/`, drop and create the `lportal` database again (`DROP DATABASE lportal;` then the `CREATE DATABASE` line), run step 2 again, then start it.

📖 **Why it matters:** both options give you the same Liferay. With Option A, Liferay's container shares a few folders with your workspace under `bundles/` (created on the first start); with Option B, the Tomcat bundle *is* in `bundles/`. Either way your agent deploys client extensions into `bundles/osgi/client-extensions` and reads the log in `bundles/logs`, so it works the same way with both. Only how you start and stop Liferay differs.

### S.3 — Connect your agent to Liferay

🎯 **Goal:** your agent signing in to Liferay as the Clarity admin without you ever typing a password into a chat, and connected to Liferay's MCP server at `http://localhost:8080/o/mcp`, so it can call Liferay's APIs as a tool instead of hand-writing `curl` commands.

**Skills:** `mcp-server`

💬 **Prompt:**
```
Using the mcp-server skill, connect me to this workspace's running Liferay.

1. If configs/local/admin.properties doesn't exist, copy it from
   configs/local/admin.properties.example (the training admin). Confirm
   .gitignore lists admin.properties.
2. Read the admin email and password from it, never printing the password,
   and check them: GET /o/headless-admin-user/v1.0/my-user-account with Basic
   auth on Liferay's HTTP port (CLAUDE.md says how to find it). Show me the
   name and emailAddress from the response.
3. Probe the MCP server: a JSON-RPC initialize request to /o/mcp, with the
   same Basic auth. Show me the serverInfo. The workspace already turns the
   server on (configs/local/osgi/configs); if /o/mcp answers 404, follow the
   skill to turn it on, without restarting Liferay.
4. Register it as an HTTP (Streamable HTTP, not SSE) MCP server named
   "liferay" in the configuration file of the agent I'm using right now:
   .mcp.json for Claude Code, .vscode/mcp.json for GitHub Copilot,
   .codex/config.toml for Codex. Authenticate with a Basic Authorization
   header built from configs/local/admin.properties.
5. Make sure .gitignore lists that configuration file: it holds a credential.
6. Tell me exactly how to restart my session so the server loads.
```

📋 **After the prompt:**
1. **Restart your agent session** (close and reopen the chat, or reload the VS Code window). Agents read their MCP configuration only when a session starts.
2. Approve the project's `liferay` server if your agent asks (Claude Code does, for servers in `.mcp.json`).
3. **GitHub Copilot:** if the chat later shows *1 workspace customization needs an update to keep working*, click **Review Migrations**, then **Migrate…** and **Migrate**. Copilot's new agent runtime reads MCP servers from `.mcp.json`, so it moves `liferay` there from `.vscode/mcp.json`. The server keeps working, and `.mcp.json` is git-ignored too.

✅ **Verify** (look, don't change anything):
1. The agent's answer: it shows *Clarity Admin* and `admin@clarityvisionsolutions.com`, and a `serverInfo`. None of its messages contains the password.
2. `configs/local/admin.properties` in VS Code: it has the admin's email and password. You didn't type them: the agent copied the course's template.
3. Your agent's MCP server list, after the restart (Claude Code: type `/mcp`; Copilot: *MCP: List Servers* in the Command Palette; Codex: its MCP settings): `liferay` is listed as connected. Copilot starts it on first use, so it may show *Stopped*: select it, then **Start Server**.
4. *Global Menu* → *Control Panel* → *Instance Settings* → *Platform* → *MCP Server*: **Enabled** is checked. Don't change it.

![Instance Settings → MCP Server, with Enabled checked. The notice that the configuration isn't saved is expected: the workspace turns it on with a configuration file, not this form.](screenshots/s-4-mcp-server.png)

🧪 **Acceptance criteria** (Level 1's Playwright bonus, 1.3, tests these):

- **AC S.3-1** · *Files:* `configs/local/admin.properties` exists, and git ignores it (`git check-ignore` matches it).
- **AC S.3-2** · *API, as the admin:* `my-user-account` returns the email address `admin@clarityvisionsolutions.com`.
- **AC S.3-3** · *API, as the admin:* a JSON-RPC `initialize` request to `/o/mcp` answers with a `serverInfo`.
- **AC S.3-4** · *Files:* the agent's MCP configuration file (`.mcp.json`, `.vscode/mcp.json` or `.codex/config.toml`) exists, and git ignores it.

⚠️ **If it doesn't match:** if the server shows as connected but lists no tools, Liferay was restarted since your session started. Reconnect or restart the session.

📖 **Why it matters:** Liferay DXP 2026.Q3's MCP server exposes every headless API (sites, pages, CMS, objects, commerce, users…) as tools, which the agent discovers at runtime and calls with the permissions of the user it authenticates as. On 2026.Q3 it has two switches: the feature flag `LPD-63311` in `configs/local/portal-ext.properties`, and the *MCP Server* instance setting, an ordinary OSGi configuration that the workspace ships in `configs/local/osgi/configs`. Both are on from Liferay's first start. The credentials file is how every later session signs in: your agent reads it for Basic auth and never prints the password.

### S.4 — Read the terrain

🎯 **Goal:** in your restarted session, the agent confirms the facts every later prompt depends on, before anything is built.

**Skills:** none

💬 **Prompt:**
```
Read .claude/CLAUDE.md (or .agents/ if that's what you use) and tell me,
without changing anything: the workspace root, the DXP version from
gradle.properties, the database Liferay is using, whether Liferay runs in
Docker or as a Tomcat bundle and on which port, how you authenticate,
whether the liferay MCP server is available to you (call it to list its
tool sets), and which sites already exist in the instance.
```

✅ **Verify** (look, don't change anything):
1. `gradle.properties` and `configs/local/portal-ext.properties` in VS Code: they match what the agent reported.
2. The agent's answer: it listed the MCP server's tool sets by calling it, not from memory.
3. *Global Menu* → *Control Panel* → *Sites*: the only sites are Liferay's defaults. The Clarity sites don't exist yet.

ℹ️ **Note:** from here on, start a new agent session when you move to an exercise that doesn't build directly on the previous one, as the workbook's *Working rules* describe. To start one in VS Code: *Claude Code:* type `/clear` in its chat; *OpenAI Codex:* click **New chat** (+) at the top of the Codex panel; *GitHub Copilot:* click **New Chat** (+) at the top of the Chat view, and check it's still in *Agent* mode.

### Running the course in GitHub Codespaces

🎯 **Goal:** the course in a cloud machine, with JDK 21, Blade, Python, Node, Docker, Chrome and the agents' extensions already installed, so nothing needs installing or allowing on your computer.

**Skills:** none, you do this yourself

**What you need:**
- A **GitHub account** (a free one is fine), and either a browser or VS Code with the **GitHub Codespaces** extension.
- A network that reaches `github.com`, `*.github.dev` and `*.app.github.dev`. Your computer only shows the screen: downloads, builds and Liferay all run in GitHub's cloud.
- **Usage:**
  - The codespace has 4 cores and 16 GB. A free personal account includes 120 core-hours a month, about 30 hours on this machine, which covers the two days.
  - The codespace stops after 30 minutes without activity. Stop it yourself at the end of each day: on [github.com/codespaces](https://github.com/codespaces), open its **⋯** menu and choose **Stop codespace**.

📋 **Steps:**
1. **Save your activation key as a Codespaces secret** (optional, but it saves a step):
   1. Open [github.com/settings/codespaces](https://github.com/settings/codespaces) and click **New secret**.
   2. Name it `LIFERAY_ACTIVATION_KEY`.
   3. Open your key file (`.xml`) in a text editor and paste its whole content as the value.
   4. Under *Repository access*, choose `Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai`.

   The codespace writes it to `configs/local/deploy/`, which git ignores. Without the secret, drag the key file onto that folder in the Explorer later, as S.0 describes.
2. **Create the codespace:** open [codespaces.new/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai](https://codespaces.new/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai?quickstart=1) and click **Create codespace**. The machine type is set to 4 cores and 16 GB for you.

   The first creation takes about 10 minutes: it installs Blade and Chrome and downloads Liferay (a few GB). Later starts take a minute.
3. **Open it in VS Code on your computer** if you can: in the codespace, open the menu (☰, top left) and choose **Open in VS Code Desktop**. VS Code then forwards Liferay to `http://localhost:8080` on your computer, exactly as the workbook writes it, which also suits the free key, issued for `localhost`.

   **In the browser only?** That works too. Liferay is then at the address in the **Ports** tab (next to *Terminal*), on the **Liferay (8080)** row: `https://<your-codespace>-8080.app.github.dev`. Wherever the workbook says `http://localhost:8080` for your browser, use that address instead. Your agent keeps using `localhost:8080` inside the codespace.
4. **Continue with S.0's step 6.** Three differences:
   - Your workspace root is `/workspaces/liferay-course-building-enterprise-websites-ai`, not `bewl-ai`.
   - The Claude Code, Codex and GitHub Copilot Chat extensions are already installed. Sign in to yours.
   - In the browser, VS Code can open the folder in **Restricted Mode** without asking (*Restricted Mode* at the left of the status bar). Click it, then **Trust**, as in S.0's step 5.
5. **S.2 mostly does itself.** When the codespace has your key (from the secret), it starts PostgreSQL and Liferay (Option A) every time it starts, and S.3's credentials file is already there. Run `docker compose up -d --wait`: it returns once Liferay answers, at once if it already does. If you dragged your key in yourself after the codespace was created, this is also the command that starts Liferay the first time. Then do S.2's *Verify*.

⚠️ **Keep the codespace until the course ends.** Your work lives in it: deleting the codespace deletes your workspace and your Liferay. Stopping it, or GitHub stopping it when you're away, keeps both. After a restart, the codespace starts Liferay again by itself; `docker compose up -d --wait` waits until it answers.

📖 **Why it matters:** the codespace runs the same `docker-compose.yml` and workspace as everyone else, so every exercise, script and prompt works unchanged. Only where the computer is differs. The setup lives in `.devcontainer/` if you're curious.
