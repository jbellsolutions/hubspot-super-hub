# Migration rules

1. **Keep the source alive.** GoHighLevel CSV exports hold only visible columns, cut notes
   at 255 characters and leave out every SMS, email and call. History comes out only
   through the source API while the account exists. A deleted LC Phone number can be
   restored only within 10 days; turning off LC Phone without porting releases numbers.
2. **Inventory before mapping.** Users and owners, pipelines and stages, custom fields,
   tags, smart lists, calendars, forms and surveys, workflows and triggers, templates,
   phone numbers and A2P status, integrations, opt-outs and DND flags. Screenshot what has
   no API (GHL exposes only workflow names and status).
3. **Design the HubSpot model first** (see hubspot-crm): objects, properties with internal
   names, pipelines, lifecycle stages and lead status, owners and teams. Add unique
   properties `ghl_contact_id` and `ghl_opportunity_id` (or the source's IDs) before any
   import, and update by them so SMS-only leads without email do not duplicate.
4. **Import in order:** users and the owner map, companies, contacts, deals, then
   activities and messages. Test 50 to 100 records, check them, then run batches the owner
   approves one at a time.
5. **Protect people and the bill.** Pause HubSpot workflows that could fire on imported
   records, import contacts as non-marketing unless they are meant to be marketed to, and
   carry opt-outs and DND across. Marketing-contact tier upgrades happen automatically and
   are not reversed mid-term.
6. **Backfill history with the original dates.** Set `hs_timestamp` on notes, calls,
   emails and communications (SMS uses the communications object), associate each to the
   contact and owner, and keep the source message ID in a property to make reruns safe.
7. **Phone and SMS are a compliance decision first.** HubSpot's Sales and Service SMS
   add-on is US only with limited numbers per tier and needs new A2P 10DLC registration.
   Carriers and Twilio forbid some lending and credit-repair messaging on every platform.
   Decide the texting route with the owner before promising continuity.
8. **Rebuild, do not copy, automation.** Workflows, funnels and snapshots do not transfer.
   Rebuild from the inventory (hubspot-workflows), test with a test contact, then turn on.
9. **Map attribution.** Carry original source, UTMs and click IDs, or migrated leads show
   as offline or import sources forever.
10. **Run in parallel, then cut over.** One to two weeks in parallel; at cutover turn off
    source messaging workflows, swap booking links and forms, and train setters on where
    lead history now lives.

## Verify (owner signs)

Record counts per object match the source export (minus intended exclusions);
spot-check 20 random records for owner, stage, opt-out, history and dates; association
counts per contact; no workflow fired unexpectedly (check workflow history); opt-outs
honored; reports and views the team uses work. Keep the source account until the owner
signs this list.

## Irreversible steps that need explicit approval

Cancelling or downgrading the source account, releasing or porting numbers, deleting
source sub-accounts, merging duplicates in HubSpot, bulk deletes, sending to imported
contacts, and changing marketing-contact status in bulk.
