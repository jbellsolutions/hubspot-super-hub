# Admin rules

Sources: the `users-teams-permissions`, `governance-and-portal-audit` and
`agent-access-and-ai-data-governance` playbooks, the service key and versioning pages and
changelogs in `hshub docs`, and `docs/research/official-agent-tooling.md`.

## 1. Credentials HubSpot offers in 2026

| Credential | State | Notes |
| - | - | - |
| Service key | Beta. Created in Development > Keys > Service keys by a Super Admin or a user with Developer tools access (older changelogs say Settings > Integrations > Service Keys) | REST only, account-level, object-specific scopes editable after creation, private-app rate limits, View logs per key. Automatic rotation is off by default; HubSpot recommends rotating every six months. Cannot use webhooks or other platform features, and cannot enroll in sequences (that API is user-level only) |
| Legacy private app | Creation closed (28 Sep 2026 for accounts created from that date, 26 Oct 2026 for older ones) | Existing tokens keep working; they must move to Projects-based apps by the Sept 2027 enforcement |
| Project-based app | Current app model: static auth (one account, a static token) or OAuth (several accounts, marketplace, or user-level with `isUserLevel`) | Apps, unlike keys, get webhooks, UI extensions and custom workflow actions; the webhooks journal uses client-credentials tokens. Auth type and distribution cannot change after the first upload |
| MCP connector | Development > MCP Connectors | For HubSpot's remote MCP server; acts as the signed-in user; cannot choose scopes |

Project-based apps, service keys and MCP connectors share a cap of 100 per account.

`hshub connect --from-clipboard` (or the hidden-prompt `hshub connect`) stores a service key or legacy private app token. Each AI agent should get
its own least-privilege identity so the audit log shows who did what.

## 2. Session start

`hshub whoami` (account-info details: Hub ID, account type, time zone, currency,
`dataHostingLocation` and `uiDomain`, the dashboard host to use; both field names are in
HubSpot's 2026-09 spec). Hubs, tiers and seats are not in that response: ask the owner or
read the account's billing page. Daily API usage:
`account-info@2026-09:get-account-info-api-usage-daily-private-apps`. Tier and seats: seat
names vary by pricing model (GTM and Ops seats for flexible seat pricing bought from 1 Oct
2026; Core, Sales, Service and Revenue seats on hub-based plans).

## 3. Users, teams and permissions

- Users and roles: `user-provisioning@2026-09` (users, roles). Teams: `teams@2026-09`. Owners
  are read-only (`hshub crm owners`); the owner `id` is what records take, not the user ID.
- Read freely. Creating users, deactivating them, assigning seats, changing roles or permission
  sets and editing teams need the account owner's written approval. Reassign records before
  anyone is deactivated, and flag records owned by deactivated owners.
- At most two Super Admins, role-based permission sets, and two-factor authentication
  required for every user. Agents never handle other users' 2FA codes.

## 4. Audit and "who changed this"

- `audit-logs@2026-09`: audit log entries, login activity and security history (read-only).
  The redesigned audit log (public beta, Nov 2026) has Security and CRM data tabs and an actor
  filter that tells people from agents.
- Order for "who changed this": record property history (source and actor per change), the
  audit log's CRM data tab filtered by actor, workflow history, then integration logs.
- Stamp agent bulk changes with a batch tag so they can be found.

## 5. Sandboxes

Standard sandboxes are an Enterprise feature managed in the dashboard (Account Management >
Sandboxes). Test structural changes there and deploy; on other tiers use test records and a
written rollback plan. HubSpot's KB says legacy standard sandboxes are unsupported since
30 Apr 2026.

## 6. Versions and scopes on the move

- Date-based API versions since 30 Mar 2026: `2026-09` is the latest GA, `2027-03-beta` the
  preview. v4 APIs become unsupported on 30 Mar 2027 and v1 to v3 in Sept 2027 (no fixes,
  and apps lose certification).
- Granular scopes replace coarse ones (`automation` becomes `workflows.all.*`, `files`
  becomes `files.read` / `.write` / `.delete`, and so on); phase 1 rolls out automatically on
  9 Mar 2027, phase 2 on 14 Sep 2027. Inventory keys and apps with a migration date.
- Sensitive data scopes (`.sensitive.read`, `.highly_sensitive.read`) are Enterprise for most
  objects.

## 7. Webhooks

App webhooks belong to an app (`webhooks@2026-09` app subscriptions) and are retried up to 10
times over 24 hours with a 5-second timeout; make handlers idempotent. The webhooks journal
(`/webhooks-journal/...`) keeps three days of events and needs an OAuth client-credentials
token. Neither works with a service key.

## 8. Portal audit

Run the governance playbook's checklist read-only: users and Super Admins, permission sets,
2FA, connected apps and AI connectors with their scopes, legacy private apps and service keys,
properties and data quality, duplicates, workflows needing attention, sandboxes, credit
limits. Report findings in plain language with counts; fix nothing without approval.

## 9. AI credits

Smart properties, data agent runs and Breeze agents consume HubSpot credits. Read the balance,
monthly cap and overage setting before enabling anything that spends them, and recommend a
cap with overages off (see hubspot-ai).
