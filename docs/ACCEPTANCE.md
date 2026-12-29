# Live acceptance

Nothing in this toolkit has been verified against a live HubSpot account yet
(`hshub doctor` reports `live_account_verified: false`). Run this checklist on a HubSpot
developer test account or a sandbox first, then read-only on a production portal. Record
evidence (command output with IDs, or screenshots kept in the owner's private store) for
each line. Do not mark a line done without evidence.

## A. Connection (read-only)

- [ ] `hshub connect` saves a service key with only the scopes the job needs (start with
      `crm.objects.contacts.read`, `crm.objects.companies.read`, `crm.objects.deals.read`,
      `crm.objects.owners.read`, `crm.schemas.contacts.read`).
- [ ] `hshub whoami` returns the expected portal ID, account type, time zone and data
      hosting, with no `portal_mismatch`.
- [ ] `hshub crm owners`, `hshub crm pipelines deals`, `hshub crm properties contacts`
      return data; `hshub crm search contacts --filter createdate:GTE:2026-01-01 --limit 5`
      returns records and `paging`.
- [ ] A call without the needed scope returns 403 with the scope hint.

## B. Writes on a test account only

- [ ] Plan, then execute: create a test contact (plus-tagged email you own), upsert it by
      email, create a test company, associate them (default association), log a note with
      `hs_timestamp`, read everything back.
- [ ] Delete the test contact: the dry run shows `confirm_digest`; execute without it
      fails; execute with it succeeds; the contact shows in the recycling bin.
- [ ] Batch upsert of 3 records returns per-item results; a deliberately bad item shows a
      207 or per-item error that hshub reports.
- [ ] External gate: enrolling the test contact in the test workflow from section D through
      the workflow runs API shows `external: true` and a `confirm_digest` in the dry run;
      execute without it fails; with it, the run status shows the enrollment.
- [ ] Sequences with a service key: a dry run of a sequence enrollment, then one execute on a
      test sequence with the owner's OK, confirms HubSpot's rule that the API refuses
      account-level tokens (expect an error; record the message).
- [ ] v4 full replace: GET the test workflow through `/automation/v4/flows/{flowId}`, PUT
      it back unchanged except `isEnabled`, GET again and diff: nothing else changed.

## C. MCP

- [ ] The agent lists 11 `hubspot_*` tools from this server; `hubspot_doctor`,
      `hubspot_docs_search` and `hubspot_whoami` work.
- [ ] HubSpot's remote MCP server connects through OAuth (the account holder signs in),
      `get_user_details` and `discover_hubspot_schema` return the same portal.

## D. Dashboard

- [ ] `hshub open` URLs for the contacts index, a contact record, deals board, workflows
      list, users and teams settings, properties settings, and reports list load in the
      signed-in browser with the expected heading and Hub ID. Note any redirect and correct
      `hubspot_hub/data/dashboard_pages.json` with the observed URL.
- [ ] Build one simple workflow on the test account through the UI (contact-based, a
      manual trigger, one internal-notification action), turn it on, enroll the test
      contact, and confirm the enrollment history. Turn it off afterwards.

## E. Docs

- [ ] `hshub docs status` shows the archive counts; five sampled KB answers match the live
      knowledge base article (spot-check for UI drift).

When A to D pass on a test account and A passes on a production portal, record the
evidence in [BUILD-STATUS.md](BUILD-STATUS.md) with the date and portal type.
