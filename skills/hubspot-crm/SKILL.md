---
name: hubspot-crm
description: Read and change HubSpot CRM data and its model - contacts, companies, deals, tickets, leads and custom objects, properties, associations and labels, pipelines and stages, lifecycle stage and lead status, segments (lists), imports, exports, duplicates, merges, data quality and logged activities. Use for any record or schema work in HubSpot.
---

# hubspot-crm

Read the [CRM rules](references/guide.md) before the first write, then the [field notes](references/field-notes.md) for the job at hand (they carry every playbook's agent notes and pitfalls). Package location: [installation](references/installation.md).

Read the model before you write: `hshub crm schemas`, `hshub crm properties OBJECT`, `hshub crm pipelines OBJECT`, `hshub crm owners`. Write internal property names and internal option values, never labels, and never guess an object type ID, stage ID or owner ID.

Find operations with `hshub ops "words"`, inspect them with `hshub schema ID`, and plan them with `hshub call ID ...` (a dry run). Writes need `--execute`; deletes, archives, merges and GDPR deletes also need the `--confirm` digest the dry run printed, and only when the task authorizes them. Read the plan's `cautions`.

Batch writes (100 inputs per call), upsert on a unique property instead of retrying a create, confirm writes by reading the record by ID (search lags), and stamp bulk changes with a batch tag so they can be found and reversed. Merges, GDPR deletes, property or pipeline deletes, imports that set marketing status and anything over a few hundred records need the account owner's explicit yes on the exact list.
