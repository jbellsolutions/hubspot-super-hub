---
name: hubspot-admin
description: Administer a HubSpot account safely - account details and API usage, users, teams, seats and permission sets, service keys, legacy private apps, connected apps and AI connectors, audit logs and login history, sandboxes, brands and currencies, webhooks, granular scope changes and read-only portal audits. Use for access, governance and account health.
---

# hubspot-admin

Read the [admin rules](references/guide.md) first, then the [field notes](references/field-notes.md). Package location: [installation](references/installation.md). Portal audit checklist: `hshub docs read playbook:crm-data-admin-reporting/governance-and-portal-audit`.

Know which identity you are and what it may do: `hshub whoami` for the portal, the credential type (service key, legacy private app, OAuth user) and its scopes. If an action fails on permissions, report it; never look for another credential or account.

Never grant Super Admin, create users, assign paid seats, change permission sets, rotate or delete keys, or change security settings without written approval from the account owner. Audits are read-only: findings go to a report and fixes wait for approval.
