---
title: "Views and workspaces: saved views, board, report and calendar views, record layouts, sidebar cards, sales workspace, navigation"
area: crm-data-admin-reporting
topics:
  - saved-views
  - index-pages
  - board-view
  - record-customization
  - sidebar-cards
  - sales-workspace
  - personalized-navigation
tiers:
  - "Any tier: saved views, table and board views, default record layout"
  - "Professional or Enterprise: team-specific record views and sidebar sections, report view from a saved view"
  - "Sales Hub Professional or Enterprise seat: sales workspace for reps (per HubSpot Hacks 2026; confirm on the account)"
  - "Sales Hub Enterprise: approvals card on board view"
sources:
  - https://knowledge.hubspot.com/records/create-and-manage-saved-views
  - https://knowledge.hubspot.com/records/collaborate-with-your-team-on-saved-views
  - https://knowledge.hubspot.com/object-settings/set-default-index-page-views
  - https://knowledge.hubspot.com/records/view-and-filter-records
  - https://knowledge.hubspot.com/object-settings/customize-records
  - https://knowledge.hubspot.com/object-settings/set-up-fields-seen-when-manually-creating-records
  - https://knowledge.hubspot.com/object-settings/select-properties-to-show-on-records-in-board-view
  - https://knowledge.hubspot.com/prospecting/configure-the-sales-workspace-settings
  - https://knowledge.hubspot.com/sales-workspace/manage-sales-activities-in-the-updated-sales-workspace
  - https://knowledge.hubspot.com/prospecting/add-multiple-dashboards-in-the-sales-workspace
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
  - https://www.youtube.com/watch?v=mwtGIepbACM
  - https://www.youtube.com/watch?v=NPd2RnwrABs
  - https://www.youtube.com/watch?v=dRAc_YMGDPw
  - https://www.youtube.com/watch?v=_xsGDuBqfec
updated: 2026-12-28
---

# Views and workspaces

Views decide what each person sees first. Good views make the right next action obvious for a setter, closer, installer or manager, and they are also the cheapest way to make an AI agent's work reviewable ("show me every record the agent changed today").

## What good looks like

1. **Build saved views per role, named for the job they do.** Index pages can be filtered, sorted and column-adjusted, then saved as tabs for yourself or for team members (Kyle Jepson, HubSpot, https://www.youtube.com/watch?v=-cKqb4CVzyE at 7:00). Name views as a verb plus scope: "Call today: my new leads", "Docs missing: my deals", "Stale > 14 days in stage". Why: reps open a tab, not a filter panel.
2. **Use the right view type.** Board view now exists for contacts, companies and other objects, grouped by any enumeration property (for example owner); report view turns a table you like into a chart without starting over in the report builder; calendar view lays records out by any date property such as close date or next activity date (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 7:00 to 8:01). A Professional or Enterprise subscription is needed to create a report from a saved view (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-default-index-page-views).
3. **Share views with clear ownership.** In the saved views collaboration beta (KB updated 2026-12-16), a view can be shared with users or teams as Owner (edit and publish), Collaborator (edit for their own use only) or Member (read only), plus an "Access for everyone else" switch (HubSpot KB: https://knowledge.hubspot.com/records/collaborate-with-your-team-on-saved-views). Admins can also set the default index view configuration for new users, suggest view tabs to everyone, bulk delete stale views and restore recently deleted ones (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-default-index-page-views). Why: one admin-owned version of "Pipeline review" beats ten personal copies.
4. **Customize the record page for the decision made on it.** Records have a left column (key properties and actions), a middle column (activity timeline and tabs, with pinning), and a right column (associations and app cards); admins customize it with the Customize button, and depending on subscription can create different views per team, such as a sales view and a support view (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 9:00 to 10:00; HubSpot KB: https://knowledge.hubspot.com/object-settings/customize-records). Put the five fields a closer needs at the top; hide the rest in a lower card.
5. **Control the create form.** Choose which properties appear when users manually create a record, so required data is captured at birth (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-fields-seen-when-manually-creating-records; HubSpot Academy shows customizing the index page, record layout and creation form in its 2026 setup session, https://www.youtube.com/watch?v=mwtGIepbACM at 59:07).
6. **Configure board cards per pipeline.** Show the properties and associations a manager scans in pipeline review (amount, close date, next step, associated company) (HubSpot KB: https://knowledge.hubspot.com/object-settings/select-properties-to-show-on-records-in-board-view).
7. **Make the sales workspace the rep's home page.** It surfaces AI-prioritized actions on leads and deals, a leads view where reps can email, call or enroll in sequences without leaving the screen, a deals view with predictive deal score, and a Target Accounts tab (HubSpot Spotlight, https://www.youtube.com/watch?v=NPd2RnwrABs at 0:00 to 2:00). Super Admins choose whether the Companies, Leads and Deals tabs show and can exclude users or teams (HubSpot KB: https://knowledge.hubspot.com/prospecting/configure-the-sales-workspace-settings), and can add dashboards to the workspace for chosen teams (HubSpot KB: https://knowledge.hubspot.com/prospecting/add-multiple-dashboards-in-the-sales-workspace). Consultant tip: bookmark the workspace and start the day on its Summary tab, working calls, then emails, in batches (HubSpot Hacks, https://www.youtube.com/watch?v=dRAc_YMGDPw at 0:00 to 1:00).
8. **Trim the navigation for each team.** Personalized navigation lets each user organize their menu; the admin layer lets admins build navigations from templates and assign them to teams or users, with user assignments overriding team ones; Super Admins cannot be assigned a navigation and always see everything (HubSpot product team, Admin HUG, 2026-08-06, https://www.youtube.com/watch?v=_xsGDuBqfec at 5:03 to 10:00). This was rolling out as a beta in August 2026; check availability.

## Use cases

**Funding/loans.**
- Setters: sales workspace Leads tab plus saved lead views "New today, not attempted", "Attempted 3+ times, no connect", "Appointment booked tomorrow".
- Closers: deal board for the New funding pipeline with cards showing Requested amount, Product type, Docs received, Days in stage; views "Docs missing > 3 days", "Offers expiring this week".
- Managers: report view on "Funded this month by closer" and "Leads by setter by stage"; sales workspace dashboards assigned to the closers team.
- Record layout: deal left column shows Requested amount, Product type, Lender submitted to, Best offer, Lead setter; right column shows associated lender companies with labels.

**Solar installer.**
- Sales consultants: calendar view of deals by "Assessment date"; board grouped by stage; view "Quotes presented > 7 days, no decision".
- Operations: project or ticket board for installs grouped by stage, calendar view by "Install date", saved view "Grid approval pending > 20 days".
- Record layout: Site (listing) record shows NMI, Roof type, Phase, Distributor up top; deal and install records in the right column.
- Marketing (Marketing Hub user): navigation trimmed to campaigns, email, forms, segments and dashboards.

## How to do it in HubSpot

**Saved views.** CRM > Contacts (or any object) > adjust filters, columns and sort > Save, or clone into a new view; add existing views with the + add view icon (HubSpot KB: https://knowledge.hubspot.com/records/view-and-filter-records; https://knowledge.hubspot.com/records/create-and-manage-saved-views). Share: open the view > configure view icon > Manage sharing (beta accounts) (HubSpot KB: https://knowledge.hubspot.com/records/collaborate-with-your-team-on-saved-views).

**Default views for the account.** Use the admin view manager described in the KB to set defaults for new users, suggest tabs, filter all views by object, owner or last used date, bulk delete and restore views (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-default-index-page-views). The exact menu location has moved between releases; follow the KB's current steps rather than a remembered path.

**Record layout.** Open any record > Customize (or Settings > Data Management > Objects > object > Record customization); edit the default view or create team views; add, remove and reorder cards (HubSpot KB: https://knowledge.hubspot.com/object-settings/customize-records).

**Sales workspace.** Settings > Sales Workspace: toggle Companies, Leads and Deals tabs, exclude users or teams; Dashboards tab to add dashboards by team (HubSpot KB links above). Reps open Sales > Sales Workspace. The updated workspace does not support "View as user"; managers use saved views filtered to a rep instead (HubSpot KB: https://knowledge.hubspot.com/sales-workspace/manage-sales-activities-in-the-updated-sales-workspace).

**Navigation.** Settings > Navigation (beta): edit the default, create navigations from templates, assign to teams or users, preview, then Turn on (https://www.youtube.com/watch?v=_xsGDuBqfec at 8:01 to 10:00).

**API, MCP and Agent CLI.** Saved views, record layouts and navigation are UI configuration; there is no general public API to create them, so an agent does this through computer use in app.hubspot.com. App cards on records come from project-based apps built with the `hs` developer CLI. Agents can reproduce a view's logic with a CRM search request (same filters), keeping within the 5 requests per second CRM search limit.

## Pitfalls

- **View sprawl.** Every user creates "My deals 2". Review views quarterly with the admin view manager and delete unused ones (they can be restored for a period if needed).
- **Personal views hide process changes.** When a pipeline or property changes, personal views keep old filters. Publish an admin-owned view and retire the personal copies.
- **Over-customized record pages.** A record with 40 properties in the left column means nobody reads it. Fewer, ordered fields win.
- **Team views require teams.** Team-specific record views only work if users are in teams (see users-teams-permissions.md).
- **Record page redesign is coming.** HubSpot's Admin HUG announced a CRM record redesign session with the product team in late 2026 (https://www.youtube.com/watch?v=smUE1r8F_CQ at 1:01). Click paths in this file may shift in 2027; re-verify before scripted computer-use runs.
- **Pre-2024 tutorials** show the old index page without board, report and calendar views for contacts and companies, and the old sales workspace.

## Agent notes

- Computer-use only: views, layouts, workspace tabs and navigation have no public API. Take a screenshot or snapshot before and after any layout change and keep it as proof.
- Never edit an admin-owned shared view to suit one request; clone it.
- Create an "Agent review" saved view per object (for example "Last modified by integration or agent today") so humans can check agent work. Pair it with the audit log (see governance-and-portal-audit.md).
- When translating a view into API filters, remember CRM search returns at most 10,000 results per query and is rate limited to 5 requests per second per account.
- Do not change navigation or workspace tabs without the account owner's approval; these affect every user on next page load.

## Sources

- HubSpot KB, Create and manage saved views: https://knowledge.hubspot.com/records/create-and-manage-saved-views
- HubSpot KB, Collaborate with your team on saved views (beta, 2026-12-16): https://knowledge.hubspot.com/records/collaborate-with-your-team-on-saved-views
- HubSpot KB, Manage saved and default index page views: https://knowledge.hubspot.com/object-settings/set-default-index-page-views
- HubSpot KB, Customize records: https://knowledge.hubspot.com/object-settings/customize-records
- HubSpot KB, Fields seen when manually creating records: https://knowledge.hubspot.com/object-settings/set-up-fields-seen-when-manually-creating-records
- HubSpot KB, Board view customization: https://knowledge.hubspot.com/object-settings/select-properties-to-show-on-records-in-board-view
- HubSpot KB, Sales workspace settings: https://knowledge.hubspot.com/prospecting/configure-the-sales-workspace-settings
- HubSpot KB, Updated sales workspace: https://knowledge.hubspot.com/sales-workspace/manage-sales-activities-in-the-updated-sales-workspace
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- HubSpot Academy, CRM setup 2026: https://www.youtube.com/watch?v=mwtGIepbACM
- HubSpot Spotlight, Introducing Sales Workspace, 2025-04-10: https://www.youtube.com/watch?v=NPd2RnwrABs
- HubSpot Hacks, A Day in the Life: Using HubSpot Sales Workspace, 2026-05-04: https://www.youtube.com/watch?v=dRAc_YMGDPw
- HubSpot Admin HUG, Personalized Navigation and Admin Controls, 2026-08-06: https://www.youtube.com/watch?v=_xsGDuBqfec
