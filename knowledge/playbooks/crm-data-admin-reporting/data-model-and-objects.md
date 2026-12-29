---
title: "Data model and objects: standard, object library, custom objects, associations and labels"
area: crm-data-admin-reporting
topics:
  - data-model
  - standard-objects
  - object-library
  - custom-objects
  - associations
  - association-labels
tiers:
  - "Any tier: contacts, companies, deals, tickets, leads; object library objects (appointments, courses, listings, services and others) can be activated on all tiers"
  - "Professional or Enterprise: custom association labels and filtering segments by label"
  - "Enterprise (any hub, or standalone Smart CRM Enterprise): custom objects"
sources:
  - https://knowledge.hubspot.com/data-management/use-the-data-model-builder
  - https://knowledge.hubspot.com/data-management/manage-your-data-model
  - https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
  - https://knowledge.hubspot.com/object-settings/set-limits-for-record-associations
  - https://knowledge.hubspot.com/object-settings/create-custom-objects
  - https://knowledge.hubspot.com/import-and-export/understand-the-import-tool
  - https://developers.hubspot.com/docs/api-reference/latest/crm/associations/associate-records/guide
  - https://legal.hubspot.com/hubspot-product-and-services-catalog
  - https://www.youtube.com/watch?v=3QMkpeEIooU
  - https://www.youtube.com/watch?v=-cKqb4CVzyE
  - https://www.youtube.com/watch?v=mYg8mQrp-Ek
  - https://www.youtube.com/watch?v=NK8k_s-wNkw
  - https://www.youtube.com/watch?v=mmmdmmv1bQA
  - https://www.youtube.com/watch?v=UNH5MYH_Z4A
updated: 2026-12-28
---

# Data model and objects

The data model is the set of objects (record types), the properties on them, and the associations between them. Every other admin decision (pipelines, segments, reports, automation, agent behavior) sits on top of it, so it is the first thing to get right and the most expensive thing to change later.

## What good looks like

1. **Use standard objects for what they were built for.** Contacts are people, companies are organizations, deals are revenue opportunities, tickets are service requests, leads are pre-deal qualification attempts. Why: HubSpot's tools (sales workspace, forecasting, attribution, help desk, lifecycle sync) are wired to these objects; bending one object into another role breaks those tools. (HubSpot Academy, Ashley Massicott, https://www.youtube.com/watch?v=mwtGIepbACM at 13:42)
2. **Check the object library before you build anything custom.** HubSpot ships ready-made objects you switch on: appointments, courses, listings and services were released in 2024 and are available on every tier and hub (Maggie Mirsky, HubSpot product lead for the data model, Admin HUG, https://www.youtube.com/watch?v=3QMkpeEIooU at 1:44). Projects, orders and carts are also importable objects (HubSpot KB: https://knowledge.hubspot.com/import-and-export/understand-the-import-tool). Why: activated objects come with default properties, pipelines and tool support, and they do not need Enterprise. (Consultant view: The Gist calls these "semi-default objects that you don't need Enterprise for", https://www.youtube.com/watch?v=mmmdmmv1bQA at 1:02)
3. **Decide property vs association vs custom object with one test: is it a separate thing with its own lifecycle, its own many-to-many relationships, or more than one per parent record?** If it is a single fact about a record, it is a property. If it is a relationship between two existing records, it is an association (optionally labeled). If there can be many of them per contact or deal and each needs its own fields, history and reporting, it is an object. Why: repeating fields like "Lender 1, Lender 2, Lender 3" on a deal cannot be reported on cleanly and run out the moment there is a fourth. (Consultant view: Kiwi Creative recommends custom objects when associations are "difficult to establish with the existing default objects", such as many license keys to many end users, https://www.youtube.com/watch?v=NK8k_s-wNkw at 1:29)
4. **Name the unique identifier (primary display property) of every custom object up front.** It is the only property the custom object wizard forces you to create, and it plays the role email plays for contacts and domain for companies (Kiwi Creative, https://www.youtube.com/watch?v=NK8k_s-wNkw at 3:56). Why: imports, dedupe and API upserts all key on it.
5. **Use association labels to say how records relate, not more properties.** Examples: Decision maker, Billing contact, Guarantor, Referring broker, Installer, Property owner. HubSpot allows up to 50 labels per object pair, a paired label (Manager and Employee) counts as one, and Super Admin permissions are needed to create labels (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels). Why: labels can be used in segments, workflow triggers and branches, and as an axis or filter in custom reports (same KB).
6. **Set association limits where the business has a real rule.** You can cap how many records of the other object a label can be used with (for example, one Primary borrower per deal) (HubSpot KB: https://knowledge.hubspot.com/object-settings/set-limits-for-record-associations). Why: limits stop data that is impossible in the real world.
7. **Document the model in the data model builder and keep it current.** Data Management > Data Model shows objects and how they connect; the Manage tab and a Limits view show usage against record, association, pipeline, property, association label and custom object limits; the Analysis tab shows create, update, delete and merge activity (Maggie Mirsky, https://www.youtube.com/watch?v=3QMkpeEIooU at 15:32; HubSpot KB: https://knowledge.hubspot.com/data-management/use-the-data-model-builder, published 2026-09-25). Why: agents and new admins read the model before they write.
8. **Design for reporting first.** Every object and association you add should answer a question someone will ask in a report. (Consultant view, Aptitude 8: a well structured data model "is going to ensure scalability... better reporting, better workflow automations", https://www.youtube.com/watch?v=mYg8mQrp-Ek at 2:50)

## Use cases

**Funding/loans sales team (setters and closers, multiple lenders).**
- Contact = the business owner or applicant. Company = the business being funded. Lead = each qualification attempt by a setter (a business that applied twice in a year gets two leads, one contact). Deal = the funding opportunity a closer works.
- Lenders: model each lender as a company record with a "Company type = Lender" property, then associate the lender company to the deal with labels such as "Submitted to", "Offer received from", "Funded by". Labels are many-to-many and reportable.
- Limitation: association labels cannot carry their own fields (offer amount, factor rate, term, decision date per lender). If the team needs those per submission, the clean model is a custom object "Lender submission" (Enterprise) associated to the deal and the lender company. Without Enterprise, keep the accepted offer's terms on the deal and log the other offers as notes or as a small set of deal properties for the best two offers. This tradeoff is a modeling judgment, not HubSpot guidance.
- Brokers and referral partners: a company or contact with a "Referring partner" label to the deal, so commission reports can group by partner.

**Solar installer (residential and commercial, Australia).**
- Contact = homeowner or site contact. Company = commercial customer or builder. Deal = the sale (quote to signed contract).
- The physical site (address, roof type, phase, meter number such as the NMI, distributor) is its own thing: one homeowner can own two sites, and a site outlives a sale (repairs, battery add-on years later). Activate the Listings object for sites, or build a custom "Site" object on Enterprise. Associate site to contact (label "Owner", "Tenant"), to deal, and to tickets.
- Installation work after the sale: use the Projects or Appointments object (or tickets for service and warranty) rather than piling install stages onto the sales pipeline.
- Equipment (panels, inverters, batteries): products and line items on the deal for what was sold; a custom "Asset" object only if you track serial numbers and warranties per unit.

## How to do it in HubSpot

**See and plan the model (UI).**
1. Go to Data Management > Data Model (in some accounts under More). The Intro tab offers AI suggestions; the Manage tab lists objects; all users can view it, but edits need Super Admin (HubSpot KB: https://knowledge.hubspot.com/data-management/use-the-data-model-builder).
2. Check the Limits view before adding objects, labels or pipelines (Maggie Mirsky, https://www.youtube.com/watch?v=3QMkpeEIooU at 15:32).

**Activate an object library object (UI).** Settings > Data Management > Objects, or Data Model > Object library; open the object (for example Listings), review its default properties with Details, then activate it (Maggie Mirsky, https://www.youtube.com/watch?v=3QMkpeEIooU at 1:44). Activation is effectively permanent for planning purposes; confirm with the client before switching on.

**Create a custom object (UI, Enterprise).** Data Management > Data Model > Edit data model > the + icon next to All objects > Custom object. Enter singular and plural names and a description, the primary display property (its type, its internal name, and whether it must be unique, for example Order number), and optional secondary display properties, then Create. Internal names cannot be edited after the object is created (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-custom-objects). Breeze Assistant can also create objects from a prompt such as "Create a jobs object" (HubSpot KB: https://knowledge.hubspot.com/data-management/use-the-data-model-builder).

**Define the custom object's associations before records can be linked.** Data Model > Edit Data Model > graph view > search the object > three dots > View all associated objects > add association icon > pick the object > Create (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-custom-objects).

**Create association labels (UI).** Data Management > Data Model > Edit Data Model > graph view > search the object > View all associated objects > three dots on the other object > Create association label. Choose a single label or a pair, name it, optionally edit the internal name (cannot be changed after creation), then set label limits (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels). Labels can also be set in bulk by import (same KB).

**API route.**
- Custom object schemas: legacy `GET/POST /crm/v3/schemas` (unsupported from Sept 2027); prefer the 2026-09 dated version for new code and check the reference for the exact path.
- Association labels: legacy `GET/POST /crm/v4/associations/{fromObjectType}/{toObjectType}/labels`; create labeled associations with the associations API using the label's association type ID, which you can copy from View API details on the label (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels; developer guide: https://developers.hubspot.com/docs/api-reference/latest/crm/associations/associate-records/guide).
- Always address objects by objectTypeId (for example `0-1` contacts, `0-2` companies, `0-3` deals, `0-5` tickets, custom objects `2-xxxx`) or the fully qualified name, not a bare name like "services". HubSpot-created objects can clash with a custom object of the same name (Maggie Mirsky, https://www.youtube.com/watch?v=3QMkpeEIooU at 48:28).

**MCP and Agent CLI route.** The remote HubSpot MCP server (https://mcp.hubspot.com) can read and write records and associations within the connecting user's permissions. Use it for reads, spot fixes and single-record association changes. Use the HubSpot Agent CLI (beta, binary `hubspot`) with dry-run first for bulk association or label backfills. Schema changes (new objects, labels) are admin decisions: do them in the UI or a reviewed API script, ideally tested in a standard sandbox first.

## Pitfalls

- **Custom object limits are not one number.** The service limits catalog lists Enterprise at 10 custom object definitions and 1,000,000 custom object records in one table, while another table on the same catalog lists 20 definitions and 1,500,000 records (likely a higher tier or add-on). Kiwi Creative's 2024 video says "up to 10 custom objects... up to 1 million total records" (https://www.youtube.com/watch?v=NK8k_s-wNkw at 0:16). Read the live account's Data Model Limits view instead of quoting a number.
- **Custom objects are Enterprise, but no longer only via Sales or Marketing Hub Enterprise.** Kyle Jepson notes that custom objects and sandboxes historically required a Pro or Enterprise Sales or Marketing Hub purchase, and that standalone Smart CRM Professional and Enterprise pricing now exists for these features (https://www.youtube.com/watch?v=-cKqb4CVzyE at 3:31). Check what the client actually owns.
- **Association labels cannot store data.** A label says "Funded by"; it cannot hold "funded amount". Put per-relationship data on an object.
- **Label internal names are permanent.** Pick API-safe internal names (snake_case) before saving (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels).
- **Deleting a label cannot be undone,** and labels in use must be removed from records and tools first (same KB).
- **Do not rebuild an object HubSpot already ships.** A custom "Appointments" or "Projects" object duplicates a library object and can confuse API calls that use names (rule above, 48:28).
- **HubSpot's own two "bad custom object" examples:** separate Parents and Teachers objects (they are all contacts; use a Contact type property instead, because a person can be both and bulk marketing email only goes to contacts) and a custom Notes object (do not replace activities) (HubSpot KB: https://knowledge.hubspot.com/object-settings/create-custom-objects). The same page warns that deal attribution reports and the forecast tool work only on deals, so do not move revenue onto a custom object.
- **Deleting a custom object cannot be undone,** and an object in use by tools cannot be deleted until those references are removed (same KB).
- **Advice on custom objects from before 2024** predates the object library and the data model builder redesign; check dates on any guide you follow.

## Agent notes

- Before any write, read the model: list objects and schemas, association types and labels, and the Limits view. Record objectTypeIds in the client's notes.
- Confirm tier before proposing custom objects or labels. Free and Starter accounts cannot use custom labels or custom objects.
- Treat these as irreversible or high-impact, and require explicit human approval: creating or deleting a custom object, activating a library object, deleting association labels, changing label limits, mass re-association.
- Association writes count against rate limits (100 or 190 requests per 10 seconds per app or service key, and the account's daily cap). Use batch association endpoints, not one call per pair.
- When a record has several associations of the same type, read labels before acting; "the contact on the deal" is ambiguous without a label such as Primary borrower.
- Log every schema change (what, why, who approved) in the client's change log; the audit log will show the actor, but not the reason.

## Sources

- HubSpot KB, Use the data model builder (published 2026-09-25): https://knowledge.hubspot.com/data-management/use-the-data-model-builder
- HubSpot KB, Create and use association labels: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
- HubSpot KB, Set limits for record associations: https://knowledge.hubspot.com/object-settings/set-limits-for-record-associations
- HubSpot KB, Understand the import tool (object list): https://knowledge.hubspot.com/import-and-export/understand-the-import-tool
- HubSpot developer docs, Associations guide: https://developers.hubspot.com/docs/api-reference/latest/crm/associations/associate-records/guide
- HubSpot Products and Services Catalog (limits): https://legal.hubspot.com/hubspot-product-and-services-catalog
- Maggie Mirsky (HubSpot), HubSpot's Data Model, Admin HUG, 2025-05-21: https://www.youtube.com/watch?v=3QMkpeEIooU
- Kyle Jepson (HubSpot), Admin Essentials, INBOUND 2025: https://www.youtube.com/watch?v=-cKqb4CVzyE
- Ashley Massicott (HubSpot Academy), CRM setup 2026: https://www.youtube.com/watch?v=mwtGIepbACM
- Aptitude 8, How Custom Objects Unlock Real HubSpot Scale, 2025: https://www.youtube.com/watch?v=mYg8mQrp-Ek
- Kiwi Creative, Custom Objects: When to Build and How, 2024 (limits outdated): https://www.youtube.com/watch?v=NK8k_s-wNkw
- The Gist, HubSpot Data Hub Explained, 2026: https://www.youtube.com/watch?v=mmmdmmv1bQA
- HubSpot Hacks, Association Labels, 2025: https://www.youtube.com/watch?v=UNH5MYH_Z4A
