---
title: "Imports, exports and data quality: import prep, multi-object imports, dedupe and merge, formatting, data quality tools, enrichment"
area: crm-data-admin-reporting
topics:
  - imports
  - multi-object-import
  - unique-identifiers
  - exports
  - duplicates
  - merge
  - data-quality
  - formatting
  - enrichment
  - breeze-data-agent
tiers:
  - "Any tier: imports, exports (with permission), duplicate management basics, automatic dedupe by email and domain"
  - "Paid tiers (Starter, Professional, Enterprise): data quality overview and enrichment without credits per HubSpot at INBOUND 2025; some data quality features still need Data Hub Professional or Enterprise"
  - "Data Hub Professional or Enterprise: data quality automation, custom duplicate rules, format data and scheduled workflows; Enterprise for warehouse sync"
  - "Enterprise: account cleanup automation"
sources:
  - https://knowledge.hubspot.com/import-and-export/get-started-with-imports
  - https://knowledge.hubspot.com/import-and-export/understand-the-import-tool
  - https://knowledge.hubspot.com/import-and-export/set-up-your-import-file
  - https://knowledge.hubspot.com/import-and-export/import-objects
  - https://knowledge.hubspot.com/import-and-export/add-or-replace-multiple-checkbox-property-values
  - https://knowledge.hubspot.com/records/deduplication-of-records
  - https://knowledge.hubspot.com/properties/automatic-formatting-for-property-rules
  - https://knowledge.hubspot.com/account-management/remove-unused-assets-from-your-account-with-account-cleanup
  - https://www.youtube.com/watch?v=mwtGIepbACM
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
  - https://www.youtube.com/watch?v=pozBsQ9az3M
  - https://www.youtube.com/watch?v=XezaM3TkfL0
  - https://www.youtube.com/watch?v=BP6YCHjqonQ
  - https://www.youtube.com/watch?v=3DnsnvzQlfY
  - https://www.youtube.com/watch?v=jjbylNd_ePk
  - https://www.youtube.com/watch?v=HEeg8uPG4_E
  - https://www.youtube.com/watch?v=-k2_K01R6Zo
updated: 2026-12-28
---

# Imports, exports and data quality

Most data problems enter through three doors: imports, integrations and people. This playbook covers the first two in depth and the tools that catch what gets through.

## What good looks like

1. **Decide the unique identifier for every object before you build the file.** A unique identifier is how HubSpot updates records, avoids duplicates and creates associations in an import (HubSpot KB: https://knowledge.hubspot.com/import-and-export/understand-the-import-tool). Contacts: email. Companies: domain. Everything else: Record ID or a custom property that requires unique values (for example Loan application ID, NMI on a Site). Why: without one, every re-run creates a second copy.
2. **Use one multi-object file with shared keys when records relate.** A multi-object import can create, update and associate contacts, companies, deals, tickets, appointments, courses, listings, services, calls, orders, projects, carts and custom objects in one go; with two files, they must share a column (HubSpot KB: https://knowledge.hubspot.com/import-and-export/understand-the-import-tool). Why: associations imported with the records do not need a second clean-up pass.
3. **Format to the rules, then let Breeze check the file.** Files must be .csv, .xlsx or .xls with only one sheet, and the KB (last updated 1 Dec 2026) offers a Breeze prompt to review an import file before upload (HubSpot KB: https://knowledge.hubspot.com/import-and-export/set-up-your-import-file). Clean in the spreadsheet: one value per cell, dropdown values exactly matching option labels or internal values, multi-checkbox values separated by semicolons (HubSpot KB: https://knowledge.hubspot.com/import-and-export/add-or-replace-multiple-checkbox-property-values), phone numbers with country code (+61 for Australia, +1 for the US), dates in one consistent format, owners by HubSpot user email.
4. **Treat the mapping screen as the most important step.** In HubSpot Academy's 2026 setup session the instructor walks through quick import (one object) and advanced import (contacts, companies and deals together, same process with more mapping), and spends the time on column mapping (Ashley Massicott, https://www.youtube.com/watch?v=mwtGIepbACM at 50:59 to 51:14). Map every column deliberately; choose "Don't import column" for anything without a home.
5. **Decide marketing contact status at import.** The import has an option to set the imported contacts as marketing contacts; if forgotten, it can be changed afterwards (https://www.youtube.com/watch?v=mwtGIepbACM at 53:29). Why: on Marketing Hub, marketing contacts drive billing tiers.
6. **Test with 20 rows, then import the rest.** Review created records, associations and property values on the test batch, then run the full file. Keep the import file and HubSpot's error file together as the record of what happened.
7. **Prevent duplicates at the door, then clean the rest.** HubSpot will not create a second contact with an email already in the CRM, or a second company with the same domain, when records come from forms or manual creation (HubSpot Hacks, https://www.youtube.com/watch?v=XezaM3TkfL0 at 1:07 and 1:25). For suggested duplicates, use Manage duplicates: pick the primary record (check last activity dates), merge, or reject the pair (same video at 2:22 to 3:23). Data Hub's custom duplicate rules let you "decide exactly what a duplicate looks like, which fields you want to merge" (HubSpot product team, Inside Data Hub, INBOUND 2025, https://www.youtube.com/watch?v=3DnsnvzQlfY at 23:00).
8. **Watch the data quality dashboard weekly, and turn on the weekly digest.** The data quality tools (Data Management > Data quality) cover duplicates, formatting issues, low-use properties and low fill rates, with alerts and a weekly digest worth turning on (Ryan DiPetta, Admin HUG, https://www.youtube.com/watch?v=pozBsQ9az3M at 11:35 to 12:20). HubSpot said at INBOUND 2025 that the data quality dashboard, historically Operations Hub, is now available on any paid subscription, and that enriching contacts and companies no longer consumes credits on paid plans (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 2:00 to 2:37). Ryan DiPetta added in August 2026 that "not everything is available to all tiers" (same HUG at 11:41), so confirm per feature.
9. **Use the data model Analysis tab as a smoke alarm.** Check it weekly or monthly; a spike in creates or updates usually means an import, integration or workflow went wrong. HubSpot found one of its own integrations dumping data this way (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 5:01 to 6:00).
10. **Control enrichment overwrite behavior before switching it on.** Settings > Data Management > Data enrichment > Mapping tab: per property choose fill empty values only, fill empty and overwrite existing, or do not fill (Kyle Jepson, HubSpot Academy, https://www.youtube.com/watch?v=BP6YCHjqonQ at 3:04 to 3:40). Why: "fill empty only" protects data your team or the client verified. Enrichment now works even with limited data, for example inferring a company from a domain (same video at 1:30 to 2:04). It is strongest for B2B; for consumer contacts (homeowners, small business owners using Gmail) it relies on the data you already have (Consultant view, Neighbourhood, https://www.youtube.com/watch?v=-k2_K01R6Zo at 1:01).

## Use cases

**Funding/loans: migrating from GoHighLevel.**
- Export GHL contacts, opportunities, pipelines, notes and custom fields. Build one multi-object file: contact email, company name and domain (many small businesses have none: then import companies with a custom unique "Business ID" or skip company creation and add later), deal name, pipeline, stage, amount, owner email.
- Map GHL opportunity stages to HubSpot lead stages or deal stages first (see pipelines-design.md). Import leads and deals separately if the split differs.
- Put unmapped GHL fields into a `ghl_` legacy property group so nothing is lost, then retire it.
- Do not import bank statements, ID images or tax file numbers into properties; keep documents where the lender process requires them.
- After import: run Manage duplicates for contacts (same owner with different emails is common with setters), check the Analysis tab for the spike you expect, and nothing more.

**Solar installer: job management export and enquiries.**
- Import Sites (listings or custom object) keyed by NMI, contacts keyed by email, deals keyed by a job number, all in one file so site, owner and job associate at once.
- Use HubSpot's enrichment for commercial customers (builders, businesses); for homeowners, rely on form capture and set enrichment to fill empty values only.
- Formatting: Australian mobile numbers as +61 4xx xxx xxx; state as a dropdown (NSW, VIC, QLD, SA, WA, TAS, ACT, NT); postcodes as text, not numbers, so leading zeros survive (NT postcodes start with 0).

## How to do it in HubSpot

**Import (UI).** CRM > Contacts (or any object) > Import (or Data Management > Imports in some navigations) > Start an import > choose file > one or multiple objects > choose create and update, create only, or update only > map columns > set marketing contact status if relevant > Finish import (HubSpot KB: https://knowledge.hubspot.com/import-and-export/get-started-with-imports; https://knowledge.hubspot.com/import-and-export/import-objects). Use Smart Transfer when moving from another platform that HubSpot supports, which audits the data as part of migration (HubSpot Academy, https://www.youtube.com/watch?v=mwtGIepbACM at 23:04).

**Duplicates.** Data Management > Data quality > Manage duplicates (or from the contacts and companies index pages) (https://www.youtube.com/watch?v=XezaM3TkfL0 at 2:22; HubSpot KB: https://knowledge.hubspot.com/records/deduplication-of-records).

**Formatting.** Data quality formatting issues, plus automatic formatting rules on properties (HubSpot KB: https://knowledge.hubspot.com/properties/automatic-formatting-for-property-rules). On Data Hub Professional, the workflow "Format data" action handles string and number manipulation, and workflows can run on a schedule (Consultant view, MergeYourData, https://www.youtube.com/watch?v=HEeg8uPG4_E at 2:29 and 3:43).

**Account cleanup (Enterprise).** Settings > account cleanup: preview eligible unused assets (CRM records, marketing emails, blog posts, pages, segments, reports, workflows, custom objects), turn on automation, which runs on the first of each month; Super Admin only (HubSpot KB: https://knowledge.hubspot.com/account-management/remove-unused-assets-from-your-account-with-account-cleanup). Cleaned assets can be reverted for up to 90 days (Ryan DiPetta, https://www.youtube.com/watch?v=pozBsQ9az3M at 20:28).

**API route.**
- Imports: `POST /crm/imports/2026-09` (multipart: `files` plus an `importRequest` JSON describing file format, column mappings, object types and association columns); legacy `POST /crm/v3/imports`; check status and errors at `/crm/v3/imports/{importId}` and `/crm/v3/imports/{importId}/errors`.
- Upserts without files: `POST /crm/v3/objects/{objectType}/batch/upsert` with `idProperty` set to the unique property (up to 100 inputs per call). Prefer this for agent-driven syncs; it respects your unique key and avoids duplicate creation.
- Merge: `POST /crm/v3/objects/{objectType}/merge` with `primaryObjectId` and `objectIdToMerge`.
- Exports: `POST /crm/v3/exports/export/async`, then poll for the download link.

**MCP and Agent CLI.** MCP for checking a few records ("does this email already exist?"). Agent CLI (beta) for bulk upserts and merges, always with dry-run output reviewed by a human: list of record IDs, matched key, fields to change, before and after values.

## Pitfalls

- **Merges are effectively permanent.** HubSpot does not offer a one-click unmerge for contacts; treat every merge as irreversible and export both records first.
- **Imports overwrite, but do not clear.** In update imports, any non-blank mapped cell overwrites the existing value, while blank cells leave existing values alone, so you cannot clear data by importing blanks (long-standing HubSpot import behavior; confirm in the import KB if a job depends on it). Double-check that the file's "newer" values really are newer.
- **Lifecycle stage in imports** will not move backward over a later stage; clear first if the business rule demands it.
- **Owner mapping fails silently on deactivated users.** Consultants regularly find "deactivated users still being assigned to active client records" (MergeYourData, https://www.youtube.com/watch?v=jjbylNd_ePk at 1:56). Map to active users only.
- **Activities import as new records.** Emails, meetings and notes can be imported and associated, but plan carefully because re-running creates them again.
- **Integrations bypass your import hygiene.** A form, ad platform or GHL sync still writing to HubSpot after migration will reintroduce old fields and duplicates. Switch them off or remap them on cutover day.
- **Exports leave the building.** Export permission should be limited; exports appear in security activity (HubSpot developer docs, audit logs guide: https://developers.hubspot.com/docs/api-reference/latest/account/audit-logs/guide).
- **Cleanup for its own sake.** Ryan DiPetta argues renaming and re-foldering assets "is not really a thing that is probably going to deliver a lot of ROI"; focus on what affects data and measurement (https://www.youtube.com/watch?v=pozBsQ9az3M at 4:54 to 4:57).
- **Pre-2024 data quality guides** assume Operations Hub Professional for most tools. The product is now Data Hub, and parts moved to all paid tiers.

## Agent notes

- Always run imports through a staged process: profile the file (row count, blanks, duplicates by key), build mappings, dry-run or test 20 rows, verify, then run. Report counts back (created, updated, errored).
- Never import without a unique identifier column for update or upsert runs.
- Before a merge, read both records and their associations; keep the record with the most activity and the correct owner as primary. Require human approval for any batch of merges.
- Set enrichment mapping to "fill empty values only" unless the client says otherwise; record the setting in the client notes.
- Watch rate limits on bulk work: 100 or 190 requests per 10 seconds per app or service key, daily caps of 250k, 625k or 1M per account, and 5 requests per second for CRM search.
- After any bulk change, check the data model Analysis tab and the audit log to confirm the change landed once.
- Smart properties and data agent runs consume credits; confirm the account's credit limit before running them across thousands of records.

## Sources

- HubSpot KB, Overview of imports (2026-03-06): https://knowledge.hubspot.com/import-and-export/get-started-with-imports
- HubSpot KB, Understand the import tool (2024-12-03): https://knowledge.hubspot.com/import-and-export/understand-the-import-tool
- HubSpot KB, Format import files (updated 2026-12-01): https://knowledge.hubspot.com/import-and-export/set-up-your-import-file
- HubSpot KB, Import records for multiple objects: https://knowledge.hubspot.com/import-and-export/import-objects
- HubSpot KB, Multiple checkbox values in imports: https://knowledge.hubspot.com/import-and-export/add-or-replace-multiple-checkbox-property-values
- HubSpot KB, Deduplication of records: https://knowledge.hubspot.com/records/deduplication-of-records
- HubSpot KB, Automatic formatting for property rules: https://knowledge.hubspot.com/properties/automatic-formatting-for-property-rules
- HubSpot KB, Account cleanup: https://knowledge.hubspot.com/account-management/remove-unused-assets-from-your-account-with-account-cleanup
- HubSpot Academy, CRM setup 2026: https://www.youtube.com/watch?v=mwtGIepbACM
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- Kyle Jepson (HubSpot Academy), Data Enrichment and Buyer Intent, 2026-03-03: https://www.youtube.com/watch?v=BP6YCHjqonQ
- HubSpot, Inside Data Hub, INBOUND 2025: https://www.youtube.com/watch?v=3DnsnvzQlfY
- HubSpot Admin HUG, Account Cleanup: What Stays and What Goes, 2026-08-20: https://www.youtube.com/watch?v=pozBsQ9az3M
- HubSpot Hacks, Managing Duplicates, 2026-05-26: https://www.youtube.com/watch?v=XezaM3TkfL0
- MergeYourData, 30-day cleanup, 2026-02-05: https://www.youtube.com/watch?v=jjbylNd_ePk
- MergeYourData, Deep Dive on Data Hub Professional, 2025-11-13: https://www.youtube.com/watch?v=HEeg8uPG4_E
- Neighbourhood, How to Use HubSpot's Breeze Data Agent, 2025-11-18: https://www.youtube.com/watch?v=-k2_K01R6Zo
