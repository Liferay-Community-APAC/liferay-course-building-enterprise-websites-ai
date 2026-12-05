AC 12.2-1 passes now, and `npx playwright test level-12` passed all **10 tests in 28.4s**.

**The change** is in `client-extensions/clarity-site/site-initializer/layouts/07-contact-us/page-definition.json`. I moved fields between the two steps and left the steps, the stepper and the buttons as they were:

| Step | Fields | Buttons |
| --- | --- | --- |
| 1 · Contact Details | Full Name, Email Address, Phone, Inquiry Type | Next |
| 2 · Your Request | State or Province, City, Comment | Previous, Submit |

Read across both steps, a visitor now meets the seven fields in the Level 12.2 order. The step titles already said "Contact Details" and "Your Request", so I didn't change them.

**Deploy:** I ran `scripts/deploy_site.sh`. `blade gw clean deploy` failed after under a second, so the script built the zip with `scripts/build_cx.py` instead, as it's meant to. The initializer then ran, finishing with "Initialized Clarity Public Enterprise Website … in 2484 ms". The site settings were re-applied and all checked OK. I didn't look into why Gradle failed. Run `blade gw clean deploy` in `client-extensions/clarity-site` to see the error if you want to fix it.

The whole `clarity-site` folder is untracked in git, so `git diff` won't show this change.
