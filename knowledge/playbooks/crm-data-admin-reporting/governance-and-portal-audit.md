---
title: "Governance and portal audit: field governance, sandboxes, audit logs, change control, the consultant audit checklist"
area: crm-data-admin-reporting
topics:
  - governance
  - portal-audit
  - audit-logs
  - sandboxes
  - change-management
  - account-cleanup
  - credits
  - connected-apps
tiers:
  - "Any tier: data model Limits and Analysis tabs, property history, connected apps review"
  - "All hubs and tiers (public beta, Nov 2026): redesigned audit log with Security activity and CRM data changes tabs"
  - "Super Admin permission: audit logs view and export"
  - "Enterprise: standard sandboxes with deploy to production, account cleanup automation, property audit log, audit logs API"
sources:
  - https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history
  - https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide
  - https://knowledge.hubspot.com/account-management/deploy-sandbox-changes-to-production
  - https://knowledge.hubspot.com/account-management/remove-unused-assets-from-your-account-with-account-cleanup
  - https://knowledge.hubspot.com/properties/create-and-edit-properties
  - https://knowledge.hubspot.com/data-management/use-the-data-model-builder
  - https://anotherorangemorning.com/hubspot-updates/audit-log-redesign
  - https://www.bbdboom.com/blog/hubspot-product-update-november-2026
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
  - https://www.youtube.com/watch?v=Q9k-F_Sxtbo
  - https://www.youtube.com/watch?v=jjbylNd_ePk
  - https://www.youtube.com/watch?v=pozBsQ9az3M
  - https://www.youtube.com/watch?v=qSfJ4ukGG2I
  - https://www.youtube.com/watch?v=dcdAAIEDblc
  - https://www.youtube.com/watch?v=pjglkWrzT14
  - https://www.youtube.com/watch?v=8CUPXe-q7G4
updated: 2026-12-28
---

# Governance and portal audit

Governance is how a portal stays clean after the cleanup: who may change what, how changes are tested, how you find out who changed something, and how often someone looks. The audit is the periodic health check, and its checklist is at the end of this file.

## What good looks like

1. **Understand the business before touching the portal.** Digital Reach's audit method: step one is a workshop on the business, the revenue motion, how teams are set up and where revenue comes from; step two is the CRM foundation (core objects, definitions, identifiers); only then audit the portal. They warn against the "immediate urge" to start fixing duplicates and associations on sight (Consultant view, Digital Reach RevOps Loop, https://www.youtube.com/watch?v=Q9k-F_Sxtbo at 1:18 to 2:43).
2. **Name owners for every field group, pipeline, workflow and dashboard.** A property without an owner becomes nobody's problem. Record owner and purpose in the description field (see properties-and-naming.md).
3. **Change in a sandbox, deploy, then document.** New standard sandboxes copy your production setup and supported assets, and can deploy tested changes to production; deploy to production is not supported in legacy sandboxes, and per the KB "as of April 30, 2026, legacy standard sandboxes are no longer supported", with temporarily raised sandbox limits so you can create a new one (HubSpot KB: https://knowledge.hubspot.com/account-management/deploy-sandbox-changes-to-production). Standard sandboxes are an Enterprise feature (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 3:31). Without Enterprise, test in a clone of the asset (cloned workflow turned off, test pipeline, test property group) and document.
4. **Review the audit log on a schedule, not only after incidents.** Super Admins can view, filter and export the centralized audit log (HubSpot KB: https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history). The November 2026 redesign (public beta, all hubs and tiers) splits it into Security activity and CRM data changes tabs, each with its own event filters, and labels whether a person or an agent made each change; a single Actor filter replaces the old Modified by and Source filters, so one search finds the person, agent or integration behind a change (Another Orange Morning: https://anotherorangemorning.com/hubspot-updates/audit-log-redesign; BBD Boom: https://www.bbdboom.com/blog/hubspot-product-update-november-2026; Value-First clip, https://www.youtube.com/watch?v=qSfJ4ukGG2I at 0:03 to 0:25).
5. **Know what the audit log does not show.** The KB states the log records HubSpot-user based actions, and property updates not made by a user, such as a form submission, do not appear (HubSpot KB: https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history). Use record property history for those. The redesign adds agent and integration actors, so check which version the account shows.
6. **Watch the data model Limits and Analysis tabs.** Limits quarterly, Analysis weekly or monthly; spikes in creates, updates, deletes or merges point to a runaway import, integration or workflow (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 5:01 to 6:00).
7. **Protect sensitive fields and audit property changes.** On Enterprise, use Sensitive Data settings and the property audit log (Super Admin to view) (HubSpot KB: https://knowledge.hubspot.com/properties/create-and-edit-properties).
8. **Cap AI spend.** HubSpot credits now support pay as you go, and admins can set a credit limit at which "all tools using credits will be paused" (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 3:00). Set one before switching on agents, smart properties or data agent at scale.
9. **Inventory every integration and key.** Connected apps (including AI connectors), legacy private apps (new ones cannot be created since 26 Oct 2026; existing ones keep working, and legacy apps lose support in Sept 2027), Service Keys and project-based apps. Each gets an owner, scopes, purpose and a migration date where needed.
10. **Clean up continuously, and only what matters.** Account cleanup (Enterprise, Super Admin) can automatically delete eligible unused CRM records, marketing emails, blog posts, pages, segments, reports, workflows and custom objects, running on the first of each month (HubSpot KB: https://knowledge.hubspot.com/account-management/remove-unused-assets-from-your-account-with-account-cleanup), with reversal possible for up to 90 days (Ryan DiPetta, Admin HUG, https://www.youtube.com/watch?v=pozBsQ9az3M at 20:28). Ryan's view: duplicate workflows and lists that nobody can find are a real problem, renaming folders is low ROI (same video at 7:37 and 4:54).

## Use cases

**Funding/loans (post-migration).** Thirty days after moving from GoHighLevel, run the checklist below with emphasis on: duplicate contacts created by setters, GHL legacy fields still being written by an old integration, lifecycle values imported wrong, deals owned by people who left, and who has export permission (customer financial data). Set a monthly audit-log review of CRM data changes filtered by agent actors.

**Solar installer.** Annual audit before renewal: marketing contacts count versus tier, unused segments and emails, install pipeline stale stages, Site records without an owner contact, and whether the AI connector used by the office team has more scopes than it needs. Use a standard sandbox (if Enterprise) before changing the install pipeline that the operations team relies on daily.

## How to do it in HubSpot

**Audit log.** Settings > search "Audit log" (the page has lived under Account Management and Security in different releases); in the redesigned beta, choose the Security activity or CRM data changes tab, filter by Actor, event type and time range, export as needed (HubSpot KB above; Another Orange Morning recap above). Agent changes can be filtered by the agent actor; HubSpot co-founder Dharmesh Shah wrote that agent activity shows "under the agent, just like a human user", with before and after values, and that a previous value can be restored from the audit entry (LinkedIn post, 12 Dec 2026: https://www.linkedin.com/posts/dharmesh_hubspot12daysofheadless-activity-7537551008604999680-_g3e). Verify the restore option in the account before relying on it.

**Audit logs via API and MCP.**
- `GET /account-info/2026-09/activity/audit-logs` returns user actions, including CRM object creation, property value updates and security activity; `GET /account-info/2026-09/activity/security` returns security history such as CRM exports, user changes and integration installs, filterable by `userId`, `fromTimestamp`, `toTimestamp` (HubSpot developer docs: https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide). The audit log API is an Enterprise feature.
- Read-only audit log tools are available through the HubSpot MCP server for any MCP client (Claude, ChatGPT, Gemini, Copilot), filterable by actor, object, action and date range (Value-First, Another Orange Morning, 2026-12-10, https://www.youtube.com/watch?v=dcdAAIEDblc at 0:12 to 0:53). SmartBug calls audit logs "the most important thing" when AI takes actions in the portal (https://www.youtube.com/watch?v=8CUPXe-q7G4 at 19:56).

**Sandboxes.** Settings > search "Sandboxes" > Create a standard sandbox; build and test; Deploy to production for supported assets (HubSpot KB: https://knowledge.hubspot.com/account-management/deploy-sandbox-changes-to-production). Raka's summary of the change: the new sandbox more closely mirrors production, removes the unreliable resync and adds deploy to production; teams using integrations or custom-coded actions need extra checks (Consultant view, Raka, https://www.youtube.com/watch?v=pjglkWrzT14 at 0:08 to 0:25).

**Pipeline and property history.** Pipeline change history: legacy `GET /crm/v3/pipelines/{objectType}/{pipelineId}/audit`. Record property history: request records with `propertiesWithHistory`.

## The portal audit checklist

Sources: Digital Reach audit method (https://www.youtube.com/watch?v=Q9k-F_Sxtbo), MergeYourData 30-day cleanup (https://www.youtube.com/watch?v=jjbylNd_ePk), HubSpot Admin HUG cleanup session (https://www.youtube.com/watch?v=pozBsQ9az3M), Kyle Jepson's admin essentials (https://www.youtube.com/watch?v=-cKqb4CVzyE), plus HubSpot KB pages cited in this folder. Run it read-only first; fixes come after the findings are agreed.

**A. Business context**
- [ ] Revenue motion, teams, handoffs and the five reports leadership actually uses are written down (Digital Reach step one).
- [ ] Definitions exist for lifecycle stages, lead stages, deal stages and key identifiers (Digital Reach step two).

**B. Access and security**
- [ ] Number of Super Admins (target two named humans).
- [ ] Two-factor authentication required; SSO if available.
- [ ] Users with paid seats who have not logged in for 60+ days.
- [ ] Deactivated users still owning open records (MergeYourData finds this "over and over").
- [ ] Who holds export, import, bulk delete and workflow edit permissions.
- [ ] Connected apps, AI connectors and their scopes; legacy private apps with a migration plan before Sept 2027; Service Keys inventory.

**C. Data model**
- [ ] Objects in use, library objects activated, custom objects and their purpose.
- [ ] Association labels in use and records missing key associations (contacts without companies, deals without contacts).
- [ ] Limits tab headroom; Analysis tab spikes in the last 90 days.

**D. Properties**
- [ ] Custom property count per object; properties filled on less than 5 percent of records (MergeYourData threshold); low-use properties in data quality tools.
- [ ] Duplicate-meaning properties (three "Lead source" fields), free text where dropdowns belong, missing descriptions, internal names without convention.
- [ ] Sensitive data stored in plain properties.

**E. Lifecycle and leads**
- [ ] Lifecycle automation settings versus workflows writing the same field.
- [ ] Records whose lifecycle moved backward; records stuck at Lead for years.
- [ ] Lead object in use; disqualification reasons filled.

**F. Pipelines**
- [ ] Stage definitions, probabilities versus actual win rates, pipeline rules and required properties.
- [ ] Deals past close date or stale in stage (time in stage properties); Closed lost reason fill rate.

**G. Data quality**
- [ ] Duplicate contacts and companies; formatting issues; enrichment mapping (fill empty only?).
- [ ] Owner gaps and round-robin rules.

**H. Automation**
- [ ] Workflow count, errors, turned-off workflows, duplicates doing the same job, naming and folders (Ryan DiPetta: duplicate workflows are common).
- [ ] Integrations' sync rules and field mappings; error logs.

**I. Segments, views and reporting**
- [ ] Unused segments and views; suppression segments present.
- [ ] Dashboards with owners; reports nobody opened in 90 days; conflicting definitions of the same KPI.

**J. Governance**
- [ ] Change log maintained; sandbox used for structural changes (Enterprise).
- [ ] Audit log review cadence; credit limit set; account cleanup policy agreed.

Typical outcomes from a consultant cleanup: deduplication, enrichment, a 30 to 50 percent property reduction, standardized formats and naming, and complete association mapping (Consultant view, MergeYourData, https://www.youtube.com/watch?v=jjbylNd_ePk at 9:35).

## Pitfalls

- **Fixing before understanding** (Digital Reach's warning). Deleting a "useless" property that feeds a lender integration is worse than leaving it.
- **Legacy sandbox habits.** Old guides describe resyncing legacy sandboxes; that experience is gone (see the date conflict noted in Agent notes).
- **Audit log scope.** Form-driven and some system changes may not appear; do not conclude "nobody changed it" from an empty audit log.
- **Credits without limits.** Agents, smart properties and data agent runs can burn credits quickly.
- **Cleanup automation deletes.** Account cleanup removes assets automatically each month once turned on; agree criteria with the client in writing.

## Agent notes

- Run audits read-only: export findings to a report and get approval before fixing anything.
- Every agent write should be attributable: act through a dedicated agent identity, and stamp bulk changes with a batch tag property so they can be found in history.
- Before structural changes on Enterprise accounts, use a standard sandbox and deploy; on non-Enterprise accounts, use test assets and a written rollback plan.
- Date conflict to keep in mind: Raka said legacy standard sandboxes retire on 16 March 2026 (https://www.youtube.com/watch?v=pjglkWrzT14 at 0:08), while the HubSpot KB says 30 April 2026. Use the KB date.
- When asked "who changed this?", check in order: record property history (source and actor per change), the CRM data changes tab of the audit log filtered by actor, workflow history, then integration logs.
- Treat deletes, merges, cleanup automation, sandbox deploys and permission changes as human-approved actions only.

## Sources

- HubSpot KB, View and export account activity history (audit log): https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history
- HubSpot developer docs, Audit logs and security activity API (2026-09): https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide
- HubSpot KB, Create a sandbox and deploy changes to production: https://knowledge.hubspot.com/account-management/deploy-sandbox-changes-to-production
- HubSpot KB, Account cleanup: https://knowledge.hubspot.com/account-management/remove-unused-assets-from-your-account-with-account-cleanup
- HubSpot KB, Create and edit properties (property audit, sensitive data): https://knowledge.hubspot.com/properties/create-and-edit-properties
- HubSpot KB, Use the data model builder: https://knowledge.hubspot.com/data-management/use-the-data-model-builder
- Another Orange Morning, Audit Log Redesign (2026-11-13): https://anotherorangemorning.com/hubspot-updates/audit-log-redesign
- BBD Boom, HubSpot Product Update November 2026: https://www.bbdboom.com/blog/hubspot-product-update-november-2026
- Dharmesh Shah (HubSpot co-founder), LinkedIn, 12 Dec 2026: https://www.linkedin.com/posts/dharmesh_hubspot12daysofheadless-activity-7537551008604999680-_g3e
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- Digital Reach RevOps Loop, Ep. 12 Auditing your HubSpot Portal, 2026-03-05: https://www.youtube.com/watch?v=Q9k-F_Sxtbo
- MergeYourData, 30-day cleanup, 2026-02-05: https://www.youtube.com/watch?v=jjbylNd_ePk
- HubSpot Admin HUG, Account Cleanup, 2026-08-20: https://www.youtube.com/watch?v=pozBsQ9az3M
- Value-First, Audit log redesign clip, 2026-12-10: https://www.youtube.com/watch?v=qSfJ4ukGG2I
- Value-First, Audit logs in any MCP-connected AI tool, 2026-12-10: https://www.youtube.com/watch?v=dcdAAIEDblc
- Raka, HubSpot Is Retiring Legacy Sandboxes, 2026-04-13: https://www.youtube.com/watch?v=pjglkWrzT14
- SmartBug, SmartTake December 2026: https://www.youtube.com/watch?v=8CUPXe-q7G4
