# Level 9 — Headless APIs: importing legacy data

⏱ **About 55 minutes**, with the talk and the knowledge check · **Builds on:** Levels 6, 7 and 8

**What you'll build:** Clarity's legacy blog post, articles, products and office locations, brought across from the old portal through the same APIs your agent uses. You'll also look at those APIs yourself.

▶ **Watch first:** [Level 9: Headless APIs](../walkthroughs/level-9.html) ([日本語](../walkthroughs/level-9.ja.html)), a 5-minute narrated walkthrough of 9.1 to 9.3, their checks and the ⭐ extra.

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
- **Headless API:** Liferay's REST (and GraphQL) endpoints for sites, pages, content, users, commerce and more. Everything your agent has done so far went through them.
- **API Explorer:** the page at `http://localhost:8080/o/api` that documents and runs every headless endpoint in your browser.
- **Batch endpoint:** an endpoint that takes a whole JSON array in one request and processes it as an asynchronous task.
- **Import task:** the asynchronous task a batch request creates; you poll it until its status is *COMPLETED*.
- **Blog structure:** Liferay CMS's built-in structure for blog posts, the replacement for the Blogs application (in maintenance mode on this release). Its entries live in a Space like your own structures.

### 9.1 — Explore the API your agent uses

🎯 **Goal:** you can find, read and run an endpoint in the API Explorer yourself.

**Part 1 — You run an endpoint**

📋 **Before the prompt:**
1. Open `http://localhost:8080/o/api` while signed in as the Clarity Admin.
2. Choose **headless-admin-user/v1.0** in the *REST Applications* menu, then find **GET /my-user-account** and click *Execute*.

✅ **Verify** (look, don't change anything):
1. The response is your own user: the same call your agent made in Setup.

![The API Explorer at /o/api, showing Headless Admin User, the API your agent called.](screenshots/9-1-api-explorer.png)

**Part 2 — The agent finds the batch endpoints**

💬 **Prompt:**
```
Using the liferay MCP server's discovery tools (or the OpenAPI spec at
/o/<module>/openapi.json if MCP isn't available), find the endpoints you'd
use to: (1) create an entry of Liferay CMS's built-in Blog structure, with
a cover image and a category, in the Marketing Space, (2) create Article entries in the Marketing Space in one
batch request, (3) create products in one batch request, (4) add
categories to a vocabulary in one batch request. For each, give me the
REST application, method and path, the request body's key fields, and how
I'd find the operation in the API Explorer. Don't call any of them yet.
```

✅ **Verify** (look, don't change anything):
1. In the API Explorer, find each of the four operations the agent named, under the REST application it named.
2. Read each one's request body schema: the fields match what the agent told you.

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 9.1-1** · *Browser, as the admin:* the API Explorer at `/o/api` lists the REST applications `headless-admin-user/v1.0` and `headless-batch-engine/v1.0`.

### 9.2 — Import the legacy blog post and articles

🎯 **Goal:** the legacy blog post as a **Blog** entry in the Marketing Space, shown on the Blog page, and three legacy articles in the Marketing Space, imported through the API.

**Requirement:** R9 · **Skills:** `manage-cms`, `manage-pages`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 9.2`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Use the manage-cms and manage-pages skills.
Import Clarity's legacy content from context-source/legacy-import/:

1. legacy-blog-post.json as an entry of the built-in CMS Blog structure
   in the Marketing Space, folder "Blog": upload its image as a file in
   the Space (Files folder "Blog Images") and use it as the cover image;
   categorize it with a "Blog Topics" vocabulary in the Marketing Space
   (Innovation, Industry, Style, Fashion; create it if it doesn't exist,
   limited to the Blog structure, Guest VIEW). The entry and its image are
   viewable by Guest.
2. legacy-articles.json as Article entries in the Marketing Space's
   "Articles" folder, in ONE batch request, categorized with the Articles
   vocabulary, linking the image file already in the Space.
3. In client-extensions/clarity-site: a dynamic collection "Blog Posts"
   (Blog entries of the Marketing Space, newest first), a Collection Display
   of it on the Blog page rendered with Clarity Cards (cover image,
   category, title, subtitle as the summary, link to the entry), and a display page template "Blog
   Post" for the Blog structure, on the Primary Master Page, marked
   default. Deploy.

For the batch, show me the request you send and poll the import task until
it completes; report its status and processed count. Then list what was
created, and fetch the Blog page and the post's display page as Guest.
```

✅ **Verify** (look, don't change anything):
1. *Global Menu* → *CMS* → **Marketing** → *Contents* → *Blog*: **Things I Find Interesting in Eyewear**, with its cover image.
2. In the same Space, *Articles*: six articles now.
3. Open **Blog** in a private window: the post is a card. Click it: its display page shows the title, image and text.
4. In `http://localhost:8080/o/api`, run **GET** on the batch task the agent reported (*headless-batch-engine* → `/import-task/{importTaskId}`): `executeStatus` is **COMPLETED**.

![The Blog page as a visitor sees it: the legacy post as a Clarity Card with its cover image and the Fashion category.](screenshots/9-2-blog.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 9.2-1** · *API, as the admin:* the Marketing Space's *Blog* folder has *Things I Find Interesting in Eyewear*, with a cover image and a Blog Topics category.
- **AC 9.2-2** · *API, as the admin:* the Marketing Space's *Articles* folder has at least six articles.
- **AC 9.2-3** · *Browser, as Guest:* Blog shows the post as a card, and its link opens the Blog Post display page with the post's title and image.

📖 **Why it matters:** a CMS structure has no batch endpoint of its own: the agent used the generic batch engine with the structure's delegate name (`C_Article`) and the Space as scope.

### 9.3 — Import legacy products and office locations

🎯 **Goal:** eight legacy products in the catalog, and twelve new office locations in the HR Space's **Location** vocabulary, each through a batch request.

**Requirement:** R9 · **Skills:** `commerce-catalogs`, `manage-cms`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 9.3`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Use the commerce-catalogs and manage-cms skills.
From context-source/legacy-import/:

1. legacy-products.json: create the products in the Clarity Eyewear catalog
   in ONE batch request (headless-commerce-admin-catalog), with their ERCs,
   category (Clarity Products vocabulary), SKU and price, specifications,
   and the image of the matching category from the Marketing Space's files.
2. legacy-locations.json: add the locations to the HR Space's "Location"
   vocabulary in ONE batch request.

For each batch, show the request, poll the task until it completes and
report status and counts. Then assign the new location "Morocco,
Casablanca" to the job listing "Retail Associate" as an example.
```

✅ **Verify** (look, don't change anything):
1. *Global Menu* → *Commerce* → *Products*: eleven products (your three plus eight legacy ones).
2. The **Eyeglasses** category page now lists products.
3. The HR Space's categories screen (the link from 6.3; ask your agent for it again if you need it) → **Location**: 26 categories.
4. Open the job listing **Retail Associate**: *Morocco, Casablanca* is among its categories.

![Commerce → Products after the import: the legacy products are listed next to yours, all in the Clarity Eyewear catalog.](screenshots/9-3-products.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 9.3-1** · *API, as the admin:* Clarity Eyewear has at least 11 products, including the eight from `legacy-products.json`.
- **AC 9.3-2** · *Browser, as Guest:* the Eyeglasses category page lists at least one product.
- **AC 9.3-3** · *API, as the admin:* the HR Space's Location vocabulary has at least 26 categories, and the job listing *Retail Associate* has *Morocco, Casablanca*.

## 🧠 Knowledge check

⏱ **About 3 minutes, on your own**, while your last prompt runs. Choose one answer for each question. Your instructor then goes over the answers with the class.

**Question 1.** Your agent sends a batch request and gets a response right away. What does that response prove?

- **A.** That every item was imported without errors.
- **B.** That the data passed validation, though it isn't saved yet.
- **C.** Only that a task was created to run the import.
- **D.** Nothing: batch requests return an empty response.

**Question 2.** The CMS **Article** structure has no batch endpoint of its own. How did the agent import three articles in one request?

- **A.** Through the generic batch engine, scoped to the Space.
- **B.** It couldn't, so it sent three requests instead.
- **C.** Through the Blogs batch endpoint, which accepts any content.
- **D.** By adding them to the site initializer and deploying it.

**Question 3.** Clarity's legacy blog post becomes an entry of CMS's built-in **Blog** structure, not a post in the Blogs application. Why?

- **A.** The Blogs application can't store a cover image.
- **B.** Blog structure entries load faster on the Blog page.
- **C.** Blogs posts can't be shown on a public site.
- **D.** Blogs is in maintenance mode on this release.

## ⭐ Extras

Optional, for when you finish early. The next level doesn't depend on them.

### ⭐ 9.4 — Bonus: check Level 9 with Playwright

🎯 **Goal:** `tests/e2e/level-9.spec.ts`, with one test per acceptance criterion (🧪) of Level 9, added to the Playwright suite from 1.3. Write the prompt yourself: start from 1.3's and point it at this level's criteria.

📋 **Before the prompt:**
1. If you skipped 1.3, do it first: it sets up the suite and its sign-in helpers.

✅ **Success looks like:**
1. In `tests/e2e`, `npx playwright test level-9` runs one test per acceptance criterion of Level 9, each named by its id, and all pass.
2. Remove the category *Morocco, Casablanca* from the job listing *Retail Associate*, and run the tests again: **AC 9.3-3** fails. To undo it, add it back, and run them again: all pass.
3. `npx playwright test` still passes for every level you've added.
