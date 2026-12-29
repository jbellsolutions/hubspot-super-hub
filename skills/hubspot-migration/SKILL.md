---
name: hubspot-migration
description: Move a business into HubSpot from GoHighLevel (or another CRM) without losing lead history, phone numbers or opt-outs, or audit and repair a partial migration. Use for inventory, data model mapping, dedupe, imports, history backfill, SMS continuity, workflow rebuilds, parallel run and cutover.
---

# hubspot-migration

Read [migration rules](references/guide.md) first. The full playbook is `hshub docs read playbook:ghl-to-hubspot-migration/migration-playbook`; the GHL to HubSpot concept map is `playbook:ghl-to-hubspot-migration/concept-map`; the keep-or-switch decision is `playbook:ghl-to-hubspot-migration/when-to-keep-ghl`; vetted consultants, apps and creators are in `playbook:ghl-to-hubspot-migration/consultants`; videos: `hshub videos --area ghl-to-hubspot-migration`.

The first question is always whether the source account, its sub-accounts and its phone numbers are still alive. Nothing gets cancelled, downgraded or released until the history archive is pulled, imported and checked.

Read the source system read-only (for GoHighLevel, the ghl-super-hub toolkit's `ghl hub` tools); write to HubSpot through hshub with dry runs; get the account owner's approval for every import batch.
