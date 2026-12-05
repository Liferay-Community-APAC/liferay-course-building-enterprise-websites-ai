A script for this already existed, `scripts/map_space_images.py`. It looked up the Home, FAQ and master page images by title in their Space and wrote the ids into the tree, but it did nothing for the display page templates. I extended it. The check-mode run against your local instance passes (exit 0, "tree already current").

**What the display pages actually map.** They don't store file ids. They store the numeric id of the CMS structure's image field, in a key like `ObjectField_40543#previewURL`. That id also differs on every instance and has no portable form. So the extended script looks these up by object name and field name instead of by file title.

**Two kinds of id are now covered:**

| What's mapped | Looked up by | Where |
| --- | --- | --- |
| Images and backgrounds pointing at a Space file | file title, in its Space | Home, FAQ, both masters |
| Article image / Leadership portrait fields | object name + field name | both display page templates, plus the article cards on Home, Blog and FAQ |

**Coverage check.** After rewriting, the script scans every JSON file in the tree. It exits with code 2, listing each id as `NOT COVERED`, if any file reference or numeric field key isn't in its two lists. That check found the article cards on Home, Blog and FAQ, which also use `Article.image` and which neither the old script nor my first search had caught.

**Check-mode output, each lookup with its id:**

```
Files, looked up by title in their Space:
  layouts/01-home            Banner Content           image      space-marketing/home-banner-narrow-no-background -> 41566
  layouts/01-home            Clarity Solutions Promo  image      space-marketing/sunglasses-on-shelves -> 41756
  layouts/01-home            Content Wrapper          background space-marketing/gradient-overlay -> 41547
  layouts/01-home            Distributor Promo        background space-marketing/home-promotion -> 41604
  layouts/05-faq             (page)                   image      space-marketing/glasses-vertical-banner-with-text-lg -> 41509
  primary-master-page        Header Branding          image      space-branding/logo-name-vector -> 42598
  primary-master-page        Footer Branding          image      space-branding/logo-full-name-vector -> 42488
  secondary-master-page      Header Branding          image      space-branding/logo-name-vector -> 42598
Attachment fields, looked up by object and field name:
  display-page-templates/article             Article Image   Article.image -> 40543 (1 key)
  display-page-templates/leadership-profile  Leader Image    LeadershipProfile.portrait -> 40701 (1 key)
  layouts/01-home                            (page)          Article.image -> 40543 (1 key)
  layouts/04-blog                            (page)          Article.image -> 40543 (1 key)
  layouts/05-faq                             (page)          Article.image -> 40543 (1 key)
tree already current
exit=0
```

(I shortened the paths; the script prints them relative to the tree.)

**Other changes to the script:**
- Check mode now only reports a file when an id actually changes. Before, one master page always showed "would update" because `©` and `\u00a9` were compared as text. When it does write, it keeps characters as UTF-8.
- I tested it on a scratch copy of the tree. It rewrote a wrong field id, and it exited with code 2 on an unmapped file reference. The real tree wasn't changed.

**Usage:** `PORT=<port> python3 scripts/map_space_images.py --check` (`PORT` defaults to 8080). Exit 0 means the tree matches the instance, 1 means ids would change, 2 means an id isn't covered. Without `--check` it rewrites the ids, and then you deploy with `scripts/deploy_site.sh`.

**Still not portable:**
- **The Blog page's collection** uses the hardcoded id `45275`. That is "Editor's Picks", a manual collection made in the UI that isn't in `asset-list-entries.json`. It will point at nothing on another instance. It needs to be added to the tree (`manage-pages` recommends a dynamic collection) and referenced with the `[#ASSET_LIST_ENTRY_ID:…#]` token.
- **The script only talks to `localhost`.** For another environment, run it through a tunnel or port-forward to that instance, using that instance's admin credentials.
- **`deploy_site.sh` doesn't run it.** I can add a `--check` step that stops the deploy when the tree doesn't match the target, if you want that.
