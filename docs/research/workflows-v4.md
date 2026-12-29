# Workflows v4 (flows) API: endpoints, flow JSON, action IDs, and a speed-to-lead example

Status: research notes, compiled 28 Dec 2026 from HubSpot developer docs, HubSpot changelogs and HubSpot's own `agent-cli-skills` repo. Read only: nothing was created in any HubSpot account, so every JSON body here is unexecuted. Build in a sandbox account, create flows turned OFF, and check them in the UI before turning them on.

Markers used below:

- **Confirmed**: stated in an official HubSpot doc, changelog or HubSpot-owned repo (cited).
- **Unconfirmed**: my inference, or a value that appears only in an example without explanation. Verify before relying on it.
- **Conflict**: two official sources disagree. Both are cited.

## Sources

| Key | Source |
|---|---|
| W1 | v4 workflows guide (legacy, BETA): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/guide |
| W2 | v4 action and enrollment types reference: https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/action-enrollment-reference |
| W3 | Create a workflow (OpenAPI): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/create-workflow |
| W4 | Update a workflow (OpenAPI): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/update-workflow |
| W5 | Delete a workflow (OpenAPI): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/delete-workflow |
| W6 | Retrieve workflows (OpenAPI): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/get-workflows |
| W7 | Retrieve workflow ID mappings (OpenAPI): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/batch/get-workflow-id-mappings |
| W8 | Retrieve workflow email campaigns (OpenAPI): https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/get-email-campaigns |
| W9 | v2 enroll contact: https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/v2/enroll-contact |
| W10 | v2 unenroll contact: https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/v2/unenroll-contact |
| W11 | v2 get current enrollment: https://developers.hubspot.com/docs/api-reference/legacy/automation/workflows/v2/get-current-enrollment |
| W12 | Workflows API 2027-03-beta (Agent Hub): https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/guide |
| W13 | 2027-03-beta overview (search excerpt only): https://developers.hubspot.com/docs/api-reference/2027-03-beta/overview |
| W14 | Changelog, v4 APIs going unsupported (announced 21 May 2026, live 30 Mar 2027): https://developers.hubspot.com/changelog/deprecating-support-for-hubspot-v4-apis |
| W15 | Changelog, legacy APIs and apps going unsupported (15 Sep 2026): https://developers.hubspot.com/changelog/legacy-apis-and-legacy-apps-whats-going-unsupported-and-when |
| W16 | Date-based versioning migration guide: https://developers.hubspot.com/docs/api-reference/legacy/migration-guide |
| W17 | Scopes list: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/scopes |
| W18 | Granular scopes migration: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/migrate-an-app/update-your-app-to-granular-scopes |
| W19 | Agent CLI skill `workflow-automation`: https://github.com/HubSpot/agent-cli-skills/blob/main/workflow-automation/SKILL.md |
| W20 | Agent CLI skill resource `workflow-json-reference.md`: https://github.com/HubSpot/agent-cli-skills/blob/main/workflow-automation/resources/workflow-json-reference.md |
| W21 | HubSpot Community announcement, 8 Dec 2026, "[Public Beta] The new Workflows API for the new workflow builder in Agent Hub" (search excerpt only; page blocked automated reads): https://community.hubspot.com/t/public-beta-the-new-workflows-api-for-the-new-workflow-builder-in-agent-hub/166900 |
| W22 | Knowledge base, migrate workflows from the legacy workflows tool to Agent Hub (search excerpt only): https://knowledge.hubspot.com/workflows/migrate-workflows-from-the-workflows-tool-to-agent-hub |
| W23 | Associations guide (v4 and v1 type ID tables): https://developers.hubspot.com/docs/api-reference/latest/crm/associations/associate-records/guide |
| W24 | Error handling (webhook and workflow retries): https://developers.hubspot.com/docs/api-reference/latest/error-handling |
| W25 | Agent CLI guide: https://developers.hubspot.com/docs/developer-tooling/local-development/agent-cli/guide |
| W26 | Changelog, November 2026 rollup: https://developers.hubspot.com/changelog/november-2026-rollup |
| W27 | Owners guide (owner ID vs user ID): https://developers.hubspot.com/docs/api-reference/latest/crm/owners/guide |
| W28 | 2026-09 docs index (Automation section): https://developers.hubspot.com/docs/_llms/apis/2026-09.txt |

## 1. Where v4 stands (read this first)

1. The v4 flows API lives at `/automation/v4/flows`. HubSpot documents it under **legacy** API reference and labels it **BETA** ("subject to change based on testing and feedback") [W1][W2].
2. **v4 goes unsupported on 30 March 2027.** HubSpot: "In March 2027, HubSpot v4 APIs will move to an unsupported state", plan to migrate "before March 30, 2027"; unsupported versions "may continue to function for some period of time" with no stability guarantee [W14]. The 15 Sep 2026 changelog repeats that v4 ends on its own timeline, 30 Mar 2027 [W15].
   - Conflict: the migration guide says "In September 2027, all legacy APIs using semantic versions (v4, v3, v2, v1) will no longer be supported" [W16]. Plan for the earlier date (30 Mar 2027).
3. **The latest GA version (2026-09) has no workflows CRUD API.** The 2026-09 Automation section lists only email templates, sequences and custom workflow actions (definitions, functions, callbacks, custom code), not flows [W28].
4. **The 2027-03-beta Workflows API is a different API, not v4.** It is "built on top of Agentic Workflows and replaces the legacy v2, v3, and v4 workflow read and write endpoints", and "will only apply to workflows created in Agent Hub" [W12]. Paths look like `/automation/workflows/2027-03-beta/workflows` with validate, async publish, revisions and ID mappings [W12]. The 2027-03-beta overview lists it under `/automation/2027-03-beta/` [W13], which does not match the guide's paths; trust the guide.
   - HubSpot's community announcement (8 Dec 2026): CRUD works only for workflows in the new Agent Hub builder, on any object; "legacy workflows aren't visible through it unless they've been migrated to the new builder"; runs and reporting "work for every workflow, legacy and new" [W21] (search excerpt).
   - Migrating a legacy workflow to the Agent Hub builder keeps its workflow ID, history and reporting, a published workflow keeps running, and the migration can be undone [W22] (search excerpt).
5. Not all replacement paths are final: "The March 2027 DBV release will include full per-endpoint replacement documentation for every legacy API" [W15].

What this means for hubspot-super-hub: use v4 today for workflows built in the legacy workflows tool, keep every v4 call behind a version flag, and plan a 2027-03 path (Agent Hub workflows API) before 30 Mar 2027. Do not describe v4 as part of `/2027-03-beta/`.

## 2. Auth and scopes

- The guide says v4 needs the `automation` scope [W1]. The scopes list calls `automation` a **legacy** scope that covers custom workflow actions and "usage of the v4 workflow APIs", available to Professional or Enterprise accounts only, and recommends moving to granular scopes such as `workflows.all.read` [W17].
- The v4 OpenAPI accepts either granular family: list and reads `workflows.read` or `workflows.all.read`; create and update `workflows.write` or `workflows.all.write`; delete `workflows.delete` or `workflows.all.delete` [W3][W4][W5][W6]. The ID-mappings and email-campaigns endpoints also list `workflows.publish`, `workflows.all.publish`, `workflows.trigger` and `workflows.all.trigger` [W7][W8].
- Granular migration (phase 2, available 2 Dec 2026, automatic rollout 14 Sep 2027): `automation` maps to `workflows.all.read`, `workflows.all.write`, `workflows.all.delete`, `workflows.all.publish`, `workflows.all.trigger` [W18]. While "Keep legacy scopes working" is on, HubSpot expands the legacy scope on install URLs and returns the legacy name in token responses [W18].
- The 2027-03-beta API uses `workflows.read` (required for all endpoints), `workflows.write`, `workflows.publish`, `workflows.delete` [W12].
- Unconfirmed: what separates `workflows.read` from `workflows.all.read`, and which of these a service key can select. Check the scope picker when creating the key.
- Sensitive data: to read enrollment and performance data for workflows that reference sensitive properties you need `crm.objects.{contacts|companies|deals|custom}.sensitive.read`; to create or delete such workflows, or enroll records in them, you need the matching `.sensitive.write` scope [W1].
- Agent CLI: every `hubspot workflows` command works with user OAuth (`hubspot auth login`, grant `automation`) or a service key in `HUBSPOT_ACCESS_TOKEN` [W19]. (Release v0.16.0 moved workflows to accept user OAuth; see official-agent-tooling.md.)

## 3. Endpoints

| Operation | Method and path | Notes |
|---|---|---|
| List | `GET /automation/v4/flows?limit=&after=` | `limit` default 100; returns only `id`, `isEnabled`, `objectTypeId`, latest `revisionId` [W1][W6]. Page with `after` [W6]. The CLI pages at 100 and loops on `meta.next` [W19] |
| Get one | `GET /automation/v4/flows/{flowId}` | Full spec: actions, enrollment, settings, `revisionId` [W1]. `flowId` is the second ID in the workflow editor URL [W1] |
| Batch get | `POST /automation/v4/flows/batch/read` | Body `{"inputs":[{"flowId":"123","type":"FLOW_ID"}]}` [W1] |
| Create | `POST /automation/v4/flows` | Returns 201 with a `Location` header [W3] |
| Update | `PUT /automation/v4/flows/{flowId}` | Full replace; needs current `revisionId` and `type` [W1][W4]. The guide text writes `/automation/v4/{flowId}`, a typo; the OpenAPI path includes `/flows/` [W1][W4] |
| Delete | `DELETE /automation/v4/flows/{flowId}` | Not restorable via API; contact HubSpot Support [W1][W5]. Same guide typo [W1] |
| Email campaigns | `GET /automation/v4/flows/email-campaigns?flowId=&limit=&after=&before=` | Marketing email campaigns used by flows [W8] |
| ID mappings | `POST /automation/v4/workflow-id-mappings/batch/read` | Inputs `{"type":"FLOW_ID","flowId":"..."}` or `{"type":"WORKFLOW_ID","workflowId":"..."}`; results pair `flowId` (int64) with legacy `workflowId` (int32); 207 on partial errors [W7] |
| Enroll a contact | `POST /automation/v2/workflows/{workflowId}/enrollments/contacts/{email}` | Legacy v2. `workflowId` is the integer legacy ID, not the v4 `flowId` (map it with the endpoint above). 204 on success [W9] |
| Unenroll a contact | `DELETE /automation/v2/workflows/{workflowId}/enrollments/contacts/{email}` | 204 on success [W10] |
| Current enrollments | `GET /automation/v2/workflows/enrollments/contacts/{vid}` | Workflows a contact (by legacy `vid`) is enrolled in [W11] |

Not in v4: revisions, validate, publish, PATCH, search by name. Those capabilities (revisions, validate, async publish) exist only in the 2027-03-beta Agent Hub API [W12]. The legacy index also has v3 endpoints (`v3/get-workflows`, `v3/get-workflow`, `v3/create-workflow`, `v3/delete-workflow`, `v3/get-workflow-performance`) for older classic workflows; I did not read them in detail.

Scope note for the v2 enrollment endpoints: the OpenAPI excerpt shows no security block [W9]. Unconfirmed which scope they need (likely the legacy `automation` scope).

## 4. The flow object

Top-level fields. "Create req." and "PUT req." mark fields the OpenAPI lists as required for a `CONTACT_FLOW` [W3][W4].

| Field | Create req. | PUT req. | Meaning and gotchas |
|---|---|---|---|
| `type` | yes | yes | `CONTACT_FLOW` for contact-based; `PLATFORM_FLOW` for every other type (deal, company, ticket, custom, goal-based) [W1] |
| `objectTypeId` | yes | no | `0-1` contacts, `0-2` companies, `0-3` deals, etc. Set it for contact flows too [W3][W20] |
| `flowType` | yes | no | `WORKFLOW` for a standard workflow (enum also has `ACTION_SET`, `UNKNOWN`) [W3] |
| `isEnabled` | yes | yes | `true` turns the workflow on. HubSpot's own create example sends `true`; our toolkit always sends `false` [W1] |
| `name`, `description`, `uuid` | no | no | Display name and free text [W3] |
| `actions` | yes | yes | Flat array wired as a graph; see section 5 [W3][W20] |
| `startActionId` | no | no | `actionId` of the first action [W1][W3] |
| `nextAvailableActionId` | not in request schema | no | Guide example sends it on create (`"4"` for actions 1 to 3) [W1]; the CLI skill calls it read-only and API-maintained [W20]. Unconfirmed whether create honours it |
| `enrollmentCriteria` | no | no | `EVENT_BASED`, `LIST_BASED`, `MANUAL` or `DATASET`; see section 7 [W3] |
| `enrollmentSchedule` | no | no | Daily, weekly, monthly (specific or relative days), yearly, or property-based schedules [W3] |
| `eventAnchor` | no | no | Contact flows: `CONTACT_PROPERTY_ANCHOR` (`contactProperty`) or `STATIC_DATE_ANCHOR` (`dayOfMonth`, `month`) [W3] |
| `goalFilterBranch` | no | no | Contact flows only: goal criteria as a filter branch [W3] |
| `unEnrollmentSetting` | no | no | Contact flows only: `{"type":"ALL"|"SELECTIVE","flowIds":[...]}` [W3] |
| `suppressionListIds` | yes | yes | Contact flows: list IDs (integers) whose members never enroll; `[]` if none [W3][W20] |
| `suppressionFilterBranch` | no | no | Platform flows use a filter branch instead of list IDs [W3] |
| `timeWindows` | yes | yes | `[{"day":"MONDAY","startTime":{...},"endTime":{...}}]`, days `MONDAY` to `SUNDAY` [W3] |
| `blockedDates` | yes | yes | `[{"dayOfMonth":25,"month":"DECEMBER","year":2027}]` (`year` optional) [W3] |
| `customProperties` | yes | yes | String map; `{}` if none [W3] |
| `canEnrollFromSalesforce` | yes | yes | Contact flows only; `false` unless you use the Salesforce integration [W3][W4] |
| `dataSources` | yes (Conflict) | no | OpenAPI lists it as required on create [W3], but the guide example omits it [W1], the guide says to strip it before PUT [W1], and the CLI calls it read-only and strips it [W19][W20] |
| `revisionId` | n/a | yes | Optimistic concurrency: must be the latest revision [W1][W20] |
| `id`, `createdAt`, `updatedAt` | read-only | strip | Strip `createdAt`, `updatedAt` and `dataSources` from a GET copy before PUT "to avoid validation errors" [W1] |
| `crmObjectCreationStatus` | read-only | no | Must read `COMPLETE` before a PUT is accepted; it is provisioned asynchronously right after create, so re-GET until it does [W20]. The guide's create example sends `"COMPLETE"` [W1] |

Minimal create body that HubSpot's CLI team says works (verified against their acceptance test): `name`, `type`, `flowType`, `isEnabled: false`, `objectTypeId`, `actions: []`. The API fills defaults for `blockedDates`, `canEnrollFromSalesforce`, `customProperties`, `timeWindows` [W20]. That contradicts the OpenAPI required list [W3]; if a create returns 400, add the missing arrays and objects as empty values.

## 5. Actions: shape, wiring, branches

### 5.1 Standard action (`SINGLE_CONNECTION`)

```json
{
  "type": "SINGLE_CONNECTION",
  "actionId": "2",
  "actionTypeVersion": 0,
  "actionTypeId": "0-5",
  "connection": { "edgeType": "STANDARD", "nextActionId": "3" },
  "fields": { }
}
```

- `actionId`: string, unique within the flow [W2][W20].
- `actionTypeId`: what the action does (catalog in section 6) [W2].
- `actionTypeVersion`: `0` for all built-in action types [W2]. The CLI skill's generic template shows `1` and says to copy the value from a real GET [W20].
- `connection`: `edgeType` `STANDARD` (go to the next action) or `GOTO` (jump into another branch); `nextActionId` is the target [W2][W3].
- An action with no `connection` ends that path [W1][W20].
- Array order means nothing; only the connections define order [W20].
- `fields` is free-form in the OpenAPI (an untyped object) [W3], so the schema cannot tell you what an action needs. HubSpot's advice: build the action in the workflows tool, then GET the flow to see its fields [W2].
- Optional `objectRequestOptions.propertyNames` exists on `SINGLE_CONNECTION` [W3]. Unconfirmed what it is for in v4.

### 5.2 Branches

Branch actions have no `actionTypeId`, no `fields` and no top-level `connection` [W2]. The OpenAPI requires a `type` on each [W3]; the guide's examples leave `type` out [W2]. Always send it.

| `type` | Required fields [W3] | Shape |
|---|---|---|
| `LIST_BRANCH` | `actionId`, `listBranches`, `type` | `listBranches[]` of `{branchName, filterBranch, connection}`; `filterBranch` uses the list filters syntax; plus `defaultBranchName` and `defaultBranch` (a connection) [W2][W20] |
| `STATIC_BRANCH` | `actionId`, `inputValue`, `staticBranches`, `type` | `inputValue` such as `{"type":"OBJECT_PROPERTY","propertyName":"hs_lead_status"}`; `staticBranches[]` of `{branchValue, connection}` with an optional `operator` (`IS_EQUAL_TO`, `CONTAINS`, `IS_KNOWN`, `IS_UNKNOWN`, `STARTS_WITH` and others); plus `defaultBranchName`, `defaultBranch` [W2][W3] |
| `AB_TEST_BRANCH` | `actionId`, `testBranches`, `type` | `testBranches[]` of `{percentage, connection}` [W3] |
| `CRITERIA_BRANCH` | `actionId`, `branches`, `type` | `branches[]` of `{branchName, criteriaGroups, connection}`, plus `defaultBranch`, `defaultBranchName` [W3]. Not described in the guide; unconfirmed in practice |

- The guide says a default branch must be defined for list and static branches [W2]; the OpenAPI does not mark it required [W3]. Always send one.
- Branches can converge: point several connections at the same `actionId`; a record runs the shared action once [W20].
- A record travels exactly one branch [W20].
- The reference example for static branches repeats `"example_value_1"` for both branches [W2]; that is a doc typo, not a pattern to copy.

### 5.3 Webhook and custom code actions

These are their own action `type`s in the v4 OpenAPI, not `actionTypeId` values [W3]:

- `WEBHOOK`: required `actionId`, `method` (`GET`, `POST`, `PUT`, `PATCH`, `DELETE` and others), `queryParams`, `type`, `webhookUrl`; optional `authSettings` (`AUTH_KEY` with `location` `HEADER` or `QUERY_PARAM`, `name`, `secretName`; or `SIGNATURE` with `appId`), `body` (`LEAF`, `ARRAY` or `OBJECT` schema types), `connection` [W3].
- `CUSTOM_CODE`: required `actionId`, `inputFields`, `outputFields`, `runtime`, `secretNames`, `sourceCode`, `type`; optional `connection` [W3]. Allowed `runtime` values are not enumerated [W3]. HubSpot is sunsetting older Node.js runtimes for custom code actions (changelog title only; not read) [W26].
- Neither appears in the v4 action type table [W2], and the guide has no example for either. Treat both as unconfirmed for create: build one in the UI, GET it, and copy.
- Retry behaviour: workflow webhooks do not retry 4XX responses except 429 (and honour `Retry-After` in milliseconds); custom code actions retry for up to three days on 429 and 5XX [W24].

## 6. Action type ID catalog (v4)

All IDs below are from the v4 action type table [W2] unless marked. "Fields known" means the docs show a working `fields` example.

| Action | `actionTypeId` | Fields known? |
|---|---|---|
| Delay for a set amount of time; until a day of week; until a time of day | `0-1` | Yes: `{"delta":"1440","time_unit":"MINUTES"}` [W1]. Conflict: the reference's "set amount of time" example uses `0-35` with `delta "720"`, `MINUTES` [W2] |
| Delay until a calendar date; until a date property | `0-35` | Yes: `date` `{type STATIC_VALUE, staticValue <unix ms>}` or `{type OBJECT_PROPERTY, propertyName}`, `delta "0"`, `time_unit "DAYS"`, `time_of_day {hour, minute}` [W2] |
| Delay until an event occurs | `0-29` | No |
| Go to workflow (enroll in another workflow of the same type) | `0-15` | No |
| Enroll in a sequence | `0-46510720` | No |
| Unenroll from sequence | `0-4702372` | No |
| Send email (automated marketing email) | `0-4` | Yes: `{"content_id":"<email id>"}` [W1][W2] |
| Send in-app notification | `0-9` | Yes (from a GET example): `user_ids` (array of strings), `delivery_method "APP"`, `subject`, `body` [W1] |
| Send internal email notification | `0-8` | No |
| Send internal marketing emails | `0-23` | No |
| Send survey (BETA) | `0-199186210` | No |
| Send WhatsApp message | `0-25085031` | No |
| Send SMS message | `0-40900952` | No |
| Assign conversation owner | `0-44475148` | No |
| Validate and format phone number | `0-225935194` | No |
| Enrich record | `0-177946906` | No |
| Edit records (set, copy, clear property) and increase or decrease a number | `0-5` | Partly: `property_name`, `value {staticValue}`, plus an `association {associationCategory, associationTypeId: 1}` block [W2]. Type ID 1 is "contact to company" in the v1 table [W23], so the example may edit the associated company. Unconfirmed how to target the enrolled record |
| Create record (contact, company, deal, ticket, lead, custom) | `0-14` | Yes: `object_type_id`, `properties [{targetProperty, value {type STATIC_VALUE, staticValue}}]`, `associations [{target {associationCategory, associationTypeId}, value {type ENROLLED_OBJECT}}]` or `COPY_ASSOCIATION` with `sourceSpec`, `use_explicit_associations "true"` [W1][W2] |
| Create task | `0-3` | Yes (unassigned task): `task_type "TODO"`, `subject`, `body` (HTML), `associations [{target {HUBSPOT_DEFINED, associationTypeId: 10}, value {type ENROLLED_OBJECT}}]`, `use_explicit_associations "true"`, `priority "NONE"` [W2]. Type ID 10 is "engagement to contact" in the v1 table [W23]. Owner assignment and due date fields are not documented |
| Create note | `0-169425243` | No |
| Delete contact | `0-18224765` | No |
| Manage communication subscriptions | `0-43347357` | No |
| Rotate record to owner | `0-11` | No |
| Create associations | `0-63189541` | No |
| Apply association labels | `0-73444249` | No |
| Update association labels | `0-61139484` | No |
| Remove association labels | `0-61139476` | No |
| Track intent signals; stop tracking | `0-219160146`; `0-219161394` | No |
| Add to static list; remove from static list | `0-63809083`; `0-63863438` | Yes: `{"listId":"123"}` [W2] |
| Add to or remove from ads audience | `0-30` | No |
| Set marketing contact status | `0-31` | No |
| Create Salesforce task; set Salesforce campaign | `0-19`; `0-18` | No |
| Slack notification; Asana task; Trello card (integrations) | `1-179507819`; `1-100451`; `1-2825058` | No. For integration actions, add one in the UI and GET the flow to learn its ID [W2] |
| AI actions (BETA): Data Agent custom prompt, research, fill smart property; summarize record; infer value prop and ICP; enroll in or unenroll from prospecting agent; custom LLM | `0-172351286`, `0-216647524`, `0-201091202`, `0-195318603`, `0-207702619`, `0-219292676`, `0-217709844`, `0-218870680` | No |
| Webhook; custom code | none (`type` `WEBHOOK`; `type` `CUSTOM_CODE`) | Schema only [W3]; see 5.3 |
| Branches; Go to (action) | none | See 5.2; Go to is a `GOTO` connection [W2] |

- `0-13` appears in the guide's GET example with `{"operation":"ADD","list_id":"178"}` [W1] but is not in the type table [W2]. Treat it as a legacy list action you may meet in old flows; use `0-63809083` for new ones. (Inference.)
- Available actions depend on the account's subscriptions [W2].
- The 2027-03-beta API uses some of the same IDs with a different `fields` format (for example `0-5`, `0-1`, `0-3`, and `0-12` for webhooks) [W12]. Do not mix the two formats.

## 7. Enrollment, re-enrollment, suppression, goals and timing

### 7.1 Event-based (`EVENT_BASED`)

Required: `eventFilterBranches`, `listMembershipFilterBranches`, `shouldReEnroll`, `type`; optional `refinementCriteria` [W3]. Each event filter branch names an `eventTypeId`; most use `operator "HAS_COMPLETED"`, `filterBranchType "UNIFIED_EVENTS"`, `filterBranchOperator "AND"` [W2]. Form-specific trigger: add a filter `{"property":"hs_form_id","operation":{"operator":"IS_ANY_OF","includeObjectsWithNoValueSet":false,"values":["<form guid>"],"operationType":"ENUMERATION"},"filterType":"PROPERTY"}` [W1].

Common event type IDs [W2]:

| Event | `eventTypeId` |
|---|---|
| Form submission | `4-1639801` |
| Form view; form interaction | `4-1639797`; `4-1639799` |
| Property value changed (exactly one property, one value to another) | `4-655002` |
| CRM object created (use refinement criteria to filter) | `4-1463224` |
| Meeting booked; meeting outcome change | `4-1720599`; `4-1724222` |
| Call started; call ended | `4-1733817`; `4-1741072` |
| Page visited (known contacts only) | `4-96000` |
| Clicked link in email; opened; replied; bounced; delivered; sent | `4-666288`; `4-666440`; `4-665538`; `4-5470331`; `4-665536`; `4-667638` |
| Updated email subscription status | `4-666289` |
| Custom event occurs (existing contacts only) | `6-2117363` |
| Enrolled in workflow; unenrolled; achieved workflow goal | `4-1466013`; `4-1466014`; `4-1753168` |
| Sequence: enrolled; finished; unenrolled; booked meeting | `4-675777`; `4-675778`; `4-675776`; `4-675773` |
| SMS sent; delivered; failed to send | `4-1719453`; `4-1721168`; `4-1752904` |
| CTA viewed; clicked | `4-1555804`; `4-1555805` |
| Ad interaction | `4-1553675` |

Segment (list) membership change has no event type ID; it uses `IN_LIST` / `NOT_IN_LIST` operators [W2].

### 7.2 Filter-based (`LIST_BASED`)

Required: `listFilterBranch`, `reEnrollmentTriggersFilterBranches`, `shouldReEnroll`, `type`, `unEnrollObjectsNotMeetingCriteria` [W3]. The outer branch is `OR`, inner groups `AND`, filters like `{"property":"city","operation":{"operator":"IS_EQUAL_TO","includeObjectsWithNoValueSet":false,"values":["Dublin"],"operationType":"MULTISTRING"},"filterType":"PROPERTY"}` [W2]. Filter branch types in the schema: `OR`, `AND`, `NOT_ALL`, `NOT_ANY`, `RESTRICTED`, `UNIFIED_EVENTS`, `ASSOCIATION` [W3].

### 7.3 Manual and dataset

- `MANUAL`: only `shouldReEnroll` [W3]. Unconfirmed (inference): records then enroll from the UI, from another workflow's Go to workflow action, or (contacts) through the v2 enroll endpoint [W9].
- `DATASET`: `datasetId`, optional `subviewId`, `shouldReEnroll` [W3]. Not described in the guide.

### 7.4 Re-enrollment, unenrollment, suppression, goals, timing

- `shouldReEnroll` on every criteria type [W2][W3]; filter-based flows can name re-enrollment triggers in `reEnrollmentTriggersFilterBranches` [W3].
- `unEnrollObjectsNotMeetingCriteria` (filter-based) removes records that stop matching [W3].
- `unEnrollmentSetting` (contact flows) unenrolls from `ALL` or `SELECTIVE` other flows by `flowIds` [W3].
- Suppression: `suppressionListIds` (contact flows) or `suppressionFilterBranch` (platform flows) [W3].
- Goals: `goalFilterBranch` (contact flows only) [W3]. Unconfirmed: how goal-based flows differ, beyond the guide saying they use `PLATFORM_FLOW` [W1].
- Execution windows: `timeWindows` and `blockedDates` [W3]. Delays and these windows interact in the UI in ways the API docs do not describe; check in the UI.

## 8. How to copy an action safely

HubSpot's own advice is to build the action in the UI and read it back [W2]; the CLI skill says the easiest path to a new workflow is to GET a similar one and use it as the template [W19].

1. In a sandbox account, build a scratch workflow in the UI with the exact action you need (same object type, same settings). Leave it OFF.
2. `GET /automation/v4/flows/{flowId}` and save the raw JSON.
3. Copy the action object. Keep `actionTypeId`, `actionTypeVersion` and the whole `fields` object exactly as returned, including tokens and IDs you do not understand.
4. Give it a new `actionId` that is unused in the target flow (at or above the target's `nextAvailableActionId`), and rewire: the previous action's `connection.nextActionId` points to it, and its `connection` points to what came next.
5. Replace account-specific values (list IDs, email `content_id`, user IDs, pipeline stage IDs, form GUIDs) with the target account's values. Never carry IDs across accounts.
6. If you copy a branch, copy every action its branches point to, or rewire each branch connection.
7. Send the update as a full PUT (section 9), then GET again and diff against what you sent.
8. Delete the scratch workflow when done (and remember deletes are not restorable via API [W1]).

## 9. Update replaces the whole flow

- PUT is a full replace: "Any existing data retrieved from the GET request, not included in the PUT request, will be omitted from the updated workflow" (an action left out is removed) [W1].
- The guide's intro still says to provide "any properties you want to change" [W1]; ignore that wording.
- Sending only `actions` wipes `enrollmentCriteria`, silently, with no error [W20].
- Required in a contact-flow PUT: `actions`, `blockedDates`, `canEnrollFromSalesforce`, `customProperties`, `isEnabled`, `revisionId`, `suppressionListIds`, `timeWindows`, `type`. Platform flows: the same minus `canEnrollFromSalesforce` and `suppressionListIds` [W4].
- `revisionId` must be the most current [W1]. Any UI edit creates a new revision, so always GET right before you PUT.
- Strip `createdAt`, `updatedAt`, `dataSources` [W1]. Wait until `crmObjectCreationStatus` is `COMPLETE` after a create [W20].
- Turning a flow on or off is also a full PUT with `isEnabled` changed [W1].
- Safe procedure: GET, save a backup file, change only what you mean to, strip the read-only fields, PUT, GET again, diff against the backup. With the Agent CLI: `hubspot workflows update <flowId> --file workflow.json --dry-run`, then `--digest <hash> --confirm <flowId>` [W19].

## 10. Delete

- `DELETE /automation/v4/flows/{flowId}`; cannot be restored through the API; HubSpot Support can help [W1][W5].
- Agent CLI: dry-run, then `--digest <hash> --confirm "<workflow name>"` (the confirm value is the name, not the ID) [W19].
- Safer default for our toolkit: turn the flow OFF with a full PUT and keep a JSON backup, rather than deleting.

## 11. What the API cannot do (or does not document)

- No PATCH, no revision history, no validate, no publish in v4 [W1][W12].
- No search by name; list and filter client-side [W19].
- The v4 list does not return classic contact-based workflows from `/automation/v3/workflows`; an empty list does not mean a missing scope [W19].
- The new Agent Hub workflows API cannot see legacy workflows unless they are migrated to the new builder [W21] (search excerpt). Unconfirmed whether v4 can see Agent Hub workflows.
- Enrollment by API is documented only for contacts, by email, through legacy v2 with the integer `workflowId` [W9]. No documented v4 enrollment endpoint for deal, company, ticket or custom object flows (unconfirmed whether one exists). The 2027-03-beta API adds workflow runs that, per HubSpot, work for every workflow [W12][W21].
- `dataSources` is read-only and cannot be rewired [W19].
- Integration action IDs are only discoverable by building them in the UI [W2]. Owner assignment, due dates and many other `fields` are undocumented (section 6).
- Some actions depend on subscriptions [W2]; `automation` itself requires Professional or Enterprise [W17].
- Deleted flows cannot be restored [W1].
- Performance data lives in legacy v3 (`v3/get-workflow-performance`, not read); v4 only offers the email-campaigns lookup [W8].

## 12. Worked example: speed-to-lead (contact flow, created OFF)

Goal: when a contact submits the demo form, mark them as a new lead, create a high-priority task, ping the rep, wait 15 minutes, and if the lead status is still `NEW`, alert the manager and put the contact on an "SLA missed" list; otherwise put them on an "SLA met" list.

Before sending, replace every `REPLACE_` value. Our executor must refuse to send a body that still contains `REPLACE_`.

```json
{
  "name": "Speed to lead: demo form (API draft)",
  "description": "Created by hubspot-super-hub. Created OFF. Verify in UI before enabling.",
  "type": "CONTACT_FLOW",
  "flowType": "WORKFLOW",
  "objectTypeId": "0-1",
  "isEnabled": false,
  "startActionId": "1",
  "nextAvailableActionId": "9",
  "actions": [
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "1",
      "actionTypeVersion": 0,
      "actionTypeId": "0-5",
      "connection": { "edgeType": "STANDARD", "nextActionId": "2" },
      "fields": {
        "property_name": "hs_lead_status",
        "value": { "type": "STATIC_VALUE", "staticValue": "NEW" }
      }
    },
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "2",
      "actionTypeVersion": 0,
      "actionTypeId": "0-3",
      "connection": { "edgeType": "STANDARD", "nextActionId": "3" },
      "fields": {
        "task_type": "TODO",
        "subject": "Call new demo lead now (speed to lead)",
        "body": "<p>New demo request. Call within 5 minutes, then update Lead status.</p>",
        "associations": [
          {
            "target": { "associationCategory": "HUBSPOT_DEFINED", "associationTypeId": 10 },
            "value": { "type": "ENROLLED_OBJECT" }
          }
        ],
        "use_explicit_associations": "true",
        "priority": "HIGH"
      }
    },
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "3",
      "actionTypeVersion": 0,
      "actionTypeId": "0-9",
      "connection": { "edgeType": "STANDARD", "nextActionId": "4" },
      "fields": {
        "user_ids": ["REPLACE_REP_USER_ID"],
        "delivery_method": "APP",
        "subject": "New demo lead",
        "body": "A new lead just requested a demo. Call within 5 minutes."
      }
    },
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "4",
      "actionTypeVersion": 0,
      "actionTypeId": "0-1",
      "connection": { "edgeType": "STANDARD", "nextActionId": "5" },
      "fields": { "delta": "15", "time_unit": "MINUTES" }
    },
    {
      "type": "STATIC_BRANCH",
      "actionId": "5",
      "inputValue": { "type": "OBJECT_PROPERTY", "propertyName": "hs_lead_status" },
      "staticBranches": [
        {
          "branchValue": "NEW",
          "connection": { "edgeType": "STANDARD", "nextActionId": "6" }
        }
      ],
      "defaultBranchName": "Lead was worked",
      "defaultBranch": { "edgeType": "STANDARD", "nextActionId": "8" }
    },
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "6",
      "actionTypeVersion": 0,
      "actionTypeId": "0-9",
      "connection": { "edgeType": "STANDARD", "nextActionId": "7" },
      "fields": {
        "user_ids": ["REPLACE_MANAGER_USER_ID"],
        "delivery_method": "APP",
        "subject": "Speed-to-lead SLA missed",
        "body": "A demo lead has not been worked 15 minutes after submitting."
      }
    },
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "7",
      "actionTypeVersion": 0,
      "actionTypeId": "0-63809083",
      "fields": { "listId": "REPLACE_SLA_MISSED_LIST_ID" }
    },
    {
      "type": "SINGLE_CONNECTION",
      "actionId": "8",
      "actionTypeVersion": 0,
      "actionTypeId": "0-63809083",
      "fields": { "listId": "REPLACE_SLA_MET_LIST_ID" }
    }
  ],
  "enrollmentCriteria": {
    "type": "EVENT_BASED",
    "shouldReEnroll": false,
    "eventFilterBranches": [
      {
        "filterBranches": [],
        "filters": [
          {
            "property": "hs_form_id",
            "operation": {
              "operator": "IS_ANY_OF",
              "includeObjectsWithNoValueSet": false,
              "values": ["REPLACE_FORM_GUID"],
              "operationType": "ENUMERATION"
            },
            "filterType": "PROPERTY"
          }
        ],
        "eventTypeId": "4-1639801",
        "operator": "HAS_COMPLETED",
        "filterBranchType": "UNIFIED_EVENTS",
        "filterBranchOperator": "AND"
      }
    ],
    "listMembershipFilterBranches": []
  },
  "timeWindows": [],
  "blockedDates": [],
  "customProperties": {},
  "suppressionListIds": [],
  "canEnrollFromSalesforce": false
}
```

How each piece is grounded:

| Piece | Status |
|---|---|
| Top-level shape, form trigger, `0-1` delay fields | Confirmed from the guide's create example [W1] |
| `isEnabled: false`, no `dataSources`, no `crmObjectCreationStatus` | Our choice; consistent with the CLI's minimal body [W20]. If create returns 400 for `dataSources`, add `"dataSources": []` (OpenAPI lists it as required [W3]) |
| `0-5` set property without the `association` block | **Unconfirmed.** The doc example includes `association` type ID 1 [W2]. I assume leaving it out targets the enrolled contact. Verify (checklist item 4) |
| `0-3` task fields, association type 10 | Confirmed from the reference example [W2]. `priority "HIGH"` is unconfirmed (example uses `"NONE"`). `task_type "CALL"` would suit speed-to-lead better but is unconfirmed (example uses `"TODO"`). No owner or due date field is documented, so this task is **unassigned** |
| `0-9` notification fields | Confirmed from the guide's GET example [W1]. Whether `user_ids` takes user IDs or owner IDs is unconfirmed; the owners API returns both and they differ [W27] |
| `STATIC_BRANCH` with `type` and `inputValue.type` | Schema-confirmed [W3]; the guide example omits both `type` keys [W2] |
| `0-63809083` list adds | Confirmed [W2]. The lists must be static (manual) contact lists |
| `hs_lead_status` value `NEW` | Unconfirmed for any given account: lead status options are configurable. Read the property's options first and use the internal value |

How to send it:

- REST: `POST /automation/v4/flows` with the body above [W3]. Save the returned `id`, then GET it until `crmObjectCreationStatus` is `COMPLETE` [W20].
- Agent CLI: `hubspot workflows create --file speed-to-lead.json --dry-run`, then without `--dry-run`. The dry-run does not validate the body; only the live create does [W19].

## 13. Verify in the UI before turning it on

Open the workflow in HubSpot (Automation > Workflows) and check every item. Do not enable from the API until all pass.

1. The workflow exists, has the right name, is a contact-based workflow, and is **OFF**.
2. Trigger: "Form submission" on the intended form (the GUID matches), no extra filters. Re-enrollment is off (`shouldReEnroll: false`); turn it on only if repeat submissions should re-run the flow.
3. No action shows an error or "needs attention" badge.
4. Action 1 edits **Lead status** on the **enrolled contact** (not an associated company) and sets it to the right option. If it targets the wrong record, fix it in the UI, GET the flow, and copy the `fields` HubSpot produced into our template.
5. Action 2 task: title, body, type (To-do or Call), priority, due date, and **assigned to** (set it to the contact owner in the UI if needed, then GET to learn the owner field), associated to the enrolled contact.
6. Actions 3 and 6: the notification recipients are the intended users (rep and manager).
7. Action 4: the delay reads 15 minutes.
8. Action 5: the branch reads "Lead status is New", goes to the manager alert and the SLA-missed list; the default branch goes to the SLA-met list.
9. Actions 7 and 8 point at the right static contact lists, and those lists exist.
10. Settings tab: execution time windows, blocked dates, suppression lists, unenrollment and goal settings match what you intend (all empty in this draft).
11. Test: use the workflow's test feature with a test contact, or submit the form with a test email in the sandbox. After 15 minutes check the task, notifications, lead status, list membership and the action history.
12. Turn it on in the UI, or via API with a full PUT: GET first for the newest `revisionId`, change only `isEnabled` to `true`, strip `createdAt`, `updatedAt`, `dataSources` [W1].
13. After any UI edit, GET again before any API update; the `revisionId` will have changed [W1].
14. If anything will enroll contacts by API, record the legacy `workflowId` from the ID-mappings endpoint [W7][W9].

## 14. Known inconsistencies in HubSpot's own workflow docs

| Topic | What the sources say |
|---|---|
| Version status | 2027-03-beta API is Agent Hub-only and replaces v2/v3/v4 [W12]; v4 stays under legacy at `/automation/v4/` [W1] |
| v4 end of support | 30 Mar 2027 [W14][W15] vs September 2027 for "v4, v3, v2, v1" [W16] |
| Scopes | `automation` in the guide [W1] vs granular `workflows.*` / `workflows.all.*` in the OpenAPI [W3]. Not a true conflict: `automation` is the legacy scope and maps to `workflows.all.*` [W17][W18] |
| Update and delete path | `/automation/v4/{flowId}` in guide text vs `/automation/v4/flows/{flowId}` in the OpenAPI [W1][W4][W5] |
| Delay type for "set amount of time" | `0-1` in the table and the guide's create example [W1][W2] vs `0-35` in the reference example [W2] |
| Go-to edge type | "GO-TO" in the reference text [W2] vs `GOTO` in the schema enum and examples [W2][W3] |
| Branch `type` | Required by the OpenAPI [W3]; missing from the guide's branch examples [W2] |
| `dataSources` on create | Required by the OpenAPI [W3]; absent from the guide example [W1]; read-only per the CLI [W20] |
| `nextAvailableActionId`, `crmObjectCreationStatus` on create | Sent in the guide example [W1]; not in the create request schema [W3]; read-only per the CLI [W20] |
| `actionTypeVersion` | `0` for built-ins [W2] vs `1` in the CLI's generic template [W20] |
| Create example enables the flow | The guide's create example sends `"isEnabled": true` [W1]; a pasted example would go live at once |
| CLI example flows | `example-contact-flow.json` is a verified minimal skeleton with no actions; `example-branching-flow.json` uses placeholders (`"actionTypeId": "<copy-from-a-real-get>"`) and says "as written, this body will not create" (files under `workflow-automation/resources/` in the repo) [W19] |
| 2027-03-beta base path | `/automation/2027-03-beta/` in the overview [W13] vs `/automation/workflows/2027-03-beta/workflows` in the guide [W12] |
