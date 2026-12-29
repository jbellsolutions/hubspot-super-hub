# Workflow rules

Sources: `docs/research/workflows-v4.md` (endpoints, flow JSON, action IDs, a worked
speed-to-lead example and a 14-step UI check), the `workflows-design` and
`workflow-recipes` playbooks, and HubSpot's changelog in `hshub docs`.

## 1. Two builders, three APIs

| Where it was built | API | Status |
| - | - | - |
| Legacy workflows tool (Automation > Workflows; the KB now calls these "legacy workflows") | v4 flows: `/automation/v4/flows` (labelled BETA in HubSpot's legacy docs). HubSpot's spec index also lists a copy at `/automation/v4/2027-03-beta/flows` | v4 APIs become unsupported on 30 Mar 2027 |
| Agent Hub builder (Agents > Agent Hub > Workflows tab) | Workflows API `/automation/workflows/2027-03-beta/workflows`: create, validate, publish async, revisions (`hshub ops "workflows" --version beta`) | Public beta announced 8 Dec 2026; legacy workflows appear only after migration |
| Either | Workflow runs `/automation/workflows-runs/2027-03-beta/run...`: start a run, batch enroll, unenroll, run status | HubSpot's announcement says runs work for every workflow (search excerpt; confirm on a test record) |

Custom workflow actions (definitions, functions, callbacks) are `actions-v4@2026-09`. Legacy
contact enrollment by email (`/automation/v2/workflows/{workflowId}/enrollments/contacts/{email}`)
is documented in HubSpot's legacy docs but is not in the spec catalog; it takes the integer
legacy `workflowId`, which `/automation/v4/workflow-id-mappings/batch/read` maps from the v4
`flowId`.

## 2. Tier and seats

Workflows need a Professional or Enterprise hub (the `automation` scope is Pro and
Enterprise only). Automated marketing email in a workflow needs Marketing Hub Professional or
Enterprise; Rotate record to owner assigns only to users with paid Sales or Service Hub
Professional or Enterprise seats; custom code needs Data Hub Professional or Enterprise.
Workflow counts are capped per tier (see the field notes). Confirm before designing.

## 3. Design before building

Write down: the one goal, the trigger (event-based for anything time-critical; filter-based
re-checks periodically and re-fires on updates), enrollment criteria, re-enrollment,
suppression segments (customers, open deals, staff, unsubscribed, hard bounced), goal and
exit, execution windows in the account's time zone, and each action. Confirm every custom
property the design writes exists, by internal name; create it first if not.

## 4. Build procedure (both builders)

1. Build in a sandbox account when the client has one.
2. Create OFF. v4: `isEnabled: false`. HubSpot's own create example sends `true`; never paste
   it as is. Agent Hub: create the draft, `validate`, show the owner the definition and the
   estimated enrollment, then publish async with `enrollExisting: false` unless told
   otherwise and poll the task until `COMPLETE`.
3. Copy actions instead of inventing them: build the action once in the UI, GET the flow,
   reuse `actionTypeId`, `actionTypeVersion` and `fields` exactly. Replace account-specific
   values (list IDs, email IDs, owner IDs, stage IDs, form GUIDs); never carry IDs between
   accounts.
4. Check in the UI with the 14-step list in `docs/research/workflows-v4.md` section 13: right
   object, trigger and form, no "needs attention" badge, each action targets the enrolled
   record, owners and recipients right, delays and branches read correctly.
5. Test on one internal record, read the action log, then turn on with the owner's yes.
6. After turning on, read the first three to five enrollments in the action log and confirm
   tasks and notifications reached the right owner.

## 5. Changing a live workflow

- v4 `PUT` is a full replace. Fields you leave out are removed without an error; sending only
  `actions` wipes the enrollment trigger. Required on a contact-flow PUT: `actions`,
  `blockedDates`, `canEnrollFromSalesforce`, `customProperties`, `isEnabled`, `revisionId`,
  `suppressionListIds`, `timeWindows`, `type`.
- Procedure: GET, save the backup, change only what you mean to, strip `createdAt`,
  `updatedAt` and `dataSources`, PUT with the newest `revisionId`, GET again, diff. After any
  UI edit the `revisionId` changes: GET again before the next PUT. After a create, wait until
  `crmObjectCreationStatus` is `COMPLETE`.
- Turning a v4 flow on or off is the same full PUT with only `isEnabled` changed.
- Prefer turning a workflow off over deleting it: deleted workflows cannot be restored
  through the API.

## 6. Enrollment

Enrolling a record runs every action on it, so treat enrollment as external: `hshub` asks for
the dry-run digest on the runs API. Check suppression and the record's current enrollments
first, enroll one record, read its run status, then the rest in small batches with the
owner's yes on the list.

## 7. Migration to Agent Hub

Convert one at a time (File > Convert to new builder) or in bulk from Agents > Agent Hub >
Needs attention. A converted workflow keeps its ID, run history and reporting, version
history restarts, and reverting loses changes made since conversion. For routing,
lifecycle and deal workflows, clone into the new builder, test the clone, then convert the
original so the ID and history survive (consultant practice, see the field notes). Agent Hub
workflows cannot be scheduled to turn themselves off; legacy workflows can.

## 8. Externally visible and irreversible actions

External: sending email, SMS or WhatsApp, enrolling in sequences, Slack posts, webhooks, and
`enrollExisting: true`. Irreversible or billing: deleting records, setting contacts as
non-marketing (or marketing), unsubscribing, changing lead status in bulk. Each needs the
owner's explicit approval and a one-record test. Native HubSpot SMS works only with US and
Canada numbers, so do not plan SMS steps for Australian clients.

## 9. Troubleshooting

Read the action log and run history (kept 90 days), the enrollment history and "needs
attention" alerts before changing anything. An empty v4 list does not mean a missing scope:
classic workflows from `/automation/v3/workflows` do not appear in it.
