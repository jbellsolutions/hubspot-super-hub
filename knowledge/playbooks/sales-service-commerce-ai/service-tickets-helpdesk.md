---
title: "Service tickets and help desk"
area: sales-service-commerce-ai
topics:
  - ticket pipelines (onboarding and support)
  - help desk workspace, views and spaces
  - channels, routing and ticket status automation
  - SLAs and business hours
  - service reporting
  - hybrid AI and human service (Customer Agent, reply recommendations, CX score)
  - Customer Success Workspace and health scores
tiers:
  - "Help desk: Service Hub Professional or Enterprise; Service seat for advanced features such as custom views, SLAs and reply recommendations (HubSpot KB)"
  - "Help desk spaces: Service seat; up to 100 spaces (HubSpot KB)"
  - "Ticket pipelines: available across tiers; custom pipeline counts by tier (Starter 15, Professional 100, Enterprise 350 custom pipelines across objects)"
  - "Customer Success Workspace: Service Hub Professional or Enterprise (HubSpot Excellence)"
  - "Customer Agent: Professional and up, 50 credits per resolved text conversation (HubSpot pricing and KB)"
sources:
  - https://knowledge.hubspot.com/help-desk/overview-of-the-help-desk-workspace
  - https://knowledge.hubspot.com/help-desk/set-sla-goals-in-help-desk
  - http://knowledge.hubspot.com/help-desk/use-spaces-in-help-desk
  - https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
  - https://developers.hubspot.com/docs/api-reference/latest/crm/objects/tickets/guide
  - https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent
  - https://www.youtube.com/watch?v=5xMj8LKXRt8
  - https://www.youtube.com/watch?v=n29u6--Dffc
  - https://www.youtube.com/watch?v=6jb3zoOZ3ug
  - https://www.youtube.com/watch?v=2KI8ewab4KQ
  - https://www.youtube.com/watch?v=TyBZ2l7UCKM
  - https://www.youtube.com/watch?v=n49-O_e3jj4
  - https://www.youtube.com/watch?v=gmAVoQyPAk0
  - https://www.youtube.com/watch?v=8-ePBepOQsE
updated: 2026-12-28
---

# Service tickets and help desk

Labels: **[Official]** = HubSpot KB, developer docs, pricing or HubSpot-run sessions. **[Consultant]** = partner or creator opinion. Vendor performance numbers are HubSpot's claims.

## What good looks like

1. **Start with clean companies, contacts and associations.** [Consultant] Service Hub works only on top of clean company and contact records; tickets without good associations are hard to report on (The Gist, https://www.youtube.com/watch?v=5xMj8LKXRt8 at 00:00 to 01:30). Why: SLA, CSAT and health scores roll up by company.

2. **Run two pipelines: onboarding (implementation) and support.** [Consultant] These are the most common ticket pipelines; create onboarding tickets automatically from closed-won deals (The Gist, same video at 01:30; The Gist, https://www.youtube.com/watch?v=8-ePBepOQsE at 12:00). Why: onboarding is a project with stages, support is a queue with SLAs; mixing them breaks both reports.

3. **Let channels create tickets, and decide assignment on purpose.** [Consultant] Tickets are created automatically from channels connected in help desk settings (forms, team email, chat), with either auto-assignment or unassigned (Evenbound, https://www.youtube.com/watch?v=6jb3zoOZ3ug at 00:00). Work the Unassigned view first and set the owner inline; split view shows the list, conversation and ticket details together (same video at 01:30 and 03:00).

4. **Automate ticket status from conversation activity.** [Consultant] Turn on ticket status automation so an agent reply moves the ticket to "Waiting on contact" and a customer reply moves it back to "Waiting on us"; closing is still manual unless you automate it (Evenbound, same video at 06:00). Why: statuses that update themselves make the queues truthful.

5. **Set business hours, then SLAs.** [Consultant] Set operating hours first so SLA clocks run only in business hours; use one time-to-first-reply SLA for all tickets (for example due soon at 2 hours, overdue at 4 hours) and tiered time-to-close SLAs by priority; set priority with workflows by inbox, ticket type or category (The Gist, https://www.youtube.com/watch?v=n29u6--Dffc at 04:30 and 06:00). [Official] SLA goals are configured in help desk and need a Service seat (HubSpot KB: https://knowledge.hubspot.com/help-desk/set-sla-goals-in-help-desk and https://knowledge.hubspot.com/help-desk/overview-of-the-help-desk-workspace).

6. **Report on SLA, volume and satisfaction together.** [Consultant] Turn on SLA reporting for the six default reports, then add ticket volume by owner and type and SLA met rate, and tie resolution data back to CSAT and NPS by company (The Gist, same SLA video at 07:30 and 09:00).

7. **Design a hybrid team: AI for routine, humans for judgment.** [Official] HubSpot frames service as Automate (Customer Agent, now with segments, CRM-powered actions and voice in public beta), Assist (AI categorizes, detects language, routes, surfaces KB articles and summarizes the AI conversation before a human picks up, plus reply recommendations), Adapt (a CX score from 0 to 100 on every ticket from the customer's point of view) and Accelerate (growth from service) (HubSpot UNBOUND 2026, https://www.youtube.com/watch?v=2KI8ewab4KQ at 02:00 to 13:00). HubSpot says about 75% of support queries are informational, transactional or basic troubleshooting (same video at 03:00) and recommends service teams start their AI rollout with Customer Agent (HubSpot, https://www.youtube.com/watch?v=gmAVoQyPAk0 at 00:30).

8. **Route by risk.** [Official] Use workflow routing to assign low-risk ticket types to Customer Agent and keep billing and escalations with humans; start with reply recommendations that a human approves (HubSpot Academy, https://www.youtube.com/watch?v=n49-O_e3jj4 at 06:00). Segments can send VIP customers straight to humans (HubSpot, https://www.youtube.com/watch?v=2KI8ewab4KQ at 08:00). Credit note: a workflow assignment to a human does not by itself stop a conversation counting as resolved by the agent (HubSpot KB: https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent). See breeze-ai.md.

9. **Give account owners a health view.** [Consultant] The Customer Success Workspace (Service > Customer success, Service Hub Professional or Enterprise) starts the day from alerts on customers trending down, offers views such as renewing in the next 90 days and at-risk, and builds health scores from engagement, support and custom product-usage data (HubSpot Excellence, https://www.youtube.com/watch?v=TyBZ2l7UCKM at 01:30 to 03:00).

## Use cases

**Funding and loans, post-funding servicing.**
- "Funded client support" pipeline: New, Waiting on us, Waiting on contact, With lender, Closed. Ticket types: statement request, payoff letter, payment issue, renewal question.
- SLA: first reply within 2 business hours; time to close by priority (payment issue high, statement request normal).
- Renewal opportunities: when a funded client becomes eligible for more funding, a workflow creates a deal in a "Renewals" pipeline owned by the original closer, not a ticket.
- Customer Agent can answer "how do I get my payoff letter" from the knowledge base; anything about payment disputes goes to a human.
- Tier reality: help desk SLAs and Customer Agent need Service Hub Professional or higher, with Service seats for the staff who work tickets.

**Solar installer in Australia.**
- "Installation" pipeline created from closed-won deals: Scheduled, Installed, Grid connection submitted, Meter changed and energized, Handover complete. This keeps installs out of the sales pipeline.
- "Warranty and service" pipeline with priority set by ticket category: "No power or safety concern" is urgent and always routed to a human; "Inverter error code", "App not reporting" and "Panel cleaning" are normal.
- SLAs only in business hours for normal tickets; an after-hours notification for urgent safety tickets.
- Customer Agent answers inverter app and error-code questions from KB articles; it must hand off anything mentioning burning smells, sparks or no power.
- Tier reality (an account on HubSpot CRM plus Marketing Hub only): tickets and ticket pipelines exist on every tier, but help desk, SLAs, the Customer Success Workspace and Customer Agent need Service Hub Professional with Service seats for the service team (see Tiers above).

## How to do it in HubSpot

**Ticket pipelines (UI).** Settings > Objects > Tickets > Pipelines: create onboarding and support pipelines, statuses and their open or closed state (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines).

**Help desk (UI).** Service > Help desk for daily work (Evenbound, https://www.youtube.com/watch?v=6jb3zoOZ3ug at 00:00). In help desk settings: connect channels (email, forms, chat, calling), choose assignment, set operating hours, turn on ticket status automation, set SLA goals and turn on SLA reporting (The Gist, https://www.youtube.com/watch?v=n29u6--Dffc at 04:30 to 07:30). Spaces group tickets for a team; up to 100 spaces (HubSpot KB: http://knowledge.hubspot.com/help-desk/use-spaces-in-help-desk).

**Priority and routing workflows.** Ticket-based workflow that sets priority from category or source, and assigns to a team, a person or Customer Agent ("Assign to Customer Agent" for low-risk types) (HubSpot Academy, https://www.youtube.com/watch?v=n49-O_e3jj4 at 06:00).

**Customer Success Workspace.** Service > Customer success: configure health score inputs and alerts (HubSpot Excellence, https://www.youtube.com/watch?v=TyBZ2l7UCKM).

**API route.** Tickets: `POST /crm/objects/2026-09/tickets` to create, `GET /crm/objects/2026-09/tickets/{ticketId}` to read, batch and search endpoints for bulk work (HubSpot developer docs: https://developers.hubspot.com/docs/api-reference/latest/crm/objects/tickets/guide). Set `hs_pipeline` and `hs_pipeline_stage` with internal IDs read from the ticket pipeline first. Help desk settings, SLAs and spaces are UI settings.

**MCP.** The remote MCP server can create and update CRM records such as tickets, but conversations are read-only through MCP, so an agent can read the thread and prepare a reply, while a human (or the UI) sends it.

## Pitfalls

- Tickets with no company or contact association.
- SLA clocks running overnight because business hours were never set.
- Tickets left open because closing was never automated or done.
- Routing to users without a Service seat, who cannot use advanced help desk features.
- An AI agent confidently wrong because two KB articles contradict each other; HubSpot's CX score is meant to catch this (HubSpot, https://www.youtube.com/watch?v=2KI8ewab4KQ at 13:00).
- HubSpot's cautionary example of a car-dealership chatbot that agreed to absurd terms is a reminder to scope what the agent may promise (same video at 04:30).
- Older content: HubSpot's 2022 "Help Desk: Ticketing System and Inbox" video (https://www.youtube.com/watch?v=j2ze8lzeglg) shows the pre-2024 Conversations inbox, not the current help desk workspace.

## Agent notes

- **Externally visible:** replying to customers, closing tickets (which can trigger CES surveys) and changing statuses that send automated emails. Draft replies; a human sends.
- **Bulk ticket changes** (reassigning, closing old tickets, moving pipelines) need a reviewed list and approval, because SLA, survey and notification workflows fire on status changes.
- **Settings** (SLA goals, operating hours, channel connections, assignment rules) affect reporting and customers; change only with explicit instruction, and record before and after values.
- **Verify after writes:** read the ticket back, check associations to contact and company, and confirm the pipeline stage ID is valid for that pipeline.
- **Rate limits:** CRM search 5 requests per second per account; use batch endpoints for bulk updates.

## Sources

- HubSpot KB, Set up help desk (updated 2026-11-12): https://knowledge.hubspot.com/help-desk/overview-of-the-help-desk-workspace
- HubSpot KB, Set SLA goals in help desk: https://knowledge.hubspot.com/help-desk/set-sla-goals-in-help-desk
- HubSpot KB, Use help desk spaces: http://knowledge.hubspot.com/help-desk/use-spaces-in-help-desk
- HubSpot KB, Set up and manage object pipelines: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
- HubSpot developer docs, Tickets API (2026-09): https://developers.hubspot.com/docs/api-reference/latest/crm/objects/tickets/guide
- HubSpot KB, Understand the customer agent: https://knowledge.hubspot.com/customer-agent/understand-the-customer-agent
- The Gist, Service Hub Explained (2026-01-12): https://www.youtube.com/watch?v=5xMj8LKXRt8
- The Gist, SLAs and Customer Service Metrics (2025-11-24): https://www.youtube.com/watch?v=n29u6--Dffc
- Evenbound, Managing Tickets in HubSpot's Help Desk (2025-10-20): https://www.youtube.com/watch?v=6jb3zoOZ3ug
- HubSpot, The Hybrid Service Team, UNBOUND 2026 (2026-10-26): https://www.youtube.com/watch?v=2KI8ewab4KQ
- HubSpot Excellence, Customer Success Workspace Tutorial (2025-10-28): https://www.youtube.com/watch?v=TyBZ2l7UCKM
- HubSpot Academy, Customer Agent: Deploy with confidence (2026-02-23): https://www.youtube.com/watch?v=n49-O_e3jj4
- HubSpot, Delight customers with HubSpot, Fall 2026 Spotlight (2026-09-16): https://www.youtube.com/watch?v=gmAVoQyPAk0
- The Gist, Optimize Your Sales Pipeline Configuration (closed-won handoff): https://www.youtube.com/watch?v=8-ePBepOQsE
