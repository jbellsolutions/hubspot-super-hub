---
title: "Deal pipeline management"
area: sales-service-commerce-ai
topics:
  - deal stages and exit criteria
  - required and conditional stage properties
  - deal hygiene views
  - next steps and stalled deals
  - deal board
  - deal progression (AI)
tiers:
  - "Free CRM and Sales Hub Starter: deal pipelines, deal board, basic stage-change tasks and notifications"
  - "Custom pipeline limits (all objects): Starter 15, Professional 100, Enterprise 350 (HubSpot KB, late 2026)"
  - "Sales Hub Professional or Enterprise: lead object (keeps unqualified interest out of deals), full workflows"
  - "Deal Progression: Sales Hub or Service Hub Professional or Enterprise, assigned Sales or Service seat, Super Admin beta opt-in"
sources:
  - https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
  - https://knowledge.hubspot.com/records/understand-objects
  - https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression
  - https://www.hubspot.com/products/sales/deal-progression
  - https://blog.hubspot.com/sales/deal-progression
  - https://developers.hubspot.com/docs/api-reference/legacy/migration-guide
  - https://www.youtube.com/watch?v=8-ePBepOQsE
  - https://www.youtube.com/watch?v=eqjx8pioeVo
  - https://www.youtube.com/watch?v=MWEBE9rg_NA
  - https://www.youtube.com/watch?v=dRAc_YMGDPw
  - https://www.youtube.com/watch?v=IVaq0cmKJBk
  - https://www.youtube.com/watch?v=hskg8VuRrBs
  - https://www.youtube.com/watch?v=iDGH8l7l82g
  - https://www.youtube.com/watch?v=DUwEovgjDA8
  - https://www.youtube.com/watch?v=AQRJb6rv5Vc
updated: 2026-12-28
---

# Deal pipeline management

Labels used below: **[Official]** means HubSpot KB, developer docs, pricing pages or HubSpot-run sessions. **[Consultant]** means a partner or creator's opinion or field experience. Vendor performance numbers are HubSpot's own claims, not independent results.

## What good looks like

1. **A deal exists only when there is a real opportunity.** [Consultant] On The Fuze calls "a deal for every inquiry" the most common pipeline mistake: unqualified interest belongs in the lead pipeline, and a record earns a deal only when it has a potential amount, an identified decision maker, a preliminary close date and a budget (On The Fuze, https://www.youtube.com/watch?v=eqjx8pioeVo at 01:00 and 03:00). [Official] HubSpot's lead object exists to hold the qualification stage and needs Sales Hub Professional or Enterprise (HubSpot KB: https://knowledge.hubspot.com/records/understand-objects). Why: deals created at first touch inflate pipeline, wreck win rates and make the forecast meaningless. On Starter, the workaround is one early "qualification" stage that is excluded from forecast reports (On The Fuze, same video at 03:00).

2. **Name each stage as a completed buyer milestone and write its exit criteria.** [Consultant] Use a consistent tense such as "Fit assessment complete" or "Proposal sent" so nobody guesses what a stage means, and record a written definition and win probability for each stage before you build (The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 01:30 and 03:00). Why: stage probability drives the weighted forecast and the weighted pipeline reports (HubSpot Academy, https://www.youtube.com/watch?v=DUwEovgjDA8 at 06:00), so vague stages produce a vague forecast.

3. **Split pipelines only when the process differs.** [Consultant] New business, renewals and expansion can each have a pipeline when their stages and definitions differ; the same process with different products is one pipeline plus a product or deal type property (On The Fuze, https://www.youtube.com/watch?v=eqjx8pioeVo at 04:00). Why: every extra pipeline fragments reporting and doubles maintenance.

4. **Make the data the next stage needs mandatory.** [Consultant] Require owner, deal type and source on the create-deal form, and use conditional stage properties so moving into a stage forces the fields the next person needs (The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 04:30 and 10:30). Why: you can only report on what you capture; source, deal type and pain points make every later breakdown possible (The Gist, https://www.youtube.com/watch?v=AQRJb6rv5Vc at 03:00).

5. **Every open deal has a next step and a dated next task.** [Consultant] HubSpot Hacks' daily routine checks the deal board for deals without a next task, and Sales Workspace surfaces "recently stalled" deals with no activity for 14 days by default (HubSpot Hacks, https://www.youtube.com/watch?v=dRAc_YMGDPw at 01:30 and 06:00). Why: stalled deals hide when nothing is scheduled; a task is the cheapest alarm.

6. **Audit hygiene weekly with four saved views.** [Consultant] Jasper (HubSpot Excellence) builds: overdue (close date more than 0 days ago and "Is deal closed" not true), stalled (last activity more than 30 days ago on open deals, with time in current stage next to the owner's average), orphan (no associated company or zero contacts), and time in stage (https://www.youtube.com/watch?v=MWEBE9rg_NA at 01:30 to 06:00). Use "Deal owner is me" so each rep sees their own list and fix in table view with inline bulk edit instead of export and reimport (same video at 07:30). Why: dirty pipelines distort HubSpot's AI deal score and the forecast.

7. **Automate escalation, but keep a reason on every closed-lost.** [Consultant] Remind the owner when a deal sits too long in a stage, and consider auto-closing deals with no contact after a long time in proposal (The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 06:00). Always stamp a closed-lost reason, including on automated closes, so re-engagement lists and loss analysis still work. Why: silent auto-closes hide why deals die.

8. **Hand off on closed-won automatically.** [Consultant] Use closed-won data and workflows to create onboarding tickets and notify delivery (The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 12:00). Why: the sale is not done until delivery has the context, and a ticket gives service a pipeline and SLA.

9. **Use AI deal updates in approve mode first.** [Official] Deal Progression proposes stage, amount, next step and description updates from calls and emails; reps approve in one click or admins allow auto-update per property (HubSpot, https://www.youtube.com/watch?v=hskg8VuRrBs at 12:00 and 15:00). It needs an assigned Sales or Service seat, a Super Admin enrolled in the "Deal Progression: Next Best Actions and Deal Plans" public beta, Notetaker or a Zoom, Teams or Meet connection, recording and transcription on, and a connected inbox to apply recommendations (HubSpot KB: https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression). [Consultant] The Gist auto-updates only "Deal description" and "Next step" after testing and keeps source-type fields manual (https://www.youtube.com/watch?v=IVaq0cmKJBk at 06:00). Why: an AI that silently changes amount or stage changes the forecast.

## Use cases

**Funding and loans, setter-closer team (for example one moving from GoHighLevel).**
- Setters work the lead pipeline (see leads-and-prospecting.md). A deal is created only when the setter marks the lead Qualified, with the closer as deal owner.
- "Funding" deal pipeline, stages written as completed milestones: Application complete, Documents received (bank statements and ID verified), Submitted to lender(s), Offer received, Offer presented, Funded (won), Declined or Lost (lost). Exit criteria for each are written in the stage description and enforced with conditional properties, for example "Documents received" requires statement months received and a verified ID checkbox; "Offer presented" requires offer amount, lender and term.
- Required properties on create: deal owner (closer), setter (a custom user property for commission), product type (term loan, line of credit, advance), amount requested, lead source.
- GoHighLevel habit to break: GHL opportunities are often created for every new contact. Map those GHL stages that mean "not yet qualified" to lead stages, not deal stages, during migration.
- Hygiene: stalled view at 7 days for this fast-moving motion, overdue close dates reviewed in the Monday sales meeting.

**Solar installer in Australia (reps working bought leads).**
- Bought leads do not create deals on import. A deal starts at "Site assessment booked" or later, once the rep has spoken to the homeowner.
- "Residential solar" pipeline: Site assessment booked, Site assessment done (roof, shading, switchboard and meter details captured), Proposal sent (system size, battery option, price after incentives), Finance or approval in progress, Contract signed and deposit paid (won), Lost. A separate "Commercial solar" pipeline only if the commercial process really differs (longer cycle, tenders, multiple decision makers).
- Keep installation out of the sales pipeline: closed-won creates an installation ticket (see service-tickets-helpdesk.md) so the deal pipeline measures selling, not scheduling and grid connection.
- Required properties: lead vendor and lead cost (for lead-vendor ROI), system size, battery yes or no, postcode or region.
- Tier note (an account on CRM plus Marketing Hub only): deal pipelines work there, but the lead object and Deal Progression need Sales Hub Professional seats.

## How to do it in HubSpot

**Build or edit a pipeline (UI, Super Admin or pipeline permissions).**
1. Settings (gear icon) > Objects > Deals > Pipelines tab (path shown in The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 10:30; KB: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines).
2. Create the pipeline, add stages in order, set the win probability for each, and write the stage description as the exit criteria.
3. Edit each stage's conditional (required) properties so the stage cannot be entered without them.
4. Check your custom pipeline usage under Data Management > Data Model > Limits tab > Pipelines (HubSpot KB, same page).

**Run hygiene.** CRM > Deals, switch between table and board views, and create the four saved views from rule 6. Customize board cards to show next step, close date and amount.

**Deal Progression (AI).** Super Admin opts in to the public beta, turns on Notetaker or connects Zoom, Teams or Meet, and turns on recording and transcription (HubSpot KB: https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression). Choose which properties AI may suggest or auto-update under Settings > Data management > Data capture (The Gist, https://www.youtube.com/watch?v=IVaq0cmKJBk at 04:45).

**API route.** Deals use the date-based CRM objects API, for example `GET /crm/objects/2026-09/deals` and `POST /crm/objects/2026-09/deals`, on `https://api.hubapi.com` (pattern from HubSpot's migration guide: https://developers.hubspot.com/docs/api-reference/legacy/migration-guide). The `dealstage` value is the internal stage ID, not the label, so read the pipeline definition first (pipelines API in the 2026-09 reference; confirm the exact path there). Use the search endpoint for views like "close date in the past and not closed" (5 requests per second per account) and batch endpoints for updates.

**MCP and Agent CLI.** The remote HubSpot MCP server (https://mcp.hubspot.com, OAuth) can read and write CRM records, so it can create deals, update properties and associate records. Pipeline and stage configuration, conditional stage properties and Data capture settings are settings screens; if the API or MCP does not expose a setting, use computer use in app.hubspot.com.

## Pitfalls

- Stages that describe rep activity ("Called", "Emailed") instead of buyer progress; they measure effort, not likelihood to close.
- Too many stages, or probabilities never checked against real win rates.
- Deleting or renaming stages that hold deals: you must move the deals, and historical "date entered stage" reporting changes. Document every change.
- Open deals with close dates in the past, which quietly corrupt forecasts (HubSpot Excellence, https://www.youtube.com/watch?v=MWEBE9rg_NA at 01:30).
- Exporting, editing in a spreadsheet and reimporting to fix hygiene, which risks overwriting newer data; use inline bulk edit (same video at 07:30).
- Letting Deal Progression auto-update amount or stage before testing.
- Older material: pipeline settings screens moved during the 2024 navigation redesign; videos recorded before 2024 show "Sales > Deals" settings layouts that no longer match. The KB and the 2025 to 2026 videos above match the current UI.

## Agent notes

- **Verify before writing:** read the pipeline (stage IDs, probabilities, closed-won and closed-lost stage IDs) before setting `dealstage`. Confirm the deal owner is an active user with a seat.
- **Side effects:** moving a deal to a stage or to closed-won can trigger workflows that email customers, create tickets, notify delivery or create invoices. Before any bulk stage change, list active workflows with deal-stage triggers and get human approval on the exact list of deals.
- **Irreversible or externally visible:** closing deals, deleting deals or stages, and deal plans shared through the customer portal (visible to the buyer) need explicit approval.
- **UI vs API:** record work (create, update, associate, search) is API or MCP. Pipeline design, conditional properties and Deal Progression settings are best done in the UI by a human or with computer use, then verified by reading the pipeline back through the API.
- **Rate limits:** 100 or 190 requests per 10 seconds per app or service key, and 5 requests per second for CRM search; page through searches and back off on 429 responses.
- **Do not auto-approve AI suggestions** on behalf of reps; Deal Progression approvals are a rep decision.

## Sources

- HubSpot KB, Set up and manage object pipelines: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
- HubSpot KB, How to use objects for business processes: https://knowledge.hubspot.com/records/understand-objects
- HubSpot KB, Move deals forward with deal progression (updated 2026-09-11): https://knowledge.hubspot.com/records/move-deals-forward-with-deal-progression
- HubSpot product page, Deal progression: https://www.hubspot.com/products/sales/deal-progression
- HubSpot blog, Deal progression (2026-12-09): https://blog.hubspot.com/sales/deal-progression
- HubSpot developer docs, Legacy API migration guide: https://developers.hubspot.com/docs/api-reference/legacy/migration-guide
- The Gist, Optimize Your Sales Pipeline Configuration (2025-03-31): https://www.youtube.com/watch?v=8-ePBepOQsE
- On The Fuze, How to Create a Sales Pipeline in HubSpot (2026-04-14): https://www.youtube.com/watch?v=eqjx8pioeVo
- HubSpot Excellence, How to Clean Up Your HubSpot Pipeline in 2026 (2026-06-23): https://www.youtube.com/watch?v=MWEBE9rg_NA
- HubSpot Hacks, A Day in the Life: Using HubSpot Sales Workspace (2026-05-04): https://www.youtube.com/watch?v=dRAc_YMGDPw
- The Gist, HubSpot AI Meetings Just Changed Everything (2026-07-13): https://www.youtube.com/watch?v=IVaq0cmKJBk
- HubSpot, What's New in Sales Hub, UNBOUND 2026 (2026-10-29): https://www.youtube.com/watch?v=hskg8VuRrBs
- HubSpot Academy, Why Most Sales Forecasts Fail (2025-09-16): https://www.youtube.com/watch?v=DUwEovgjDA8
- The Gist, Build Sales Dashboards That Track Growth (2025-07-28): https://www.youtube.com/watch?v=AQRJb6rv5Vc
