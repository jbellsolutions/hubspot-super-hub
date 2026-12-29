# UI map (from HubSpot's knowledge base, Dec 2026)

Graded routes for 124 pages live in `hubspot_hub/data/dashboard_pages.json` (87
documented, 32 inferred, 5 community) and are served by `hshub open`. Research notes,
including open questions: `docs/research/dashboard-map-notes.md`. Nothing here has been
checked in a signed-in session yet.

## Navigation

- **Left navigation**: collapsed by default, grouped by function: CRM, Marketing, Content,
  Sales, Service, Automation, Reporting, Data Management, Revenue (formerly Commerce),
  Agents (formerly Breeze), Work Management, Development (in the main navigation since
  9 Mar 2026). Extra tools sit under **More**. What shows depends on permissions,
  seats and subscription; locked tools show a lock icon.
- **Top bar**: sprocket (home), global search, + (quick create), calling, Marketplace,
  help, Breeze Assistant, notifications, settings gear, account menu (Profile and
  Preferences, Hub ID, Account and Billing, Product Updates, sign out).
- **Global search** (top left) finds records, content, segments, dashboards, workflows,
  tools and settings. It is the fastest fallback when a route fails.
- **Settings**: the gear opens Profile and Preferences; the left sidebar then lists
  General, Users and Teams (with Permission Sets), Account Defaults (Currency tab),
  Account Management (Audit Log, Sandboxes), Privacy and Consent, Integrations
  (Connected Apps), Tracking and Analytics, Data Management (Properties), Marketing
  (Email > Subscription Types), Content (Domains and URLs), Calling, Approvals. Settings
  sub-pages have no documented URLs: navigate by the sidebar.

## Moved and renamed (KB, 2026)

- Lists are **Segments** (`/l/contacts/objectLists`).
- New workflows are built in **Agents > Agent Hub > Workflows**; Automation > Workflows is
  now called legacy workflows. Legacy workflows go live with Review and publish, then
  Next (or Skip to turn on), then Turn on legacy workflow.
- Pipelines: Data Management > Data Model > Manage tab > the object > All pipelines.
- Imports: Data Management > Data Integration (`/l/import`). Duplicates: `/l/data-quality`
  > Manage Duplicates. Custom events: Data Management > Event Management.
- Service keys: Development > Keys > Service keys. MCP connectors: Development > MCP
  Connectors (`/l/mcp-auth-apps/`).
- The campaigns tool shuts down on 1 Feb 2027 and moves to Marketing > Marketing Studio.
- HubSpot Work is a public beta at `/l/work` (a Super Admin turns it on).

## URLs

- `https://app.hubspot.com/l/{path}` links (used throughout the KB) open the page in the
  signed-in user's account. Whether they route correctly on EU, NA2, NA3 or AP1 hosts is
  not documented; on those accounts prefer the direct URL on the right host.
- Direct URLs put the Hub ID after the first path segment:
  `https://{host}/contacts/{portal}/objects/{objectTypeId}/views/all/list` covers every
  CRM and Revenue object index (contacts 0-1, companies 0-2, deals 0-3 with
  `/views/all/board` for the board, tickets 0-5, products 0-7, quotes 0-14, invoices 0-53,
  subscriptions 0-69, payments 0-101, orders 0-123, leads 0-136, projects 0-970, custom
  objects 2-N).
- Record pages `.../contacts/{portal}/record/{objectTypeId}/{recordId}` are inferred, not
  documented: confirm the record name in the left panel after loading.
- Hosts: app.hubspot.com (na1), app-eu1 (EU), app-na2, app-na3, app-ap1. `hshub whoami`
  reports the account's `ui_domain`; mixing hosts can bounce to the account picker, a
  redirect loop or a blank page.

## Working in pages

- Many create and edit actions open a right-side panel. Hovering an index row and clicking
  Preview opens a record panel instead of the full record.
- Destructive actions confirm in a dialog: read its title before confirming.
- Save versus publish: settings and records Save; content needs Publish, Schedule or Send;
  reports need Save report. A saved draft is not live.
- Editors warn before leaving with unsaved changes: save or discard on purpose.
- The workflow editor has undo and redo at the top left.
- Account switching: account name > the account list, or All accounts. The list is per
  host.
- OAuth pop-ups (ads, social, inbox, app installs, MCP connectors), passkeys and 2FA need
  the account holder.
- A blank settings page can come from cookie-blocking extensions: reload in a clean window.
