The blueprint is fixed on the running instance. Preview should now return the job listings with the Associate ones first, but I couldn't open the Blueprints UI to see it: Playwright isn't installed here. I ran the UI's own JavaScript against the stored blueprint instead (details below).

**What was wrong:** the "Filter by Exact Terms Match" element stored its settings as plain strings: `"field": "objectDefinitionExternalReferenceCode"` and `"values": ["job_listing_structure"]`. Searches over REST and on the page accept that, which is why Open Positions kept working. The Query Builder and Preview don't: they rebuild each element's query in the browser and expect the field as `{field, locale}` and each value as `{label, value}`. Given strings, the Field box shows empty and Preview sends `{"terms":{"undefined":[null]}}`, which matches nothing.

**The fix:** I updated blueprint `CLARITY_BOOST_ASSOCIATE_JOB_LISTINGS` in place, keeping its ERC and id, with the two values in the shape the UI expects:
```json
"field":  {"field": "objectDefinitionExternalReferenceCode", "locale": ""},
"values": [{"label": "job_listing_structure", "value": "job_listing_structure"}]
```
The boost element was already in the right shape.

**Checks:**
- **Preview:** I ran Liferay's own query-building code from the Blueprints module on the blueprint before and after the fix, and sent each result to `/search`.
  - Before: 0 hits, matching the bug you saw.
  - After, "Associate": 5 hits, all Associate job listings.
  - After, empty search: all 10 job listings, the 5 Associate ones first.
- **Open Positions, as Guest:** I fetched `/web/clarity/open-positions` without signing in. "Associate" gives "5 Results", and an empty search gives "10 Results" with Warehouse, Retail and Web Developer Associate at the top. The page is unchanged.
- **Still worth doing:** open the blueprint in the UI to confirm the Field box shows `objectDefinitionExternalReferenceCode`.

**Other files I changed:**
- `catch-up/level-12-start/scripts/setup_job_blueprint.py` wrote the same broken values, so running it again would have brought the bug back. It now writes the corrected shape.
- The `manage-search` skill gave `{field, values}` as the example for this element. It now shows the correct shape and has a note on why plain strings break the UI. I copied it to both `.claude/skills` and `.agents/skills`.

Nothing is committed.
