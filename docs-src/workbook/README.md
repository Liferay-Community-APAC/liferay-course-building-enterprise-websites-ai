# Building Enterprise Websites with Liferay and AI — Workbook

Over three days you build **Clarity Vision Solutions' public enterprise website** on Liferay DXP 2026.Q3. Every exercise is a **prompt** you give your AI coding agent, followed by a **check** you do yourself in Liferay: the agent does the typing, and you confirm the result on screen before you build on it.

🔑 **Which activation key?** The course runs on Liferay DXP with either key: the free key from the [Liferay DXP Free Tier](https://one.liferay.com/p/liferay-dxp-free-tier), or a developer key issued to you on one.liferay.com. One limitation: the **free key doesn't include Liferay Enterprise Search**, so it has no **Search Blueprints**. Levels 11.2 and 11.3 use blueprints; each has a **free-key path** that reaches the same result another way, and you lose only the blueprint itself. The bonus ⭐ 14.6 needs blueprints and has no free-key path. With a developer key, everything runs as written. Details: *Setup*, S.2.

## How the workbook works

Each level opens with a short intro, then its exercises. Every exercise uses the same blocks, always in this order. A block is left out when the exercise doesn't need it.

| Block | Meaning |
| --- | --- |
| 🎯 **Goal** | What exists when you're done. |
| **Requirement** and **Skills** | The requirement the exercise builds (R1 to R13) and the skills your agent relies on. |
| 📋 **Before the prompt** | Steps you do yourself before you send the prompt. |
| 💬 **Prompt** | The text to paste into your agent. |
| 🔑 **Free-key path** | A second prompt for the same goal, for the DXP Free Tier key, which lacks a feature the main prompt uses (Levels 11.2 and 11.3 only). |
| 📋 **After the prompt** | Steps you do yourself after the agent answers. |
| ✅ **Verify** | Where to look in Liferay, and what you should see. Look, don't change anything. |
| 🧪 **Acceptance criteria** | What must be true when the exercise is done, as checks a test can run: who checks (Guest, a persona, the admin over the API, or the files) and what they find. Each has an id, such as AC 2.3-1. |
| ⚠️ **If it doesn't match** | Likely causes, and what to tell the agent. |
| 📖 **Why it matters** | The concept behind the exercise, in a few sentences. |
| 🧠 **Knowledge check** | Three questions at the end of each level, after its exercises. Answer them on your own while your last prompt runs (about 3 minutes); your instructor then goes over the answers with the class. They're for you, not graded. |
| ⭐ **Extras** | Optional bonus exercises at the end of a level, for when you finish early. Every level's last bonus has your agent write a Playwright test of that level's acceptance criteria, so you can check your whole build again in a minute. |

Level intros also have:

| Block | Meaning |
| --- | --- |
| ⏱ | How long the level takes, including the talk, and which levels it builds on. |
| **Key terms** | The terms the level's exercises use, defined before you need them. |

## Working rules

- **Your agent builds, you verify.** ✅ **Verify** steps are read-only: open the screen, look, don't change anything. If what you see doesn't match, tell the agent what's wrong and let it fix it.
- **Get the course updates at the start of each level** (`git pull --ff-only`, as each level's first step shows). Fixes to prompts, skills and catch-up kits can land during the course.
- **One fresh agent session per exercise**, or per small group of related ones. A fresh session costs fewer tokens and stays focused. It picks the project up from `solution-context.md` and `solution-index.yaml` (Exercise S.1). To start one in VS Code: *Claude Code:* type `/clear` in its chat; *OpenAI Codex:* click **New chat** (+) at the top of the Codex panel; *GitHub Copilot:* click **New Chat** (+) at the top of the Chat view, and check it's still in *Agent* mode.
- **Using GitHub Copilot?** Set it up as in *Making GitHub Copilot faster* below before Level 1. It's slower than the other agents and more likely to wander off; a stronger model and one exercise per chat fix most of it.
- **Gradle or Blade blocked on your computer?** Deploys don't need them: your agent builds and deploys client extensions with `python3 scripts/build_cx.py client-extensions/<name> --deploy`, which needs only Python. If it tries Gradle and fails, tell it to use that.
- **Personas sign in with the password `learn`.** Use a private window for a persona, so you stay signed in as the admin in the other window.
- **You start and stop Liferay yourself, never the agent.** A server started inside an agent session stops when that session ends (Exercise S.2).
- **Keep the access lines.** Prompts that create something public say who may see it. Permission gaps fail silently: a page answers, a form saves, and only a visitor notices. Keep those lines when you adapt a prompt.

## Making GitHub Copilot faster

Copilot runs the same prompts and skills as Claude Code and Codex, but it picks a model for you, stops often for approval and keeps a long chat's history, which all slow it down. Before Level 1, and whenever it starts to drag:

1. **Pick a stronger model, not *Auto*.** Click the model name under the chat box and choose the newest **Claude Sonnet** in the list (or the newest GPT model if your organization doesn't offer Claude). *Auto* can route a step to a small model, and small models are the ones that invent API calls and repeat steps. Don't raise its thinking effort (the **>** next to the model): the default is right for this course, and higher is slower. On the free Copilot plan you can't choose: only *Auto* (shown as *Copilot Fusion*) is offered, so keep each chat to one exercise and use step 5 as soon as it drifts.
2. **Stay in *Agent* mode**, and start a **New Chat** (+) for every exercise. A long chat makes every request slower, and Copilot starts mixing up exercises.
3. **Approve once per session.** When Copilot asks to run a tool, open the arrow next to **Allow** and choose to allow it for this session, so it doesn't stop at every call. Read what it wants to do first, as always.
4. **Send the prompt as written, then let it run.** If it asks "Continue?", click **Continue**. The workspace raises that limit for you (`.vscode/settings.json`), so it should be rare.
5. **Stop it when it wanders.** Signs: it reads the same files again, retries a call that failed the same way, runs `gradle` or `blade` after they failed, or edits files the exercise doesn't mention. Click **Stop**, start a **New Chat**, and send the prompt again with this line added at the top:
   ```
   Read solution-context.md and the skill this exercise names first. Do only this
   exercise. Deploy with python3 scripts/build_cx.py if Gradle fails. Stop and ask me
   if something fails twice.
   ```
6. **Behind on time?** Use the catch-up kit your instructor names (`catch-up/`), rather than letting Copilot rebuild missed levels. To build one exercise without an agent, run the 🛠️ **Without AI** command under its goal (`no-ai/README.md` explains it).

The workspace's `.vscode/settings.json` also stops Copilot from reading the course's instructions and skills twice: the course keeps one copy for each agent, and Copilot reads all of them by default.

## Glossary

- **Global Menu:** the grid icon, top right. It opens the *Control Panel*, *CMS*, *Applications* and *Commerce*.
- **Site Menu:** the panel on the left of a site, opened with the icon at the top left. It holds the site's *Site Builder*, *Design*, *People* and *Configuration* sections.
- **Control Panel:** *Global Menu* → *Control Panel*. Settings for the whole instance: users, user groups, roles, sites and instance settings.
- **CMS:** *Global Menu* → *CMS*. Liferay CMS, where Spaces, content structures, content and files live (Level 6).
- **Applications menu:** *Global Menu* → *Applications*. Instance-wide applications, such as *Client Extensions*.
- **Private window:** your browser's private (incognito) window. Use it to look at the site as a visitor, or to sign in as a persona while you stay signed in as the admin.
- **Persona:** one of Clarity's test users, such as Christian Carter (Marketing Coordinator). Level 1 creates them from `context-source/data/personas.csv`. Their password is `learn`.
- **External reference code (ERC):** an ID you choose, such as `clarity-public`, that prompts use to address an item. It stays the same when the agent runs a prompt again or on another environment.
- **Requirement IDs (R1 to R13):** Clarity's requirements, from section 8 of `context-source/clarity-brief.md`. `solution-index.yaml` tracks which are done.
- **Skills:** instructions in `.claude/skills/` (or `.agents/skills/`) that tell your agent how Liferay behaves. You don't have to name them: the agent loads them from the prompt's wording. Naming one helps a less capable agent.
- **Workspace root:** the `bewl-ai` folder you open in VS Code (Exercise S.0). VS Code's terminal opens there.
- **MCP:** the Model Context Protocol, a standard way for an AI agent to use tools. Liferay's MCP server exposes Liferay's headless APIs as tools for your agent (Exercise S.3).

## Roadmap

| Day | Level | You build | Original BEWL challenge |
| --- | --- | --- | --- |
| 1 | [Setup](#setup-your-workspace-liferay-dxp-and-the-mcp-server) | The course repository in VS Code, PostgreSQL, DXP, MCP server, context files | 2 |
| 1 | [1 — Users and permissions](#level-1-users-and-permissions) | Personas, user groups, roles, least-privilege permissions | 3 |
| 1 | [2 — Sites](#level-2-sites) | The public site and the distributor portal, membership, site settings, instance home page | 4 |
| 1 | [3 — Pages and navigation](#level-3-pages-master-pages-and-navigation) | Page hierarchy, master pages, display page templates, navigation menus | 5, 6 |
| 1 | [4 — Fragments](#level-4-fragments-and-page-compositions) | The Clarity Components fragment set and page compositions | 7 |
| 1 | [5 — Design](#level-5-design-style-book-theme-css-favicon-and-logo) | Style book, Theme CSS client extension, favicon, logo | 8 |
| 1 | [6 — CMS content](#level-6-content-in-liferay-cms) | Spaces, content structures, file structures, entries, taxonomy | 9, 10, 11, 14 |
| 2 | [7 — Displaying content](#level-7-displaying-content-mapping-display-pages-and-collections) | Mapping, collections, the FAQ page, the announcement bar | 12, 15 |
| 2 | [8 — Commerce](#level-8-commerce-catalog-products-and-product-pages) | Catalog, specifications, products, channel, product pages | 16 |
| 2 | [9 — Headless APIs](#level-9-headless-apis-importing-legacy-data) | API Explorer, batch imports of legacy content and products | 17 |
| 2 | [10 — Workflow and publishing](#level-10-workflow-and-publishing) | Approval workflow for articles and the site-wide announcement | 18 |
| 2 | [11 — Search](#level-11-search-job-openings-blueprints-and-events) | Job search page, facets, search blueprints, upcoming events | 19, 20 |
| 2 | [12 — Objects](#level-12-objects-the-contact-us-form-and-its-follow-up) | Contact Us object, form, follow-up workflow, data set dashboard | 21 |
| 2 | [13 — Personalization](#level-13-personalization-a-home-page-for-distributors) | A Home page variant for distributors, by user group | 22 |
| Bonus | [14 — Liferay AI Hub](#level-14-liferay-ai-hub-an-ai-chatbot-for-your-website-bonus) | An AI chatbot on every page, built with Liferay AI Hub's agents and chatbots, answering from the site's content | — |

Challenge 1 (touring the finished site), Challenge 13 (ChatGPT content creation), the Liferay Data Platform overview and the performance tuning module aren't exercises in this course. Your instructor covers them in the slides.

The course avoids features Liferay has deprecated or moved to maintenance mode on 2026.Q3: it uses Liferay CMS instead of Web Content, Blogs, Documents and Media and Asset Libraries; workflow instead of Publications; Object fields instead of Custom Fields; and user-group targeting instead of DXP segments.

## After the course: keep your work (optional)

Everything your agent built is in your copy of the course repository, on your computer only: nothing has been pushed anywhere, and you can't push to the course repository. If you want to keep your work, push it to a **private repository of your own** on GitHub. It takes about five minutes.

📋 **Steps:**
1. **Check that nothing secret goes in.** Your admin credentials, your activation key and your agent's MCP configuration are git-ignored. In VS Code's terminal, at the workspace root:
   ```bash
   git status --short
   ```
   The list shows what you changed and added: `client-extensions/`, `scripts/`, `solution-context.md` and the like. It must not show `admin.properties`, an `.xml` key or `.mcp.json`. If one shows, stop and ask your instructor or your agent why before you go on.
2. **Commit your work:**
   ```bash
   git add -A
   git commit -m "My Clarity build"
   ```
3. **Create an empty private repository** on GitHub: *New repository*, a name such as `bewl-ai-clarity`, **Private**, and **no** README, `.gitignore` or license, so it starts empty. Copy its URL.
4. **Push to it.** Keep the course repository as a second remote called `course`, so you can still get its updates, and make your new repository `origin`. Replace the URL with yours:
   ```bash
   git remote rename origin course
   git remote add origin https://github.com/<your-account>/bewl-ai-clarity.git
   git push -u origin main
   ```
   GitHub asks you to sign in the first time.

✅ **Verify:** your repository's page on GitHub shows your `client-extensions` folder and the *Private* label.

ℹ️ **Note:** Git keeps your **files**: the site initializer, the theme, the scripts and the context files. It doesn't keep Liferay's **data**: the content, users and settings live in its database (Option A: Docker's volumes; Option B: your PostgreSQL). To rebuild the site on another computer, set up Liferay as in Setup, deploy the client extensions, and rerun the scripts and prompts. To get later updates of the course, run `git pull course main`.
