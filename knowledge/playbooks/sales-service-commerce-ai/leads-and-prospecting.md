---
title: "Leads and prospecting"
area: sales-service-commerce-ai
topics:
  - lead object and lead pipeline
  - lifecycle stage vs lead stage vs lead status
  - Sales Workspace leads tab
  - lead rotation and round robin
  - speed to lead and lead SLAs
  - setter-to-closer handoff
  - Prospecting Agent and Inbound Agent
  - bought leads and consent
tiers:
  - "Lead object: Sales Hub Professional or Enterprise (HubSpot KB); leads must have an owner to show in Sales Workspace"
  - "Sales Workspace: Sales Hub Professional or Enterprise seat (HubSpot Hacks, 2026)"
  - "Owner rotation in workflows: Professional or Enterprise workflows; Starter has simpler automation"
  - "Round robin scheduling pages: Sales Hub or Service Hub Starter and up, users need a Sales or Service seat"
  - "Prospecting Agent: Starter and up per HubSpot pricing page and Academy (June 2026); 100 credits per recommended lead"
  - "Inbound Agent: beta (Dec 2026), credits charged only for qualified or partially qualified conversations"
sources:
  - https://knowledge.hubspot.com/records/understand-objects
  - https://knowledge.hubspot.com/records/manage-leads
  - https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows
  - https://developers.hubspot.com/docs/api-reference/latest/crm/objects/leads/guide
  - https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent
  - https://www.hubspot.com/pricing/sales
  - https://www.hubspot.com/company-news/hubspots-customer-agent-and-prospecting-agent-now-you-pay-when-the-task-is-complete
  - https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email
  - https://www.acma.gov.au/avoid-sending-spam
  - https://www.youtube.com/watch?v=QmdCysmqbfc
  - https://www.youtube.com/watch?v=CNKeHTe1lYk
  - https://www.youtube.com/watch?v=eqjx8pioeVo
  - https://www.youtube.com/watch?v=dRAc_YMGDPw
  - https://www.youtube.com/watch?v=iDGH8l7l82g
  - https://www.youtube.com/watch?v=2KRhZyP--TY
  - https://www.youtube.com/watch?v=sORSi-1UnjQ
  - https://www.youtube.com/watch?v=hskg8VuRrBs
  - https://www.youtube.com/watch?v=9E1VgesaZ4c
  - https://www.youtube.com/watch?v=jBmeqhesI5c
updated: 2026-12-28
---

# Leads and prospecting

Labels: **[Official]** = HubSpot KB, developer docs, pricing or HubSpot-run sessions. **[Consultant]** = partner or creator opinion. Results quoted by agencies or HubSpot are their claims.

## What good looks like

1. **Use the lead object as the qualification layer, one lead per pursuit.** [Official] Leads store the progress of a contact or company through sales qualification and end either qualified or closed; they need Sales Hub Professional or Enterprise (HubSpot KB: https://knowledge.hubspot.com/records/understand-objects). [Consultant] A contact can carry several historical leads (disqualified for timing, later for budget), so each attempt keeps its own history and re-engagement does not overwrite earlier timestamps (Blend, https://www.youtube.com/watch?v=CNKeHTe1lYk at 01:00; Nuwar Logic at HubSpot Live, https://www.youtube.com/watch?v=QmdCysmqbfc at 05:00). Why: deals stay clean and you can measure every pursuit.

2. **Keep three fields with three jobs.** [Consultant] Lifecycle stage says what the account is to you, lead stage says where this pursuit is, lead status is an automated roll-up for lists and suppression (Nuwar Logic, https://www.youtube.com/watch?v=QmdCysmqbfc at 06:00). Why: using lifecycle stage as the work queue breaks as soon as a customer is re-prospected (same video at 04:00).

3. **Create a lead at a clear trigger, stamp the source, alert the owner.** [Consultant] Triggers such as a score threshold, a hand-raiser form or a reply to outreach; stamp latest source and context on the lead at creation for attribution (Nuwar Logic, same video at 09:00 and 11:00). [Official] A lead needs an assigned owner to appear in Sales Workspace; unowned leads only show on the leads index and the associated record (HubSpot KB: https://knowledge.hubspot.com/records/manage-leads). Why: an unowned lead is an invisible lead.

4. **Route instantly with rules, never by hand.** [Consultant] Rotate only records without an owner so contacts keep the same rep, exclude contacts that already have an open deal, branch by region and company size, and always add a fallback alert when no owner was set (Hubjoy, https://www.youtube.com/watch?v=iDGH8l7l82g at 00:30 to 05:30). [Official] Workflows can assign and rotate record owners (HubSpot KB: https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows). Why: routing errors create duplicate calls and angry prospects.

5. **Set a speed-to-lead SLA and enforce it with an escalation.** [Consultant] Tag leads that pass the SLA as "out of SLA"; the tag triggers a workflow that alerts, then escalates and reroutes after a delay (Nuwar Logic, https://www.youtube.com/watch?v=QmdCysmqbfc at 14:00). Send an instant confirmation and owner alert on demo or quote requests so after-hours leads are not left hanging (Hubjoy, https://www.youtube.com/watch?v=iDGH8l7l82g at 07:00). Agency-reported result: speed to lead went from 4 days to under 2 hours and lead-to-opportunity from 12% to 22% after this system (Nuwar Logic, same session). Why: response time is the cheapest conversion lever you control.

6. **Let activity move early stages, keep the decisions human.** [Consultant] Default stages are New, Attempting, Connected, Qualified and Disqualified; leads move to Attempting when an email, call or task is logged and to Connected on a tracked reply or booked meeting (Blend, https://www.youtube.com/watch?v=CNKeHTe1lYk at 03:00 and 07:00; HubSpot Hacks, https://www.youtube.com/watch?v=dRAc_YMGDPw at 06:00). Custom stages can be added in the middle. Require a disqualification reason (dropdown plus free text) and turn on "create deal when qualified" so Qualified always means a real deal (Blend, same video at 05:00 and 06:00).

7. **Make the setter-to-closer handoff a single event.** Qualification creates the deal (rule 6), the closer becomes deal owner, the setter stays credited on a property, and the setter books the closer's time on a round robin scheduling page (see meetings-and-calling.md). [Official] Round robin pages show the individual availability of all selected team members (HubSpot KB: https://knowledge.hubspot.com/meetings-tool/create-and-edit-scheduling-pages). Why: one event means one timestamp to measure handoff speed and no lost context.

8. **Run Prospecting Agent in review mode first.** [Official] The agent ranks monitored companies by signals (funding, hiring, launches, tech adoption, engagement), recommends contacts with a reason, drafts researched outreach, and runs "plays" with audience, selling context, outreach, guardrails and automation settings; start every play in review mode and only move low-priority segments to autonomous sending; outreach stops when a prospect replies, engages or books (HubSpot Academy, https://www.youtube.com/watch?v=2KRhZyP--TY at 01:30 to 04:30). [Official] Since 14 Apr 2026 it costs 100 credits per lead recommended for outreach (HubSpot company news and pricing page). [Consultant] HubSpot's own customer panel advised SDRs to review every email at first and to expect early targeting mistakes (HubSpot, https://www.youtube.com/watch?v=9E1VgesaZ4c at 1:22:00).

9. **Use Inbound Agent for website visitors, Customer Agent for customers.** [Official] Inbound Agent (beta) qualifies visitors against your criteria and books meetings; it consumes credits only for qualified or partially qualified conversations (HubSpot KB: https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent). [Consultant] Define up to 10 qualification branches ("sales opportunities"), add a booking link for qualified visitors, add a rule for spam and non-sales messages, and make it obvious the visitor is talking to an AI (Blend, https://www.youtube.com/watch?v=sORSi-1UnjQ at 05:00 to 17:30). See breeze-ai.md for credit details.

10. **Treat bought leads as cold and prove consent before email.** [Official] HubSpot does not allow purchased, rented or third-party lists in its marketing email tool (HubSpot KB: https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email). [Official, regulator] In Australia you need consent before sending commercial email or SMS, you cannot send an electronic message to ask for consent, and you must keep a record of who consented, when and how (ACMA: https://www.acma.gov.au/avoid-sending-spam). Why: one bad list can blocklist the domain your reps' one-to-one email also uses.

## Use cases

**Funding and loans, setters and closers (moving from GoHighLevel).**
- Inbound applications and ad leads create a contact plus a lead with source stamped. A workflow rotates unowned leads across on-shift setters, skips contacts with an open funding deal, and alerts a manager if no owner is set within 2 minutes.
- Lead stages: New, Attempting, Connected, custom "Documents requested", then Qualified or Disqualified. Disqualification reasons: revenue below minimum, time in business too short, credit profile, industry not funded, no response, not interested.
- Speed-to-lead SLA: 5 minutes in business hours. Out-of-SLA tag escalates to the setter manager, then reroutes.
- Qualified creates a deal in the Funding pipeline; the setter books a closer on a round robin "Funding strategy call" page; a "Setter" property keeps commission credit.
- Migration note: GoHighLevel tends to store setter work in an opportunity pipeline. Move pre-qualification stages to HubSpot lead stages, and check that the account has Sales Hub Professional seats, because the lead object and Sales Workspace require them.

**Solar installer in Australia with bought leads.**
- Leads bought from lead vendors are often sold to several installers, so the first call wins. Import or integrate each purchase as contact plus lead with "Lead vendor", "Lead cost" and "Consent source" properties, dedupe on email and phone first.
- A workflow rotates by postcode region to the rep who covers it, creates a high-priority call task in a "New bought leads" queue, and alerts the rep. Attempt cadence: call within 5 minutes, then a call-first sequence (see sequences-and-sales-email.md) only if the vendor's consent covers the installer.
- After six attempts over ten days with no contact, disqualify with reason "No contact" and suppress.
- Tier reality (an account on CRM plus Marketing Hub only): Marketing Hub Professional workflows can rotate owners, but the lead object, Sales Workspace and sequences need Sales Hub Professional seats. Without them, use an early "New lead" deal stage excluded from forecasts (On The Fuze workaround, https://www.youtube.com/watch?v=eqjx8pioeVo at 03:00).

## How to do it in HubSpot

**Turn on and configure leads.**
1. Data management > Data model > Edit data model, activate Leads if it is not active (HubSpot Excellence, https://www.youtube.com/watch?v=jBmeqhesI5c at 03:00).
2. In the lead pipeline settings, add custom stages between Connected and Qualified, set required disqualification reasons, and turn on deal creation when a lead is qualified (Blend, https://www.youtube.com/watch?v=CNKeHTe1lYk at 03:00 to 06:00).
3. Reps work leads in Sales > Sales Workspace > Leads tab (HubSpot Hacks, https://www.youtube.com/watch?v=dRAc_YMGDPw at 06:00).

**Rotation workflow.** Agents > Agent Hub > Workflows tab (the current KB path, updated 2026-08-14; older accounts and videos show Automation > Workflows) > create a contact- or lead-based workflow; enrollment on lead creation where owner is unknown; branch for "associated open deals is greater than or equal to 1" (unenroll), branch by region and size, "Rotate record to owner" action per branch, fallback branch that notifies a manager (Hubjoy, https://www.youtube.com/watch?v=iDGH8l7l82g at 00:30 to 05:30). [Official] For lead, deal and ticket records the action also offers load balanced, round robin and random distribution; if no eligible user exists, no owner is assigned; and adding or removing owners after the workflow is on resets the assignment counts (HubSpot KB: https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows).

**SLA escalation.** Workflow on leads in New stage with no activity after the SLA window: set an "out of SLA" tag, notify the owner, wait, then notify the manager and rotate again (Nuwar Logic, https://www.youtube.com/watch?v=QmdCysmqbfc at 14:00).

**Prospecting Agent.** Lives in Sales Workspace (HubSpot Academy, https://www.youtube.com/watch?v=2KRhZyP--TY at 06:00). Build a play: audience, selling context (read from your website, edit it), outreach mode (adaptive or sequence), guardrails (sender, tone, language, call to action), automation level (review first).

**Inbound Agent.** Sales > Inbound Agent; enroll in the beta if prompted; set up with Breeze, define sales opportunities, booking links, properties to set, personal-email policy and page targeting (Blend, https://www.youtube.com/watch?v=sORSi-1UnjQ at 05:30 to 20:00).

**API route.** Create leads with `POST /crm/objects/2026-09/leads`: the lead must have `hs_lead_name`, must be associated with an existing contact in the same request, and should be owned by a user with a seat because leads are worked in the workspace (HubSpot developer docs: https://developers.hubspot.com/docs/api-reference/latest/crm/objects/leads/guide). Batch create is `POST /crm/objects/2026-09/leads/batch/create`. Owner rotation itself is a workflow; an external router can also set `hubspot_owner_id` directly.

**MCP.** The remote MCP server writes CRM records, so an agent can create contacts and leads, set owners and log activities. Agent configuration (Prospecting Agent plays, Inbound Agent) is UI only as far as public docs show.

## Pitfalls

- Leads with no owner never appear in Sales Workspace (HubSpot KB).
- Rotating contacts that already have an owner or an open deal, which gives one prospect two reps (Hubjoy).
- Creating a deal when the lead is created, which defeats the lead object.
- Measuring speed to lead in calendar time while reps only work business hours; report both.
- Using lifecycle stage or lead status as the working queue (Nuwar Logic).
- Turning Prospecting Agent to autonomous before the selling context and guardrails are right; early targeting mistakes are expected (HubSpot customer panel).
- Emailing bought leads through marketing email, which HubSpot prohibits, or through sequences without consent that covers your business.
- Older content: guides that use the contact "Lead status" property as the pipeline predate the lead object (Blend, same video at 08:00).

## Agent notes

- **Check first:** is the leads object active, which pipeline and stage IDs exist, which users have Sales seats, and whether active workflows fire on lead creation (they may notify reps or rotate owners).
- **Externally visible actions:** Prospecting Agent outreach, Inbound Agent publishing, and any sequence enrollment send messages to real people. An agent may draft and stage, but a human approves the send or the switch to autonomous mode.
- **Consent gate for bought leads:** before any email, confirm a consent source property is filled and that the vendor's consent names or covers the business; otherwise create call tasks only.
- **Bulk creation:** creating hundreds of leads fires routing and notifications. Run a small batch, check owners and notifications, then continue. Dedupe on email and phone before creating.
- **UI vs API:** lead records and owners via API or MCP; pipeline stage design, "create deal when qualified" and agent setup via the UI.
- **Rate limits:** CRM search is 5 requests per second per account; use batch endpoints for creates and updates.

## Sources

- HubSpot KB, How to use objects for business processes (leads tier): https://knowledge.hubspot.com/records/understand-objects
- HubSpot KB, Manage leads (owner required for Sales Workspace): https://knowledge.hubspot.com/records/manage-leads
- HubSpot KB, Assign and rotate record owners using workflows: https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows
- HubSpot KB, Create scheduling pages (round robin): https://knowledge.hubspot.com/meetings-tool/create-and-edit-scheduling-pages
- HubSpot developer docs, Leads API (2026-09): https://developers.hubspot.com/docs/api-reference/latest/crm/objects/leads/guide
- HubSpot KB, Create and set up inbound agent (2026-12-01): https://knowledge.hubspot.com/ai/create-and-set-up-inbound-agent
- HubSpot pricing, Sales Hub (agent credit rates and tiers): https://www.hubspot.com/pricing/sales
- HubSpot company news, outcome-based pricing for Customer Agent and Prospecting Agent (2026-04-13): https://www.hubspot.com/company-news/hubspots-customer-agent-and-prospecting-agent-now-you-pay-when-the-task-is-complete
- HubSpot KB, Understand opt-in consent for email: https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email
- ACMA, Avoid sending spam: https://www.acma.gov.au/avoid-sending-spam
- HubSpot Live, Lead Management Mastery, UNBOUND 2026 (2026-10-22): https://www.youtube.com/watch?v=QmdCysmqbfc
- Blend B2B, HubSpot Lead Object Explained (2025-05-29): https://www.youtube.com/watch?v=CNKeHTe1lYk
- On The Fuze, How to Create a Sales Pipeline (2026-04-14): https://www.youtube.com/watch?v=eqjx8pioeVo
- HubSpot Hacks, A Day in the Life: Sales Workspace (2026-05-04): https://www.youtube.com/watch?v=dRAc_YMGDPw
- Hubjoy, 10 HubSpot Workflows Every Sales Team Needs (2026-11-23): https://www.youtube.com/watch?v=iDGH8l7l82g
- HubSpot Academy, Prospecting Agent (2026-06-22): https://www.youtube.com/watch?v=2KRhZyP--TY
- Blend B2B, HubSpot's NEW Inbound Agent (2026-12-01): https://www.youtube.com/watch?v=sORSi-1UnjQ
- HubSpot, What's New in Sales Hub, UNBOUND 2026: https://www.youtube.com/watch?v=hskg8VuRrBs
- HubSpot, Spotlight keynote, UNBOUND 2026: https://www.youtube.com/watch?v=9E1VgesaZ4c
- HubSpot Excellence, Leads Object Setup (2026-04-07): https://www.youtube.com/watch?v=jBmeqhesI5c
