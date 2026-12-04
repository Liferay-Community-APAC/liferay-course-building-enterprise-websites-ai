Christian created the Summer Preview announcement and it went into review. Clara approved it with the comment "Scheduled for next week." It is now **Scheduled**, and the Home page bar doesn't show it yet, which is expected until its display date.

**The entry** (`announcement-summer-preview`, id 48554, Marketing Space › Contents › Announcements)

| Field | Value |
| --- | --- |
| Title | Summer Preview |
| Message | Summer frames are coming soon to Clarity. |
| Link | "Take a look" → `/web/clarity/products` |
| Creator | Christian Carter |
| **Status** | **Scheduled** (code 7) |
| **Display date** | **2026-12-10T20:14:00Z** (7 days from now; Liferay stores it to the minute) |

**How it ran**
1. **As Christian Carter:** I created the entry in the Marketing Space. That create is the workflow submission, because the Announcement structure is linked to the "Clarity Article Approval" workflow in that Space. It came back **Pending**.
2. **As Clara Murphy:** I found the review task (48565, "Summer Preview") among her role's tasks, assigned it to her, and approved it with the comment. The task reads back as completed.
3. After approval the entry moved from Pending to **Scheduled**, not Approved, because its display date is in the future.

**Home as Guest** (`/web/clarity/home`, no sign-in, HTTP 200). The announcement bar reads:

> **Spring into Style with Clarity: new frames have arrived!** — button "Shop the collection" → `/web/clarity/products`

That is the existing "Spring Campaign" announcement. "Summer Preview" and "Summer frames" don't appear anywhere in the page, because a scheduled entry isn't shown to visitors until its display date. On 2026-12-10 at 20:14 UTC Liferay should publish it and the bar should change. I haven't seen that happen yet; fetch Home as Guest again after that time to confirm.
