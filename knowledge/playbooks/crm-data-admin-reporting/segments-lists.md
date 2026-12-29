---
title: "Segments (formerly lists): active vs static, naming, folders, uses"
area: crm-data-admin-reporting
topics:
  - segments
  - lists
  - active-segments
  - static-segments
  - suppression
  - naming-conventions
tiers:
  - "Any tier: active and static segments (count limits differ by tier; check the account)"
  - "Professional or Enterprise: filtering segments by association labels"
  - "Marketing Hub: segments for email sends, ads audiences and suppression"
sources:
  - https://knowledge.hubspot.com/segments/create-active-or-static-lists
  - https://knowledge.hubspot.com/segments/segments-overview
  - https://knowledge.hubspot.com/segments/change-segment-type
  - https://knowledge.hubspot.com/segments/determine-filter-criteria
  - https://knowledge.hubspot.com/segments/what-is-the-difference-between-saved-filters-smart-lists-and-static-lists
  - https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
  - https://www.youtube.com/watch?v=9h4XTJjUirU
  - https://www.youtube.com/watch?v=Mldhitk6g7U
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
  - https://www.youtube.com/watch?v=stHi2AXQUH0
  - https://www.youtube.com/watch?v=pozBsQ9az3M
updated: 2026-12-28
---

# Segments (formerly lists)

HubSpot renamed lists to segments in 2025 (Consultant view, On The Fuze, https://www.youtube.com/watch?v=9h4XTJjUirU at 0:29; Kyle Jepson at INBOUND 2025: "Lists are now segments", https://www.youtube.com/watch?v=-cKqb4CVzyE at 2:10). The KB now says "Create segments (previously called lists)" (HubSpot KB: https://knowledge.hubspot.com/segments/create-active-or-static-lists). Old docs, the API's `lists` paths and some menu labels still say lists.

## What good looks like

1. **Choose the type by whether membership should change.** Active segments add and remove records automatically as they meet or stop meeting criteria; static segments capture records that meet criteria when the segment is saved and change only when you add or remove manually (HubSpot KB: https://knowledge.hubspot.com/segments/segments-overview). On The Fuze's analogy: static is a vinyl record, active is a Spotify playlist (https://www.youtube.com/watch?v=9h4XTJjUirU at 1:02). Use active for nurture, suppression, alerts and reporting cohorts that should stay current; static for event attendee lists, import batches, one-time sends and audit snapshots.
2. **Use saved views for working records and segments for automation and audiences.** HubSpot documents the difference between saved views and segments (HubSpot KB: https://knowledge.hubspot.com/segments/what-is-the-difference-between-saved-filters-smart-lists-and-static-lists). Why: every segment counts toward a limit and gets processed, a view does not.
3. **Name every segment with type, purpose and audience.** Suggested convention (consultant practice): `ACTIVE | Nurture | Solar homeowners QLD`, `STATIC | Import | GHL migration 2026-12-15`, `SUPPRESS | Do not email | Competitors and lenders`. HubSpot Hacks: always name the segment before building so you do not end up "with a ton of unnamed segments" (https://www.youtube.com/watch?v=Mldhitk6g7U at 1:02).
4. **Organize segments into folders.** Group by campaign, data hygiene, suppression and a sandbox folder for tests (Consultant view, On The Fuze, https://www.youtube.com/watch?v=9h4XTJjUirU at 8:31).
5. **Build suppression segments once and reuse them everywhere.** Lenders, vendors, competitors, staff, unsubscribed, hard bounced, disqualified-do-not-contact. Why: one source of truth prevents emailing the wrong people.
6. **Segment any object, not only contacts.** Segments used to be contacts and companies only, then deals and tickets; now any object including custom objects, with beta options such as website visitors and AI lookalike audiences (Consultant view, HubSpot Hacks, 2026-01-20, https://www.youtube.com/watch?v=Mldhitk6g7U at 0:00 to 1:00).
7. **Filter by associations precisely.** Segment filters can use associated objects, the primary company and association labels; label filtering needs Professional or Enterprise (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels).
8. **Convert rather than rebuild.** An active segment can be converted to static and back (HubSpot KB: https://knowledge.hubspot.com/segments/change-segment-type). Freeze a cohort for a report by converting a copy to static.
9. **Use datasets when the audience depends on outside data.** Data Studio datasets can power segments, automation and reports (HubSpot Spotlight, https://www.youtube.com/watch?v=stHi2AXQUH0 at 0:20).

## Use cases

**Funding/loans.**
- `ACTIVE | Alert | MQL not attempted in 24h`: lifecycle = MQL, lead stage = New, create date more than 1 day ago. Drives a workflow that notifies the setter manager.
- `ACTIVE | Renewal | Funded 5+ months, in good standing`: deals closed won 150+ days ago with no open renewal deal. Feeds a renewal sequence or a closer task list.
- `ACTIVE | Suppress | Restricted industries`: industry is any of the lender-restricted values; excluded from all marketing.
- `STATIC | Import | GHL migration batch 1`: every record from a migration import, used to audit and, if needed, roll back.

**Solar installer (Marketing Hub).**
- `ACTIVE | Nurture | Quote presented 14+ days, no decision`: deals in Quote presented stage for 14+ days (time in stage property), associated contacts.
- `ACTIVE | Upsell | Installed 12+ months, no battery`: contacts associated to Site records with Battery = No and install date older than 12 months.
- `ACTIVE | Service | Annual inspection due`: installs with an anniversary in the next 30 days.
- `STATIC | Event | Home show Brisbane 2026`: attendees imported after the event.
- `ACTIVE | Suppress | Renters and out of area`: disqualification reasons renter or out of area.

## How to do it in HubSpot

**Create a segment (UI).** CRM > Segments (the menu may still say Segments (Lists)) > Create segment > choose the object > name it > add filters (properties, events such as CTA clicks and ad interactions, membership of other segments) > choose active or static > Save (HubSpot Hacks walkthrough, https://www.youtube.com/watch?v=Mldhitk6g7U at 0:00 to 2:02; HubSpot KB: https://knowledge.hubspot.com/segments/create-active-or-static-lists; filter logic: https://knowledge.hubspot.com/segments/determine-filter-criteria).

**Change type.** Open the segment > actions > convert to static or active (HubSpot KB: https://knowledge.hubspot.com/segments/change-segment-type).

**API route.**
- Lists API, date-versioned: `/crm/lists/2026-09/` with `processingType` set to `DYNAMIC` (active), `MANUAL` (static, add and remove by hand) or `SNAPSHOT` (filter once at creation, then manual) and a `filterBranch` for DYNAMIC and SNAPSHOT segments (HubSpot developer docs, Lists API, 2026-09). Legacy `/crm/v3/lists` paths become unsupported in Sept 2027.
- Add or remove members of MANUAL or SNAPSHOT segments with the memberships endpoints; DYNAMIC membership is controlled only by filters.
- Search segments by name before creating one, to avoid duplicates.

**MCP and Agent CLI.** MCP can read segment definitions and memberships for analysis. Create segments through the API with a reviewed filter spec; agents should not create one-off active segments to answer a question, because they persist and count toward limits. Use CRM search for ad hoc questions.

## Pitfalls

- **Deleting or editing a segment in use** breaks workflows, emails and ads audiences that reference it. Check where it is used before changing filters.
- **Duplicate segments** pile up when people cannot find the existing one, the same problem as duplicate workflows (Ryan DiPetta, Admin HUG, https://www.youtube.com/watch?v=pozBsQ9az3M at 7:37). Search first, use folders and names.
- **Static segments go stale** silently; do not use them for suppression.
- **"Is unknown" filters** catch records that are simply not enriched yet. Combine with create date or source filters.
- **Lifecycle-based segments** inherit any lifecycle mistakes; fix definitions first (see lifecycle-and-lead-status.md).
- **Pre-2025 tutorials** call segments "lists" (and older ones "smart lists"); the logic is the same, the names and some menus moved.

## Agent notes

- Check whether a matching segment already exists (search by name and filters) before creating.
- Use SNAPSHOT for "capture who matches today" requests, DYNAMIC only when the client wants ongoing membership, MANUAL for curated lists.
- Never delete a segment without listing its dependencies and getting approval.
- Segment processing is asynchronous: after creating a DYNAMIC segment, wait for processing to finish before reading membership counts.
- Name agent-created segments with an `AGENT |` prefix and the date, and put them in an "Agent" folder so humans can review and clean them up.

## Sources

- HubSpot KB, Create segments: https://knowledge.hubspot.com/segments/create-active-or-static-lists
- HubSpot KB, Segments overview and AI insights: https://knowledge.hubspot.com/segments/segments-overview
- HubSpot KB, Change the type of a segment (2024-10-15): https://knowledge.hubspot.com/segments/change-segment-type
- HubSpot KB, Determine filter criteria: https://knowledge.hubspot.com/segments/determine-filter-criteria
- HubSpot KB, Saved views vs segments: https://knowledge.hubspot.com/segments/what-is-the-difference-between-saved-filters-smart-lists-and-static-lists
- HubSpot KB, Association labels in segments: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
- On The Fuze, HubSpot Segments replaced Lists, 2026-07-14: https://www.youtube.com/watch?v=9h4XTJjUirU
- HubSpot Hacks, Stop Treating HubSpot Segments Like Old Lists, 2026-01-20: https://www.youtube.com/watch?v=Mldhitk6g7U
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- HubSpot Spotlight, Data Studio, Fall 2025: https://www.youtube.com/watch?v=stHi2AXQUH0
- HubSpot Admin HUG, Account Cleanup (duplicate lists and workflows), 2026-08-20: https://www.youtube.com/watch?v=pozBsQ9az3M
