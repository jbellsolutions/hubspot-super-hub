# HubSpot API gotchas: what an agent must know before calling the API

Status: research notes, compiled 28 Dec 2026 from HubSpot developer docs (2026-09 "latest", 2027-03-beta and legacy), HubSpot changelogs, and HubSpot's own `agent-cli-skills` repo. Read only: nothing here was executed against an account. Where a path is marked "pattern", I inferred it from HubSpot's stated migration pattern and did not see it on its own doc page.

Markers:

- **Confirmed**: stated in an official HubSpot doc, changelog or HubSpot-owned repo (cited).
- **Unconfirmed**: inference, or seen only outside the docs (for example a community post). Verify before relying on it.
- **Conflict**: two official sources disagree. Both are cited.

## Sources

| Key | Source |
|---|---|
| G1 | Versioning: https://developers.hubspot.com/docs/developer-tooling/platform/versioning |
| G2 | Date-based versioning migration guide: https://developers.hubspot.com/docs/api-reference/legacy/migration-guide |
| G3 | Changelog, v4 APIs unsupported 30 Mar 2027: https://developers.hubspot.com/changelog/deprecating-support-for-hubspot-v4-apis |
| G4 | Changelog, legacy APIs and apps going unsupported: https://developers.hubspot.com/changelog/legacy-apis-and-legacy-apps-whats-going-unsupported-and-when |
| G5 | Understanding the CRM APIs: https://developers.hubspot.com/docs/api-reference/latest/crm/understanding-the-crm |
| G6 | Using object APIs: https://developers.hubspot.com/docs/api-reference/latest/crm/using-object-apis |
| G7 | Contacts guide: https://developers.hubspot.com/docs/api-reference/latest/crm/objects/contacts/guide |
| G8 | CRM search: https://developers.hubspot.com/docs/api-reference/latest/crm/search-the-crm |
| G9 | Associations guide: https://developers.hubspot.com/docs/api-reference/latest/crm/associations/associate-records/guide |
| G10 | Properties guide: https://developers.hubspot.com/docs/api-reference/latest/crm/properties/guide |
| G11 | Create property (OpenAPI): https://developers.hubspot.com/docs/api-reference/latest/crm/properties/create-property |
| G12 | Pipelines guide: https://developers.hubspot.com/docs/api-reference/latest/crm/pipelines/guide |
| G13 | Owners guide: https://developers.hubspot.com/docs/api-reference/latest/crm/owners/guide |
| G14 | Imports guide: https://developers.hubspot.com/docs/api-reference/latest/crm/imports/guide |
| G15 | Exports guide: https://developers.hubspot.com/docs/api-reference/latest/crm/exports/guide |
| G16 | Segments (lists) guide: https://developers.hubspot.com/docs/api-reference/latest/crm/lists/guide |
| G17 | Files guide: https://developers.hubspot.com/docs/api-reference/latest/files/guide |
| G18 | Marketing emails guide: https://developers.hubspot.com/docs/api-reference/latest/marketing/marketing-emails/guide |
| G19 | Forms API 2027-03-beta: https://developers.hubspot.com/docs/api-reference/2027-03-beta/marketing/forms/guide |
| G20 | Sequences guide: https://developers.hubspot.com/docs/api-reference/latest/automation/sequences/guide |
| G21 | Usage guidelines and limits: https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines |
| G22 | Error handling: https://developers.hubspot.com/docs/api-reference/latest/error-handling |
| G23 | Webhooks journal guide: https://developers.hubspot.com/docs/api-reference/latest/webhooks-journal/guide |
| G24 | Scopes list: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/scopes |
| G25 | Granular scopes migration: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/migrate-an-app/update-your-app-to-granular-scopes |
| G26 | Changelog, primary record ID preserved after merge: https://developers.hubspot.com/changelog/breaking-change-primary-record-id-now-preserved-after-merge |
| G27 | GDPR delete a contact (2026-09 reference): https://developers.hubspot.com/docs/api-reference/latest/crm/objects/contacts/gdpr-delete-contact |
| G28 | Update a contact (reference): https://developers.hubspot.com/docs/api-reference/latest/crm/objects/contacts/update-contact |
| G29 | HubSpot Community, "Updated 409 Conflict responses" (2024, search excerpt only): https://community.hubspot.com/t/updated-409-conflict-responses/103687 |
| G30 | Changelog, November 2026 rollup: https://developers.hubspot.com/changelog/november-2026-rollup |
| G31 | Authentication overview: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/overview |
| G32 | User-level apps: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/user-level-apps |
| G33 | 2026-09 docs indexes: https://developers.hubspot.com/docs/_llms/apis/2026-09.txt, https://developers.hubspot.com/docs/_llms/apis/2026-09/crm.txt and https://developers.hubspot.com/docs/_llms/apis/2026-09/crm/objects.txt |
| G34 | Agent CLI skills repo (bulk-operations, data-enrichment, deal-management, crm-data-quality): https://github.com/HubSpot/agent-cli-skills |
| G35 | Legacy properties v3 guide (search excerpt): https://developers.hubspot.com/docs/api-reference/crm-properties-v3/guide |
| G36 | Create a contact (OpenAPI): https://developers.hubspot.com/docs/api-reference/latest/crm/objects/contacts/create-contact |
| G37 | Remote MCP tools (search semantics): https://developers.hubspot.com/docs/apps/developer-platform/build-apps/remote-mcp-server-tools |
| G38 | Service keys: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/account-service-keys |
| W | Our `workflows-v4.md` (same folder) for everything about workflows |

## 0. The ten that break things most often

1. **Partial PUTs wipe data.** Workflow updates (v4 flows) and sequence updates are full replaces: fields you leave out are removed or reset, with no error. GET first, change only what you mean to, send everything back [W][G20].
2. **There are no idempotency keys.** A retried create can make a duplicate. Read before you retry a write; prefer upsert on a unique property (section 15) [G6].
3. **Merges change IDs today and are not undoable via API.** Until 1 Mar 2027 a merge mints a new record ID unless the account joined the Primary ID Preservation beta; from 1 Mar 2027 the primary ID is kept everywhere [G6][G26].
4. **Search is capped and lagging.** 10,000 results per query (400 beyond), 5 requests per second per account, 200 per page (default 10), and new or updated records take "a few moments" to appear [G8]. Never use search to confirm a write you just made; GET by ID.
5. **Batch limits differ by API.** Objects 100 inputs; associations batch read 1,000 and batch create 2,000; batch archive of associations 100 [G6][G9].
6. **Association labels: PUT replaces.** To add a label, send the existing labels plus the new one; sending only the new one removes the others [G9].
7. **Enumeration values are internal values, not labels**, and many are portal-specific (lead status, pipeline stages, ticket priority). Read the property's options first [G11][G34].
8. **Owner ID is not user ID.** `hubspot_owner_id` takes the owners API `id`; `userId` causes an error [G13].
9. **Rate limits are shared and the 429 body tells you which one you hit.** Burst limits are per app, daily limits are shared across the account; search responses carry no rate-limit headers [G21].
10. **Versions are moving under you.** Latest GA is `/2026-09/`; v4 APIs (associations v4, workflows v4) go unsupported 30 Mar 2027; v1 to v3 in September 2027 [G1][G3][G4]. Put the version in config, not in code.

## 1. Versions and path shapes

- Date-based versions: a GA release every March and September; "Current" for 6 months, then "Supported", unsupported 18 months after GA. Beta versions are the next release plus `-beta` (today `/2027-03-beta/`). Date-based versioning started 30 Mar 2026 [G1].
- The version moves into the path after the API family: `/crm/v3/objects/contacts` becomes `/crm/objects/2026-09/contacts` [G2].
- Legacy end of support: v4 on 30 Mar 2027 [G3]; v1, v2, v3 in September 2027 [G4]. Conflict: the migration guide says September 2027 for v4 too [G2]. Use the earlier date.
- HubSpot's advice: migrate straight to date-based versions; do not use v3 or v4 as a stepping stone [G4]. Some v1 and v2 endpoints have no date-based equivalent yet [G2], and full per-endpoint replacement docs arrive with the March 2027 release [G4].
- Response shapes can change between versions, not just URLs [G4].
- Doc trap: example `paging.next.link` values in the 2026-09 docs still point at `/crm/objects/v3/...` [G6]. Build the next request yourself from `paging.next.after`.

| API | 2026-09 path (confirmed) | Legacy path | Notes |
|---|---|---|---|
| Objects (any type) | `/crm/objects/2026-09/{objectTypeId}`, `/{recordId}`, `/batch/read`, `/batch/create`, `/batch/update`, `/batch/upsert`, `/batch/archive`, `/merge` [G6] | `/crm/v3/objects/{objectType}/...` [G2] | Use type IDs (`0-1`) or names for standard objects (section 2) |
| Contacts by email | `GET` or `PATCH /crm/objects/2026-09/contacts/{email}?idProperty=email` [G7] | `/crm/v3/objects/contacts/{email}?idProperty=email` [G28] | Same works with any unique property [G10] |
| GDPR delete (contacts) | `POST /crm/objects/2026-09/contacts/gdpr-delete` [G27] | `/crm/v3/objects/contacts/gdpr-delete` (pattern) | Section 16 |
| Search | `POST /crm/objects/2026-09/{objectType}/search` [G8] | `/crm/v3/objects/{objectType}/search` (pattern) | Section 4 |
| Associations | `/crm/associations/2026-09/{from}/{to}/batch/read`, `/batch/create`, `/batch/associate/default`, `/batch/archive`, `/batch/labels/archive`, `/labels`; record level `PUT /crm/objects/2026-09/{fromType}/{fromId}/associations/default/{toType}/{toId}` (unlabeled) and `PUT /crm/objects/2026-09/{type}/{id}/associations/{toType}/{toId}` (labeled, body is an array of types) [G9] | `/crm/v4/associations/...` and `/crm/v4/objects/.../associations/...` (pattern) | v4 unsupported 30 Mar 2027 [G3] |
| Properties | `/crm/properties/2026-09/{objectType}`, `/{propertyName}` [G10] | `/crm/v3/properties/{objectType}` [G35] | |
| Pipelines | `/crm/pipelines/2026-09/{objectType}`, `/{pipelineId}`, `/{pipelineId}/stages`, `/{pipelineId}/stages/{stageId}`, `/{pipelineId}/audit` [G12] | `/crm/v3/pipelines/{objectType}` (pattern) | Pipelines v1 is being sunset [G30] |
| Owners | `/crm/owners/2026-09`, `/{ownerId}` [G13] | `/crm/v3/owners` (pattern) | Read-only API [G13] |
| Imports | `/crm/imports/2026-09`, `/{importId}`, `/{importId}/cancel`, `/{importId}/errors` [G14] | `/crm/v3/imports` (pattern) | |
| Exports | `POST /crm/exports/2026-09/export/async`, `GET /crm/exports/2026-09/export/async/tasks/{taskId}/status` [G15] | `/crm/v3/exports/export/async` (pattern) | |
| Segments (lists) | `/crm/lists/2026-09/`, `/{listId}`, `/search`, `/{listId}/memberships/...`, `/records/{objectTypeId}/{recordId}/memberships`, `/idmapping?legacyListId=` [G16] | `/crm/v3/lists` (pattern) | Section 11 |
| Files | `/files/2026-09/files`, `/files/2026-09/files/{fileId}`, `/signed-url`, `/gdpr-delete`, `/files/2026-09/folders` [G17] | `/files/v3/files` (pattern) | Download path in the guide is still `/v3/files/{fileId}/download` [G17] |
| Marketing emails | `/marketing/emails/2026-09`, `/{emailId}` [G18] | `/marketing/v3/emails` (pattern) | |
| Forms | No forms CRUD in 2026-09 (only front-end "global form events") [G33]; Forms API is in `2027-03-beta` [G19] | `/marketing/v3/forms` (pattern); submissions use the legacy v3 submit endpoint [G19] | Section 13 |
| Sequences | `/automation/sequences/2026-09/...` (`serviceaccounts/sequences`, `serviceaccounts/enrollments`, `enrollments/contact/{contactId}`) [G20] | `/automation/v4/sequences` (pattern, unconfirmed) | User-level apps only [G20] |
| Workflows | None in 2026-09 [G33]; Agent Hub API in `2027-03-beta` | `/automation/v4/flows` (BETA, legacy) | See workflows-v4.md |

## 2. Object type IDs and record IDs

| Object | ID | Object | ID |
|---|---|---|---|
| Contacts | `0-1` | Calls | `0-48` |
| Companies | `0-2` | Emails | `0-49` |
| Deals | `0-3` | Meetings | `0-47` |
| Tickets | `0-5` | Notes | `0-46` |
| Line items | `0-8` | Tasks | `0-27` |
| Products | `0-7` | Communications | `0-18` |
| Quotes | `0-14` | Postal mail | `0-116` |
| Leads | `0-136` | Users | `0-115` |
| Invoices | `0-53` | Goals | `0-74` |
| Orders | `0-123` | Carts | `0-142` |
| Subscriptions | `0-69` | Payments | `0-101` |
| Appointments | `0-421` | Courses | `0-410` |
| Listings | `0-420` | Services | `0-162` |
| Projects | `0-970` | Marketing events | `0-54` |
| Feedback submissions | `0-19` | Discounts, fees, taxes | `0-84`, `0-85`, `0-86` |
| Custom objects | `2-XXXXXXX` | | |

All from [G5]. Partner clients are `0-145` (HubSpot's Partner plugin, see official-agent-tooling.md).

- Custom object type IDs (`2-...`) differ per account (inference from the placeholder; get them from `GET /crm-object-schemas/2026-09/schemas` [G5]).
- Record IDs (`hs_object_id`) are strings, unique only within an object type: a contact and a company can share an ID [G10].
- Fully qualified names (for example `contacts`, `contact`) work in some places for contacts, companies, deals, tickets and notes [G5].
- Products cannot be associated with records (use line items); users cannot be associated [G5].
- Contacts: email is the primary unique identifier for deduplication; `hs_additional_emails` also counts [G7].

## 3. Pagination

- Object list: `limit` up to 100, then pass `after` from `paging.next.after`; the `after` value is the next record's ID [G6]. Stop when `paging` is absent (standard HubSpot behaviour; inference).
- Search: `limit` default 10, max 200; `after` from `paging.next.after`, sent as an integer string; hard stop at 10,000 results [G8].
- Batch read of associations: up to 1,000 inputs per call [G9].
- Segment memberships by join order: `after`, `before`, `limit` (default 100) [G16].
- Workflows v4 list: default 100 per page [W].
- The Agent CLI warns that exactly 100 rows back almost always means truncated: keep paging [G34].

## 4. Search API

- `POST /crm/objects/2026-09/{objectType}/search` with `filterGroups`, `sorts`, `query`, `properties`, `limit`, `after` [G8].
- Logic: filters inside one group are ANDed; groups are ORed [G37]. The search guide's own wording ("To apply OR logic, include multiple filters within a filterGroup") is garbled; its example is two groups ORed [G8].
- Limits: 5 `filterGroups`, 6 filters per group, 18 filters total (`VALIDATION_ERROR` beyond) [G8]; body max 3,000 characters (400) [G8]; 10,000 results per query (400 when paging past it) [G8]; 5 requests per second per account [G8]; 200 per page [G8].
- Freshness: "It may take a few moments for newly created or updated CRM objects to appear in search results" [G8]. Archived records are excluded [G8].
- Sorting: default order is creation, oldest first; only one sort rule per search [G8]. (The Agent CLI defaults to newest first since v0.16.0; that is a CLI choice, not the API [G34].)
- Operators: `LT`, `LTE`, `GT`, `GTE`, `EQ`, `NEQ`, `BETWEEN` (`value` and `highValue`), `IN` and `NOT_IN` (`values`, lowercase strings), `HAS_PROPERTY`, `NOT_HAS_PROPERTY`, `CONTAINS_TOKEN` (supports `*`), `NOT_CONTAINS_TOKEN` [G8].
- Case: matching is case-insensitive except enumeration values (case-sensitive); `IN` / `NOT_IN` string values must be lowercase [G8].
- `NOT_IN` skips records with no value; to include blanks add a second group with `NOT_HAS_PROPERTY` [G34].
- Associations in search: use the pseudo-property `associations.{objectType}` (for example `associations.contact` `EQ` `123`); custom object associations are not supported [G8].
- Phone search uses `hs_searchable_calculated_*` properties, without country code [G8].
- Default properties come back unless you list `properties`; custom objects allow up to 20 selected properties in `query` [G8].
- Unsupported filters: `hs_body_preview_html` on engagements; `hs_email_html` and `hs_body_preview` on emails [G8].

## 5. Batch limits

| Operation | Max per request | Source |
|---|---|---|
| Objects batch read, create, update, upsert, archive | 100 inputs | [G6] |
| Associations batch read | 1,000 inputs | [G9] |
| Associations batch create | 2,000 inputs | [G9] |
| Associations batch archive; batch labels archive | 100 inputs | [G9] |
| Segment add-from another list | 100,000 records | [G16] |
| MCP `get_crm_objects` | 100 IDs | [G37] |

- Batch read uses POST so long ID lists do not hit URL limits [G6].
- Contacts batch update: the guide says you must use record IDs [G7] (the v3 reference text also mentions `idProperty`, so behaviour may differ by version); when you only have emails, use batch upsert [G6]. Contacts batch read accepts record ID, email or a unique property via `idProperty`, but cannot return associations [G7].
- Batch create can return `207 Multi-Status` with partial failures if you send an `objectWriteTraceId` per input; errors point back to that ID [G22].
- In a batch update that includes both a merged-away ID and its survivor, only the first input is applied; the others get `VALIDATION_ERROR` [G6].

## 6. Associations

- Direction matters: contact to company and company to contact have different type IDs [G9].
- Default (unlabeled) association: `PUT .../associations/default/...` or `batch/associate/default` [G9].
- Labels: `associationCategory` is `HUBSPOT_DEFINED` or `USER_DEFINED` (custom labels); list them with `GET /crm/associations/2026-09/{from}/{to}/labels` [G9].
- Updating labels replaces them: include only the new label to replace, include old plus new to append [G9].
- Deleting: `DELETE /crm/objects/2026-09/{type}/{id}/associations/{toType}/{toId}` removes all associations between the pair; `batch/labels/archive` removes only labels [G9].
- Limits: daily 500,000 association requests for Professional and Enterprise (up to 1,000,000 with the increase); burst 100 per 10 s on Free and Starter, 150 per 10 s on Professional and Enterprise (up to 200 with the increase) [G9]. A usage report is available at 80 percent of the limit: `POST /crm/associations/2026-09/usage/high-usage-report/{userID}` [G9].
- Activities are invisible in the UI until associated to a record [G34].

Common HubSpot-defined type IDs (v4 and 2026-09) [G9]:

| From to | ID | From to | ID |
|---|---|---|---|
| Contact to company | 279 | Company to contact | 280 |
| Contact to primary company | 1 | Company to primary contact | 2 |
| Contact to deal | 4 | Deal to contact | 3 |
| Deal to company | 341 | Deal to primary company | 5 |
| Company to deal | 342 | Primary company to deal | 6 |
| Contact to ticket | 15 | Ticket to contact | 16 |
| Ticket to company | 339 | Ticket to primary company | 26 |
| Deal to ticket | 27 | Ticket to deal | 28 |
| Deal to line item | 19 | Line item to deal | 20 |
| Deal to quote | 63 | Line item to quote | 68 |
| Contact to lead | 609 | Lead to contact | 608 |
| Lead to primary contact | 578 | Lead to company | 610 |
| Note to contact | 202 | Task to contact | 204 |
| Call to contact | 194 | Meeting to contact | 200 |
| Note to deal | 214 | Task to deal | 216 |
| Note to company | 190 | Task to company | 192 |
| Parent to child company | 13 | Child to parent company | 14 |

The legacy v1 table uses different numbers for some pairs (for example "engagement to contact" is 10, "ticket to company" is 26) [G9]; v4 workflow actions still use some v1 IDs (see workflows-v4.md).

## 7. Properties: types, field types, options

- Create needs `groupName`, `name`, `label`, `type`, `fieldType` [G11]; both `type` and `fieldType` are required [G10].

| `type` | Valid `fieldType` | Value format |
|---|---|---|
| `bool` | `booleancheckbox`, `calculation_equation` | `true` / `false` |
| `enumeration` | `booleancheckbox`, `checkbox`, `radio`, `select`, `calculation_equation` | Internal option value; multi-select values separated by semicolons |
| `date` | `date` | `YYYY-MM-DD` or midnight UTC in epoch ms |
| `datetime` | `date` | ISO 8601 or epoch ms, UTC |
| `string` | `text`, `textarea`, `html`, `phonenumber`, `file`, `calculation_equation` | Up to 65,536 characters |
| `number` | `number`, `calculation_equation` | Digits, at most one decimal point |

From [G10].

- Enumeration options are objects `{label, value, displayOrder, hidden, description}`; `value` is "the internal value of the option, which must be used when setting the property value through the API" [G11]. Sending a label or an unknown value fails (the Agent CLI skills list "invalid enum" as a top 400 cause) [G34].
- Multi-checkbox append: start with a semicolon (`";A;B"`); without it you overwrite [G10].
- Clear a value with an empty string [G10][G28]. Read-only and non-existent properties cause an error [G28].
- `hubspot_owner_id` takes an owner ID [G10][G13].
- Unique values: `hasUniqueValue: true`, up to 10 unique ID properties per object; then read or update with `?idProperty=` [G10]. Cloned records do not copy unique values [G10].
- `lifecyclestage` only moves forward; to go back, clear it first [G7].
- Read-only computed fields (for example `hs_is_closed`, `hs_is_closed_won`, `hs_total_discount`) cannot be written [G34].
- Sensitive properties: `GET /crm/properties/2026-09/{objectType}` returns only non-sensitive properties unless you add `dataSensitivity=sensitive` (BETA, Enterprise) [G10].
- Since the 2026-09 GA (8 Sep 2026), admin-configured property validation rules are enforced on all CRM API write paths [G10]. Writes that used to pass can now fail; read rules with the property validations API [G10].
- Property values come back as strings, numbers and booleans included (stated in HubSpot's CLI skill for CLI output; parse API values the same way) [G34].

## 8. Pipelines and owners

- Pipeline and stage IDs are portal-specific; discover them every run [G34].
- Deal stages need `metadata.probability` from 0.0 to 1.0; ticket stages need `metadata.ticketState` `OPEN` or `CLOSED`; stage labels must be unique [G12].
- Stage caps: 100 for deals, tickets and custom objects; 30 for appointments, courses, listings, leads, orders and services [G12].
- In 2026-09, deletes check references first and block if the stage or pipeline is in use; bypass with `validateDealStageUsagesBeforeDelete=false` (deals) or `validateReferencesBeforeDelete=false` (others) [G12]. Do not bypass without a human OK.
- `PUT` replaces a pipeline; `PATCH` is partial [G12].
- Owners API is read-only. `id` is the owner ID (use it for `hubspot_owner_id`); `userId` is the user ID and causes an error if used for ownership; `archived=true` shows deactivated owners [G13].

## 9. Imports and exports

- Imports: multipart `POST /crm/imports/2026-09` with an `importRequest` JSON and files; every column must be mapped; at most three imports process at once, others wait as `DEFERRED`; custom events cannot be imported [G14].
- Exports: async; up to 30 exports in a rolling 24 hours, one at a time (others queue); up to 4 associated object types; large exports are zipped [G15]. With OAuth, the installing user must be a Super Admin to grant `crm.export` [G15].

## 10. Segments (lists)

- The API calls them lists; the ID is the ILS `listId` [G16]. Legacy list IDs differ: map them with `GET /crm/lists/2026-09/idmapping?legacyListId=` [G16].
- `processingType`: `MANUAL` and `SNAPSHOT` accept membership writes; `DYNAMIC` membership comes from filters only [G16].
- `DELETE /crm/lists/2026-09/{listId}/memberships` removes **all** members; use `memberships/remove` for specific IDs [G16].
- Deleted lists can be restored within 90 days (`PUT .../restore`) [G16].
- Names must be unique [G16].
- Unconfirmed: whether workflow `listId` and `suppressionListIds` values expect ILS IDs or legacy IDs. Check against a UI-built workflow.

## 11. Files

- Upload: multipart `POST /files/2026-09/files` with `file`, `options` (`access` required; `ttl` 1 day to 1 year), and `folderId` or `folderPath` (one, not both) [G17].
- Private files: get a signed URL [G17]. The download endpoint in the guide is still `/v3/files/{fileId}/download` [G17].
- `DELETE` marks a file deleted but keeps the content on HubSpot's servers (private); `DELETE /files/2026-09/files/{fileId}/gdpr-delete` removes it permanently within 7 days [G17].
- Attach a file to a record: create a note with `hs_attachment_ids` and associate it [G17].
- Scopes: `files.read`, `files.write`, `files.delete` replace the legacy `files` scope [G24][G25].

## 12. Marketing emails

- `POST /marketing/emails/2026-09` with `name`, `subject`, `templatePath` at minimum [G18].
- Not for one-to-one sales emails (log those as email engagements) [G18].
- `folderIdV2` replaced `folderId` (28 Jan 2025) [G18].
- `/publish` and `/unpublish` require Marketing Hub Enterprise or the transactional email add-on [G18]. The scopes page says the same for publishing under `marketing-email` [G24].

## 13. Forms

- No forms CRUD in 2026-09 [G33]. The Forms API is in `2027-03-beta` (BETA) [G19].
- It can create and update only legacy-editor forms; new-editor (v4) forms are read-only and `PATCH` / `PUT` return `403` [G19].
- Submissions go through the legacy v3 submit endpoint (`/marketing/forms/v3-legacy/submit-data-authenticated` doc page) [G19].
- The `forms` scope grants the legacy and v3 forms APIs [G24].

## 14. Sequences and workflows

- Sequences API (2026-09) works only for apps with **user-level** access, not account-level apps or service keys; the user needs a Sales Hub or Service Hub Professional or Enterprise seat [G20].
- Scopes: `automation.sequences.read`; `automation.sequences.enrollments.write` to enroll [G20][G24].
- Enrollment limit: 1,000 per connected inbox per day [G20]. No unenroll endpoint is documented in the guide (unconfirmed whether one exists).
- Sequence `PUT` needs all fields; missing ones reset to defaults, so GET first [G20].
- Workflows: see workflows-v4.md (v4 flows API, 30 Mar 2027 end of support, full-replace PUT, action IDs).

## 15. Idempotency and safe retries

- HubSpot's CRM APIs have no idempotency-key header (none appears in the object, search, error-handling or usage docs I read) [G6][G21][G22]. Unconfirmed as an absolute: no doc says so explicitly.
- Before retrying a failed or timed-out create: look the record up by a unique key (`?idProperty=email`, domain, or your own unique property) or by GET, then decide [G7][G10].
- Prefer upsert: `POST /crm/objects/2026-09/{objectTypeId}/batch/upsert` with `idProperty` (custom unique property, or `email` for contacts); partial upserts are not supported with `email`, so use a custom unique property when you only want to touch some fields [G6].
- Search is eventually consistent; never use it to check a write you just made [G8].
- `207` batch responses: retry only the failed inputs, using `objectWriteTraceId` to match them [G22].
- `423 Locked` on high-volume upserts: wait at least 2 seconds [G22].
- Workflow webhooks: 4XX are not retried except 429 [G22]; app webhooks are retried up to 10 times over 24 hours with a 5-second timeout [G22]. Design webhook handlers to be idempotent.

## 16. Delete vs archive vs GDPR delete

| Action | Path | Recoverable? |
|---|---|---|
| Delete (archive) a record | `DELETE /crm/objects/2026-09/{objectTypeId}/{recordId}` or `POST .../batch/archive` | Goes to the recycling bin; restore in HubSpot for up to 90 days [G6][G33] |
| GDPR delete a contact | `POST /crm/objects/2026-09/contacts/gdpr-delete` with `{"objectId":"...","idProperty":"email"}` (204) | No: permanently deletes the contact and associated content. If the email is not found, it is added to a blocklist and cannot be used again [G27] |
| Delete a file | `DELETE /files/2026-09/files/{fileId}` | Content kept privately [G17] |
| GDPR delete a file | `DELETE /files/2026-09/files/{fileId}/gdpr-delete` | No, within 7 days [G17] |
| Delete a list | `DELETE /crm/lists/2026-09/{listId}` | Restore within 90 days [G16] |
| Delete a workflow (v4) | `DELETE /automation/v4/flows/{flowId}` | Not via API [W] |

- A restored record comes back from the UI recycle bin, not the API (the docs describe restore in HubSpot only) [G6].
- Call recordings are permanently deleted when calls are archived [G33].
- The Agent CLI notes the GDPR endpoint rejects user OAuth tokens; use a service key [G34].

## 17. Merges

- `POST /crm/objects/2026-09/{objectTypeId}/merge` with `{"objectIdToMerge":"45678","primaryObjectId":"12345"}`; activities, associations and most properties combine on the remaining record [G6].
- IDs today: HubSpot "currently generates a brand-new record ID after each merge" unless the account joined the Primary ID Preservation beta (opt in or out until 1 Mar 2027; whole-portal setting) [G26][G6]. From **1 Mar 2027** the primary ID is kept for all accounts, all API versions and the UI, and the v3 merge endpoint is deprecated [G26].
- Reads and updates with a merged-away ID resolve to the surviving record [G6]; webhook MERGE events carry `mergedObjectIds` [G26].
- There is no unmerge endpoint in the docs I read. HubSpot's CLI skill treats merge as irreversible (dry-run, digest, confirm) and its only recovery path is restoring the secondary from the recycle bin [G34].
- `414` with "Cannot have more than 250 identities on a profile" means the merge cap for a contact was hit [G22].
- The beta path in the changelog is written `/crm/2027-03-beta/objects/{objectType}/merge` [G26], which does not match the `/crm/objects/{version}/` shape used everywhere else [G6]. Treat it as a typo until tested.
- HubSpot's Data Quality API (2027-03-beta) reads HubSpot's own duplicate pairs with a `similarityScore`; use it to propose merges, not to perform them [G30].

## 18. Rate limits and 429 handling

| App type | Burst | Daily |
|---|---|---|
| Free and Starter (privately distributed apps, service keys) | 100 per 10 s per app | 250,000 per account |
| Professional | 190 per 10 s | 625,000 |
| Enterprise | 190 per 10 s | 1,000,000 |
| API limit increase (max two) | 250 per 10 s | +1,000,000 each |
| Public marketplace OAuth apps | 110 per 10 s per installing account (search excluded) | n/a |

From [G21]; service keys share the private-app limits [G38].

- Burst limits are per app; the daily limit is shared by all apps in the account [G21]. MCP traffic counts against OAuth limits, with the burst tracked per connector (see official-agent-tooling.md, section 2.7).
- Search has its own limit (5 per second) and no rate-limit headers [G8][G21].
- Headers: `X-HubSpot-RateLimit-Daily`, `X-HubSpot-RateLimit-Daily-Remaining` (not sent for OAuth apps), `X-HubSpot-RateLimit-Interval-Milliseconds`, `X-HubSpot-RateLimit-Max`, `X-HubSpot-RateLimit-Remaining`; the per-second headers are deprecated [G21].
- `429` body includes `"errorType": "RATE_LIMIT"` and a `policyName` (for example `DAILY` or `TEN_SECONDLY_ROLLING`) [G21]. Back off until the interval resets for burst; stop until midnight in the account's time zone for daily [G21].
- Keep error responses under 5 percent of daily requests (marketplace requirement) [G21].
- Webhook calls made by workflows do not count toward API limits [G21].
- The Agent CLI retries 429s with backoff since v0.11.0 [G34].

## 19. Errors

- Body shape: `status`, `message`, `correlationId`, `category` (for example `VALIDATION_ERROR`), and `errors[]` with `message`, `code` (for example `INVALID_INTEGER`, `PROPERTY_DOESNT_EXIST`) and `context` (for example `propertyName`) [G22][G6]. Treat every field as optional [G22]. Log `correlationId` for HubSpot support.

| Status | Meaning and what to do | Source |
|---|---|---|
| 400 | Validation: unknown property (`PROPERTY_DOESNT_EXIST`), wrong type (`INVALID_INTEGER`), bad enum value, too many filters, search body over 3,000 characters, paging past 10,000, failed validation rule | [G6][G8][G10][G22] |
| 401 | Bad or expired token. Not a reliable signal to refresh: track `expires_in` | [G21] |
| 403 | `MISSING_SCOPES`, with `context.requiredGranularScopes` listing what is missing and `links.scopes` [G6]. Also: new-editor forms on PATCH or PUT [G19]; sensitive data without the sensitive scope (inference from the scope rules [G24]). A user-level OAuth token on an endpoint that refuses it returns the message `User level OAuth token is not allowed for this endpoint` (Agent CLI guide; status code not stated; see official-agent-tooling.md 3.3) | [G6][G19] |
| 409 | Not documented in the 2026-09 pages I read (the create contact reference lists only 201 and a default error) [G36]. A 2024 HubSpot Community post shows duplicate contacts returning 409 with `category` `OBJECT_ALREADY_EXISTS`, `error` `CONTACT_EXISTS` and "Contact already exists. Existing ID: ..." in the message [G29]. Unconfirmed for 2026-09; handle it by reading the existing ID and switching to update | [G29][G36] |
| 414 | URI too long, or the 250-identity merge cap | [G22] |
| 423 | Locked during high-volume writes; wait 2 s or more | [G22] |
| 429 | Rate limit; see section 18 | [G21] |
| 477 | Account migrating between data centres; honour `Retry-After` (up to 24 hours) | [G22] |
| 502, 504 | Processing limits; pause and retry | [G22] |
| 524 | No response within 100 s (large queries); pause, then retry with smaller requests | [G22] |

- The OpenAPI `security` blocks on 2026-09 object pages list a broad union of scopes (the create contact page lists ticket, deal and order scopes, among others) [G36]. Use each guide's "Scope requirements" section and the 403 `requiredGranularScopes` list instead.

## 20. Webhooks and the webhooks journal

- App webhooks are an app feature (not available to service keys or user-level apps) [G38][G32]. Retries: up to 10 times over 24 hours, 5-second timeout [G22].
- The webhooks journal is API-only: create subscriptions, then read events in order for the **past three days**, plus snapshots of objects at a point in time [G23].
- Auth: an OAuth client credentials token from `POST https://api.hubapi.com/oauth/2026-09/token` (`grant_type=client_credentials`) with `developer.webhooks_journal.read`, `.subscriptions.read/.write`, `.snapshots.read/.write`, plus the object read scopes [G23][G24]. The auth overview shows the same call at `/oauth/2026-03/token` [G31]; use the version your app targets.
- MERGE events in the journal will carry the primary record's ID once the merge change is GA (1 Mar 2027) [G26].
- OAuth access tokens have no maximum size; store them in a column with no length limit [G30].

## 21. Scope naming

- Pattern: `crm.objects.<object>.read` / `.write` for records, `crm.schemas.<object>.read` / `.write` for property settings, `crm.lists.read` / `.write`, `crm.import`, `crm.export`, `crm.objects.owners.read`, `files.read` / `.write` / `.delete`, `forms`, `marketing-email`, `marketing.campaigns.read` / `.write`, `automation.sequences.read`, `automation.sequences.enrollments.write`, `conversations.read` / `.write`, `developer.webhooks_journal.*`, `oauth` (added to every app) [G24].
- Sensitive data adds `.sensitive.read` / `.sensitive.write` and `.highly_sensitive.read` / `.write` per object, Enterprise only for most objects (tickets on all accounts) [G24]. Some error responses and references show `.v2` variants such as `crm.objects.deals.sensitive.read.v2` [G6][G36].
- Custom objects need `crm.objects.custom.*` and `crm.schemas.custom.*`, Enterprise only [G24].
- Legacy coarse scopes are being split: `automation` into `workflows.all.read`, `.write`, `.delete`, `.publish`, `.trigger`; `tickets` into `crm.objects.tickets.*` and `crm.schemas.tickets.*`; `files` into `files.read`, `.write`, `.delete`; `content` into 44 scopes; quotes and others too [G25]. Phase 1 opened 8 Sep 2026 (automatic rollout 9 Mar 2027); phase 2 opened 2 Dec 2026 (automatic rollout 14 Sep 2027) [G25].
- Find an endpoint's scopes in its reference page ("Required Scopes") or the guide's "Scope requirements" section [G24].
- Service keys can have their scopes edited after creation [G38]; MCP connectors cannot choose scopes at all (see official-agent-tooling.md).
