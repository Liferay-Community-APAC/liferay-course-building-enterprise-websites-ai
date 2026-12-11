# Level 11 — Search: job openings, blueprints and events

⏱ **About 55 minutes**, with the talk and the knowledge check · **Builds on:** Levels 6 and 7

**What you'll build:** an Open Positions job search for Clarity's CMS job listings, tuned by a blueprint, and an Events page that lists only upcoming hiring events.

▶ **Watch first:** [Level 11: Search](../walkthroughs/level-11.html) ([日本語](../walkthroughs/level-11.ja.html)), a 4-minute narrated walkthrough of 11.1 to 11.3, their checks and the ⭐ extras.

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
- **Search widgets:** Search Bar, Search Results, facets, Search Options and Custom Filter. They build pages where visitors find and filter content, and all widgets on a page share one search.
- **Search Blueprint:** a set of *query elements* (filters, boosts…) that changes how results are filtered and scored without touching the page.
- **Search element:** a query element you create yourself and use in a blueprint.
- **Blueprints Options:** the widget that applies a blueprint to the search on a page.
- **Collection provider:** a source of items that a Collection Display can render like a collection. A blueprint can be one, so a Collection Display renders its results.
- **Expiration date:** the date after which a CMS entry should stop showing. An *expired* entry drops out of collections; the free-key path of 11.3 uses it for past events.

🔑 **On the Free Tier key?** Search Blueprints, search elements and the Blueprints Options widget are part of Liferay Enterprise Search, which the Free Tier doesn't include (see *Setup*, S.2). 11.1 works as written. 11.2 and 11.3 each have a **free-key path** below that reaches the same result with features the free key has: Custom Filter widgets, and a collection of entries with expiration dates. Not sure which key you have? *Global Menu* → *Applications*: if there's no **Blueprints**, follow the free-key paths.

### 11.1 — The Open Positions job search

🎯 **Goal:** Open Positions is a working job search: a search bar, a category facet grouped by vocabulary, results, and empty searches allowed. The Careers page links to it.

**Requirement:** R11 · **Skills:** `manage-search`, `manage-pages`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 11.1`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Use the manage-search and manage-pages skills.
In client-extensions/clarity-site, build the Open Positions page as a job
search, laid out like this: a "Banner" container with a heading and a
Search Bar widget (minimum width 500px); then a fixed-width "Search Results
and Options" container holding a two-column grid: left, a Category Facet
showing all vocabularies, grouped by vocabulary (write a facet widget
template "Clarity Search Category" if the default display can't group);
right, Search Results. Under the grid, a Search Options widget with "Allow
Empty Searches" on. Also give the Careers page a banner with a Clarity
Button "Explore Open Positions" linking to Open Positions.

The CMS job listings must be searchable from the public site (the HR Space
is connected to it). Deploy, then search as Guest for "Developer" and list
what the results show.
```

✅ **Verify** (look, don't change anything):
1. Open **Careers** in a private window and click **Explore Open Positions**: Open Positions opens.
2. Search for *Developer*: both web developer listings appear.
3. Click *Remote* in the *Location* group of the facet: the results narrow.

![Open Positions searching "Developer": facets grouped by Job Positions, Location and Region on the left, job listings with their categories on the right.](screenshots/11-1-open-positions.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 11.1-1** · *Browser, as Guest:* Careers has an **Explore Open Positions** link to Open Positions.
- **AC 11.1-2** · *Browser, as Guest:* searching *Developer* on Open Positions lists both web developer job listings.
- **AC 11.1-3** · *Browser, as Guest:* the facet groups its categories by Job Positions, Location and Region, and selecting *Remote* narrows the results.

### 11.2 — A blueprint that keeps only job listings and boosts associates

🎯 **Goal:** a **Boost Associate Job Listings** blueprint: only Job Listing entries, with *Associate* positions first, applied to Open Positions.

**Requirement:** R11 · **Skills:** `manage-search`, `manage-pages`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 11.2`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Use the manage-search and manage-pages skills.
Create a Search Blueprint "Boost Associate Job Listings" (ERC
BOOST_ASSOCIATE_JOB_LISTINGS) that 1) filters to Job Listing CMS entries
only, using the field that identifies an object entry's definition (read
the indexed fields of one job listing first to find it), and 2) boosts
results whose title matches all the keywords of "Associate". Use the
search-experiences REST API; validate the blueprint with its
preview/search endpoint before saving. Then add a Blueprints Options
widget with this blueprint to the Open Positions page in
client-extensions/clarity-site, under Search Options, and deploy. Search
"Engineer" as Guest and show the order of results before and after.
```

🔑 **Free-key path** (no Blueprints): the same result with two hidden **Custom Filter** widgets on Open Positions, one that filters and one that boosts.
```
Using the manage-search skill, on the Open Positions page in
client-extensions/clarity-site, add two Custom Filter widgets under
Search Options, both invisible and immutable: 1) "Job Listings Only",
occur "filter", a term query that keeps only Job Listing CMS entries,
on the field that identifies an object entry's definition (read the
indexed fields of one job listing first to find it and its value);
2) "Associate First", occur "should", boost 100, a match query for
"Associate" on the English title field. Deploy, then search "Engineer"
and run an empty search as Guest, and show the order of results.
```

✅ **Verify** (look, don't change anything):
1. *Global Menu* → *Applications* → *Blueprints* → open **Boost Associate Job Listings** → *Preview*, and search *Associate*: Associate listings come first, and no FAQ or article appears. Close without saving. *Free key:* skip this step; instead, as the admin, open Open Positions in edit mode: the two Custom Filter widgets are under Search Options (they're hidden from visitors).
2. On **Open Positions**, run an empty search: it lists only job listings, Associate ones first.

![Applications → Blueprints: Boost Associate Job Listings, and Future Events from 11.3.](screenshots/11-2-blueprints.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 11.2-1** · *API, as the admin:* the blueprint *Boost Associate Job Listings* exists. *Free key:* searching *Engineer* on Open Positions, as Guest, lists only job listings, *Associate Optical Engineer (Level 2)* first.
- **AC 11.2-2** · *Browser, as Guest:* an empty search on Open Positions lists only job listings, Associate ones first.

### 11.3 — The Events page of upcoming hiring events

🎯 **Goal:** an **Events** page whose *Upcoming Events* list comes from a **Future Events** blueprint used as a collection provider: only events that haven't started, soonest first.

**Requirement:** R11 · **Skills:** `manage-search`, `manage-cms`, `manage-pages`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 11.3`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Use the manage-search, manage-cms and manage-pages skills.
1. Create the hiring events in context-source/content/hiring-events.json
   as Event Information entries in the Events Space, in a Contents folder
   "Hiring Events", dated relative to today as the file says, viewable by
   Guest.
2. Create a search element "Future Events" that keeps only Event
   Information entries whose start date and time is after now, and a
   blueprint "Future Events", enabled as a collection provider for Event
   Information, with that element, sorted by start date ascending. Read
   one event's indexed fields first to find the date field's name and
   type.
3. In client-extensions/clarity-site, add an Events page (/events) on the
   Primary Master Page with an "Upcoming Events" container: a heading
   "Upcoming Events" and a Collection Display of that collection
   provider, flex column, no pagination (don't set "display all items"),
   each item a Heading (H4, title)
   and a Paragraph (location). Add Events to the Footer Resources Menu
   after Careers. Deploy and check as Guest.
```

🔑 **Free-key path** (no Blueprints): give each event an **expiration date** equal to its start, expire the ones that already started, and list Event Information entries in a dynamic collection sorted by expiration date.
```
Using the manage-cms and manage-pages skills:
1. Create the hiring events in context-source/content/hiring-events.json
   as Event Information entries in the Events Space, in a Contents folder
   "Hiring Events", dated relative to today as the file says, viewable by
   Guest. Then set the expiration date of every Event Information entry
   in the Events Space (Level 6's showcase too) to its start date and
   time. Liferay refuses an expiration date in the past, so expire the
   events that already started with the entry's expire endpoint instead.
2. In client-extensions/clarity-site, add a dynamic collection "Upcoming
   Events" of Event Information entries from the Events Space, ordered by
   expiration date ascending, and an Events page (/events) on the
   Primary Master Page with an "Upcoming Events" container: a heading
   "Upcoming Events" and a Collection Display of that collection, flex
   column, no pagination (don't set "display all items"), each item a
   Heading (H4, title) and a Paragraph (location). Add Events to the
   Footer Resources Menu after Careers. Deploy and check as Guest.
```

✅ **Verify** (look, don't change anything):
1. Open **Events** in a private window: *Upcoming Events* lists **Summer Job Fair**, **Campus Recruiting Event** and **Clarity Vision Showcase 2027**, soonest first, and not the past *Spring Job Fair*.
2. *Global Menu* → *Applications* → *Blueprints* → **Future Events** → *Preview*: the same three, in that order. *Free key:* instead, open the Events Space's *Hiring Events* folder: *Spring Job Fair* is **Expired**, and the others are approved, each with an expiration date.

ℹ️ **Note:** on the free-key path an event leaves the list only once it's expired, and DXP 2026.Q3 doesn't expire CMS entries by itself when their expiration date passes. On a real site, an editor (or a scheduled job) would expire each event when it starts: select it in the Space and choose *Expire*. The blueprint path doesn't need this, since it compares the start date with the current time on every search.

![The Events page: Upcoming Events lists Summer Job Fair, Campus Recruiting Event and Clarity Vision Showcase 2027 with their locations.](screenshots/11-3-events.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 11.3-1** · *Browser, as Guest:* Events lists *Summer Job Fair*, *Campus Recruiting Event* and *Clarity Vision Showcase 2027*, in that order, and not *Spring Job Fair*.
- **AC 11.3-2** · *API, as the admin:* the Footer Resources Menu has Events right after Careers.

📖 **Why it matters:** the original BEWL course used the Calendar widget here. On this release calendar events have no REST API, so the course keeps events in Liferay CMS, where your agent can create them and a blueprint can query them. The free-key path shows the trade-off: a collection can only sort and filter on what's stored on the entries, so "upcoming" has to be kept up to date on the content itself, while a blueprint computes it at search time.



## 🧠 Knowledge check

⏱ **About 3 minutes, on your own**, while your last prompt runs. Choose one answer for each question. Your instructor then goes over the answers with the class.

**Question 1.** You saved the *Boost Associate Job Listings* blueprint, but Open Positions still shows FAQs and articles. What's missing?

- **A.** A Blueprints Options widget on the page.
- **B.** A reindex, so the job listings pick up the blueprint.
- **C.** A restart of Liferay, so the new blueprint loads.
- **D.** Marking the blueprint as the default for the public site.

**Question 2.** A visitor opens Open Positions without typing anything. Without **Allow Empty Searches**, what do they see?

- **A.** Every job listing, newest first.
- **B.** No results until they type a keyword.
- **C.** An error asking them for a keyword.
- **D.** Only the Associate listings, from the boost.

**Question 3.** A week after the *Summer Job Fair*, it no longer appears under Upcoming Events, though nobody edited the page. Why?

- **A.** Its search keeps only events that start after now.
- **B.** A nightly job unpublishes events once they start.
- **C.** Someone removed it from a manual collection.
- **D.** The event's category changed when it ended.

## ⭐ Extras

Optional, for when you finish early. The next level doesn't depend on them.

### ⭐ 11.4 — Bonus: find an employee by an external id through search

🎯 **Goal:** Clarity's benefits system knows employees by a registration id. Make Ian Miller findable by that id through a blueprint. You write the prompt yourself.

⚠️ **Before you start:** keep the id in its own object, related to User. Liferay recommends Objects over Custom Fields for extending system entities, but on this release it doesn't put Object fields added to **User** in the search index, so a blueprint can't find users by them. Entries of a custom object are indexed.

✅ **Success looks like:**
1. A company-scoped **Benefits Registration** object with a **registrationId** Text field and an employee name as its title, related to the **User** system object.
2. Ian Miller has a Benefits Registration with registrationId `555777`, related to his user.
3. A **Registration ID** blueprint keeps only Benefits Registration entries and matches them on the search keywords.
4. Your agent calls `POST /o/search/v1.0/search` with the blueprint and the keyword `555777`: the response returns Ian Miller's registration and nothing else.

### ⭐ 11.5 — Bonus: check Level 11 with Playwright

🎯 **Goal:** `tests/e2e/level-11.spec.ts`, with one test per acceptance criterion (🧪) of Level 11, added to the Playwright suite from 1.3. Write the prompt yourself: start from 1.3's and point it at this level's criteria.

📋 **Before the prompt:**
1. If you skipped 1.3, do it first: it sets up the suite and its sign-in helpers.

✅ **Success looks like:**
1. In `tests/e2e`, `npx playwright test level-11` runs one test per acceptance criterion of Level 11, each named by its id, and all pass.
2. In *Applications* → *Blueprints* → **Boost Associate Job Listings**, turn off the boost element and save, and run the tests again: **AC 11.2-2** fails. To undo it, turn it on again, and run them again: all pass.
3. `npx playwright test` still passes for every level you've added.
