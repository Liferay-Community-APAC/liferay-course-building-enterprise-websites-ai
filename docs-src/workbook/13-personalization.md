# Level 13 — Personalization: a Home page for distributors

⏱ **About 35 minutes**, with the talk and the knowledge check · **Builds on:** Levels 1 and 4

**What you'll build:** a reusable **Clarity Audience Container** fragment, and a Home page that welcomes signed-in distributors back instead of asking them to become distributors. It tailors the page by **who the visitor is**, using only non-deprecated features.

▶ **Watch first:** [Level 13: Personalization](../walkthroughs/level-13.html) ([日本語](../walkthroughs/level-13.ja.html)), a 4-minute narrated walkthrough of 13.1 and 13.2, their checks and the ⭐ extra.

🔄 **First, get the latest course updates.** The course repository can change during the course, with fixes to prompts, skills and catch-up kits. In VS Code's terminal, at the workspace root:
```bash
git pull --ff-only
```
`Already up to date.` or a list of updated files both mean you're current. If git refuses instead (your own changes are in the way, or it can't fast-forward), ask your agent:
```
Get the latest course updates from origin main without losing my work. If
my uncommitted changes are in the way, stash them, pull, and reapply them.
If my branch has commits of its own, merge origin main. Show me which
files changed. If there's a conflict, stop and tell me instead of
resolving it.
```
Then start a new agent session (the workbook's *Working rules* say how for your agent), so it reads the updated skills.

**Key terms**
- **Audience Container:** the fragment you build here. It reads the signed-in user's user groups and decides whether to render what's dropped inside it.
- **FreeMarker:** the template language a fragment's HTML can use. It runs on the server, before the page reaches the browser.
- **Fragment configuration:** the settings a fragment exposes in the page editor's *Configuration* tab, such as *userGroup* and *mode* here.
- **DXP segments and experiences:** Liferay's classic way to show a page differently to groups of visitors. Deprecated on 2026.Q1 and later.
- **Liferay Data Platform:** where segmentation moves after DXP segments. It needs a Data Platform workspace connected to your instance.

ℹ️ **Note:** this level doesn't use DXP segments, because they're deprecated. Your instructor shows Liferay Data Platform segmentation in the slides.

### 13.1 — The Clarity Audience Container fragment

🎯 **Goal:** a fragment with a drop zone that renders its content only for members of a chosen user group, or only for everyone else.

**Requirement:** R13 · **Skills:** `scaffold-fragment`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 13.1`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Using the scaffold-fragment skill, add a "Clarity Audience Container"
fragment to the Clarity Components set in client-extensions/clarity-site:
a drop zone whose content renders only when the configured audience
matches. Configuration: userGroup (text: a user group name, e.g.
"Distributors") and mode (select: "members" = show only to signed-in
members of that user group, "others" = show to everyone else, Guest
included). Decide in FreeMarker on the server, not with JavaScript, so
hidden content never reaches the browser. In the page editor, always show
the content, with a small label saying who it's for. Deploy, then check the
fragment compiled.
```

✅ **Verify** (look, don't change anything):
1. *Site Menu* → *Design* → *Fragments* → **Clarity Components**: **Clarity Audience Container** is listed.
2. Open it: the *Configuration* tab shows *userGroup* and *mode*. Close without publishing.

![Design → Fragments → Clarity Components, searched for Audience: the Clarity Audience Container fragment.](screenshots/13-1-audience-container.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 13.1-1** · *Browser, as the admin:* *Design* → *Fragments* → **Clarity Components** lists Clarity Audience Container; *API, as the admin:* Home's page definition places it with `userGroup` and `mode` set.

### 13.2 — A distributor variant of Home

🎯 **Goal:** signed-in distributors see *Welcome Back! Elevate Your Inventory with Premium Eyewear.* and no distributor promotion; everyone else sees the usual Home.

**Requirement:** R13 · **Skills:** `manage-pages`, `scaffold-fragment`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 13.2`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Use the manage-pages and scaffold-fragment skills.
In client-extensions/clarity-site, on the Home page:
- wrap the Banner in a Clarity Audience Container (userGroup
  "Distributors", mode "others"), and add a copy of the Banner in a second
  Audience Container (userGroup "Distributors", mode "members") whose
  heading reads "Welcome Back! Elevate Your Inventory with Premium
  Eyewear.";
- wrap the Distributor Promo container in an Audience Container
  (userGroup "Distributors", mode "others").
Deploy, then fetch Home as Guest and as Terrence Wheatley (training
password "learn", a member of Distributors) in a real browser session, and
show me the banner heading and whether the Distributor Promo is present
for each.
```

✅ **Verify** (look, don't change anything):
1. In a private window, sign in as **Terrence Wheatley**: Home says *Welcome Back!…*.
2. On the same page, there's no *Become a Clarity Distributor* section.
3. Sign out: the default Home is back, with the promotion.
4. As the admin, open **Home** in edit mode: both banners show, each labeled with its audience. Leave without publishing.

![Home as Terrence Wheatley, a distributor: the banner reads "Welcome Back! Elevate Your Inventory with Premium Eyewear." and Terrence's avatar replaces the Sign In button.](screenshots/13-2-terrence-home.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 13.2-1** · *Browser, as Guest:* Home has the banner *Elevate Your Brand with Premium Eyewear* and the *Become a Clarity Distributor* section, and the page's HTML doesn't contain *Welcome Back!*.
- **AC 13.2-2** · *Browser, as Terrence Wheatley:* Home has *Welcome Back! Elevate Your Inventory with Premium Eyewear.*, and the page's HTML doesn't contain *Become a Clarity Distributor*.
- **AC 13.2-3** · *Browser, as Christian Carter* (not a distributor): Home has the default banner and the *Become a Clarity Distributor* section.

📖 **Why it matters:** this works for signed-in users and user groups. For anonymous visitors (by behavior, location or campaign), you need Liferay Data Platform segments, which is the supported path for that kind of personalization.

## 🧠 Knowledge check

⏱ **About 3 minutes, on your own**, while your last prompt runs. Choose one answer for each question. Your instructor then goes over the answers with the class.

**Question 1.** Why does the Clarity Audience Container decide in FreeMarker, on the server, instead of hiding content with JavaScript?

- **A.** JavaScript can't read the user's user groups.
- **B.** FreeMarker makes the page load faster for visitors.
- **C.** Hidden content never reaches the browser.
- **D.** Fragments can't run JavaScript inside a drop zone.

**Question 2.** Marketing wants a different Home banner for anonymous visitors arriving from a spring campaign. What does Clarity need?

- **A.** Liferay Data Platform segments.
- **B.** Another Audience Container, with mode "others".
- **C.** DXP segments and experiences on the Home page.
- **D.** A second site for campaign visitors.

**Question 3.** In the page editor, the admin sees both Home banners, each with a label. Is that a bug?

- **A.** Yes: the editor should show only the admin's audience.
- **B.** No: the editor shows both so both can be edited.
- **C.** Yes: one banner failed to compile, so both show.
- **D.** No: admins see every audience on the live site too.

## ⭐ Extras

Optional, for when you finish early. The next level doesn't depend on them.

### ⭐ 13.3 — Bonus: check Level 13 with Playwright

🎯 **Goal:** `tests/e2e/level-13.spec.ts`, with one test per acceptance criterion (🧪) of Level 13, added to the Playwright suite from 1.3. Write the prompt yourself: start from 1.3's and point it at this level's criteria.

📋 **Before the prompt:**
1. If you skipped 1.3, do it first: it sets up the suite and its sign-in helpers.

✅ **Success looks like:**
1. In `tests/e2e`, `npx playwright test level-13` runs one test per acceptance criterion of Level 13, each named by its id, and all pass.
2. Add Christian Carter to the Distributors user group, and run the tests again: **AC 13.2-3** fails. To undo it, remove Christian again, and run them again: all pass.
3. `npx playwright test` still passes for every level you've added. If your AC 4.1-1 test expects exactly five fragments in Clarity Components, it now fails: 13.1 added a sixth. The test is wrong, not the build: AC 4.1-1 asks for those five to be listed, so ask your agent to check that they're there rather than count them.
