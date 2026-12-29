---
title: "Properties and naming: design, field types, groups, rules, conditional logic, calculations"
area: crm-data-admin-reporting
topics:
  - properties
  - naming-conventions
  - property-groups
  - field-types
  - validation-rules
  - conditional-properties
  - calculation-properties
  - rollups
  - data-entry-instructions
tiers:
  - "Any tier: custom properties, groups, basic validation rules"
  - "Professional or Enterprise: conditional logic on property options, calculation and rollup properties (Professional+ per HubSpot packaging; confirm on the account)"
  - "Data Hub Professional or Enterprise: data quality details per property (usage, quality, sources)"
  - "Enterprise: Sensitive Data settings, global search result property settings, property audit log"
sources:
  - https://knowledge.hubspot.com/properties/create-and-edit-properties
  - https://knowledge.hubspot.com/properties/property-field-types-in-hubspot
  - https://knowledge.hubspot.com/properties/set-validation-rules-for-properties
  - https://knowledge.hubspot.com/properties/set-up-conditional-options-for-properties
  - https://knowledge.hubspot.com/properties/organize-and-export-properties
  - https://knowledge.hubspot.com/properties/restrict-view-edit-access-for-properties
  - https://knowledge.hubspot.com/properties/create-calculation-properties
  - https://knowledge.hubspot.com/properties/stage-calculated-properties
  - https://knowledge.hubspot.com/properties/automatic-formatting-for-property-rules
  - https://knowledge.hubspot.com/account-security/store-sensitive-data
  - https://knowledge.hubspot.com/object-settings/create-custom-objects
  - https://developers.hubspot.com/docs/api-reference/latest/crm/properties/guide
  - https://www.youtube.com/watch?v=05Omhc1PVkE
  - https://www.youtube.com/watch?v=Q9bXDKgec_I
  - https://www.youtube.com/watch?v=f_ZEL7j_P_I
  - https://www.youtube.com/watch?v=jjbylNd_ePk
updated: 2026-12-28
---

# Properties and naming

Properties are the fields on records. Bad property design is the most common reason HubSpot reports cannot be trusted: free text where a dropdown belonged, five fields that mean the same thing, nobody knowing which one automation writes to.

## What good looks like

1. **Reuse a default property before creating a custom one.** HubSpot's own checklist says to check the default contact, company, deal, ticket, lead, line item and product properties first (HubSpot KB: https://knowledge.hubspot.com/properties/create-and-edit-properties). Why: default properties are wired into tools (lifecycle, attribution, forecasting) and cannot be deleted by accident.
2. **Pick the field type for how the data will be used, not how it is typed.** If you will filter, segment, branch or report on it, use dropdown select, radio, checkbox, number, date or currency, not single-line text. (Consultant view, The Gist: choose dropdown select for fixed options and keep single-line text for genuinely free values, https://www.youtube.com/watch?v=Q9bXDKgec_I at 4:44 and 6:44)
3. **Internal names are permanent, labels are not.** You cannot edit a property's internal name or object type after creation (HubSpot KB: https://knowledge.hubspot.com/properties/create-and-edit-properties), and HubSpot tells integrations to use internal names because labels can change (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-custom-objects). Why: set the internal name deliberately in the editor before saving.
4. **Adopt a written naming convention.** Recommended (consultant practice, not HubSpot policy):
   - Label: plain words, Title Case, unit in brackets: "Requested Amount (AUD)", "System Size (kW)".
   - Internal name: lower snake_case with a short domain prefix: `fin_requested_amount`, `solar_system_size_kw`, `ops_data_source`.
   - Migrated or integration-owned fields get a source prefix and their own group: `ghl_` for GoHighLevel imports, `int_` for integration-written fields.
   - No dates, people's names or "new", "2", "final" in names.
   - Every property has a description: what it means, who or what writes it, allowed values.
   Why: agents and humans pick the right field on the first try, and stale fields are easy to find.
5. **Group properties by purpose.** Groups do not change how properties behave, but an admin who creates many properties needs them organized (Consultant view, The Gist, https://www.youtube.com/watch?v=Q9bXDKgec_I at 3:39). Suggested groups: Qualification, Deal economics, Site details, Marketing source, Integration (read only), Legacy (do not use).
6. **Put rules on the property itself.** The full property editor has a Rules tab for visibility and validation, and the options depend on field type (HubSpot KB: https://knowledge.hubspot.com/properties/create-and-edit-properties). HubSpot product staff describe property validation as defining "what an acceptable value is and what a nonacceptable value is", whether a rep or an integration writes it (HubSpot, Inside Smart CRM, INBOUND 2025, https://www.youtube.com/watch?v=f_ZEL7j_P_I at 7:05). Automatic formatting rules can also clean values (HubSpot KB: https://knowledge.hubspot.com/properties/automatic-formatting-for-property-rules).
7. **Require unique values where the real world is unique.** Loan application number, NMI or meter number on a Site record, ABN on an Australian company. The Gist shows the unique-values setting in the property editor (https://www.youtube.com/watch?v=Q9bXDKgec_I at 6:01). Why: HubSpot then blocks duplicates at entry and the field can be an import key. HubSpot caps how many unique-value properties an object can have; check the limit in the account before planning many.
8. **Use conditional logic instead of giant dropdowns.** On Professional or Enterprise you can make the options of one enumeration property depend on another (HubSpot KB: https://knowledge.hubspot.com/properties/set-up-conditional-options-for-properties). Multi-condition AND/OR property rules were in beta in October 2026 and "going to be in GA quite soon" (HubSpot properties team, Admin HUG, https://www.youtube.com/watch?v=05Omhc1PVkE at 15:30).
9. **Calculate, do not retype.** Calculation properties compute values from other properties; rollups aggregate associated records (min, max, count, sum, average, earliest, latest), optionally only for a given association label (HubSpot KB: https://knowledge.hubspot.com/properties/create-calculation-properties, last major update 2023). New in 2026: calculations can output an enumeration (dropdown) value, and more conditional functions are supported (HubSpot properties team, https://www.youtube.com/watch?v=05Omhc1PVkE at 6:28 and 7:46). Stage calculated properties track time in each pipeline stage automatically (HubSpot KB: https://knowledge.hubspot.com/properties/stage-calculated-properties).
10. **Write data entry instructions for every field an AI agent may fill.** The property editor has a Data entry instructions field; reps can open it, and HubSpot's agents use it "when making updates" (HubSpot properties team, https://www.youtube.com/watch?v=05Omhc1PVkE at 17:48). Smart data capture that writes to properties has a credit charge, and can run automated (no approval) or with approval (same video at 14:22).
11. **Delete or archive what nobody uses.** Consultants routinely cut 30 to 50 percent of properties in a cleanup (Consultant view, MergeYourData, https://www.youtube.com/watch?v=jjbylNd_ePk at 9:35) and flag properties filled on less than 5 percent of records (same video at 2:23). HubSpot's data quality tools list low-use and low fill-rate properties (see imports-exports-data-quality.md).

## Use cases

**Funding/loans sales team.** Deal properties: Requested Amount (currency), Product Type (dropdown: term loan, line of credit, equipment, merchant cash advance, SBA or government-backed), Use of Funds (dropdown), Monthly Revenue (currency), Business Start Date (date) feeding a calculation "Time in Business (months)", Credit Band (dropdown of ranges, not the exact score), Lead Setter (HubSpot user property, because the closer is the deal owner), Offer Amount, Factor Rate or Interest Rate (number, 2 to 4 decimals), Term (months), Commission (calculation: offer amount times commission rate). Conditional options: Product Type = Equipment shows Equipment Type options. Keep identity numbers and bank details out of normal properties: use Sensitive Data on Enterprise (HubSpot KB: https://knowledge.hubspot.com/account-security/store-sensitive-data) or keep them in the lender portal.

**Solar installer.** Deal: System Size (kW), Panel Count, Battery Included (dropdown Yes, No, Undecided rather than a checkbox, so "unknown" is visible), Inverter Brand (dropdown), Quote Version, Rebate Program (dropdown by state), STC Count (number). Site record (Listings or custom object): NMI (single-line text, unique), Roof Type (dropdown), Phase (dropdown single or three), Distributor (dropdown), Grid Approval Status (dropdown). Calculation: Price per Watt = Amount divided by (System Size times 1000). Rollup on contact: Total kW Installed across associated closed won deals.

**Migration from GoHighLevel.** Import GHL custom fields into a "GHL legacy" group with a `ghl_` prefix, map the ones that matter into clean HubSpot properties, then archive the legacy group after 60 to 90 days of no reads. (Consultant practice.)

## How to do it in HubSpot

**Create a property (UI).** Settings (gear) > Properties > Select an object > Create property. The basic editor takes a label and field type; the full editor adds Details (description, group, internal name), Field type (options, default value), Rules (visibility and validation) and Sensitive Data (Enterprise) (HubSpot KB: https://knowledge.hubspot.com/properties/create-and-edit-properties). You need Edit property settings permission. You can also clone a property (useful for complex calculations) or ask Breeze: "Create a dropdown property on contacts called Subscription level with the options Bronze, Silver, Gold and Platinum" (same KB).

**Create with data agent.** Data agent can create text, calculation, number, phone, enumeration, date, file, URL and HubSpot user properties from a description; give it field type, rules and validation in the prompt for best results (same KB). Review the generated internal name before saving.

**Conditional options.** Edit the dropdown property > Conditional options (Professional or Enterprise) (HubSpot KB: https://knowledge.hubspot.com/properties/set-up-conditional-options-for-properties).

**Calculations and rollups.** Create property > Field type Calculation (or Rollup); pick output type (number, currency, date, boolean, string, and now enumeration) and build the formula (HubSpot KB: https://knowledge.hubspot.com/properties/create-calculation-properties; https://www.youtube.com/watch?v=05Omhc1PVkE at 6:28).

**Field-level access.** Restrict who can view or edit a property (HubSpot KB: https://knowledge.hubspot.com/properties/restrict-view-edit-access-for-properties). Confirm the tier on the account.

**API route.**
- Properties API guide: https://developers.hubspot.com/docs/api-reference/latest/crm/properties/guide. Legacy paths (unsupported from Sept 2027): `GET/POST /crm/v3/properties/{objectType}`, `PATCH/DELETE /crm/v3/properties/{objectType}/{propertyName}`, `POST /crm/v3/properties/{objectType}/batch/create`, groups at `/crm/v3/properties/{objectType}/groups`. Use the 2026-09 dated version for new builds.
- Write enumeration values using the option's internal value, multi-checkbox values separated by semicolons, and date properties as midnight UTC.

**MCP and Agent CLI.** Read property definitions through MCP before writing any record. Create properties only from an approved spec; for more than a handful, generate a script or use the Agent CLI (beta) with dry-run, then confirm.

## Pitfalls

- **Required fields are not enforced everywhere.** Conditional stage properties show "when users manually create a record in or move a record to a specific stage" (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines). Imports, the API, workflows and integrations can still write records without them. Validate in automation too.
- **Some properties cannot be edited** (certain defaults, or properties in use in segments, workflows and other tools) (HubSpot KB: https://knowledge.hubspot.com/properties/create-and-edit-properties). Plan changes by checking usage first.
- **New custom properties start empty** unless a default value is set (same KB). Backfill before building reports on them.
- **Changing a field type or deleting dropdown options** on a property used in forms, workflows or reports can break those assets or leave orphaned values. Check the property's usage first.
- **Free text "Lead source" fields.** Use HubSpot's default source properties for attribution, and a dropdown for any custom source field.
- **AI-written properties cost credits** (smart properties, smart data capture). Admins can set a credit limit at which credit tools pause (Kyle Jepson, https://www.youtube.com/watch?v=-cKqb4CVzyE at 3:00). Budget before switching them on for every record.
- **Pre-2024 property guides** predate the redesigned property editor, calculation enumeration outputs and data entry instructions.

## Agent notes

- Read the property schema (type, fieldType, options, hasUniqueValue, calculated, readOnly) before every write. Never write to calculated, read-only or integration-owned properties.
- Use internal names in code, never labels. Store a property map per client.
- Check the description and data entry instructions; if they say "integration only" or "set by workflow", do not write manually.
- Deleting a property removes its values from every record. Treat delete and archive as high-impact: export the values first and get approval.
- Property creation is cheap, cleanup is expensive. Propose new properties as a spec (label, internal name, type, options, group, description, owner) and get a yes before creating.
- When you change values in bulk, set a source or batch tag (for example `ops_last_bulk_update = 2026-12-28 agent`) so changes can be found and reversed; HubSpot's property history shows previous values per record.

## Sources

- HubSpot KB, Create and edit properties: https://knowledge.hubspot.com/properties/create-and-edit-properties
- HubSpot KB, Property field types: https://knowledge.hubspot.com/properties/property-field-types-in-hubspot
- HubSpot KB, Set validation rules: https://knowledge.hubspot.com/properties/set-validation-rules-for-properties
- HubSpot KB, Conditional options: https://knowledge.hubspot.com/properties/set-up-conditional-options-for-properties
- HubSpot KB, Calculation properties (2023): https://knowledge.hubspot.com/properties/create-calculation-properties
- HubSpot KB, Stage calculated properties: https://knowledge.hubspot.com/properties/stage-calculated-properties
- HubSpot KB, Restrict view and edit access: https://knowledge.hubspot.com/properties/restrict-view-edit-access-for-properties
- HubSpot KB, Sensitive data: https://knowledge.hubspot.com/account-security/store-sensitive-data
- HubSpot developer docs, Properties API: https://developers.hubspot.com/docs/api-reference/latest/crm/properties/guide
- HubSpot properties team, Properties: New Features + Admin Q&A, Admin HUG, 2026-10-19: https://www.youtube.com/watch?v=05Omhc1PVkE
- HubSpot, Inside Smart CRM, INBOUND 2025: https://www.youtube.com/watch?v=f_ZEL7j_P_I
- The Gist, HubSpot CRM Properties: How to Build a Better Data Model, 2026: https://www.youtube.com/watch?v=Q9bXDKgec_I
- MergeYourData, 30-day cleanup, 2026: https://www.youtube.com/watch?v=jjbylNd_ePk
