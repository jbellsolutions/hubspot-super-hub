---
title: "Agent access and AI data governance: identities, scopes, credits, AI-written data, audit and approval gates"
area: crm-data-admin-reporting
topics:
  - ai-agents
  - mcp
  - connected-apps
  - service-keys
  - credits
  - smart-properties
  - data-entry-instructions
  - enrichment
  - audit-attribution
  - approval-gates
tiers:
  - "Any tier: remote HubSpot MCP server (acts with the connecting user's permissions), connected apps management, AI settings"
  - "Paid tiers: HubSpot credits for AI features; admin credit limits"
  - "Varies by feature: Breeze agents, data agent and smart properties (beta features in 2025 and 2026; check the account)"
  - "Enterprise: audit logs API, property audit log, sandboxes for testing agent-driven changes"
sources:
  - https://knowledge.hubspot.com/account-management/manage-your-ai-settings
  - https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history
  - https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide
  - https://blog.hubspot.com/marketing/ai-agent-integrations
  - https://anotherorangemorning.com/hubspot-updates/audit-log-redesign
  - https://www.youtube.com/watch?v=smUE1r8F_CQ
  - https://www.youtube.com/watch?v=05Omhc1PVkE
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
  - https://www.youtube.com/watch?v=BP6YCHjqonQ
  - https://www.youtube.com/watch?v=-k2_K01R6Zo
  - https://www.youtube.com/watch?v=dcdAAIEDblc
  - https://www.youtube.com/watch?v=2kjlwugSao8
  - https://www.youtube.com/watch?v=1MTQM_Ix9NY
updated: 2026-12-28
---

# Agent access and AI data governance

This topic was added because the research showed a gap the other playbooks only touch: in 2026 a growing share of CRM writes come from AI (HubSpot's own agents, smart properties, enrichment, and outside agents such as Claude Code or Hermes using MCP or the API). HubSpot pitched a "self-updating CRM" at UNBOUND 2026, where "every call, every email, every meeting [is] captured automatically" (HubSpot Spotlight, https://www.youtube.com/watch?v=2kjlwugSao8 at 52:00; SmartBug recap, https://www.youtube.com/watch?v=1MTQM_Ix9NY at 4:00). Data governance now has to cover machine writers as well as people.

## What good looks like

1. **Every agent has its own identity.** Use a dedicated HubSpot user for MCP connections (MCP acts as the connecting user), and one Service Key or project-based app per integration for REST work. The Claude connector "can only see the permissions you have", and its actions are "traceable in our audit logs, attributable to the user and the connectors" (Admin HUG, https://www.youtube.com/watch?v=smUE1r8F_CQ at 12:01 to 13:00). Why: with a shared identity, the redesigned audit log's person-versus-agent attribution tells you nothing.
2. **Least privilege, reviewed.** Super Admins control which connected apps may access HubSpot and manage per-scope access toggles in Settings > Integrations > Connected apps > Manage access (same video at 18:00 to 19:00). Grant read scopes broadly and write scopes only for the objects the agent's job needs. Never connect an agent as a Super Admin.
3. **Pick the right channel for the job.** Verified 2026 stack: remote MCP server at https://mcp.hubspot.com (OAuth 2.1 with PKCE, GA since 13 April 2026, with writes) for interactive reads and small writes; Service Keys (beta, Projects 2026.09, REST only, no webhooks) or project-based apps for scheduled single-account jobs; the HubSpot Agent CLI (beta, `hubspot`) with dry-run and confirm for bulk work. New legacy private apps cannot be created since 26 October 2026.
4. **Write instructions where AI reads them.** Fill each property's Data entry instructions; reps can view them and HubSpot's agents use them "when making updates" (HubSpot properties team, https://www.youtube.com/watch?v=05Omhc1PVkE at 17:48). Outside agents should read the same field before writing.
5. **Decide automated versus approved AI updates per property.** Smart data capture can update records automatically ("it won't ask permission") or with approval, and it carries a credit charge (same video at 14:22). Default to approval for revenue, lifecycle and owner fields.
6. **Protect verified data from enrichment.** In Settings > Data Management > Data enrichment > Mapping, choose per property whether enrichment fills empty values only, fills and overwrites, or never fills (Kyle Jepson, HubSpot Academy, https://www.youtube.com/watch?v=BP6YCHjqonQ at 3:04 to 3:40).
7. **Set a credit limit before switching AI on at scale.** Admins can set a credit limit at which all credit-consuming tools pause, and pay as you go replaced automatic upgrades (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 3:00). Smart properties, data agent runs, agent builder agents and smart data capture all draw on credits.
8. **Treat beta AI as beta.** The Breeze data agent sits under Data management, needs AI settings and user-level access turned on, and is in beta: "definitely be doing a lot of testing and scoping for any inaccuracies" (Consultant view, Neighbourhood, https://www.youtube.com/watch?v=-k2_K01R6Zo at 0:04 to 0:50). Account AI settings are managed by admins (HubSpot KB: https://knowledge.hubspot.com/account-management/manage-your-ai-settings).
9. **Make every agent action auditable.** HubSpot's own guidance lists what an AI audit record should capture: actor (agent name and version), authority (scopes, delegation), object, changed fields, before and after values, trigger (instruction or prompt), approval, review location and whether a human checked it (HubSpot blog, 2026-12-14: https://blog.hubspot.com/marketing/ai-agent-integrations). The redesigned audit log labels whether a person or an agent made a change, with an Actor filter covering people, agents and integrations (Another Orange Morning: https://anotherorangemorning.com/hubspot-updates/audit-log-redesign). Read-only audit log tools are available through MCP (Value-First, https://www.youtube.com/watch?v=dcdAAIEDblc at 0:42 to 0:53).
10. **Human gates on irreversible actions.** Deletes, merges, bulk stage moves, lifecycle resets, property or object deletion, permission and seat changes, account cleanup automation and sandbox deploys always need a named human's approval.

## Use cases

**Funding/loans.** An agent triages new applications overnight: reads new leads via MCP, scores them against written MQL criteria, sets lead stage and a "Triage notes" property, and creates setter tasks. It may not move deals, change owners or touch lender associations. Every run writes a batch tag and a summary note; the sales manager reviews the "Agent changes today" saved view each morning.

**Solar installer.** An agent keeps Site records complete: fills empty Roof type and Distributor from assessment notes (approval mode), never overwrites values set by operations, and flags installs stuck in "Grid approval pending" for more than 20 days. Enrichment for homeowner contacts stays on "fill empty only".

## How to do it in HubSpot

- **Connected apps:** Settings > Integrations > Connected apps > app > Manage access (https://www.youtube.com/watch?v=smUE1r8F_CQ at 18:00).
- **AI settings:** the account's AI settings page in Settings (Super Admin), then per-user access where a tool needs it (HubSpot KB: https://knowledge.hubspot.com/account-management/manage-your-ai-settings; https://www.youtube.com/watch?v=-k2_K01R6Zo at 0:04).
- **Credit limit:** billing and credits settings (Super Admin); set the monthly cap and alerts.
- **Data entry instructions:** Settings > Properties > property > Data entry instructions field (https://www.youtube.com/watch?v=05Omhc1PVkE at 17:48).
- **Audit:** audit log CRM data changes tab filtered by the agent actor; API `GET /account-info/2026-09/activity/audit-logs` on Enterprise (HubSpot developer docs: https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide).

## Pitfalls

- **Shared human logins for agents.** Breaks attribution and makes revocation impossible without locking out a person.
- **Write scopes "just in case".** An agent with delete scope will eventually delete something.
- **Credit surprises.** Smart properties across every contact, or an agent loop, can drain credits in a day.
- **Overwriting human-verified data** with enrichment or AI guesses, which destroys trust in the CRM faster than missing data.
- **Assuming the audit log shows everything.** The KB says changes not made by a user, such as form submissions, do not appear (https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history); use property history too.

## Agent notes

- At session start, record: account ID, tier and hubs, your identity and scopes, credit status, and the client's approval rules.
- Read before write: schema, property instructions, current values and property history.
- Respect rate limits: 100 or 190 requests per 10 seconds per app or service key, daily 250k, 625k or 1M per account, CRM search 5 requests per second per account. Back off on HTTP 429.
- Use date-versioned endpoints (`/2026-09/`) for new code; legacy v4 paths (for example `/crm/v4/` associations) become unsupported on 30 Mar 2027 and v1 to v3 paths in Sept 2027. Unsupported means no fixes, security updates or stability guarantees, and apps lose certification (HubSpot developer changelog, 21 May 2026 and 15 Sep 2026).
- Stamp bulk changes with a batch tag, keep a before-values export, and report what changed in plain language with record counts.
- If a request needs a permission you do not have, stop and tell the human; never look for another credential.

## Sources

- HubSpot KB, Manage your AI settings: https://knowledge.hubspot.com/account-management/manage-your-ai-settings
- HubSpot KB, Audit log: https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history
- HubSpot developer docs, Audit logs API: https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide
- HubSpot blog, AI agent integrations: how to connect, sync, and monitor (2026-12-14): https://blog.hubspot.com/marketing/ai-agent-integrations
- Another Orange Morning, Audit Log Redesign: https://anotherorangemorning.com/hubspot-updates/audit-log-redesign
- HubSpot Admin HUG, HubSpot Connector for Claude, 2026-10-26: https://www.youtube.com/watch?v=smUE1r8F_CQ
- HubSpot properties team, Admin HUG, 2026-10-19: https://www.youtube.com/watch?v=05Omhc1PVkE
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- Kyle Jepson (HubSpot Academy), Data Enrichment and Buyer Intent, 2026-03-03: https://www.youtube.com/watch?v=BP6YCHjqonQ
- Neighbourhood, Breeze Data Agent, 2025-11-18: https://www.youtube.com/watch?v=-k2_K01R6Zo
- Value-First, Audit logs in any MCP-connected AI tool, 2026-12-10: https://www.youtube.com/watch?v=dcdAAIEDblc
- HubSpot Spotlight Live from UNBOUND 2026: https://www.youtube.com/watch?v=2kjlwugSao8
- SmartBug, UNBOUND 2026 AI Updates, 2026-09-24: https://www.youtube.com/watch?v=1MTQM_Ix9NY
