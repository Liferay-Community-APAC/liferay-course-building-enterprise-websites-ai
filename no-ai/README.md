# The workbook without AI

Every exercise in the workbook asks an AI agent to build something. If you'd rather not use one, or your agent is stuck, this folder builds the same thing with a script. You run one command per exercise, then do that exercise's ✅ Verify steps and 🧠 Knowledge check yourself, like everyone else.

It's the same result the agent would produce, taken from a clean run of the workbook on DXP 2026.Q3.10. It's an answer key, so read what it does: each exercise's files are in `no-ai/exercises/<exercise>/`, and its scripts in `no-ai/scripts/`, each with a comment at the top that says what it does and why.

## Before you start

Do the Setup chapter's **S.2** (PostgreSQL and Liferay running) and **S.3** (`configs/local/admin.properties` in place) yourself. You don't need an agent, so skip S.1 and S.4. You need Python 3 (it comes with the course's prerequisites) and Bash (on Windows, Git Bash).

## Run an exercise

From the workspace root:

```bash
python3 no-ai/solve.py 6.2
```

It does three things:

1. Copies the exercise's finished files into your workspace (for example a page of the site initializer in `client-extensions/clarity-site/`), and its scripts into `scripts/`.
2. Runs the exercise's scripts against your Liferay: they create what the exercise creates, over the same REST APIs your agent would call, and print what they read back.
3. Deploys what changed, with `scripts/deploy_site.sh` for the site.

Then it lists anything still yours to do by hand (a few settings have no API), and you do the exercise's ✅ Verify steps in the workbook.

Run the exercises in order. Each one expects the ones before it, whoever did them: you can do some with your agent and some with `solve.py`.

## Other ways to run it

| Command | What it does |
| --- | --- |
| `python3 no-ai/solve.py --list` | Every exercise, and what `solve.py` does for it |
| `python3 no-ai/solve.py --level 7` | Every exercise of a level, in order |
| `python3 no-ai/solve.py --through 9.3` | Every exercise from 1.1 to 9.3: a way to catch up, like the catch-up kits, but to any exercise |
| `python3 no-ai/solve.py 7.3 --dry-run` | What it would copy and run, changing nothing |

Several exercises in one command deploy the site once, at the end.

## Your own files are kept

When `solve.py` replaces a file you already have (say, a Home page your agent built), it copies yours to `.no-ai-backup/<date-time>/` first. It never deletes anything.

It replaces whole files, so an exercise that changes a page brings that page to its state at the end of the exercise. If you changed the page in your own way, compare it with the backup.

## What's still yours to do

Some steps have no API, so no agent could do them either. `solve.py` prints them when you reach them:

- **2.3:** the site's virtual host.
- **2.5:** the instance's Home URL, Default Landing Page and Default Logout Page.
- **9.1:** exploring the API yourself (nothing to apply).
- **14.1:** starting the AI Hub mock in a second terminal.
- **14.2:** the Service Access Policy that lets Guest search.

The workbook's 📋 steps, such as impersonating a persona or submitting a form as Guest, are yours whichever way you build.

## Instance-specific ids

Some page definitions point at files, fields and categories by numeric id, and those ids differ on every instance. From 7.1 on, `solve.py` runs the scripts that look them up on your Liferay and rewrite the tree before each deploy (`map_cms_images.py`, `map_attachment_fields.py`, `build_collections.py`, `setup_category_cards.py`, and on the DXP Free Tier key, `free_key_search.py`). That's also why the exercise files carry placeholder ids.

## For instructors

- The folders in `no-ai/exercises/` mirror the workspace: `no-ai/exercises/7.3/client-extensions/clarity-site/...` is copied to `client-extensions/clarity-site/...`.
- `no-ai/scripts/` holds the catch-up kits' scripts, plus each script's per-exercise option (`setup_sites.py --step 2.2`, for example) and the new scripts of Levels 12 and 14.
- A learner's build is checked with the reference tests in `instructor/tests/e2e/`, as for any build.
