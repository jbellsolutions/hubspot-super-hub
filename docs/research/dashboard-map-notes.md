# HubSpot dashboard map: research notes

Generated 2026-12-28 for `hubspot_hub/data/dashboard_pages.json`, the HubSpot version of `ghl_hub/dashboard.py` in ghl-super-hub.

## What the file holds

- **124 pages**: 87 documented, 32 inferred, 5 community.
- Each page has a key, title, `url` (direct, with `{host}`, `{portal}`, `{id}`, `{objectTypeId}` placeholders), `universal_url` (an official `app.hubspot.com/l/...` or shortlink, or null), `needs`, `menu_path`, `skill`, `docs_query`, `sources`, `confidence` and `notes`.
- `hosts` lists the five data center app hosts, `host_notes` explains how to pick the host and Hub ID, `object_type_ids` has 33 fixed object IDs plus the custom object pattern (2-{n}), and `object_type_id_notes` flags the one that is not in the developer table.
- Like the GHL version, the routes are not live-checked against a real account. An agent must confirm where it landed and fall back to the menu path.

## How it was built

1. Read `ghl_hub/dashboard.py` for the pattern (key to route, sidebar path, docs query, skill).
2. Pulled the current (2025-2026) HubSpot Knowledge Base steps. Most articles now say "In your HubSpot account, click More, then navigate to X > Y" and link the menu step to a universal link (`https://app.hubspot.com/l/...`). Those links and menu paths are the backbone of the map.
3. Read the developer docs (markdown copies) for object type IDs, the CRM embed URL, the Development area, service keys, legacy apps and MCP connectors.
4. Filled gaps from HubSpot Community threads (URL forms, hosts, account picker behavior) and labeled them community.
5. Search and read only. No login, no visits to app.hubspot.com, nothing downloaded, installed or run. The docs search endpoint (`/docs/.well-known/search`) returned 404 and `llms-full.txt` was too large, so per-page `.md` copies and web search were used instead.

### Confidence rules

- **documented**: an official HubSpot page (KB or developer docs) shows the URL (usually as the universal link) and the menu path.
- **community**: the URL comes from a HubSpot Community thread (cited). The menu path may still be official.
- **inferred**: the URL was built from a known pattern and no source shows it. The menu path is usually official (see sources). These are best guesses and the first thing to correct after a live check.

### How the direct url is built

HubSpot documents that the Hub ID is the number right after the tool segment of the URL (for example `app.hubspot.com/contacts/{HubID}/...`). The direct `url` takes the universal link path and inserts `{portal}` after its first segment: `/l/email/manage` becomes `https://{host}/email/{portal}/manage`. That matches every example seen (contacts index, settings, blog settings), but HubSpot does not publish the direct forms, so a documented page means the universal link and menu path are official and the direct url is derived.

## Solid vs shaky

**Solid**
- Universal links for 87 pages, taken from current KB articles.
- The object index pattern `contacts/{portal}/objects/{objectTypeId}/views/all/list`, used for every CRM and Revenue object (KB links plus a HubSpot staff answer showing the exact path).
- The Hub ID rule and the account menu (account name, top right, Account section shows the name and Hub ID).
- Object type IDs from the official developer table.
- The CRM embed URL `/embed/{hubId}/{objectTypeId}/{recordId}/{view}`.
- Settings entry `/l/settings/user-preferences/profile` and the left sidebar names used in KB steps.

**Shaky**
- Record pages (`contacts/{portal}/record/{objectTypeId}/{id}`): inferred. The older `/contacts/{portal}/contact/{id}` form shows up in community posts and usually redirects.
- Settings sub-page URLs (users, permission sets, account defaults, currencies, audit log, sandboxes, privacy and consent, subscription types, tracking code, calling, connected email, data enrichment, record customization, export log): only the menu paths are official.
- Editors (marketing email, form, page, workflow): URLs inferred or community. The workflow editor URL is from a community thread.
- Developer area (Development overview, projects, legacy apps, keys, monitoring): menu paths are official, URLs inferred. One docs page reportedly spells projects `developer_projects`.
- Universal links on non-na1 accounts (eu1, na2, na3, ap1): not documented. Community reports show app.hubspot.com bouncing EU and NA3 users to the account picker.
- Data hosting location: three places named in different sources (Account & Billing, Settings > Account Defaults > Data Hosting, Settings > Privacy & Consent > Data Hosting).
- Things moving right now: the campaigns tool sunsets on February 1, 2027 (Marketing Studio replaces it); the KB now calls Automation > Workflows "legacy workflows" and documents a Workflows tab in Agents > Agent Hub; Revenue replaced Commerce and Agents replaced Breeze in the left nav; SEO is under Marketing in its own article but grouped with Content in the navigation guide.
- `contracts` 0-721 appears only in KB links, not in the developer object table.
- The blog settings KB link has an odd form (`app.hubspot.com/settings/l/website/blogs/default`).

## How an agent should open a page

1. Get `{host}` and `{portal}` first: the Account Information API `uiDomain` field, or the address bar host and Hub ID after login.
2. On na1 accounts, open `universal_url` when present, otherwise `url`. On other hosts, open `url` with the right host first.
3. Confirm the account and the page (below).
4. If the page is wrong or empty, follow `menu_path`. If an item is missing from the left nav, click **More**. If it is still missing, use global search (top left), which also finds tools and settings. Missing items can also mean the user lacks the permission or the subscription.
5. Use `docs_query` against the local docs index for the how-to steps.

## Confirming the right account and the right page

- **Account**: click the account name (top right); under Account check the account name and Hub ID. The Hub ID must match the number in the URL. Check the host too (app vs app-eu1 and so on).
- **Sandboxes**: a sandbox is its own account with its own Hub ID and the same URL structure, so a correct-looking page can be in the wrong account. Check the Hub ID before any write.
- **Page**: check the page heading or object name in the header, the selected left sidebar item in Settings, the selected tab, and for records the record name in the left panel. For index pages check the object dropdown and the view name.
- **Betas**: accounts in a beta (Account name > Product Updates) can show different menus and layouts than KB screenshots.

## UI quirks for computer-use agents

- **Left navigation**: collapsed by default, grouped by function (CRM, Marketing, Content, Sales, Service, Automation, Reporting, Data Management, Revenue, Agents, Work Management). Extra tools sit under **More**, which may or may not appear. Users can bookmark menu items. What shows depends on permissions and subscription.
- **Top bar**: sprocket (home), global search, + (quick create), calling, Marketplace, help, Breeze Assistant, notifications, settings gear, account menu (Profile & Preferences, Hub ID, Account & Billing, Product Updates, Projects checklist, sign out).
- **Global search** (top left): finds records, activities, content, segments, dashboards, workflows, campaigns, tools and settings, sometimes with a Breeze summary. Index-page search is a separate CRM search.
- **Settings**: the gear lands on Profile & Preferences. KB steps then name a left sidebar item (General, Users & Teams, Account Defaults, Account Management, Privacy & Consent, Integrations, Tracking & Analytics, Data Management, Marketing, Content, Calling, Approvals).
- **Side panels**: many create and edit actions open a right panel (Create property, Add users, create a segment, campaign details). Hovering a row on an index page and clicking **Preview** opens a record panel instead of the full record.
- **Dialog boxes**: destructive actions confirm in a dialog (delete pipeline, archive subscription type). Read the dialog title before confirming.
- **Save vs publish**: settings and records use **Save** (pipeline stages save from the bottom left). Content needs **Publish**, **Schedule** or **Send** (marketing email). Legacy workflows go live with **Review and publish**, then **Next** or **Skip to turn on**, then **Turn on legacy workflow**. Reports need **Save report**. A saved draft is not live.
- **Unsaved changes**: editors can warn before you leave with unsaved changes. Save or discard on purpose; never click through a leave-page prompt blindly.
- **Undo**: the workflow editor has undo and redo icons at the top left (30 days of changes, some actions excluded).
- **Multi-account switcher**: account name > hover the account name and Hub ID > pick a recent account, or **All accounts** to pin or set a default. The account list is per host (an NA3 account showed only on app-na3.hubspot.com/myaccounts-beta).
- **EU and other hosts**: EU accounts use app-eu1.hubspot.com. Mixing hosts mid-flow can produce an empty account picker, a redirect loop or a blank page (community, 2021 to 2026).
- **User-only steps**: OAuth pop-ups (ads, social, inbox, app installs, MCP connectors), passkeys and 2FA need the user.
- **Locks**: tools missing from the subscription can show a lock icon; items the user cannot access can be greyed out. Some tools need specific seats or HubSpot Credits (customer agent, buyer intent, HubSpot Work, call transcription).
- **Blank settings pages**: the cookie banner KB says a blank page can come from cookie-blocking extensions; reload in a clean window.

## Open questions

1. Do `/l/` universal links resolve for eu1, na2, na3 and ap1 accounts? Not documented.
2. Direct URLs for settings sub-pages, editors and the Development area are not documented.
3. The record page path `contacts/{portal}/record/{objectTypeId}/{id}` is not in official docs.
4. Where the data hosting location is shown (three conflicting places).
5. Is `contracts` 0-721 stable for the API? It is missing from the developer object table.
6. na2, na3 and ap1 app host names are confirmed only by the community; the Account Information API field names (`uiDomain`, `dataHostingLocation`) also come from community answers. Resolved 28 Dec 2026: both `uiDomain` and `dataHostingLocation` are fields of the 2026-09 Account Information API spec (`account-info@2026-09:get-account-info-details`); the na2, na3 and ap1 host names still rest on community answers.
7. After Agent Hub workflows become the default, will `/l/workflows` keep opening the legacy tool?
8. No documented URL for Marketing Studio, Agent Inbox, journeys, audiences or the custom report builder.
9. Tier requirements for forecast, lead scoring and sequences were not confirmed from a current article.
10. SEO sits under Marketing (SEO article) or Content (navigation guide).

## Sources

### HubSpot Knowledge Base
- https://knowledge.hubspot.com/account-management/add-and-edit-your-account-currencies
- https://knowledge.hubspot.com/account-management/add-hubspot-users
- https://knowledge.hubspot.com/account-management/deploy-sandbox-changes-to-production
- https://knowledge.hubspot.com/account-management/manage-multiple-hubspot-accounts
- https://knowledge.hubspot.com/account-management/search-within-your-hubspot-account
- https://knowledge.hubspot.com/account-management/set-up-a-hubspot-standard-sandbox-account
- https://knowledge.hubspot.com/account-management/view-and-export-account-activity-history
- https://knowledge.hubspot.com/account/how-can-i-pay-my-invoice-with-my-credit-card
- https://knowledge.hubspot.com/account/how-can-i-update-my-company-and-billing-info
- https://knowledge.hubspot.com/account/hubspot-cloud-infrastructure-and-data-hosting-frequently-asked-questions
- https://knowledge.hubspot.com/ads/connect-and-set-up-your-ad-accounts-in-hubspot
- https://knowledge.hubspot.com/ads/connect-your-tiktok-ad-account-to-hubspot
- https://knowledge.hubspot.com/ai/create-and-customize-agents-in-the-agent-builder
- https://knowledge.hubspot.com/ai/set-up-hubspot-work
- https://knowledge.hubspot.com/ai/understand-breeze
- https://knowledge.hubspot.com/ai/use-breeze-assistant
- https://knowledge.hubspot.com/ai/when-to-use-ai-agents-or-workflows
- https://knowledge.hubspot.com/blog/create-a-new-blog
- https://knowledge.hubspot.com/blog/create-and-publish-blog-posts
- https://knowledge.hubspot.com/blog/generate-blog-posts-using-ai-assistants
- https://knowledge.hubspot.com/blog/manage-your-blog-template-and-settings
- https://knowledge.hubspot.com/calling/calling-frequently-asked-questions
- https://knowledge.hubspot.com/calling/manage-call-settings-and-preferences
- https://knowledge.hubspot.com/calling/review-calls-in-the-call-index
- https://knowledge.hubspot.com/campaigns/create-and-add-marketing-events-in-marketing-studio
- https://knowledge.hubspot.com/campaigns/create-campaigns
- https://knowledge.hubspot.com/chatflows/create-a-live-chat
- https://knowledge.hubspot.com/chatflows/create-and-customize-a-mobile-chatflow
- https://knowledge.hubspot.com/connected-email/connect-your-inbox-to-hubspot
- https://knowledge.hubspot.com/contracts/view-and-manage-contracts
- https://knowledge.hubspot.com/conversations/use-snippets
- https://knowledge.hubspot.com/ctas/create-calls-to-action
- https://knowledge.hubspot.com/customer-agent/deploy-the-customer-agent-to-channels
- https://knowledge.hubspot.com/customer-agent/set-up-the-customer-agent
- https://knowledge.hubspot.com/customer-feedback/create-a-custom-survey
- https://knowledge.hubspot.com/customer-feedback/create-and-send-customer-satisfaction-surveys
- https://knowledge.hubspot.com/dashboards/manage-your-dashboards
- https://knowledge.hubspot.com/data-management/create-and-use-datasets
- https://knowledge.hubspot.com/data-management/manage-custom-events-with-hubspot-event-health
- https://knowledge.hubspot.com/data-management/manage-your-data-model
- https://knowledge.hubspot.com/data-management/sync-data-to-hubspots-crm-in-data-studio
- https://knowledge.hubspot.com/data-management/use-data-quality-tools
- https://knowledge.hubspot.com/design-manager/a-quick-tour-of-the-design-manager
- https://knowledge.hubspot.com/design-manager/create-and-edit-modules
- https://knowledge.hubspot.com/documents/use-documents
- https://knowledge.hubspot.com/domains-and-urls/connect-a-domain-to-hubspot
- https://knowledge.hubspot.com/files/upload-files-to-use-in-your-hubspot-content
- https://knowledge.hubspot.com/forecast/use-the-forecast-tool
- https://knowledge.hubspot.com/forms/create-forms
- https://knowledge.hubspot.com/get-started/choose-how-to-accept-payments-from-your-buyers
- https://knowledge.hubspot.com/get-started/set-up-your-account
- https://knowledge.hubspot.com/help-and-resources/a-guide-to-hubspots-navigation
- https://knowledge.hubspot.com/help-desk/organize-teams-and-views-in-help-desk
- https://knowledge.hubspot.com/help-desk/overview-of-the-help-desk-workspace
- https://knowledge.hubspot.com/import-and-export/import-objects
- https://knowledge.hubspot.com/import-and-export/import-records-for-a-single-object
- https://knowledge.hubspot.com/import-and-export/view-a-log-of-your-users-exports-in-your-account
- https://knowledge.hubspot.com/inbox/manage-support-portal-settings
- https://knowledge.hubspot.com/inbox/set-up-a-support-portal
- https://knowledge.hubspot.com/inbox/use-the-conversations-inbox
- https://knowledge.hubspot.com/integrations/connect-and-use-hubspot-data-sync
- https://knowledge.hubspot.com/integrations/manage-your-connected-apps
- https://knowledge.hubspot.com/integrations/use-marketing-events
- https://knowledge.hubspot.com/invoices/create-invoices
- https://knowledge.hubspot.com/invoices/manage-invoices
- https://knowledge.hubspot.com/knowledge-base/create-a-knowledge-base
- https://knowledge.hubspot.com/knowledge-base/create-and-customize-knowledge-base-articles
- https://knowledge.hubspot.com/marketing-email/create-marketing-emails-in-the-drag-and-drop-email-editor
- https://knowledge.hubspot.com/marketing-email/manage-email-authentication-in-hubspot
- https://knowledge.hubspot.com/marketing-email/review-actively-used-subscription-types
- https://knowledge.hubspot.com/marketing-email/set-up-email-subscription-types
- https://knowledge.hubspot.com/meetings-tool/share-scheduling-pages
- https://knowledge.hubspot.com/object-settings/create-custom-objects
- https://knowledge.hubspot.com/object-settings/customize-records
- https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines
- https://knowledge.hubspot.com/object-settings/set-up-pipeline-rules
- https://knowledge.hubspot.com/payment-links/create-and-share-a-products-payment-link
- https://knowledge.hubspot.com/payment-processing/set-up-payments
- https://knowledge.hubspot.com/payments/collect-payments
- https://knowledge.hubspot.com/playbooks/use-playbooks
- https://knowledge.hubspot.com/privacy-and-consent/customize-your-consent-banner-with-the-new-editor
- https://knowledge.hubspot.com/privacy-and-consent/set-up-a-consent-banner-with-the-new-editor
- https://knowledge.hubspot.com/products/create-and-manage-orders
- https://knowledge.hubspot.com/products/create-and-manage-products
- https://knowledge.hubspot.com/properties/create-and-edit-properties
- https://knowledge.hubspot.com/prospecting/configure-prospecting-agent
- https://knowledge.hubspot.com/prospecting/manage-companies-in-the-sales-workspace
- https://knowledge.hubspot.com/prospecting/use-the-prospecting-agent
- https://knowledge.hubspot.com/prospecting/use-the-target-accounts-index-page
- https://knowledge.hubspot.com/quotes/create-and-send-quotes
- https://knowledge.hubspot.com/quotes/manage-quotes
- https://knowledge.hubspot.com/records/create-leads
- https://knowledge.hubspot.com/records/manage-data-enrichment-settings
- https://knowledge.hubspot.com/records/manage-duplicate-records
- https://knowledge.hubspot.com/records/understand-and-use-projects-object
- https://knowledge.hubspot.com/records/understand-objects
- https://knowledge.hubspot.com/records/use-target-accounts
- https://knowledge.hubspot.com/records/use-the-updated-board-view
- https://knowledge.hubspot.com/records/view-and-filter-records
- https://knowledge.hubspot.com/records/work-with-records
- https://knowledge.hubspot.com/reports/analyze-your-site-traffic-with-the-traffic-analytics-tool
- https://knowledge.hubspot.com/reports/create-attribution-reports
- https://knowledge.hubspot.com/reports/create-custom-events
- https://knowledge.hubspot.com/reports/create-reports-with-the-custom-report-builder
- https://knowledge.hubspot.com/reports/install-the-hubspot-tracking-code
- https://knowledge.hubspot.com/reports/understand-attribution-reporting
- https://knowledge.hubspot.com/reports/use-a-report-from-the-report-library
- https://knowledge.hubspot.com/reports/use-buyer-intent
- https://knowledge.hubspot.com/reports/use-intent-signals
- https://knowledge.hubspot.com/reports/use-the-updated-report-viewer-and-dashboards
- https://knowledge.hubspot.com/sales-workspace/manage-sales-activities-in-the-updated-sales-workspace
- https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool
- https://knowledge.hubspot.com/segments/analyze-individual-segment-performance
- https://knowledge.hubspot.com/segments/create-active-or-static-lists
- https://knowledge.hubspot.com/segments/edit-or-delete-lists
- https://knowledge.hubspot.com/seo/create-topics-for-your-seo-strategy
- https://knowledge.hubspot.com/seo/manage-aeo-settings
- https://knowledge.hubspot.com/seo/review-and-manage-aeo-recommendations
- https://knowledge.hubspot.com/seo/set-up-and-analyze-ai-visibility
- https://knowledge.hubspot.com/sms/create-and-send-sms-messages
- https://knowledge.hubspot.com/sms/set-up-sms-messaging
- https://knowledge.hubspot.com/social/connect-your-social-media-accounts-to-hubspot
- https://knowledge.hubspot.com/social/review-your-published-social-posts
- https://knowledge.hubspot.com/subscriptions/create-subscriptions
- https://knowledge.hubspot.com/subscriptions/manage-subscriptions
- https://knowledge.hubspot.com/tasks/create-tasks
- https://knowledge.hubspot.com/templates/create-and-send-templates
- https://knowledge.hubspot.com/user-management/create-permission-sets
- https://knowledge.hubspot.com/user-management/hubspot-user-permissions-guide
- https://knowledge.hubspot.com/user-management/remove-hubspot-users
- https://knowledge.hubspot.com/website-and-landing-pages/create-and-customize-pages
- https://knowledge.hubspot.com/website-and-landing-pages/create-and-customize-pages-in-the-new-editor
- https://knowledge.hubspot.com/website-and-landing-pages/create-and-hubdb-tables
- https://knowledge.hubspot.com/workflows/build-workflows-using-breeze-assistant-in-agent-hub
- https://knowledge.hubspot.com/workflows/choose-your-workflow-actions-in-agent-hub
- https://knowledge.hubspot.com/workflows/create-workflows
- https://knowledge.hubspot.com/workflows/use-journeys

### HubSpot developer docs
- https://developers.hubspot.com/docs/api-reference/latest/crm/embed
- https://developers.hubspot.com/docs/api-reference/latest/crm/understanding-the-crm
- https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/account-service-keys
- https://developers.hubspot.com/docs/apps/developer-platform/build-apps/create-a-custom-mcp-connector
- https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server
- https://developers.hubspot.com/docs/apps/developer-platform/build-apps/manage-apps-in-hubspot
- https://developers.hubspot.com/docs/apps/developer-platform/build-apps/remote-mcp-server-tools
- https://developers.hubspot.com/docs/apps/legacy-apps/private-apps/overview
- https://developers.hubspot.com/docs/apps/legacy-apps/public-apps/overview
- https://developers.hubspot.com/docs/cms/best-practices/testing-staging-performance/reverse-proxies/setup
- https://developers.hubspot.com/docs/getting-started/developer-overview

### HubSpot Community (community confidence only)
- https://community.hubspot.com/t/account-app-eu1-hubspot-com/47230
- https://community.hubspot.com/t/after-login-hubspot-ask-for-devolper-or-main-account/48719
- https://community.hubspot.com/t/checking-hosting-location-for-free-account/91986
- https://community.hubspot.com/t/how-to-build-a-contact-url-depending-user-subdomain/42221
- https://community.hubspot.com/t/hubspot-connector-for-claude-account-picker-shows-no-accounts-match-that-search-na3-account/160415
- https://community.hubspot.com/t/list-of-all-available-company-properties-in-api/44043
- https://community.hubspot.com/t/new-workflow-id-in-url/18193
- https://community.hubspot.com/t/outlook-desktop-add-in-login-stuck-on-blank-page-portal-picked-redirect-eu-account/166110
- https://community.hubspot.com/t/what-is-the-domain-and-url-path-for-sandbox-accounts/85782
- https://community.hubspot.com/t/where-can-i-find-the-data-center-domain-list-in-hubspot/151198
