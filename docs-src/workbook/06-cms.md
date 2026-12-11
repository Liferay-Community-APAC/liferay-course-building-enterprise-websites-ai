# Level 6 — Content in Liferay CMS

⏱ **About 70 minutes**, with the talk and the knowledge check · **Builds on:** Levels 2 and 5

**What you'll build:** Clarity's content in Liferay CMS: five Spaces connected to the public site, the structures that model each kind of content, the vocabularies that categorize it, and Clarity's real entries and files.

▶ **Watch first:** [Level 6: Content in Liferay CMS](../walkthroughs/level-6.html) ([日本語](../walkthroughs/level-6.ja.html)), a 6-minute narrated walkthrough of 6.1 to 6.4, their checks and the ⭐ extras.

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
- **Space:** where Liferay CMS keeps content, independent of the sites that display it. Each Space has its own members, folders, structures and categories.
- **Connected site:** a site a Space is connected to. A Space shows its content on a site only once it's connected.
- **Connected Site Member:** the Space role that gives a connected site's members read access to the Space.
- **Content structure:** the fields of a kind of content, like *FAQ* or *Job Listing*. Publishing one also generates REST and GraphQL APIs for its content.
- **File structure:** files with extra fields, like *Event Image*.
- **Vocabulary:** a named set of categories (for example *FAQ*) used to categorize content.
- **Guest:** the role of visitors who aren't signed in.

ℹ️ **Note:** Clarity used *Classic* web content and asset libraries on earlier releases. This course uses the new CMS throughout: Spaces replace asset libraries, content structures replace web content structures.

### 6.1 — Create the Spaces and their members

🎯 **Goal:** five Spaces (Marketing, Branding, HR, Events, Products), each connected to the public site, with the right people as members.

**Requirement:** R6 · **Skills:** `manage-cms`, `manage-roles-permissions`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 6.1`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Using the manage-cms and manage-roles-permissions skills, create the five
Spaces listed in section 6 of context-source/clarity-brief.md, each with an
external reference code of the form space-<name in lowercase> and a short
description. Connect each one to the site clarity-public (searchable).

Members:
- Marketing: the Marketing user group as members; Clara Murphy as the
  Space's administrator.
- Branding and Products: the IT user group as members; Walter Douglas as
  administrator.
- HR: the Human Resources user group as members; Harper Roberts as
  administrator.
- Events: Clara Murphy as administrator; Christian Carter as a member.

Use the Space roles Liferay provides on this release; list them first and
tell me which you chose for "administrator" and "member". Read each Space's
connected sites and members back, then tell me what a member of the site
clarity-public who isn't a member of a Space can do in it.
```

✅ **Verify** (look, don't change anything):
1. *Global Menu* → *CMS*: the five Spaces are listed.
2. Open the **Marketing** Space → its settings (the gear icon) → *Members*: the Marketing user group, and Clara Murphy with the administrator role.
3. In the same settings, *Connected Sites*: Clarity Public Enterprise Website.
4. Impersonate **Christian Carter** (as in 2.4) and open *Global Menu* → *CMS*: Christian sees every Space connected to the public site, as a member of that site.
5. Still as Christian, open **HR**: it can be browsed, with no **New** button.
6. Still as Christian, open **Marketing**: Christian can add content, as a member through the Marketing group. Don't add anything. Close the tab when you're done.

![Liferay CMS → All Spaces: Marketing, Branding, HR, Events and Products.](screenshots/6-1-spaces.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 6.1-1** · *API, as the admin:* the Spaces `space-marketing`, `space-branding`, `space-hr`, `space-events` and `space-products` exist, each connected to `clarity-public`.
- **AC 6.1-2** · *API, as the admin:* each Space's members and administrator are those in the prompt (for example, the Marketing user group in Marketing, with Clara Murphy as its administrator).
- **AC 6.1-3** · *Browser, as Christian Carter:* *CMS* lists the five Spaces, and HR's *View All Content* page has no **New** button.

📖 **Why it matters:** connecting a Space to a site gives the site's members read access to it (the *Connected Site Member* Space role). Authoring takes Space membership and a Space role. Keep that in mind when a Space holds content site members shouldn't read: don't connect it to that site.

### 6.2 — Model Clarity's content structures

🎯 **Goal:** seven structures: **Article**, **FAQ**, **Announcement**, **Leadership Profile**, **Job Listing**, **Event Information** (content) and **Event Image** (file), each limited to the Space that uses it.

**Requirement:** R6 · **Skills:** `manage-cms`, `manage-objects`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 6.2`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Using the manage-cms skill, create these CMS structures, each accepted only
in the Space named, with an ERC of the form <NAME_IN_UPPER_SNAKE>_STRUCTURE,
a field ERC for every field, a field named "title" as the display title,
and categorization enabled. Model the fields on the matching file in
context-source/content/:

- Article (Marketing): title, headline (text), content (rich text),
  image (an attachment that links a file from the Space's Files).
- FAQ (Marketing): title (the question), answer (rich text).
- Announcement (Marketing): title, message (text, required), linkText
  (text, required), linkURL (text).
- Leadership Profile (Marketing): title (the person's name), jobTitle,
  bio (rich text), portrait (attachment linking a Space file).
- Job Listing (HR): title, roleOverview, keyResponsibilities,
  qualificationsAndSkills (all rich text).
- Event Information (Events): title, subtitleDescription (rich text),
  location (long text), startDateTime and endDateTime (date and time),
  ctaLink (text).
- Event Image (Events): a file structure with title (optional), the file
  (jpeg, jpg, png), and descriptionContext (long text).

Access expectations: members of a Space can add, view and update entries
of the structures that Space accepts, and add files to its Files folders;
only Space administrators can delete. Set this through the Space's roles,
not through regular roles.

Publish them, then read each one back and show its fields and its REST
path. Prove the access as Christian Carter (training password "learn") by
creating and deleting a throwaway FAQ in the Marketing Space: the create
must succeed and the delete must be refused.
```

✅ **Verify** (look, don't change anything):
1. *Global Menu* → *CMS* → *Structures* (under the *Admin* section of the left panel): the seven structures are listed.
2. Open **Event Information**: its fields and their types match the prompt, and *Spaces* lists only **Events**. Close it without saving.

![Liferay CMS → Content Structures listing Article, FAQ, Announcement, Leadership Profile, Job Listing, Event Information and Event Image.](screenshots/6-2-structures.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 6.2-1** · *API, as the admin:* the seven structures exist with the external reference codes `ARTICLE_STRUCTURE`, `FAQ_STRUCTURE`, `ANNOUNCEMENT_STRUCTURE`, `LEADERSHIP_PROFILE_STRUCTURE`, `JOB_LISTING_STRUCTURE`, `EVENT_INFORMATION_STRUCTURE` and `EVENT_IMAGE_STRUCTURE`, each accepted only in its Space.
- **AC 6.2-2** · *API, as the admin:* Event Information has `startDateTime` and `endDateTime` as date and time fields.
- **AC 6.2-3** · *API, as Christian Carter:* creating an FAQ in the Marketing Space succeeds, and deleting it is refused. (The test then deletes it as the admin.)

### 6.3 — Create the vocabularies

🎯 **Goal:** the FAQ, Articles and job vocabularies with their categories, in the Spaces that use them.

**Requirement:** R6 · **Skills:** `manage-cms`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 6.3`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Using the manage-cms skill, create these vocabularies, each with an ERC,
upserted so the prompt can run again:

- In the Marketing Space: "FAQ" (categories: the four FAQ categories in
  context-source/content/faqs.json) and "Articles" (Innovation, Industry,
  Style), both limited to the structures that use them.
- In the HR Space: "Region", "Location" and "Job Positions", with the
  categories in context-source/data/job-taxonomy.csv.

Access expectations: the vocabularies and categories are shown to site
visitors (in facets and on cards), so Guest has VIEW on them, nothing more.

Read the vocabularies and category counts back, and give me the link to
each Space's categories screen: the CMS doesn't list a Space's
vocabularies, but its group has Liferay's categories admin, at
/group/asset-library-<the Space's id>/~/control_panel/manage?p_p_id=com_liferay_asset_categories_admin_web_portlet_AssetCategoriesAdminPortlet
```

✅ **Verify** (look, don't change anything):
1. Open the agent's link for the **HR** Space's categories (signed in as the admin): **Location** has 14 categories.
2. Open the link for the **Marketing** Space and click **FAQ**: four categories.

ℹ️ **Note:** on this release, *Global Menu* → *CMS* → *Categorization* lists only vocabularies shared by all Spaces, and a Space's own vocabularies don't appear in the CMS. Its categories screen above is where you see them; keep the links for Level 9.

![The Marketing Space's categories screen: its FAQ, Articles and Blog Topics vocabularies, and FAQ's four categories.](screenshots/6-3-faq-categories.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 6.3-1** · *API, as the admin:* the Marketing Space has the vocabularies FAQ, with the four FAQ categories, and Articles, with Innovation, Industry and Style.
- **AC 6.3-2** · *API, as the admin:* the HR Space has the vocabularies Region, Location (at least 14 categories) and Job Positions.

### 6.4 — Load Clarity's content and files

🎯 **Goal:** every Space holds Clarity's real content, categorized, in folders, with its images.

**Requirement:** R6 · **Skills:** `manage-cms`

🛠️ **Without AI:** instead of the prompt, run `python3 no-ai/solve.py 6.4`, then do the steps below as usual (no-ai/README.md).

💬 **Prompt:**
```
Using the manage-cms skill, load Clarity's content into the Spaces from
context-source (paths in context-source/README.md). Upload each image once
as a file in the Space that uses it, in a folder named after its kind, and
link it from the entries:

- Marketing: the articles (folder "Articles", categorized with the
  Articles vocabulary), the FAQs (folder "FAQ", each categorized with its
  FAQ category), the announcement (folder "Announcements"), the
  leadership profiles (folder "Leadership") and the marketing images
  (Files, folder "Marketing Images").
- HR: the job listings (folder "Job Listings"), each categorized with its
  region, location and job position.
- Events: the event image as an Event Image in a Files folder "Venues
  Gallery", and the event in a Contents folder "Events", both from
  context-source/content/events.json. Put the leadership portraits in a
  Marketing Files folder "Leadership".
- Branding: every file in context-source/assets/branding/ (Files).
- Products: every file in context-source/assets/products/ (Files).

Access expectations: these entries and files are for the public website,
so published entries and their linked files in Marketing, HR, Events,
Branding and Products must be viewable by Guest (VIEW, and DOWNLOAD_FILE
for files), including entries and files created later: set it in each
Space's default permissions too. Nothing else for Guest: no add, update or
delete.

Write a small, re-runnable script in scripts/ (Python or Node) instead of
issuing hundreds of calls by hand, upserting by ERC. Run it, and show me a
count of entries and files per Space and folder. Then prove Guest access
by fetching one FAQ and one file with no credentials.
```

✅ **Verify** (look, don't change anything):
1. *Global Menu* → *CMS* → **Marketing** → *Contents* → *FAQ*: eight FAQs.
2. Open **What is your return policy?**: the answer is there and, in the side panel's *Categorization*, **Returns and Exchanges** is assigned. Close without saving.
3. One FAQ's Actions menu → *Permissions*: **Guest** has *View* only. Close without saving.
4. *Global Menu* → *CMS* → **HR** → *Contents* → *Job Listings*: ten listings.
5. *Global Menu* → *CMS* → **Events** → *Files* → *Venues Gallery*: the event image shows a preview.

![Liferay CMS → Contents listing Clarity's articles, FAQs, announcement, leadership profiles and job listings.](screenshots/6-4-contents.png)

🧪 **Acceptance criteria** (what the level's Playwright check tests, in ⭐ Extras):

- **AC 6.4-1** · *API, as the admin:* the Marketing Space's *FAQ* folder has eight FAQs, each with one FAQ category; *What is your return policy?* has *Returns and Exchanges*.
- **AC 6.4-2** · *API, as the admin:* the HR Space's *Job Listings* folder has ten job listings, each with a region, a location and a job position.
- **AC 6.4-3** · *API, as Guest* (no credentials): one FAQ and one file of the Marketing Space can be read.
- **AC 6.4-4** · *API, as the admin:* the Events Space's *Venues Gallery* folder has the event image, and its *Events* folder has the event.

## 🧠 Knowledge check

⏱ **About 3 minutes, on your own**, while your last prompt runs. Choose one answer for each question. Your instructor then goes over the answers with the class.

**Question 1.** Christian is a member of the public site but not of the HR Space. In the HR Space, Christian can browse content but sees no **New** button. Why?

- **A.** Christian's Marketing Coordinator role blocks the HR Space.
- **B.** Connecting HR to the site gives site members read access.
- **C.** Every user in the instance can read every Space.
- **D.** HR's content is published, and published content is read-only.

**Question 2.** In 6.2, Christian creates a throwaway FAQ in the Marketing Space, then tries to delete it, and the delete is refused. Why?

- **A.** Its Space role lets members add and update, not delete.
- **B.** Nobody can delete published content, not even administrators.
- **C.** Christian's regular role doesn't include the delete permission.
- **D.** Entries can be deleted in the UI only, never through the API.

**Question 3.** 6.4 also sets Guest VIEW in each Space's **default permissions**. What would go wrong without that?

- **A.** Nothing: Guest already sees everything on a public site.
- **B.** Visitors would see the entries but not their images.
- **C.** Signed-in site members couldn't see the content either.
- **D.** Entries created later would be hidden from visitors.

## ⭐ Extras

Optional, for when you finish early. The next level doesn't depend on them.

### ⭐ 6.5 — Bonus: relate events to their images

🎯 **Goal:** **Event Information** has a related-content field that points at **Event Image** and allows several images, it's published again, and the showcase event is related to its image. Write the prompt yourself.

✅ **Success looks like:**
1. Editing the event offers a picker that lists only Event Image files.
2. More than one image can be chosen.

### ⭐ 6.6 — Bonus: check Level 6 with Playwright

🎯 **Goal:** `tests/e2e/level-6.spec.ts`, with one test per acceptance criterion (🧪) of Level 6, added to the Playwright suite from 1.3. Write the prompt yourself: start from 1.3's and point it at this level's criteria.

📋 **Before the prompt:**
1. If you skipped 1.3, do it first: it sets up the suite and its sign-in helpers.

✅ **Success looks like:**
1. In `tests/e2e`, `npx playwright test level-6` runs one test per acceptance criterion of Level 6, each named by its id, and all pass.
2. In the HR Space's settings → *Connected Sites*, disconnect the public site, and run the tests again: **AC 6.1-1** fails. To undo it, connect it again, searchable, and run them again: all pass.
3. `npx playwright test` still passes for every level you've added.
