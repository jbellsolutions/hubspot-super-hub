---
name: hubspot-browser
description: Drive the HubSpot dashboard (app.hubspot.com) by computer use or browser automation for work no API covers, such as the workflow editor, report builder, chatflows, permission sets, many settings pages, and visual checks. Use with any browser or computer-use tool.
---

# hubspot-browser

Before navigating, get the page's direct URL, menu path and help articles from `hshub open PAGE` (MCP `hubspot_dashboard`; `hshub open --search "words"` finds pages, no PAGE lists them). Open that URL instead of hunting through menus. Routes are documented patterns, not guarantees per account: confirm the page heading and the Hub ID, and fall back to the menu path if a route redirects.

Read [computer execution](references/guide.md) before the first click: account check, one action at a time, saving and publishing, and safe bulk actions. Read [UI map](references/ui-map.md) for HubSpot's navigation, record pages, index views and editors. The current UI and the current knowledge base article beat memory: `hshub docs search "TASK" --kind kb`.

Sign-in, two-factor codes, passkeys and CAPTCHAs belong to the account holder: hand the step to them. A missing menu is a permission, seat or tier signal, not a reason to switch accounts or extract session tokens.
