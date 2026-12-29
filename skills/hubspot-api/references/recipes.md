# Recipes

Every example is a plan until you add `--execute`. Replace IDs with real values from
reads. Generic endpoints take an object type name (`contacts`) or ID (`0-1`; custom
objects look like `2-12345`).

## Find a contact by email

```bash
hshub crm get contacts jane@example.com --id-property email --properties email,firstname,lifecyclestage
hshub crm search contacts --filter email:EQ:jane@example.com --properties email,hs_object_id
```

## Create or update without duplicates (upsert)

Use the batch upsert with a unique property (email for contacts, or a custom property set
to unique). Domain is not unique for companies: search first.

```json
{"inputs": [{"idProperty": "email", "id": "jane@example.com", "properties": {"firstname": "Jane", "lifecyclestage": "lead"}}]}
```

```bash
hshub ops "upsert contacts"
hshub call contacts@2026-09:post-crm-objects-contacts-batch-upsert --body @/abs/upsert.json
```

## Associate two records

Unlabeled default association (contact 12345 to company 67891):

```bash
hshub call associations@2026-09:put-crm-objects-fromobjecttype-fromobjectid-associations-default-toobjecttype-toobjectid \
  --path '{"fromObjectType":"contacts","fromObjectId":"12345","toObjectType":"companies","toObjectId":"67891"}'
```

Labeled: list labels with `hshub ops "association labels"` then use the labelled PUT or
the batch create with `associationCategory` and `associationTypeId`. Default type IDs:
`hshub docs read dev:api-reference/latest/crm/associations/associate-records/guide`.

## Log a note on a record

Create the note with `hs_timestamp` and `hs_note_body`, and associate it in the same
request through `associations` (see `hshub docs read dev:api-reference/latest/crm/activities/notes/guide`).
Calls, emails, meetings and tasks follow the same pattern with their own properties.

## Read every record (beyond the 10,000 search cap)

Prefer the list endpoint with the `after` cursor (`hshub crm list contacts --limit 100`)
for full scans. If you must search, sort by `hs_object_id` ascending and add a filter
`hs_object_id GT last_seen_id`, restarting each 10,000-record window. For large one-off
pulls use the exports API (`hshub ops exports`).

## Bulk changes

1. Read and save the current values (task record).
2. Batch in groups of 100 or fewer; stay under the 10-second limit.
3. Treat 207 results item by item; retry only failures.
4. Read back a sample and count the changed records.

## Imports

`hshub ops imports` then `hshub schema` for the multipart shape. Map columns to internal
property names, choose create or update behavior, and set the import's object
associations. Imports are visible to users; name them clearly.
