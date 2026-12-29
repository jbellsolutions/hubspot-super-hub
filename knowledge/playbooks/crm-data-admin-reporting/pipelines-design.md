---
title: "Pipelines design: deal and ticket pipelines, stage exit criteria, required properties, pipeline rules"
area: crm-data-admin-reporting
topics:
  - deal-pipelines
  - ticket-pipelines
  - stage-definitions
  - exit-criteria
  - conditional-stage-properties
  - pipeline-rules
  - approvals
  - probabilities
tiers:
  - "Any tier: deal and ticket pipelines (number of pipelines depends on tier; check the Limits view)"
  - "Sales Hub Professional or Enterprise: pipeline rules and conditional stage (required) properties for deals (stage required fields may reach Starter, beta as of Oct 2026)"
  - "Sales Hub Enterprise: deal approvals in a pipeline"
sources:
  - https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
  - https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules
  - https://knowledge.hubspot.com/object-settings/pipeline-approvals
  - https://knowledge.hubspot.com/properties/stage-calculated-properties
  - https://knowledge.hubspot.com/object-settings/select-properties-to-show-on-records-in-board-view
  - https://www.youtube.com/watch?v=eqjx8pioeVo
  - https://www.youtube.com/watch?v=8-ePBepOQsE
  - https://www.youtube.com/watch?v=1qlkUrAcrIc
  - https://www.youtube.com/watch?v=05Omhc1PVkE
updated: 2026-12-28
---

# Pipelines design

A pipeline is a set of stages that a record moves through. HubSpot's pipeline rules article covers appointment, contact, company, course, custom object, deal, lead, listing, order, project, service and ticket pipelines (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules). For contacts and companies the "pipeline" is the lifecycle stage, which has its own Pipeline Rules tab in the lifecycle settings (HubSpot KB: https://knowledge.hubspot.com/object-settings/manage-how-lifecycle-stages-sync-between-objects). The deal pipeline is the one reports, forecasts and commissions depend on, so it deserves the most care.

## What good looks like

1. **Stages are buyer commitments, not rep activities.** "Proposal sent is a weak stage. It tracks what your rep did, not what the prospect committed to" (Consultant view, On The Fuze, https://www.youtube.com/watch?v=eqjx8pioeVo at 5:46). Name stages in the past tense with a confirmation phrase such as "Discovery completed", "Pricing agreed", "Contract signed" (same video at 6:51). Why: a stage that a rep can enter by clicking send inflates pipeline.
2. **Every stage has written entry and exit criteria.** Loose entry criteria and no clear exit requirement make deals pile up in one stage and "inflate your pipeline value" (Consultant view, On The Fuze, https://www.youtube.com/watch?v=eqjx8pioeVo at 17:53). Put the definition in the stage description or a linked SOP, and turn the exit criteria into required properties.
3. **Set probabilities that match history and create internal definitions at the same time.** Stage probabilities drive weighted forecasts (Consultant view, The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 3:26). Officially, the weighted amount on the board is the stage total multiplied by stage probability, and the default sales pipeline ships with seven stages from Appointment scheduled (20%) to Closed won (100%) and Closed lost (0%) (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines). Replace the defaults with your own stages and recalibrate quarterly.
4. **Require the properties each stage needs.** Conditional stage properties show (and can require) fields when a user manually creates a record in, or moves a record to, a stage (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines). The Gist builds them per stage, for example the client's growth objectives and engagement type at Proposal (https://www.youtube.com/watch?v=8-ePBepOQsE at 10:44). Always require Closed lost reason on Closed lost.
5. **Use pipeline rules to enforce process.** Per pipeline you can set which stages new records can be created in, restrict skipping stages, restrict moving backward, limit who can edit records in certain stages, add approvals (deals only, Sales Hub Enterprise) and require a deal to be created (leads only, Sales Hub Professional or Enterprise) (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules). Neighbourhood's example: force all new deals to start in the first stage so early data collection is not skipped (Consultant view, https://www.youtube.com/watch?v=1qlkUrAcrIc at 1:00 to 2:00).
6. **One pipeline per genuinely different process, not per team or product.** Separate pipelines when the stages differ (new business vs renewals, sales vs installation). Use a property (product line, region, team) and saved views when only the label differs. Why: every extra pipeline multiplies reports, rules and automation.
7. **Keep post-sale delivery out of the sales pipeline.** Installation, onboarding and servicing go to tickets, projects, appointments or a custom object pipeline. Why: win rate and sales cycle length must end at the sale.
8. **Measure time in stage.** Stage calculated properties (cumulative time, latest time in a stage, date entered current stage, time in current stage) are created automatically; use them for stale-deal views and alerts (HubSpot KB: https://knowledge.hubspot.com/properties/stage-calculated-properties).
9. **The pipeline should feed reports and remove manual work.** A well configured pipeline "should also eliminate manual tasks and create more operational efficiencies" (Consultant view, The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 1:27). Wire stage changes to tasks, notifications and lifecycle updates.

## Use cases

**Funding/loans: closer pipeline "New funding".**
| Stage | Exit criteria (required properties) | Probability (start, then calibrate) |
|---|---|---|
| Application started | Closer call held; Product type, Requested amount | 10% |
| Documents received | Bank statements received = Yes, Monthly revenue (verified), Business start date | 25% |
| Submitted to lenders | Number of lenders submitted, Submission date; lender companies associated with label "Submitted to" | 40% |
| Offer received | Best offer amount, Rate or factor, Term, Offering lender | 60% |
| Offer accepted, contracts out | Accepted lender, Contract sent date | 80% |
| Funded (Closed won) | Funded amount, Funded date, Commission | 100% |
| Closed lost | Closed lost reason (declined by all lenders, client withdrew, funded elsewhere, docs never received, unresponsive) | 0% |

Rules: new deals only in Application started (setters qualify leads; closers own deals); restrict skipping stages; only managers can move deals out of Funded. Renewals get their own pipeline because the stages are shorter.

**Solar installer: sales pipeline plus delivery pipeline.**
- Sales (deals): Assessment booked, Assessment completed (roof photos and bill uploaded), Quote presented (system size, price, finance option required), Quote accepted and deposit paid, Closed won, Closed lost (reason: price, finance declined, roof unsuitable, went with competitor, no decision).
- Delivery (projects, tickets or a custom Installation object): Contract signed, Grid application lodged, Grid approval received, Install scheduled, Installed, Meter or connection complete, Handover and documents sent, Complete. Rule: restrict skipping stages so an install cannot be scheduled before grid approval. Warranty and service stay in a ticket pipeline (default ticket stages New, Waiting on contact, Waiting on us, Closed can be renamed).

## How to do it in HubSpot

**Create or edit a pipeline (UI).** Settings > Data Management > Objects > Deals (or Tickets, Leads, and so on) > Pipelines tab > select or create the pipeline > edit stages (name, probability for deals, order) (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines; Neighbourhood walkthrough, https://www.youtube.com/watch?v=1qlkUrAcrIc at 0:30).

**Conditional stage properties.** In the pipeline editor, the stage properties column lets you pick properties per stage; create the property first. Needs Edit property settings permission (HubSpot KB above). Stage required fields were in beta for wider tiers in October 2026, "might be available generally in maybe Starter plus" (HubSpot properties team, https://www.youtube.com/watch?v=05Omhc1PVkE at 16:19); confirm on the account.

**Pipeline rules.** Pipeline editor > Pipeline Rules tab: creation stages, skipping, backward moves, stage edit permissions, approvals (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules; approvals: https://knowledge.hubspot.com/object-settings/pipeline-approvals).

**Board cards.** Choose which properties and associations show on board cards per pipeline (HubSpot KB: https://knowledge.hubspot.com/object-settings/select-properties-to-show-on-records-in-board-view).

**API route.**
- Legacy pipelines API (unsupported from Sept 2027): `GET/POST /crm/v3/pipelines/{objectType}`, stages at `/crm/v3/pipelines/{objectType}/{pipelineId}/stages`, change history at `/crm/v3/pipelines/{objectType}/{pipelineId}/audit`. Use the 2026-09 dated version for new code.
- Deals store `pipeline` (pipeline ID) and `dealstage` (stage ID). Default IDs look like `default`, `appointmentscheduled`, `closedwon`; custom stages get numeric IDs. Read IDs, never write labels.
- Stage metadata includes `isClosed` and `probability` for deals; use them in code instead of name matching.

**MCP and Agent CLI.** MCP is fine for moving single deals and reading pipeline definitions. Use the Agent CLI with dry-run for bulk stage moves (for example, mapping GHL opportunity stages into HubSpot stages during migration).

## Pitfalls

- **UI rules are not a firewall.** Conditional stage properties apply to manual creation and stage moves in the UI (HubSpot KB above). Assume imports, workflows, integrations and API calls can move records without satisfying them, and validate in automation or in the agent itself.
- **Too many stages.** Seven to nine deal stages is usually enough; more makes forecasting noisier and reps skip stages.
- **Probabilities left at defaults.** Default 20 to 90 percent values describe nobody's business. Calibrate from closed deals by stage.
- **Deleting stages or pipelines** requires moving the records in them first and breaks reports and workflows that reference them. Archive by renaming ("Z old - do not use") and restricting creation if unsure.
- **Closed won stage changes have side effects:** lifecycle updates to Customer, forecast and revenue reports, and sometimes integrations (invoicing). Moving a deal out of Closed won and back can double count downstream.
- **Advice from pre-2024 videos** predates pipeline rules (introduced around 2023 to 2024), the Lead object and object library pipelines.

## Agent notes

- Read pipelines and stages (IDs, order, probability, isClosed) at the start of any session; cache them per client.
- Before moving a deal via API, check the target stage's required properties yourself and fill them, so API moves do not create records that a human could not have created in the UI.
- Never move a deal to a closed stage without explicit instruction; closed stages trigger lifecycle and revenue effects.
- Pipeline and stage creation or deletion is an admin change: propose it, get approval, test in a sandbox when the account has one.
- When migrating from GoHighLevel, build a stage mapping table (GHL stage, HubSpot object, HubSpot pipeline ID, stage ID) and dry-run it before importing.

## Sources

- HubSpot KB, Set up and manage object pipelines: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
- HubSpot KB, Set up rules for object pipelines: https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules
- HubSpot KB, Pipeline approvals: https://knowledge.hubspot.com/object-settings/pipeline-approvals
- HubSpot KB, Stage calculated properties: https://knowledge.hubspot.com/properties/stage-calculated-properties
- HubSpot KB, Board view customization: https://knowledge.hubspot.com/object-settings/select-properties-to-show-on-records-in-board-view
- On The Fuze, How to Create a Sales Pipeline in HubSpot, 2026-04-14: https://www.youtube.com/watch?v=eqjx8pioeVo
- The Gist, Optimize Your Sales Pipeline Configuration, 2025-03-31: https://www.youtube.com/watch?v=8-ePBepOQsE
- Neighbourhood, Pipeline Rules and Required Properties, 2024-04-09: https://www.youtube.com/watch?v=1qlkUrAcrIc
- HubSpot properties team, Admin HUG, 2026-10-19: https://www.youtube.com/watch?v=05Omhc1PVkE
