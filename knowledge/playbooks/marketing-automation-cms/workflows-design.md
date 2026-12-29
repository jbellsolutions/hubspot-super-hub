---
title: "Workflows design: legacy workflows tool and the Agent Hub workflow builder"
area: marketing-automation-cms
topics:
  - workflow types and object types
  - enrollment triggers and re-enrollment
  - branches, delays, go-to actions
  - goals, suppression and unenrollment
  - naming, folders, testing
  - troubleshooting with action logs and history
  - Agent Hub workflow builder and migration
  - workflows API (2027-03-beta)
tiers:
  - "Marketing Hub Professional or Enterprise: full workflows plus automated marketing emails"
  - "Sales Hub, Service Hub, Data Hub, Smart CRM or Revenue Hub Professional or Enterprise: full workflows, no automated marketing email unless Marketing Hub Pro+"
  - "Marketing Hub Starter: simple workflows on forms and marketing emails only (one per form, up to 10 actions)"
  - "Sales Hub Starter: up to 50 workflows with restricted triggers and actions (HubSpot pricing and Products and Services Catalog; verify Service Hub Starter in the account)"
  - "Data Hub Professional or Enterprise: custom code action, webhook actions and triggers"
  - "Rotate record to owner: assignees need paid Sales or Service Hub Professional or Enterprise seats; rotating leads or deals needs Sales Hub Pro+, tickets need Service Hub Pro+"
  - "Enterprise: workflow issue and enrollment anomaly notifications"
sources:
  - https://knowledge.hubspot.com/workflows/create-workflows
  - https://knowledge.hubspot.com/workflows/workflows-faq
  - https://knowledge.hubspot.com/workflows/workflows-legacy-frequently-asked-questions
  - https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows
  - https://www.hubspot.com/pricing/suite
  - https://legal.hubspot.com/hubspot-product-and-services-catalog/products
  - https://discoverdigital.com/insights/unbound-2026-hubspot-fall-spotlight
  - https://www.harefull.co.jp/blog/hubspot-workflow-new-builder
  - https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder
  - https://knowledge.hubspot.com/workflows/differences-between-the-agent-hub-workflow-builder-and-the-workflows-tool
  - https://knowledge.hubspot.com/workflows/migrate-workflows-from-the-workflows-tool-to-agent-hub
  - https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools
  - https://knowledge.hubspot.com/workflows/workflows-faq
  - https://knowledge.hubspot.com/forms/form-automations
  - https://knowledge.hubspot.com/workflows/automate-ab-emails-with-workflows
  - https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/guide
  - https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/get-workflows
  - https://developers.hubspot.com/changelog/deprecating-support-for-hubspot-v4-apis
  - https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/workflow-runs/guide
  - https://community.hubspot.com/t/september-2026-product-updates/160603
  - https://community.hubspot.com/t/public-beta-the-new-workflows-api-for-the-new-workflow-builder-in-agent-hub/166900
  - https://www.youtube.com/watch?v=JuE9HWY8gTg
  - https://www.youtube.com/watch?v=TsCX1yuK9I8
  - https://www.youtube.com/watch?v=ODQxoGG3CC4
  - https://www.youtube.com/watch?v=j1kb5hEZen0
  - https://www.youtube.com/watch?v=nc0vUcHg0lA
  - https://www.youtube.com/watch?v=sjAkl8pwLgg
updated: 2026-12-28
---

# Workflows design

As of 28 Dec 2026 HubSpot has two workflow builders side by side:

- **Legacy workflows tool** at Automation > Workflows. Record-centric: a record (contact, company, deal, ticket, custom object...) enrolls and moves through actions. Enrollment, re-enrollment, suppression and unenrollment settings govern the enrolled record only (HubSpot KB: https://knowledge.hubspot.com/workflows/differences-between-the-agent-hub-workflow-builder-and-the-workflows-tool).
- **Agent Hub workflow builder** at Agents > Agent Hub > Create > Workflow. Live since September 2026: partner recaps of UNBOUND 2026 (16 Sept 2026) report Agent Hub and Agent Builder as generally available after a July public beta (Discover Digital, https://discoverdigital.com/insights/unbound-2026-hubspot-fall-spotlight, consultant source). HubSpot's own September 2026 product updates post lists workflows and legacy migration for Professional and Enterprise of Sales, Service, Marketing, Data Hub and Smart CRM; only custom agents, agent plans and the Data Agent Playground reach Starter (HubSpot Community, posted 1 Oct 2026: https://community.hubspot.com/t/september-2026-product-updates/160603). A November 2026 partner review still calls the builder a beta chosen per workflow, so check the label in the account (Harefull, https://www.harefull.co.jp/blog/hubspot-workflow-new-builder, consultant source, in Japanese). Open canvas, drafts that you publish together, triggers that do not need an enrolled record (run on demand, on a schedule, Slack, Google Sheets, webhooks), "Find one record" and "Find one associated record" actions, tokens from several records and external sources, and agent steps (HubSpot KB: https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder).

HubSpot Academy's Kyle Jepson framed the shift at UNBOUND 2026: a workflow does the same steps in the same order every time, an agent figures out the steps as it goes, and admins should stop thinking "a record goes through a workflow" and start thinking "we are building a process" (HubSpot Live, https://www.youtube.com/watch?v=j1kb5hEZen0 at 29:31 to 31:53). A partner recap says the recommendation is to use the new builder for new workflows (Blue Sky Marketing recap of UNBOUND 2026, consultant source).

Most of the rules below apply to both builders. Where behavior differs, it is called out.

## What good looks like

1. **One purpose per workflow.** Official: HubSpot recommends multiple workflows with a dedicated purpose each rather than large workflows with several goals, and a well-built workflow should make its purpose obvious (HubSpot KB: https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools). Why: small workflows are easier to test, debug in action logs and hand to an agent. Split "score and enrich" from "assign owner" from "nurture".
2. **Decide the outcome before you build, and encode it as a goal.** Official: determine purpose and outcomes first; use workflow goals as guiding principles (same KB). In legacy contact workflows, a goal unenrolls a contact once met and reports goal conversion rate (HubSpot, https://www.youtube.com/watch?v=JuE9HWY8gTg at 8:38 and 9:39; HubSpot Academy, https://www.youtube.com/watch?v=sjAkl8pwLgg at 6:10). Why: without a goal, a nurture keeps emailing people who already booked or bought.
3. **Use event triggers for "every time X happens", filter triggers for "is in this state".** Consultant (Matt Stefan, Hubjoy): filter-criteria triggers with re-enrollment are only evaluated periodically, so a deal that flips to Closed Won between checks can be missed; use "property value changed" when it must fire at the moment of change (https://www.youtube.com/watch?v=ODQxoGG3CC4 at 2:49). Why: missed enrollments fail silently for weeks.
4. **Treat re-enrollment as a design decision, not a default.** Official: by default records enroll only the first time they meet the triggers; you choose which triggers may re-enroll (HubSpot KB: https://knowledge.hubspot.com/workflows/create-workflows). Consultant (HubSpot Hacks): cross-object association triggers cannot be used for re-enrollment (https://www.youtube.com/watch?v=TsCX1yuK9I8 at 9:06). Consultant (Hubjoy): when a trigger like "Last contacted is known" fires on every update, stamp a property such as "First contacted" in the workflow and require it to be unknown so the record runs once (https://www.youtube.com/watch?v=ODQxoGG3CC4 at 6:05). Why: accidental re-enrollment sends duplicate emails and duplicate tasks.
5. **Answer "enroll existing records?" deliberately.** Official: on publish you choose to enroll records that already meet criteria or only future ones (legacy "Yes, enroll existing..." vs "No, only enroll..."; Agent Hub "Start runs for eligible records immediately" vs "Only start runs when records become eligible after publishing") (HubSpot KB: https://knowledge.hubspot.com/workflows/create-workflows and https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder). Consultant: choosing "yes" can push hundreds of contacts into email steps at once, whether or not they should get them (HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 24:37). Why: this is the single most common way a workflow sends an unintended blast.
6. **Use suppression segments for "never enroll" and unenrollment for "hand off".** Official/HubSpot channel: a suppression list blocks enrollment even if the record meets criteria; you can also remove records from other workflows when they enroll in this one (HubSpot, https://www.youtube.com/watch?v=JuE9HWY8gTg at 13:06 for suppression and 12:00 for unenrollment). Typical suppressions: customers (for acquisition nurtures), open deals, competitors, staff, unsubscribed from all, hard bounced. Why: suppression is the safety net when triggers are broader than intended.
7. **Time actions for humans.** Official/HubSpot channel: set specific days and times for actions to execute and pause on dates (HubSpot, https://www.youtube.com/watch?v=JuE9HWY8gTg at 8:01 and 11:12; HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 22:45). Why: tasks and SMS at 2 am are ignored, and emails land when the audience is asleep. For an Australian portal check that the account time zone is set to the client's state.
8. **Name and file everything with a convention.** Consultant: always name workflows with a convention and stick to it (HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 2:05 and 2:33); describe exactly what it does, for example "Set lifecycle stage to customer on form submission" (ClearPivot, https://www.youtube.com/watch?v=nc0vUcHg0lA at 0:50). Suggested pattern: `[Object] | [Purpose] | [Trigger] | [Owner/team]`, for example `Contact | Speed-to-lead | Form: Funding application | Sales`. Use folders per team or lifecycle stage. Why: portals with hundreds of unnamed "Unnamed workflow (3)" items are impossible to audit or safely automate.
9. **Build a catch-all error path.** Consultant: use the "none met" branch as an error step named "Error" and create a task or notification for the portal admin (HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 18:27); for custom code actions add a branch on the action's output to catch real errors (Hubjoy, https://www.youtube.com/watch?v=ODQxoGG3CC4 at 19:17). Why: records that fall through branches otherwise disappear without anyone knowing.
10. **Test before you turn on, then watch the first runs.** Official: legacy workflows let you test actions and view a static list of contacts that meet enrollment criteria at review time (Marketing Hub Starter+) (HubSpot KB: https://knowledge.hubspot.com/workflows/create-workflows). HubSpot channel: preview as a specific contact and send yourself the emails (https://www.youtube.com/watch?v=JuE9HWY8gTg at 16:00). In Agent Hub, clone a legacy workflow and test the clone with test records before migrating (HubSpot KB: https://knowledge.hubspot.com/workflows/migrate-workflows-from-the-workflows-tool-to-agent-hub). Why: you find the bad branch on one test record instead of 500 real ones.
11. **Monitor and keep evidence.** Official: in the legacy tool, action log data is kept 90 days and enrollment history 6 months (it powers workflow-based filters), and only 100,000 success logs per day are stored, though error logs keep appearing (HubSpot KB: https://knowledge.hubspot.com/workflows/workflows-legacy-frequently-asked-questions). In the Agent Hub builder, run history is kept 90 days, shows at most 10,000 runs, and drops to basic logs after 100,000 logs a day (HubSpot KB: https://knowledge.hubspot.com/workflows/workflows-faq). Enterprise accounts can get notifications for workflow issues and for daily or weekly enrollment spikes or drops, set manually or by Breeze (HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 23:25). Why: logs expire; export or note evidence when investigating a client issue.
12. **Edit live workflows with care.** Official (Agent Hub): if you delete a delay that records are waiting in, they move to the next action immediately on publish, even if you added a new delay in the same draft; add the new action, publish, then delete the old one and publish again (HubSpot KB: https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder). Why: a "small cleanup" can fire every queued email at once.

## Workflow types, triggers and building blocks

| Building block | Legacy workflows tool | Agent Hub workflow builder |
| --- | --- | --- |
| Object type | Chosen first, cannot be changed later | Triggers and object type can change any time |
| Trigger types | Filter-based, event-based, schedule, webhook received, manual | One trigger per workflow: CRM record triggers, run on demand, run on a schedule, Slack, Google Sheets, webhooks, custom events |
| Record targeting | Enrolled record and associated records | Triggered record, associated record, "Find one record" target, records created earlier in the flow |
| Tokens | Enrolled record only | Several records plus external sources (for example a Google Sheet row) |
| Saving | Each change applied immediately | Draft auto-saves; publish changes together |
| Agents | "Run agent" for installed agents | "Run custom agent", create agents inline |

Sources: HubSpot KB differences table (https://knowledge.hubspot.com/workflows/differences-between-the-agent-hub-workflow-builder-and-the-workflows-tool) and create-workflows (https://knowledge.hubspot.com/workflows/create-workflows).

- **Branches:** if/then branches on properties or events, value-based branches, and random distribution by percentage, which HubSpot suggests for testing automation strategies (HubSpot KB: https://knowledge.hubspot.com/workflows/automate-ab-emails-with-workflows).
- **Delays:** for a set amount of time, until a day of the week, until a time of day (Agent Hub KB), plus legacy date-based delays. Put delays before emails, not after the last one.
- **Go to action:** jump from several branches into one shared tail of steps instead of cloning the same delays and emails into every branch (HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 26:40).
- **AI actions:** summarize record, data agent, customer agent, prospecting agent, and a custom LLM step where you pick a model (Anthropic, Cohere, Gemini, OpenAI, Grok were listed in July 2026); actions with a link icon use HubSpot Credits (HubSpot Hacks, https://www.youtube.com/watch?v=TsCX1yuK9I8 at 11:30).
- **Simple workflows on forms (all tiers):** Free gets one send-email action per form; Marketing Hub Starter gets one simple workflow per form with up to 10 actions; Starter or above without Marketing Hub gets one per form with three actions; Marketing Hub Pro+ gets several per form with unlimited actions (HubSpot KB: https://knowledge.hubspot.com/forms/form-automations).
- **Limits:** for the legacy tool, up to 300 workflows on Marketing, Sales or Service Hub Professional, 1,000 on Enterprise, 400 on Data Hub Professional and 1,100 on Data Hub Enterprise, plus 100 more with the Brands add-on; the highest subscription sets the cap, and simple workflows from the forms, email and ads tools, pipeline automation and sequences do not count. A legacy workflow can hold up to 250 enrollment triggers (HubSpot KB: https://knowledge.hubspot.com/workflows/workflows-legacy-frequently-asked-questions). Sales Hub Starter gets up to 50 workflows with restricted triggers and actions (HubSpot pricing: https://www.hubspot.com/pricing/suite; Products and Services Catalog: https://legal.hubspot.com/hubspot-product-and-services-catalog/products). A third-party summary of the catalog lists Service Hub Starter at 50 as well (HubBridge, Dec 2026, unverified against HubSpot); Marketing Hub Starter has form and email automation but no workflows tool.
- **Rotate record to owner rules:** records go only to active users with paid Sales or Service Hub Professional or Enterprise seats (core and view-only seats are greyed out); for teams, only main team members with those seats are eligible. Leads, deals and tickets get load balanced, round robin or random distribution. Adding or removing owners resets the rotation counts, only one record rotates at a time, and new contacts wait about 10 minutes when contact and company owner sync is on. To rotate leads, turn off "Sync lead owner with contact or company owner" first (HubSpot KB: https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows and https://knowledge.hubspot.com/workflows/workflows-faq).

## Use cases

- **Funding and loans lead nurture:** a "Funding application started" form enrolls the contact. Branch on funding type (working capital, equipment, real estate) and on monthly revenue band. Send one educational email per stage with a delay, create a task for the assigned advisor, and set a goal of "Deal stage is Application submitted to lender" so the nurture stops the moment the file moves. Suppress contacts with an open deal or a "Do not contact" flag. Workflow recipes for the full build are in `workflow-recipes.md`.
- **Solar reactivation:** a scheduled or filter-based contact workflow enrolls past customers whose install date is more than 24 months ago and who have no open deal. Send a "system health check" email, then a battery upgrade offer, then a referral ask, with delays timed for Australian business hours. Goal: meeting booked or deal created. Suppress anyone unsubscribed from the "Customer updates" subscription type.
- **Speed-to-lead routing:** event trigger on form submission, branch by territory, rotate owner, create a call task due now, notify the owner, and branch after 15 minutes on "Last contacted is unknown" to escalate.
- **Data hygiene:** schedule-triggered or filter-triggered workflows that format names, normalize state or country values, and set hard-bounced contacts to non-marketing.

## How to do it in HubSpot

### Legacy workflows tool (UI, current as of Dec 2026)

1. Click **More** if it appears, then **Automation > Workflows**. Click **Create workflow** and choose **From scratch**, **With AI** (Breeze Assistant, best prompted as "When [this happens], then [do this]"), or **From template** (toggle "Compatible with my plan only") (HubSpot KB: https://knowledge.hubspot.com/workflows/create-workflows).
2. Click the trigger box and set filter, event, schedule or webhook triggers. Open the **Settings** tab in the left panel to switch **Re-enroll** on and select which triggers re-enroll, and to set unenrollment criteria.
3. Click **+** to add actions. Use placeholder actions while drafting; they must be completed before turning on.
4. Top left **Settings**: execution timing, notifications, metrics. **Edit > Edit enrollment trigger** for enrollment, unenrollment and re-enrollment.
5. **Review and publish**: check the static list of contacts that meet criteria, choose whether to enroll existing records, review Timing and Notifications and Connections, then **Turn on**.
6. Organize: move workflows into folders from the workflows index; keep a description on every workflow.

### Agent Hub workflow builder

1. **Agents > Agent Hub**, top right **Create > Workflow** (HubSpot KB: https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder).
2. Click **Add trigger**. For CRM record triggers, open the **Rules** tab to set re-enrollment, merged-record and unenrollment rules. Use **Run on demand** or **Run on a schedule** when no record should enroll.
3. Click **+** to add HubSpot, AI or Apps actions, branches and delays. Standalone actions must be connected to the main sequence or they never run. Use the tidy-up canvas icon to straighten the layout.
4. Use **Test** and **Test history** on agent actions where available.
5. **Publish changes** and choose whether eligible records start immediately. To turn off, use the down arrow next to publish and **Unpublish**.

### Migrating legacy workflows

- One at a time: open the legacy workflow, **File > Convert to new builder**, then **Convert now** or **Preview first**. Bulk: **Agents > Agent Hub > Needs attention > Legacy workflows can be migrated**, select and **Convert**, or defer specific ones with a note and a date (HubSpot KB: https://knowledge.hubspot.com/workflows/migrate-workflows-from-the-workflows-tool-to-agent-hub).
- Published workflows keep running; the workflow keeps its ID, run history and reporting, but version history restarts. Reverting restores the legacy version and loses changes made since conversion (same KB).
- Consultant tip: for routing, lifecycle and deal workflows, clone into the new builder, test the clone, then delete the clone and convert the original so the ID and history survive (Ziel Lab guide summarizing the KB, consultant source).

### API, MCP and Agent CLI routes

- **New Workflows API (Agent Hub, public beta announced 8 Dec 2026; a separate API from v4):** `/automation/workflows/2027-03-beta/workflows`. Create (`POST`, needs `name`, `triggerCriteria`, `startActionId`, `actions` as a flat list linked by `nextId`), get, batch read (50), update (`PUT` with the full definition, `archived: true` to delete), revisions, validate (`GET .../{flowId}/validate`), and async publish or unpublish (`POST .../workflows/publish/async` with `enrollExisting`, default `false`, then poll the task status). Scopes: `workflows.read`, `workflows.write`, `workflows.publish`, `workflows.delete`. It applies only to workflows built in or migrated to Agent Hub, is described as replacing the legacy v2, v3 and v4 read and write endpoints, and offers ID mapping from legacy (v3) IDs (HubSpot developer docs, last modified 23 Dec 2026: https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/guide). The HubSpot Community announcement (8 Dec 2026) adds that legacy workflows are not visible through it unless migrated, and that the new runs and reporting endpoints work for every workflow, legacy and new.
- **v4 flows API (legacy workflows tool):** HubSpot's spec index lists v4 flows twice: the legacy path `/automation/v4/flows` (labelled BETA in the legacy docs) and a 2027-03-beta copy at `/automation/v4/2027-03-beta/flows` (https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/get-workflows). Both are v4, and v4 APIs become unsupported on 30 Mar 2027 (HubSpot changelog: https://developers.hubspot.com/changelog/deprecating-support-for-hubspot-v4-apis); HubSpot's migration guide gives Sept 2027 for all semantic-version APIs, so plan for the earlier date. The Agent Hub Workflows API above is a different API, and legacy workflows appear in it only after they are migrated. v4 `PUT` is a full replace: `GET` the flow first and send the whole flow with the newest `revisionId` (strip read-only fields such as `createdAt`, `updatedAt` and `dataSources`). v4 has no validate, publish or revisions endpoints, and a v4 `DELETE` cannot be restored through the API. Raw v4 JSON from the Agent CLI creates legacy-style flows. Keep v4 calls behind a version flag. Detail, field tables and gotchas: `docs/research/workflows-v4.md` in this repo.
- **Runs API:** `GET /automation/workflows-runs/2027-03-beta/run-inputs/{flowId}` then `POST /automation/workflows-runs/2027-03-beta/run` to start a run (https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/workflow-runs/guide).
- **HubSpot connector for Claude:** can review, draft, create, edit and turn on Agent Hub workflows after reconnecting with workflow scopes; it cannot delete workflows, run records manually, review run history or troubleshoot, and not all triggers and actions are supported. HubSpot strongly recommends manual review before turning on (HubSpot KB: https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder).
- **Remote MCP server:** check the live tool list before promising workflow writes through MCP; the verified write scope covers marketing assets, not necessarily workflows.

## Troubleshooting with history

1. Open the workflow and check **Action logs** (filter by record, action and event type) and **Enrollment history**; the errors alert lists failures with the exact reason, for example a WhatsApp message that did not send (HubSpot, https://www.youtube.com/watch?v=JuE9HWY8gTg at 10:30; HubSpot Hacks at 22:33).
2. On the record, check the timeline for workflow events and the property history of the trigger property.
3. Common causes, in order of frequency:
   - Record never enrolled: filter trigger evaluated before the change, re-enrollment off, record in a suppression segment, or "enroll existing" was set to no.
   - Email skipped: contact is non-marketing, unsubscribed from the email's subscription type, hard bounced, or excluded by "Don't send to unengaged contacts".
   - Wrong branch: property empty at branch time (add a delay or a "property is known" check first), or the branch order is wrong.
   - Two workflows fighting over the same property (one sets, another clears). Search workflows by the property in the workflows index before adding a new setter.
4. Fix, then decide whether to re-enroll affected records manually; do not flip "enroll existing" on a live nurture without checking who will get emails.

## Pitfalls

- Turning on with "enroll existing records" and an email as the first action.
- Leaving re-enrollment on "Last contacted is known" or "Lifecycle stage is any of", which re-enrolls on every update.
- Building one giant "master" workflow that nobody can safely edit.
- Using filter triggers for time-critical events (Closed Won, form submitted) when event triggers exist.
- Deleting delays or emails in a live workflow without understanding where waiting records go.
- Assuming Agent Hub workflows and legacy workflows show up in the same API: the new API sees only Agent Hub workflows (legacy ones only after migration), and the v4 flows API serves the legacy tool until v4 goes unsupported on 30 Mar 2027.
- Bulk-enrolling thousands of records at once. Official: large enrollments throttle the workflow and can delay pending actions in other workflows in the same account; split them into batches staggered by 10 minutes (HubSpot KB: https://knowledge.hubspot.com/workflows/workflows-faq).
- Two workflows writing the same property. Official: a later action can overwrite or clear the earlier value; check the record's property history and fix the overwriting workflow (same KB).
- Adding an action to a live workflow and expecting everyone to get it. Official: records already past that point never run the new action (same KB).
- A Create record action whose new record meets the same workflow's trigger. HubSpot skips it to prevent an infinite loop, so the record you expected is never created (same KB).
- Expecting an Agent Hub workflow to switch itself off on a date. Official: only legacy workflows can be scheduled to turn off automatically; the Agent Hub builder cannot as of Dec 2026, so add an end-date branch or unpublish by hand (HubSpot KB: workflows-faq and workflows-legacy-frequently-asked-questions).
- Treating "Run current draft" in the new builder as a dry run. Consultant: it really runs and uses credits, and changes only apply once you publish (Harefull, Nov 2026, consultant source). Use test records.
- Advice from the 2024 HubSpot "COMPLETE Guide" video and older uses the legacy editor UI; menus are similar but there is no Agent Hub, no Rules tab and no draft publishing.

## Agent notes

- **Check tier first.** Read the account's subscriptions before designing: automated marketing emails in workflows need Marketing Hub Professional or Enterprise; Rotate record to owner needs Sales or Service Hub Pro+ and paid seats; custom code needs Data Hub Pro+ (HubSpot KB: https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools).
- **Externally visible actions:** sending emails, SMS or WhatsApp, enrolling in sequences, posting to Slack, and calling webhooks reach real people or systems. Never publish a workflow with these actions, or with `enrollExisting: true`, without the operator's explicit approval and a test on one record.
- **Irreversible actions:** deleting records, setting non-marketing, unsubscribing and archiving workflows. Prefer turning a workflow off over deleting it.
- **API flow for agents:** create as draft, `GET .../validate`, show the operator the definition and the estimated enrollment, then publish async with `enrollExisting: false` unless told otherwise, then poll the task status until `COMPLETE` and confirm `PUBLISHED`.
- **UI vs API:** names, folders, and the review list of who would enroll are easiest to verify in the UI. Use a computer-use screenshot of the review panel as evidence before turning on a workflow that sends email.
- **Before migration:** list legacy workflows by ID, note the ones that have run in the last 90 days, and clone-test high-risk ones (routing, lifecycle, deals) before converting. Remember version history restarts.
- **Rate limits:** batch reads (up to 50 workflows per batch call) and respect 100 or 190 requests per 10 seconds per app.

## Sources

- HubSpot KB: Create legacy workflows, https://knowledge.hubspot.com/workflows/create-workflows
- HubSpot KB: Create workflows in Agent Hub, https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder
- HubSpot KB: Differences between the builders, https://knowledge.hubspot.com/workflows/differences-between-the-agent-hub-workflow-builder-and-the-workflows-tool
- HubSpot KB: Migrate legacy workflows, https://knowledge.hubspot.com/workflows/migrate-workflows-from-the-workflows-tool-to-agent-hub
- HubSpot KB: Optimize processes with workflows, https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools
- HubSpot KB: Workflows FAQ, https://knowledge.hubspot.com/workflows/workflows-faq
- HubSpot KB: Form automations, https://knowledge.hubspot.com/forms/form-automations
- HubSpot developer docs: Workflows API (beta), https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/guide
- HubSpot developer docs: v4 flows list, https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/get-workflows
- HubSpot changelog: Deprecating support for HubSpot v4 APIs (unsupported from 30 Mar 2027), https://developers.hubspot.com/changelog/deprecating-support-for-hubspot-v4-apis
- Repo research note: docs/research/workflows-v4.md (v4 flows endpoints, fields and PUT rules)
- HubSpot developer docs: Workflow runs, https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/workflow-runs/guide
- HubSpot Community: September 2026 product updates, https://community.hubspot.com/t/september-2026-product-updates/160603
- HubSpot Community: New Workflows API public beta (8 Dec 2026), https://community.hubspot.com/t/public-beta-the-new-workflows-api-for-the-new-workflow-builder-in-agent-hub/166900
- HubSpot KB: Workflows FAQ (Agent Hub builder), https://knowledge.hubspot.com/workflows/workflows-faq
- HubSpot KB: Legacy workflows FAQ (limits, data retention, triggers), https://knowledge.hubspot.com/workflows/workflows-legacy-frequently-asked-questions
- HubSpot KB: Assign and rotate record owners using workflows, https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows
- HubSpot pricing (suite comparison), https://www.hubspot.com/pricing/suite
- HubSpot Products and Services Catalog, https://legal.hubspot.com/hubspot-product-and-services-catalog/products
- Consultant: Discover Digital, UNBOUND 2026 recap (17 Sept 2026), https://discoverdigital.com/insights/unbound-2026-hubspot-fall-spotlight
- Consultant: Harefull, new workflow builder review (23 Nov 2026, Japanese), https://www.harefull.co.jp/blog/hubspot-workflow-new-builder
- Video: HubSpot, HubSpot Workflows: The COMPLETE Guide (2024), https://www.youtube.com/watch?v=JuE9HWY8gTg (legacy editor UI)
- Video: HubSpot Hacks, The Complete Guide to Building HubSpot Workflows From Scratch (Jul 2026), https://www.youtube.com/watch?v=TsCX1yuK9I8
- Video: Matt Stefan, Hubjoy, How to Create HubSpot Workflows (Sep 2026), https://www.youtube.com/watch?v=ODQxoGG3CC4
- Video: HubSpot Live, Optimization: Things Every HubSpot Admin Needs to Know, UNBOUND 2026, https://www.youtube.com/watch?v=j1kb5hEZen0
- Video: ClearPivot, How to Automate Lifecycle Stages using HubSpot Workflows, https://www.youtube.com/watch?v=nc0vUcHg0lA
- Video: HubSpot Academy, Lead Nurturing with Marketing Automation, https://www.youtube.com/watch?v=sjAkl8pwLgg
