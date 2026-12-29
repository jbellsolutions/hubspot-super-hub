# CRM rules

Sources: HubSpot's 2026-09 developer docs and changelog (in `hshub docs`), the
`crm-data-admin-reporting` playbooks, and `docs/research/api-gotchas.md`. Limits and tier
gates change: confirm anything load-bearing with `hshub docs search` before relying on it.

## 1. Start of session

1. `hshub whoami`: the Hub ID, account type and UI host the token reaches. Stop if it is not
   the account the task names.
2. Tier and hubs decide what exists: custom objects need Enterprise; Free and Starter cannot
   use custom association labels; the Leads object needs Sales Hub Professional or
   Enterprise (HubSpot KB, per the leads playbook) and leads need an owner to show in Sales
   Workspace. Read the subscription from the account owner or the account page; do not
   assume.
3. Cache per client: object type IDs (`hshub crm schemas`), property internal names and
   option values (`hshub crm properties contacts`), pipelines and stage IDs
   (`hshub crm pipelines deals`), active owners (`hshub crm owners`).

## 2. IDs

| Object | ID | Object | ID |
| - | - | - | - |
| Contacts | 0-1 | Line items | 0-8 |
| Companies | 0-2 | Products | 0-7 |
| Deals | 0-3 | Quotes | 0-14 |
| Tickets | 0-5 | Leads | 0-136 (check with `hshub crm schemas`) |
| Notes, tasks, calls, meetings, emails | 0-46, 0-27, 0-48, 0-47, 0-49 | Communications (SMS, WhatsApp, LinkedIn) | 0-18 |

Custom objects are `2-<number>` and differ per account. Record IDs are strings unique only
within one object type. `hubspot_owner_id` takes the owners API `id`, never the `userId`.

## 3. Reading

- Search (`hshub crm search OBJECT ...` or `*:post-crm-objects-*-search`): filters inside
  one group are ANDed, groups are ORed; at most 5 groups, 6 filters per group, 18 in total,
  a 3,000-character body, 200 per page, 10,000 results per query, 5 requests per second per
  account and no rate-limit headers. For more than 10,000 rows, split by `createdate` ranges
  or use the exports API.
- Enumeration values are case-sensitive internal values; `IN` and `NOT_IN` need lowercase
  strings; `NOT_IN` skips blanks (add a `NOT_HAS_PROPERTY` group to include them).
- Filter by association with the pseudo-property `associations.contact` (not supported for
  custom objects). Phones search through `hs_searchable_calculated_*` without country code.
- Search is eventually consistent. Confirm a write by reading the record by ID.
- Activities stay invisible in the UI until they are associated to a record.

## 4. Writing records

- Prefer `*:post-crm-objects-*-batch-upsert` with a unique `idProperty`. Contacts can
  upsert on `email`, but not partially; use a custom unique property (up to 10 per object)
  when only some fields may change. There are no idempotency keys: before retrying a failed
  create, look the record up.
- Batch calls take 100 inputs. A 207 response means partial failure: retry only the failed
  inputs.
- `lifecyclestage` only moves forward; moving it back means clearing it first, which needs a
  documented rule and the owner's approval. Do not write fields that a workflow or an
  integration owns (check the property description).
- Multi-checkbox values are semicolon separated; a leading semicolon appends. An empty string
  clears a value. Calculated and read-only properties cannot be written.
- Since 8 Sep 2026 admin validation rules apply to every API write: read them with
  `property-validations@2026-09:get-crm-property-validations-objecttypeid` when a write
  fails.
- UI pipeline rules and required stage properties do not bind API writes: fill the target
  stage's required fields yourself so the API never creates a record a person could not.
- Stamp bulk updates with a batch tag property (for example
  `ops_last_bulk_update = 2026-12-28 agent`) and keep a before-values export.

## 5. Associations

- Direction matters: contact to company is 279, company to contact 280; primary company is 1.
- Default (unlabeled) links: `associations@2026-09:put-crm-objects-fromobjecttype-fromobjectid-associations-default-toobjecttype-toobjectid`
  or the batch `associate/default` operation. Batch read takes 1,000 inputs, batch create
  2,000, batch archive 100.
- Labeled writes replace the labels on that pair: send the existing labels plus the new one.
  Deleting the association removes every label; `batch/labels/archive` removes only labels.
- Read labels before acting when a record has several associations of one type ("the
  contact on the deal" is ambiguous without a label such as Primary borrower).

## 6. Properties and schema

- Create needs `groupName`, `name`, `label`, `type` and `fieldType`. Internal names are
  permanent; follow the client's naming convention and fill the description and data entry
  instructions (HubSpot's own agents read them).
- Propose new properties as a spec (label, internal name, type, options, group, description,
  owner) and get a yes first. Deleting a property deletes its values on every record.
- Custom object schemas (`schemas@2026-09`), object activations and association label limits
  are admin changes: propose, get approval, test in a sandbox when the account has one.

## 7. Pipelines and stages

- Stage IDs are per portal. Deal stages carry `metadata.probability` (0.0 to 1.0); ticket
  stages carry `metadata.ticketState` `OPEN` or `CLOSED`.
- `PUT` replaces a pipeline, `PATCH` is partial. 2026-09 deletes refuse stages still in use;
  never bypass that check without a human OK.
- Moving a deal to closed won or lost changes revenue reporting and can fire workflows that
  email customers or create invoices: only on explicit instruction.

## 8. Segments (lists)

- The API calls segments lists. `processingType` is `MANUAL`, `SNAPSHOT` or `DYNAMIC`;
  only MANUAL and SNAPSHOT accept membership writes.
- `lists@2026-03:delete-crm-lists-listid-memberships` removes every member; use
  `memberships/remove` for specific records. Deleted lists restore within 90 days.
- Legacy list IDs differ from current ones: translate with
  `lists@2026-03:get-crm-lists-idmapping`.
- Name agent-made segments `AGENT | <date> | <purpose>` and keep them in an Agent folder.

## 9. Imports, exports, duplicates, deletes

- Imports (`imports@2026-09:post-crm-imports`, multipart): decide the unique key per object
  first, map every column, run 20 test rows, then the file; three imports run at once.
  Report created, updated and errored counts. Imports that mark contacts as marketing can
  raise the bill: get the count approved first.
- Exports (`exports@2026-09:post-crm-exports-export-async`): async, 30 per rolling 24 hours,
  one at a time.
- Duplicates: read HubSpot's own pairs with
  `data-quality@2027-03-beta:get-crm-data-quality-objects-duplicates-default` to propose
  merges. Merging is irreversible (no unmerge API); until 1 Mar 2027 the surviving record
  gets a new ID unless the account joined the Primary ID Preservation beta.
- Delete sends a record to the recycling bin (restore in the UI within 90 days). GDPR delete
  is permanent and blocklists an email it cannot find. Archiving calls permanently deletes
  their recordings.

## 10. Dashboard-only work

Record page layouts, saved views, workspaces, the recycling bin, the data model Analysis tab
and the import mapping wizard live in the UI (`hshub open data_model`, `hshub open imports`,
skill hubspot-browser). Snapshot before and after, clone shared views instead of editing
them, and never change navigation or workspace tabs without the owner's approval.

## 11. Done means

Records read back by ID with the intended values and associations, counts reported in plain
language (created, updated, skipped, failed), the batch tag recorded, and any approval quoted
in the task record.
