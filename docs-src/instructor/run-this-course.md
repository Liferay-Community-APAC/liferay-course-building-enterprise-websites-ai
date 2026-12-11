# Run this course

*Building Enterprise Websites with Liferay and AI* is open to any trainer: Liferay staff, partners, and teams training their own developers. Every slide, demo, test and catch-up kit is public, in the [course repository](https://github.com/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai). This page is where to start if you want to teach it.

## What's in the kit

| Material | What it's for | Where |
| --- | --- | --- |
| Workbook | What learners follow: Setup, 13 levels and a bonus, each exercise a prompt with acceptance criteria | [Workbook](../workbook/) |
| Instructor guide | How to run the three days: the first 30 minutes, the hands-on blocks, catching up, troubleshooting | [Instructor guide](index.html) |
| Schedule | All three days block by block, linked to the workbook, slides and demos | [Schedule](schedule.html) |
| Slides | Three decks, one per day, with speaker notes and a presenter view | [Day 1](slides/day-1.html), [Day 2](slides/day-2.html), [Day 3](slides/day-3.html) |
| Demo workbook | The 27 demos to run on the projector, with knowledge check answers | [Demos](demos.html) |
| Catch-up kits | The solution up to Levels 4, 7, 10 and 12, for learners who fall behind | `catch-up/` in the repository |
| Reference tests | One Playwright test per acceptance criterion, to check your build or a learner's | `instructor/tests/e2e/` in the repository |
| What's new | A one-page comparison with the original BEWL, for colleagues and managers | [What's new](whats-new.html) |

## What you need

- **Liferay know-how.** You should be able to answer questions on everything the course covers: users and permissions, sites, pages, fragments, design, Liferay CMS, collections, commerce, the headless APIs, workflow, search, objects and personalization. The [BEWL certification](https://learn.liferay.com/certification/building-enterprise-websites-with-liferay-certification) is a good benchmark.
- **One AI coding agent you know well.** Claude Code, OpenAI Codex or GitHub Copilot in agent mode. You demo with it, and learners will ask you about theirs.
- **A laptop that runs the course:** the [prerequisites](https://liferay-community-apac.github.io/resources/bewl-ai-prerequisites/), with either option for running Liferay: Docker given at least 8 GB of memory (Option A), or PostgreSQL 16 and the DXP bundle without Docker (Option B).
- **A DXP developer key** from one.liferay.com, so your demo build has the Search Blueprints of Level 11. Learners can use the free key from the [Liferay DXP Free Tier](https://one.liferay.com/p/liferay-dxp-free-tier); the workbook has paths for it.
- **Two full days and a room for up to 16 learners**, with a projector and reliable internet. Each learner brings a laptop and their own agent subscription.

## Your timeline

| When | What to do |
| --- | --- |
| 4 weeks before | Read the [instructor guide](index.html) and the [schedule](schedule.html). Decide which DXP key learners use, and how you'll get it to them. |
| 2 weeks before | Send learners the [prerequisites page](https://liferay-community-apac.github.io/resources/bewl-ai-prerequisites/). |
| 1 week before | [Set up your own machine](index.html#set-up-your-own-machine) and run the whole workbook once, with the agent you'll demo with. It takes most of a day, and it's the build you present from. Remind learners about their key and the prerequisites. |
| The day before | Check your build with [demo D1.1](demos.html#d11-tour-of-the-finished-clarity-site), and try the slides' **▶ Present** button on the projector setup. |
| Day 1 | Share the repository URL, then follow [the first 30 minutes](index.html#the-first-30-minutes). |
| After the course | Collect [course feedback](index.html#course-feedback), and tell learners about the certification. Learners who want to keep their work push it to a private repository of their own: [After the course: keep your work](../workbook/#after-the-course-keep-your-work-optional). |

## Before you teach it the first time

- **Hold the line on verification.** The agent builds; the learner checks in Liferay. The verify steps are where learners learn the product, so ask to see where they checked, not whether it worked.
- **Know the catch-up kits.** Learners fall behind, and the levels are chained. Read [Catching up](index.html#catching-up) and try one kit on your machine.
- **Expect the agents to change.** Agents and their models update often. Your run-through the week before is what tells you which prompts need help now.
- **Moving to a newer DXP release?** Rerun the reference tests and the catch-up kits on it first: they were proven on DXP 2026.Q3.10.

## Questions and fixes

Found a prompt that fails, a step that changed, or a mistake in the slides? Open an issue on the [course repository](https://github.com/Liferay-Community-APAC/liferay-course-building-enterprise-websites-ai/issues), or send a pull request: "Maintaining the course" in the repository's README explains how the pages are built.
