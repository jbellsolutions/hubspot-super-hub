---
title: "Lifecycle stages, lead status and the Lead object"
area: crm-data-admin-reporting
topics:
  - lifecycle-stage
  - lead-status
  - lead-object
  - lead-pipeline
  - stage-automation
  - setters-and-closers
tiers:
  - "Any tier: lifecycle stage and lead status properties, lifecycle automation settings"
  - "Sales Hub Starter or higher: Lead object pipelines and sales workspace (sales workspace needs a Sales Hub Professional or Enterprise seat per HubSpot Hacks; confirm)"
  - "Sales Hub Professional or Enterprise: pipeline rule that requires a deal to be created from a lead; workflows to automate stages"
sources:
  - https://knowledge.hubspot.com/records/use-lifecycle-stages
  - https://knowledge.hubspot.com/object-settings/manage-how-lifecycle-stages-sync-between-objects
  - https://knowledge.hubspot.com/object-settings/create-and-customize-lifecycle-stages
  - https://knowledge.hubspot.com/object-settings/set-up-lead-pipeline-automation
  - https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules
  - https://www.youtube.com/watch?v=Wrofb4JOIiY
  - https://www.youtube.com/watch?v=doIUYCO0xUs
  - https://www.youtube.com/watch?v=CNKeHTe1lYk
  - https://www.youtube.com/watch?v=23lnLN2kdgU
  - https://www.youtube.com/watch?v=JfEc7kqVXao
updated: 2026-12-28
---

# Lifecycle stages, lead status and the Lead object

Three different "stage" concepts live in HubSpot and teams constantly mix them up:

- **Lifecycle stage** (contacts and companies): who this person or company is to you overall (Subscriber, Lead, Marketing qualified lead, Sales qualified lead, Opportunity, Customer, Evangelist, Other, plus custom stages).
- **Lead status** (a contact property) or **lead stage** (the pipeline stage on a Lead record): where a pre-deal sales attempt stands right now.
- **Deal stage**: where revenue stands.

Kiwi Creative's summary is the clearest: lifecycle stages "tell you who someone is" to your organization, lead stages are "a kind of pre-pipeline process" for sales teams, and deals have their own stages (Consultant view, Kiwi Creative, https://www.youtube.com/watch?v=doIUYCO0xUs at 0:33 and 1:03).

## What good looks like

1. **Write one-line definitions with entry criteria for every lifecycle stage and get sales and marketing to sign them.** Why: lifecycle reports (funnel conversion, MQL volume, velocity) are only as good as the definitions. Digital Reach's audit method starts with "definitions for those identifiers" before touching the portal (Consultant view, https://www.youtube.com/watch?v=Q9k-F_Sxtbo at 2:43).
2. **Lifecycle stage moves forward only.** HubSpot's automatic lifecycle settings move stages forward, and consultants warn that building processes that reset lifecycle stage backward creates reporting pain months later; use lead status or other status properties for anything cyclical (Consultant view, MergeYourData, https://www.youtube.com/watch?v=JfEc7kqVXao at 0:30 to 1:30). If a business rule truly needs a backward move (for example, a churned customer re-entering as a new prospect), document it and clear the value before setting the new one.
3. **Use the Lead object for each sales attempt, not deals.** A contact can have many leads over time, including old disqualified ones with reasons such as bad timing or budget, which deals and lead status alone never handled well (Consultant view, Blend B2B, https://www.youtube.com/watch?v=CNKeHTe1lYk at 1:02 and 2:20). Leads became a standard CRM object with better workflow and reporting support in late 2025 (Consultant view, SmartBug, https://www.youtube.com/watch?v=23lnLN2kdgU at 1:43 and 4:28). Official: "not all contacts are leads, not all leads are contacts" (HubSpot Academy, Alex, https://www.youtube.com/watch?v=Wrofb4JOIiY at 0:53).
4. **Keep the default lead stages and add only what you need between them.** New, Attempting, Connected, Qualified and Disqualified are fixed defaults, and custom stages can be added (Consultant view, Blend B2B, https://www.youtube.com/watch?v=CNKeHTe1lYk at 3:28). Qualifying a lead from its stage is how a setter hands off to a deal (HubSpot Academy, https://www.youtube.com/watch?v=Wrofb4JOIiY at 7:20 to 7:40).
5. **Require a disqualification reason.** Make "Disqualification reason" a required dropdown when a lead moves to Disqualified (conditional stage property). Why: "why we lose leads" is the report every sales manager asks for and the one most portals cannot produce.
6. **Automate stage changes, do not ask reps to do them.** Consultant view: lifecycle stages and lead statuses "should be 100% automated", because manual updates add work without adding results (MergeYourData, https://www.youtube.com/watch?v=JfEc7kqVXao at 0:00). Official tools: default stage on creation, set stage when a deal is created or won, set stage when a lead is associated, sync contact stage to its primary company, and lead pipeline automation (HubSpot KB: https://knowledge.hubspot.com/object-settings/manage-how-lifecycle-stages-sync-between-objects; https://knowledge.hubspot.com/object-settings/set-up-lead-pipeline-automation).
7. **Turn sync settings on deliberately.** Lifecycle, lead and deal stages do not sync automatically across the board; "it's up to you to determine what innate automation needs to be turned on" (Consultant view, Kiwi Creative, https://www.youtube.com/watch?v=doIUYCO0xUs at 1:25). Kiwi also finds the small workflow sections inside pipeline settings limited compared with the full workflows tool (same video at 7:11).
8. **Use the default Lifecycle stage property, never a custom copy.** HubSpot documents how to migrate off a custom lifecycle property and delete it (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-customize-lifecycle-stages). Why: attribution, funnel reports and sync settings only read the default property.

## Use cases

**Funding/loans sales team (setters and closers).**
- Lifecycle: Lead (inquiry received), Marketing qualified lead (meets minimums such as time in business and monthly revenue, ideally set by a calculation and workflow), Sales qualified lead (setter confirmed and booked the closer call), Opportunity (deal created, application in progress), Customer (funded), Evangelist (repeat client or referrer). "Other" for lenders, brokers and vendors stored as contacts.
- Lead object: every new application attempt is a lead owned by a setter. Stages: New, Attempting, Connected, Appointment booked (custom), Qualified, Disqualified. Qualified creates the deal for the closer. Disqualification reasons: under minimum revenue, too new, restricted industry, already funded elsewhere, no response, bad timing.
- Renewals: a funded client returning 6 months later gets a new lead (or a renewal deal directly), and lifecycle stays Customer. Reports on "renewal rate" then come from deals, not lifecycle resets.
- Setter credit: store the setter on the lead (owner) and copy it to the deal (a "Lead setter" user property) when the lead is qualified, so commission and setter performance reports work after the closer takes over.

**Solar installer.**
- Lifecycle: Lead (enquiry), Marketing qualified lead (homeowner in service area, bill above threshold), Sales qualified lead (site assessment booked), Opportunity (quote issued, deal open), Customer (contract signed or system installed; pick one and document it), Evangelist (gave a referral or review).
- Lead stages: New, Attempting, Connected, Assessment booked, Qualified, Disqualified (reasons: renter, out of area, roof unsuitable, shading, price shopper).
- Existing customers who want a battery later: new lead or deal on the same contact; lifecycle remains Customer.

## How to do it in HubSpot

**Lifecycle automation settings (UI).** Settings > Data Management > Objects > Contacts > Lifecycle Stage tab. The Pipeline Rules sub-tab has "Set lifecycle stage when a contact or company is created" and related rules; the Automate sub-tab has the Sync lifecycle stages checkbox (contact follows its primary company) and rules such as setting Sales Qualified Lead when a lead is associated (HubSpot KB: https://knowledge.hubspot.com/object-settings/manage-how-lifecycle-stages-sync-between-objects; this article was first published in 2022, but its screenshots and steps match the current settings layout). A deal's pipeline stage can update associated contacts' and companies' lifecycle stages, including on deal created and deal won (same KB).

**Customize stages.** Lifecycle stages can be renamed, reordered and extended (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-customize-lifecycle-stages).

**Lead pipeline and automation.** Settings > Data Management > Objects > Leads > Pipelines to edit stages; lead pipeline automation lets you create a lead when a contact reaches selected lifecycle stages, move leads between stages, or act when a deal hits a stage (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-lead-pipeline-automation). Pipeline rules can require a deal to be created from a lead (Sales Hub Professional or Enterprise) (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules).

**Working leads.** Reps work leads in the sales workspace Leads tab, which by default hides previously qualified and disqualified leads (Consultant view, Blend B2B, https://www.youtube.com/watch?v=CNKeHTe1lYk at 4:05; HubSpot Academy walkthrough, https://www.youtube.com/watch?v=Wrofb4JOIiY at 2:20). See views-and-workspaces.md.

**API route.**
- Lifecycle stage internal name `lifecyclestage`; default values `subscriber`, `lead`, `marketingqualifiedlead`, `salesqualifiedlead`, `opportunity`, `customer`, `evangelist`, `other`. Custom stages use generated IDs: read the property options first.
- Lead status internal name `hs_lead_status` (read its options; accounts customize them).
- Leads are a CRM object (objectTypeId commonly `0-136`; confirm with the schema read). Create leads with an association to an existing contact or company in the same request, then set `hs_pipeline` and `hs_pipeline_stage`.
- Workflows remain the safest place for stage automation logic; use the API for one-off corrections and backfills.

**MCP and Agent CLI.** Use MCP to read a contact's lifecycle history (property history) before changing anything. For backfills (for example, setting Customer on 3,000 funded contacts after a GHL migration), use the Agent CLI with a dry-run file listing record IDs, old value and new value.

## Pitfalls

- **Backward moves fail silently.** Setting an earlier lifecycle stage over a later one may not take unless the value is cleared first. Expect this in imports and workflows, and verify after writing.
- **Company sync surprises.** When Sync lifecycle stages is on, a contact's stage follows its primary company. Lead pipeline automation does not create leads when a contact's lifecycle changes because of company syncing (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-lead-pipeline-automation).
- **Double automation.** A lifecycle setting plus a workflow doing the same thing creates race conditions and confusing history. List all lifecycle writers (settings, workflows, integrations, forms) before adding one.
- **Using deals as leads.** Creating deals for every inquiry inflates pipeline value and breaks win rates (SmartBug's video title says it plainly: "Stop Using Deals Wrong", https://www.youtube.com/watch?v=23lnLN2kdgU).
- **GoHighLevel habits.** GHL "opportunities" often hold both lead and deal stages in one pipeline. Split them on migration: early stages become lead stages, revenue stages become deal stages.
- **Guides from before 2024** describe lead status only and predate the Lead object and lead pipelines.

## Agent notes

- Read the account's lifecycle settings, lead pipeline automation and lifecycle-related workflows before writing any stage value. If automation owns the field, do not write it manually.
- Never move lifecycle backward without an explicit documented rule and human approval. Log the reason.
- When qualifying a lead via API, create the deal, associate it to the contact, company and lead, then set the lead stage to Qualified, in that order; verify each step.
- Lead stage and lifecycle values are enumerations: write internal values, not labels.
- Bulk lifecycle updates are visible in reports immediately and are hard to unwind; export the before-values first.

## Sources

- HubSpot KB, Use lifecycle stages: https://knowledge.hubspot.com/records/use-lifecycle-stages
- HubSpot KB, Automatically set and sync lifecycle stages (2022, layout current): https://knowledge.hubspot.com/object-settings/manage-how-lifecycle-stages-sync-between-objects
- HubSpot KB, Create and customize lifecycle stages: https://knowledge.hubspot.com/object-settings/create-and-customize-lifecycle-stages
- HubSpot KB, Set up lead pipeline automation (2025): https://knowledge.hubspot.com/object-settings/set-up-lead-pipeline-automation
- HubSpot KB, Set up pipeline rules: https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules
- HubSpot Academy (Alex), How to Manage Leads and Personalize Prospecting, 2024-12-06: https://www.youtube.com/watch?v=Wrofb4JOIiY
- Kiwi Creative, Decoding HubSpot's Lifecycle, Lead and Deal Stages, 2025-08-04: https://www.youtube.com/watch?v=doIUYCO0xUs
- Blend B2B, HubSpot Lead Object Explained, 2025-05-29: https://www.youtube.com/watch?v=CNKeHTe1lYk
- SmartBug, Stop Using Deals Wrong: HubSpot's New Leads Object Explained, 2025-11-21: https://www.youtube.com/watch?v=23lnLN2kdgU
- MergeYourData, Lifecycle Stages and Lead Statuses should be 100% automated, 2025-02-14: https://www.youtube.com/watch?v=JfEc7kqVXao
- Digital Reach, Auditing your HubSpot portal, 2026-03-05: https://www.youtube.com/watch?v=Q9k-F_Sxtbo
