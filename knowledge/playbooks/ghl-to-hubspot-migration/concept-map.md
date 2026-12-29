---
title: GoHighLevel to HubSpot concept map
area: ghl-to-hubspot-migration
topics: [concept-map, data-model, sms, calling, workflows, funnels, agency, saas-mode, snapshots, ai-agents, tiers]
tiers: [free, starter, professional, enterprise, add-ons]
sources:
  - https://knowledge.hubspot.com/import-and-export/import-objects
  - https://knowledge.hubspot.com/sms/send-and-receive-sales-and-service-sms-messages
  - https://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
  - https://legal.hubspot.com/hubspot-product-and-services-catalog/add-ons
  - https://www.hubspot.com/pricing/sales
  - https://knowledge.hubspot.com/integrations/supported-apps-for-hubspot-smart-transfer
  - https://help.gohighlevel.com/support/solutions/articles/48001238482-how-to-export-contacts-into-a-csv-
  - https://www.gohighlevel.com/pricing
updated: 2026-12-28
---

# GoHighLevel to HubSpot concept map

An honest, row-by-row map of every GoHighLevel (GHL, HighLevel) concept to its closest HubSpot equivalent, what HubSpot tier it needs, how close the match is, and what to do about the gap. Checked 28 Dec 2026.

How to read it:

- **Match**: `same` (works the same way), `close` (same job, different shape), `workaround` (no direct feature, but a reasonable pattern exists), `missing` (no HubSpot equivalent found in the docs checked).
- **Approach**: `native` (use the HubSpot feature), `marketplace` (HubSpot App Marketplace integration), `custom` (custom code, API or workflow webhooks), `keep in GHL` (GHL stays the system for that job).
- **Tier** is the lowest HubSpot tier the cited page names. Many features also need a specific seat type (Sales or Service seat) and some need add-ons. Prices are in `when-to-keep-ghl.md`.
- Every HubSpot claim links to a HubSpot KB, developer doc, pricing or catalog page (reference links at the bottom). Consultant opinions are labelled as such.
- GHL side: the capability list comes from the ghl-super-hub toolkit (docs/CAPABILITIES.md, docs/API-INVENTORY.md, ghl_hub/dashboard.py and skills/), which is built from HighLevel's pinned public API specs and help center.

Important global facts before the table:

1. **There is no automatic GHL to HubSpot path inside HubSpot.** HubSpot Smart Transfer (HubSpot's guided migration tool) supports only Account Engagement/Pardot, ActiveCampaign, Copper, Dynamics 365, Freshdesk, Keap, Mailchimp, Marketo, monday.com, Pipedrive, Salesforce, Zendesk and Zoho CRM. GoHighLevel is not on the list ([kb-smart-transfer], [kb-smart-transfer-apps]). The route is export from GHL (UI CSV and API) and import into HubSpot (import tool or Imports API), or a third-party migration app.
2. **HubSpot has no tags.** HubSpot's own Smart Transfer maps "tags on contacts to a custom contact property" for Keap, ActiveCampaign and Pardot ([kb-smart-transfer-apps]). Do the same for GHL tags.
3. **GHL's contact CSV is not a full export.** HighLevel's help center says the CSV contains only the columns visible in the contacts table, notes over 255 characters may be truncated, and exports do not include automation history such as past emails and SMS logs ([ghl-export]). Lead history has to come out through the GHL API.
4. **GHL workflows cannot be exported.** The GHL public API exposes only a workflow list (one GET operation in the `workflows` domain of the pinned spec, ghl-super-hub docs/API-INVENTORY.md). Consultant Meticulosity states the same: steps, triggers, waits and branches are not retrievable by any endpoint ([meticulosity], consultant opinion). Every workflow is rebuilt by hand.

## Main concept map

| # | GHL concept | HubSpot equivalent | HubSpot tier needed | Match | Recommended approach for gaps |
|---|---|---|---|---|---|
| 1 | **Agency** (one agency account that owns many client sub-accounts, white label, rebilling) | No agency layer. Closest: separate HubSpot accounts per business, linked with **multi-account management** (Enterprise feature that lets several accounts share assets and data) and **multi-account workflows** ([kb-multi-account], [kb-multi-account-wf]). Agencies work in client accounts as HubSpot Solutions Partners. | Enterprise for multi-account management | workaround | **keep in GHL** if you run an agency or resell software. In HubSpot, treat each business as its own account. |
| 2 | **Sub-account / location** | A separate **HubSpot account** (portal) per business, or **Brands** (Brands add-on) inside one account to separate brands for social, meetings and content ([kb-social-connect] notes the Brands add-on on Marketing Hub Enterprise; [kb-meetings-manage] filters scheduling pages by brand). | Any tier (separate accounts); Marketing Hub Enterprise plus Brands add-on for brands | close | **native**. Decide early: one HubSpot account per legal business is simplest. Merge sub-accounts only if the same team sells to the same people. |
| 3 | **Contacts** | **Contacts** object (`0-1`) ([dev-objects]). HubSpot de-duplicates contacts on email ([kb-import-format]). | Free | same | **native**. Contacts without email need a unique ID property to avoid duplicates (see playbook). |
| 4 | **Companies / businesses** | **Companies** object (`0-2`), de-duplicated on domain ([dev-objects]). GHL keeps company data on the contact; HubSpot wants a separate record plus an association. | Free | close | **native**. Split company fields out of the contact export and associate on import. |
| 5 | **Tags** | No tag feature. Use a **multi-checkbox contact property** plus **segments** (lists) built on it. HubSpot's Smart Transfer uses exactly this pattern for other tools ([kb-smart-transfer-apps]). | Free | workaround | **native** workaround. Rationalize tags first; turn meaningful ones into real properties (for example `lead_source`, `funding_product`). |
| 6 | **Custom fields** | **Properties** on each object (contact, company, deal and so on). Create them before import; dropdown values must match exactly ([kb-import-format]). | Free (property limits grow with tier) | same | **native**. Map field by field in a spreadsheet; include picklist values. |
| 7 | **Custom values** (location-wide merge values such as `{{custom_values.calendar_link}}`) | No account-wide merge-value store found in the KB pages checked. Personalization in HubSpot uses tokens from record properties (contact, company, deal, owner). | n/a | missing | **workaround**: hard-code values in templates, or keep values on the owner or company record and use their tokens. Inventory every custom value before rebuilding templates (GHL API: `GET /locations/{locationId}/customValues`). |
| 8 | **Smart lists** | **Segments** (renamed from lists; active or static) and saved views on index pages ([kb-segments]). | Free (limits by tier) | close | **native**. Rebuild the smart lists setters actually use as segments and saved views. |
| 9 | **Opportunities and pipelines** | **Deals** in **deal pipelines**. A deal needs a name, a pipeline and a stage that already exists ([dev-objects]). GHL keeps an Open/Won/Lost/Abandoned status next to the stage; in HubSpot the outcome is a stage (consultant WeekCRM: decide where Won, Lost and Abandoned land before import, [weekcrm]). | Free (multiple pipelines on paid tiers; check your tier) | close | **native**. Create pipelines and stages first, then import deals with associations. |
| 10 | **Lead qualification by setters** (often a GHL pipeline or tag stage before an opportunity exists) | **Leads** object: tracks a contact or company through qualification and closes as qualified or disqualified ([kb-objects], [kb-leads]). Used in the Sales Workspace. | Sales Hub Professional | close | **native** if you buy Sales Hub Pro. Otherwise use lead status plus a setter pipeline. |
| 11 | **Calendars** (booking calendars, round robin, group) | **Meetings scheduling pages**: one-on-one, group and round robin. Team pages need Sales Hub or Service Hub Starter or higher and an assigned Sales or Service seat for each person ([kb-meetings]). | Free for personal links; Starter for team (round robin) pages | close | **native**. Replace every GHL booking link in ads, emails and texts; redirect old links. Import past appointments as meeting activities. |
| 12 | **Conversations** (unified inbox: SMS, email, FB, IG, WhatsApp, webchat, calls) | **Conversations inbox** and **help desk** with connected channels: email, chat, Facebook Messenger, WhatsApp (Marketing or Service Hub Pro), marketing SMS (Marketing Hub Pro plus SMS add-on), service SMS (Sales or Service Hub Pro), calling ([kb-inbox-channels], [kb-whatsapp]). | Free inbox; Pro for WhatsApp and SMS channels | close | **native** plus add-ons. Old GHL conversation history does not move into the inbox; log it on the timeline instead (playbook, step 5). |
| 13 | **SMS** (two-way texting from any plan, bulk SMS, SMS in workflows) | Three HubSpot SMS products, all on Twilio: (a) **Sales and Service SMS add-on**, $75/month, Sales Hub or Service Hub Pro or Enterprise, 1:1 texting from the record or call remote ([kb-sms-sales], [cat-addons]); (b) **Marketing SMS long code add-on**, $75/month, Marketing Hub Pro or Enterprise, for campaigns and workflows to opted-in marketing contacts ([kb-sms-create], [kb-sms-workflows]); (c) **Transactional SMS add-on**, $75/month ([cat-addons]). Limits: US numbers only, not for sole proprietors, no outgoing MMS from reps, a rep must reply and create a contact within 48 hours of a customer's first text, 3 numbers on Pro and 5 on Enterprise for sales and service SMS ([kb-sms-sales], [kb-sms-register]). | Pro plus add-on | workaround (weaker than GHL for SMS-first teams) | **native** for light 1:1 texting; **marketplace** (Aircall, JustCall, Salesmsg, Sakari, Kixie, Quo and others) for SMS-heavy teams ([mkt-sms]); **keep in GHL** if SMS blasting is the core channel. See the lending warning below. |
| 14 | **Phone system** (LC Phone numbers, IVR, call recording, number pools) | **HubSpot calling**: HubSpot-provided numbers powered by Twilio (Sales Hub Starter 1 number and 500 minutes, Pro up to 3 numbers and 3,000 minutes, Enterprise up to 5 numbers and 12,000 minutes per the pricing page) ([pricing-sales], [kb-calling-setup]); call routing, work hours and voicemail ([kb-call-routing]); **number porting into HubSpot**, 2 to 4 weeks for US numbers, and ports from other Twilio-based platforms are "porting transfers" with no LOA ([kb-port]); or a **calling app** from the Marketplace ([kb-calling-apps], [mkt-calling]). | Starter (1 number); Pro for more numbers, minutes, transcription | close | **native** for basic calling; **marketplace** for power dialers, number pools or local presence. |
| 15 | **Email campaigns** | **Marketing emails** sent to **marketing contacts**, which drive the Marketing Hub bill. Tier upgrades happen automatically when you exceed the limit ([kb-mkt-contacts]). | Marketing Hub Starter or higher | close | **native**. Import contacts as non-marketing by default and promote only those you will email. |
| 16 | **Workflows and triggers** | **Workflows** (Sales Hub Starter: up to 50 with restricted triggers and actions; Pro: up to 300; Enterprise: up to 1,000) ([pricing-sales]). Workflow builder now lives under Agents > Agent Hub > Workflows in the navigation ([kb-webhooks]). **Sequences** for rep cadences (Sales or Service Hub Pro, assigned seat) ([kb-sequences]). | Starter (limited); Pro for real automation | close (rebuild only) | **native**, rebuilt by hand. GHL workflow logic cannot be exported (global fact 4). |
| 17 | **Funnels** (multi-step funnels, order bumps, upsells, one-click checkout) | **Landing pages** (Content Hub or Marketing Hub), **forms**, and **payment links** for checkout ([pricing-content], [kb-commerce]). No multi-step funnel builder with order bumps or one-click upsells was found in the docs checked. | Content Hub Starter or higher for pages | workaround | **keep in GHL** for sales funnels with upsells, or rebuild as landing pages plus payment links. GHL funnel content cannot be exported to another platform ([meticulosity], consultant). |
| 18 | **Websites** | **Content Hub** website pages, themes and SEO tools ([pricing-content]). | Content Hub Starter or higher | close | **native** rebuild with a URL redirect map. |
| 19 | **Forms** | **HubSpot forms**, available on all plans ([kb-forms]). | Free | same | **native**. Add a separate, unchecked SMS consent checkbox if you will text ([kb-sms-register]). |
| 20 | **Surveys** | **Custom feedback surveys**, CSAT, NPS and support surveys in Service Hub ([kb-surveys]); for lead-capture style surveys, use multi-step forms. | Service Hub Pro (surveys) | close | **native**. Most GHL "surveys" in lead funnels are really qualification forms; rebuild as forms. |
| 21 | **Blogs** | **HubSpot blog** (all plans, more features on paid tiers) ([kb-blog]). | Free | same | **native**. Import posts or rebuild; redirect URLs. |
| 22 | **Memberships / communities** | **Memberships** (gated content for logged-in contacts) in Content Hub Professional ([pricing-content], [hs-memberships]). No community feature (groups, channels, posts) was found in the docs checked. | Content Hub Pro (memberships) | workaround (memberships) / missing (communities) | **keep in GHL** (or a dedicated community tool) for communities. |
| 23 | **Courses** | HubSpot has a **Courses CRM object** (`0-410`) to store course records via API ([dev-courses]), not a course-delivery product with lessons, drip and learner progress in the docs checked. | API object (check tier in your account) | missing (delivery) | **keep in GHL** or use an LMS from the Marketplace; sync enrollment to HubSpot properties. |
| 24 | **Affiliates** (affiliate manager, commissions, payouts) | No affiliate manager found in the docs checked. | n/a | missing | **marketplace** (search "affiliate" in the App Marketplace) or **keep in GHL**. |
| 25 | **Invoices, payments, products** | **Commerce tools**: invoices, payment links, quotes and subscriptions, paid through HubSpot payments or Stripe ([kb-commerce], [kb-invoices]). Products and line items are CRM objects ([dev-objects]). HubSpot's pricing pages now also list a "Revenue Hub" (consultants say it replaced the Commerce Hub name; verify in your account). | Free commerce tools; paid tiers for more features | close | **native**. Re-create products first; import historical payments as notes or a custom property summary unless you need line-level history. |
| 26 | **Reputation / reviews** (Google review requests, review replies) | No Google review management feature found. HubSpot has customer feedback surveys (CSAT, NPS) in Service Hub Pro ([kb-surveys]). | Service Hub Pro (surveys only) | missing (reviews) | **keep in GHL** or **marketplace** review tool. |
| 27 | **Social planner** | **Social tool**: connect Facebook, Instagram, LinkedIn, Reddit, TikTok, X and YouTube; schedule and publish ([kb-social-connect], [kb-social-posts]). | Marketing Hub Pro | close | **native** if you buy Marketing Hub Pro; otherwise keep GHL or a scheduler. |
| 28 | **Snapshots** (copy a whole account setup into another account; sell them) | No equivalent. Closest: **standard sandboxes** (Enterprise; copy supported assets into a test account and deploy changes back; legacy sandboxes unsupported since 30 Apr 2026) ([kb-sandbox]); **multi-account management** to share assets across your own accounts (Enterprise) ([kb-multi-account]). | Enterprise | missing | **keep in GHL** for productized setups. Take a GHL snapshot as GHL-side insurance only; it imports only into GHL ([meticulosity], consultant). |
| 29 | **SaaS mode** (resell the platform under your brand with rebilling) | No equivalent; HubSpot accounts are not white-label resellable. GHL lists SaaS mode on its $497/month Founder plan ([ghl-pricing]). | n/a | missing | **keep in GHL**. |
| 30 | **Custom objects** | **Custom objects** ([kb-custom-objects]). | Enterprise (any hub) | close (tier jump) | **native** on Enterprise; on Pro, model with deals, leads, tickets or properties. |
| 31 | **Associations** (GHL associations between contacts, opportunities, companies, custom objects) | **Associations** between any objects, with **association labels** (for example Buyer, Co-signer) on Pro and Enterprise tiers of several hubs ([kb-assoc-labels]). Imports can create associations from a shared key column ([kb-import-objects], [kb-sample-files]). | Free (associations); Pro (labels) | same / better | **native**. Use labels for guarantors or co-applicants on funding deals. |
| 32 | **Users / permissions** | **Users**, **seats** (Core, Sales, Service) and **permissions**; for example a rep can be limited to contacts they own ([kb-permissions], [kb-add-users]). | Free (users); paid seats for paid tools | close | **native**. Setters and closers need Sales seats for sequences, team meetings and calling numbers ([kb-sequences], [kb-meetings], [kb-calling-setup]). |
| 33 | **Private integration tokens** (GHL location or agency API token) | Per the verified list for this repo: legacy private apps cannot be created since 26 Oct 2026; use **Service Keys** (beta, REST only) or **project-based apps**; the remote HubSpot MCP server (OAuth) is GA with writes. | Any | close | **native**. Use read-only scopes on the GHL side during discovery. |
| 34 | **Webhooks** (GHL webhook workflow action, inbound webhook trigger, app webhooks) | Workflow **Send a webhook** action (POST or GET) ([kb-webhooks]) and **Webhook event is received** trigger (Data Hub Pro or Smart CRM Pro listed) ([kb-webhook-trigger]); app webhook subscriptions for developers. | Pro for workflows; Data Hub or Smart CRM Pro for webhook triggers | close | **native** or **custom**. |
| 35 | **AI Employee / Conversation AI** (AI that answers SMS, chat, books appointments) | **Breeze Customer Agent** (Professional or Enterprise; 50 HubSpot Credits per resolved text conversation) ([kb-adopt-ai], [kb-customer-agent]); SMS, calling and WhatsApp channels need Pro for the relevant hub ([kb-customer-agent-deploy]). **Prospecting agent** (Starter or higher) and **Inbound agent** (beta, lead qualification, 100 to 1,000 credits per lead) ([kb-adopt-ai], [cat-main]). | Pro plus credits | close (support-first, not SMS-sales-first) | **native** for support and inbound qualification; **marketplace** SMS apps with AI booking agents (Salesmsg advertises AI agents that book through HubSpot Meetings, [mkt-salesmsg]); **keep in GHL** for SMS appointment-setting bots. |
| 36 | **Voice AI** (AI phone agent) | **Customer agent voice** is in beta at 50 credits per minute of voice conversation per HubSpot's product catalog ([cat-main]). | Pro plus credits (beta) | workaround (beta) | **keep in GHL** or a marketplace voice vendor until the beta is GA and tested. |

## Record and history map (what the setters lost)

This is the part that bites in a partial migration: contacts and deals move, the timeline does not.

| GHL data | Where it lives in GHL | How to get it out | HubSpot target | How to load it |
|---|---|---|---|---|
| Contact fields and tags | Contacts | UI CSV (show all columns first) ([ghl-export]); API `POST /contacts/search` | Contact properties | Import tool or Imports API ([kb-import-objects], [dev-imports]) |
| Notes (full text) | Contact notes | API `GET /contacts/{contactId}/notes` (CSV export truncates notes over 255 characters, [ghl-export]) | **Notes** activities (`0-46`) | Import tool supports notes since the 2025 import update ([hs-import-blog]); or Notes API ([dev-notes]) |
| Tasks | Contact tasks | API `GET /contacts/{contactId}/tasks`, `POST /locations/{locationId}/tasks/search` | **Tasks** | Import or API ([kb-log-activities]) |
| Appointments | Calendars | API `GET /calendars/events`, `GET /contacts/{contactId}/appointments` | **Meetings** activities (`0-47`) | Import or API |
| SMS, WhatsApp, FB/IG message history | Conversations | API `GET /conversations/messages/export` (cursor pagination, filter by contact, channel, date), `GET /conversations/{conversationId}/messages` (pinned GHL spec) | **Communications** object (`0-18`) with `hs_communication_channel_type` = `SMS`, `WHATS_APP` or `LINKEDIN_MESSAGE` ([dev-communications]); or one note per thread | Communications API, `POST /crm/objects/2026-09/communications` with an association to the contact ([dev-communications]) |
| Email history | Conversations (email) | API `GET /conversations/messages/email/{id}` per message | **Emails** activities (`0-49`, need `hs_timestamp` and `hs_email_direction`) ([dev-objects]) | Import or Emails API |
| Call logs, recordings, transcripts | Conversations (call messages) | API recording and transcription endpoints per message (pinned GHL spec) | **Calls** activities (`0-48`) ([dev-calls]) | Calls API; store recording files you must keep outside GHL before the account closes |
| Opportunities | Opportunities | UI export (Opportunities, three-dot menu, Export) ([ghl-opps-faq]); API `GET /opportunities/search` | **Deals** | Import with contact association |
| Form and survey submissions | Sites | API `GET /forms/submissions`, `GET /surveys/submissions` | Contact properties or notes | Import; HubSpot cannot recreate historical form submission events |
| Payments and invoices | Payments | API `GET /payments/transactions`, invoices endpoints | Invoices, or a note and summary properties | Import or Commerce APIs; decide how much line-level history you need |
| Workflows | Automation | Names and status only via API; logic by screenshots in the UI | Workflows and sequences | Rebuild by hand |

## Lending and credit warning for SMS (applies to GHL and HubSpot alike)

HubSpot's SMS runs on Twilio and tells you to check Twilio's forbidden categories before registering ([kb-sms-register]). Twilio's list for US and Canada forbids "high-risk financial services" including **new loan soliciting** and **third-party loans** ("third-party" means any party other than the one that services the loan), and says **credit or debt repair, debt consolidation and debt reduction are prohibited even with first-party consent**; first-party loan content is allowed only when it is not promotional ([twilio-forbidden], [twilio-30862], [twilio-30870]). HubSpot's registration form asks whether you are a financial institution doing direct, first-party lending ([kb-sms-register]). A business-funding broker or a credit-repair offer may not get promotional SMS approved on any carrier-compliant route, in GHL or HubSpot. Get a compliance read before buying SMS add-ons or porting numbers. This is not legal advice.

## Reference links

HubSpot (official):

[kb-smart-transfer]: https://knowledge.hubspot.com/integrations/transfer-data-from-other-apps-using-hubspot-smart-transfer
[kb-smart-transfer-apps]: https://knowledge.hubspot.com/integrations/supported-apps-for-hubspot-smart-transfer
[kb-import-format]: https://knowledge.hubspot.com/import-and-export/set-up-your-import-file
[kb-import-objects]: https://knowledge.hubspot.com/import-and-export/import-objects
[kb-sample-files]: https://knowledge.hubspot.com/import-and-export/sample-import-files
[hs-import-blog]: https://blog.hubspot.com/customers/everything-you-need-to-know-new-hubspot-import
[dev-imports]: http://developers.hubspot.com/docs/api-reference/latest/crm/imports/guide
[dev-objects]: http://developers.hubspot.com/docs/api-reference/latest/crm/using-object-apis
[dev-communications]: https://developers.hubspot.com/docs/api-reference/latest/crm/objects/communications/guide
[dev-calls]: https://developers.hubspot.com/docs/api-reference/latest/crm/activities/calls/guide
[dev-notes]: https://developers.hubspot.com/docs/api-reference/latest/crm/activities/notes/guide
[dev-courses]: https://developers.hubspot.com/docs/api-reference/latest/crm/objects/courses/guide
[kb-log-activities]: https://knowledge.hubspot.com/records/manually-log-activities-on-records
[kb-objects]: https://knowledge.hubspot.com/records/understand-objects
[kb-leads]: https://knowledge.hubspot.com/records/create-leads
[kb-segments]: https://knowledge.hubspot.com/segments/create-active-or-static-lists
[kb-meetings]: https://knowledge.hubspot.com/meetings-tool/create-and-edit-scheduling-pages
[kb-meetings-manage]: https://knowledge.hubspot.com/meetings-tool/manage-scheduling-pages
[kb-inbox-channels]: https://knowledge.hubspot.com/inbox/connect-channels-to-the-conversations-inbox
[kb-whatsapp]: https://knowledge.hubspot.com/inbox/connect-a-whatsapp-channel-to-the-conversations-inbox
[kb-sms-sales]: https://knowledge.hubspot.com/sms/send-and-receive-sales-and-service-sms-messages
[kb-sms-register]: https://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
[kb-sms-create]: https://knowledge.hubspot.com/sms/create-and-send-sms-messages
[kb-sms-workflows]: https://knowledge.hubspot.com/sms/send-automated-sms-messages-using-workflows
[cat-addons]: https://legal.hubspot.com/hubspot-product-and-services-catalog/add-ons
[cat-main]: https://legal.hubspot.com/hubspot-product-and-services-catalog
[pricing-sales]: https://www.hubspot.com/pricing/sales
[pricing-content]: https://www.hubspot.com/pricing/content
[kb-calling-setup]: https://knowledge.hubspot.com/calling/manage-phone-numbers-registered-for-calling
[kb-call-routing]: https://knowledge.hubspot.com/calling/configure-call-routing-work-hours-and-voicemail
[kb-port]: https://knowledge.hubspot.com/calling/port-out-a-hubspot-phone-number
[kb-calling-apps]: https://knowledge.hubspot.com/calling/integrate-a-third-party-calling-provider-with-hubspot
[kb-mkt-contacts]: https://knowledge.hubspot.com/account/understand-marketing-contacts-billing
[kb-webhooks]: https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows
[kb-webhook-trigger]: https://knowledge.hubspot.com/workflow/set-webhook-event-triggers-with-agent-hub-workflows
[kb-sequences]: https://knowledge.hubspot.com/sequences/create-and-edit-sequences
[kb-commerce]: https://knowledge.hubspot.com/get-started/collect-payments-with-commerce-tools
[kb-invoices]: http://knowledge.hubspot.com/invoices/create-invoices
[kb-forms]: https://knowledge.hubspot.com/forms/create-and-edit-forms
[kb-surveys]: https://knowledge.hubspot.com/customer-feedback/create-a-custom-survey
[kb-blog]: https://knowledge.hubspot.com/blog/create-and-publish-blog-posts
[hs-memberships]: https://www.hubspot.com/products/cms/memberships
[kb-social-connect]: https://knowledge.hubspot.com/social/connect-your-social-media-accounts-to-hubspot
[kb-social-posts]: https://knowledge.hubspot.com/social/create-and-publish-social-posts
[kb-sandbox]: https://knowledge.hubspot.com/account-management/deploy-sandbox-changes-to-production
[kb-multi-account]: https://knowledge.hubspot.com/account-management/set-up-multi-account-management
[kb-multi-account-wf]: https://knowledge.hubspot.com/account-management/create-multi-account-workflows
[kb-custom-objects]: https://knowledge.hubspot.com/object-settings/create-custom-objects
[kb-assoc-labels]: https://knowledge.hubspot.com/object-settings/create-and-use-association-labels
[kb-permissions]: https://knowledge.hubspot.com/user-management/manage-user-permissions
[kb-add-users]: https://knowledge.hubspot.com/account-management/add-hubspot-users
[kb-adopt-ai]: https://knowledge.hubspot.com/ai/set-up-a-hubspot-account-to-adopt-ai-features
[kb-customer-agent]: https://knowledge.hubspot.com/customer-agent/set-up-the-customer-agent
[kb-customer-agent-deploy]: https://knowledge.hubspot.com/customer-agent/deploy-the-customer-agent-to-channels
[mkt-sms]: https://ecosystem.hubspot.com/marketplace/apps/sms
[mkt-calling]: https://ecosystem.hubspot.com/marketplace/apps/calling
[mkt-salesmsg]: https://ecosystem.hubspot.com/marketplace/listing/salesmsg

GoHighLevel (official):

[ghl-export]: https://help.gohighlevel.com/support/solutions/articles/48001238482-how-to-export-contacts-into-a-csv-
[ghl-opps-faq]: https://help.gohighlevel.com/support/solutions/articles/155000002000-opportunities-faqs
[ghl-pricing]: https://www.gohighlevel.com/pricing

Twilio (HubSpot's SMS provider, official):

[twilio-forbidden]: https://help.twilio.com/articles/360045004974-Forbidden-Message-Categories-for-SMS-and-MMS-in-the-US-and-Canada
[twilio-30862]: https://www.twilio.com/docs/api/errors/30862
[twilio-30870]: https://www.twilio.com/docs/api/errors/30870

Consultant opinion (not official):

[meticulosity]: https://www.meticulosity.com/gohighlevel-to-hubspot-migration
[weekcrm]: https://www.weekcrm.com/migrate/highlevel-to-hubspot

Plain URL list for tools that do not render reference links:

- Smart Transfer: https://knowledge.hubspot.com/integrations/transfer-data-from-other-apps-using-hubspot-smart-transfer
- Smart Transfer supported apps: https://knowledge.hubspot.com/integrations/supported-apps-for-hubspot-smart-transfer
- Import file limits: https://knowledge.hubspot.com/import-and-export/set-up-your-import-file
- Sales and service SMS: https://knowledge.hubspot.com/sms/send-and-receive-sales-and-service-sms-messages
- Register SMS numbers: https://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
- SMS add-on prices: https://legal.hubspot.com/hubspot-product-and-services-catalog/add-ons
- Communications API: https://developers.hubspot.com/docs/api-reference/latest/crm/objects/communications/guide
- Port a number to HubSpot: https://knowledge.hubspot.com/calling/port-out-a-hubspot-phone-number
- Sales Hub pricing: https://www.hubspot.com/pricing/sales
- GHL contact export limits: https://help.gohighlevel.com/support/solutions/articles/48001238482-how-to-export-contacts-into-a-csv-
- Twilio forbidden categories: https://help.twilio.com/articles/360045004974-Forbidden-Message-Categories-for-SMS-and-MMS-in-the-US-and-Canada
