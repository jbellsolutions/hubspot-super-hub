# HubSpot's official agent tooling: what each tool does and where it stops

Status: research notes, compiled 28 Dec 2026 from HubSpot developer docs, HubSpot changelogs and HubSpot's own GitHub repos. Read only: nothing was installed, cloned or run. Install commands below are quoted from the docs so our skills can recognise them; do not run them from this toolkit.

How to read the markers:

- **Confirmed**: stated in an official HubSpot doc, changelog or HubSpot-owned repo (cited).
- **Unconfirmed**: my inference, or only seen in a third-party source. Verify before relying on it.
- **Conflict**: two official sources disagree. Both are cited; test in a sandbox before trusting either.

## Sources

| Key | Source |
|---|---|
| T1 | Remote MCP overview: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server |
| T2 | Remote MCP tools: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/remote-mcp-server-tools |
| T3 | Custom MCP connector: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/create-a-custom-mcp-connector |
| T4 | Using the HubSpot MCP server (use cases): https://developers.hubspot.com/docs/build-with-ai/remote-mcp-server |
| T5 | Agent CLI guide (BETA): https://developers.hubspot.com/docs/developer-tooling/local-development/agent-cli/guide |
| T6 | Agent CLI releases: https://github.com/HubSpot/agent-cli/releases (v0.18.0: https://github.com/HubSpot/agent-cli/releases/tag/v0.18.0) |
| T7 | Capability reference (REST vs MCP vs CLI): https://developers.hubspot.com/docs/getting-started/work-with-agents/capabilities |
| T8 | Ways to work with agents: https://developers.hubspot.com/docs/getting-started/work-with-agents/ways-to-work-with-agents |
| T9 | Developer MCP setup: https://developers.hubspot.com/docs/developer-tooling/local-development/developer-mcp/setup |
| T10 | Developer MCP tools: https://developers.hubspot.com/docs/developer-tooling/local-development/developer-mcp/tools |
| T11 | Authentication overview: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/overview |
| T12 | Service keys: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/account-service-keys |
| T13 | Changelog, legacy private app creation disabled (27 Aug 2026): https://developers.hubspot.com/changelog/legacy-private-app-creation-sunset |
| T14 | Changelog, legacy APIs and apps going unsupported (15 Sep 2026): https://developers.hubspot.com/changelog/legacy-apis-and-legacy-apps-whats-going-unsupported-and-when |
| T15 | Changelog, Fall 2026 Spotlight: https://developers.hubspot.com/changelog/fall-2026-spotlight |
| T16 | User-level apps: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/user-level-apps |
| T17 | Agent skills (official skills page): https://developers.hubspot.com/docs/build-with-ai/best-practices/agent-skills |
| T18 | Agent CLI skills repo: https://github.com/HubSpot/agent-cli-skills (each skill at `<skill>/SKILL.md`) |
| T19 | MCP plugins repo: https://github.com/HubSpot/hubspot-mcp-plugins |
| T20 | Sequences API (2026-09): https://developers.hubspot.com/docs/api-reference/latest/automation/sequences/guide |
| T21 | Changelog, Agent CLI public beta (23 Jun 2026): https://developers.hubspot.com/changelog/hubspot-agent-cli-available-in-public-beta (seen via search excerpt only) |
| T22 | Legacy private apps page: https://developers.hubspot.com/docs/guides/apps/private-apps/overview |
| T23 | API usage guidelines and limits: https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines |
| T24 | Workflows API 2027-03-beta: https://developers.hubspot.com/docs/api-reference/2027-03-beta/automation/workflows/guide |

## 1. The map: five ways in

| Surface | What it is | Auth | Good at | Stops at |
|---|---|---|---|---|
| Remote MCP server, `https://mcp.hubspot.com` | HubSpot-hosted MCP server. Powers HubSpot's own connectors for Claude, ChatGPT, Gemini and Copilot, and any custom connector you create [T1] | OAuth with PKCE, acts as the signed-in user [T1] | Conversational reads and small, user-confirmed writes | Unattended jobs, bulk import or export, workflows [T1][T7] |
| Agent CLI, binary `hubspot` (BETA) | Single-binary CLI built for agents in a terminal (Claude Code, Cowork, Codex) [T5] | User OAuth login, or a service key in `HUBSPOT_ACCESS_TOKEN` ("Admin mode") [T5] | JSONL bulk work with a dry-run, digest, confirm guard; workflows (v4); schemas; conversations; HubSpot Work [T5][T18] | Sequence enrollment, exports, CMS content, anything not wrapped (unless `headless-api` beta access) [T5][T6][T18] |
| Developer MCP server, `hs mcp start` | Local stdio MCP server shipped with the `hs` CLI, for building apps and CMS assets [T9] | Your `hs` CLI account (personal access key) [T9][T11] | Scaffolding, validating, uploading and deploying projects; doc search [T10] | It does not read or write CRM data [T1] |
| `hs` developer CLI (`@hubspot/cli`) | The developer platform CLI for projects, apps, themes and modules [T18][T11] | `hs accounts auth` / `hs init` (personal access key) [T11] | App and CMS development | Not a CRM data tool; the `hubspot` agent CLI is a different program [T18] |
| REST API | Date-versioned HTTP endpoints [T8] | Service key, static auth token (single-account app), or OAuth (multi-account app) [T11] | Everything else, unattended integrations, bulk [T1][T8] | You own safety, retries and rate limits |

HubSpot's own framing: the MCP server and the Agent CLI "overlap but aren't interchangeable", and the REST API covers what neither supports [T8].

## 2. Remote MCP server

### 2.1 Status and identity

- Status: GA with write access (already verified before this research). The docs I read describe write access without a beta banner on the server itself; only some data areas are labelled BETA (revenue objects for reads, quotes for writes) [T1].
- URL `https://mcp.hubspot.com`, Streamable HTTP transport [T3].
- OAuth with PKCE is required for every flow (S256 challenge, verifier 43 to 128 characters) [T3].
- Requests act as the authorising user and respect that user's HubSpot permissions [T1].
- Not designed for unattended use. HubSpot says to use the REST API with a service key or an app token for integrations that run without a signed-in user [T1].
- The user-level apps doc lists MCP as a user-level feature ("No" for account-level apps, "Yes" for user-level) [T16].
- Correction (28 Dec 2026): HubSpot's live authorization metadata (`https://mcp.hubspot.com/.well-known/oauth-authorization-server`) has no `registration_endpoint`, and `/oauth/register` returns 404, so clients cannot register themselves; a hand-added Claude Code entry cannot authenticate. Use the Claude app's HubSpot connector (it then appears in Claude Code as `claude.ai HubSpot`) or a custom MCP connector's client ID and secret. The original note follows.
- HubSpot's official Claude plugins point at `https://mcp.hubspot.com/anthropic` (not the bare root) in `.mcp.json`, with no `oauth` block; their CONNECTORS.md says auth relies on the OAuth client the server advertises (DCR / PKCE) [T19]. Confirmed in the repo files `HubSpot-Sales/.mcp.json` and `HubSpot-Partner/CONNECTORS.md`.

### 2.2 Custom connector setup (for our own agent or client)

1. In HubSpot: **Development > MCP Connectors > Create MCP connector** (direct link in the doc: `https://app.hubspot.com/l/mcp-auth-apps/`) [T3].
2. Enter name, optional description, redirect URL(s), optional icon. The first redirect URL is the default. For MCP Inspector testing, add `http://localhost:6274/oauth/callback/debug` [T3].
3. Click **Create**. The details page shows client ID, client secret and redirect URLs [T3].
4. In the client: Streamable HTTP, URL `https://mcp.hubspot.com/`, client ID and secret, then run the OAuth flow (pick account, grant permissions, authorise) [T3].
5. Verify with `get_user_details`; check readable and writable object types with `discover_hubspot_schema` [T3].

Rules that matter for us:

- You do not choose scopes. They are derived from the tools on the server at install time plus what the user grants. When HubSpot adds tools, existing installs must re-install to get the new scopes [T3].
- Combined cap: 100 project-based apps, service keys and MCP connectors per HubSpot account [T3][T12].
- Revoke: a user uninstalls the connector; a Super Admin can uninstall it for specific users [T3].
- Token refresh: always store the newest `refresh_token`; if it is invalid, re-run the full OAuth flow; check the redirect URL matches [T3].
- Client secrets for MCP auth apps can be rotated [T11].

### 2.3 Tools and their operations

The docs say each tool lists its operations; the markdown copy describes them in prose, which is what this table records [T2]. Tool availability varies by subscription, user permissions, account configuration and connector; some tools exist only in HubSpot's built-in connectors [T2].

| Area | Tool | Operations (as described) |
|---|---|---|
| Account | `get_user_details` | Read the user's identity, account, default brand, optional team and role context |
| Account | `get_organization_details` | Read teams, job titles, seat counts, timezone, currency, account type, brands |
| Account | `manage_onboarding` | Assess onboarding status, guide goal-setting and onboarding tasks |
| CRM | `discover_hubspot_schema` | List object types, pipelines and stages, with the user's read and write access per type |
| CRM | `search_crm_objects` | Search with filter groups, text query, sort, paging. Max 5 groups x 6 filters (AND inside a group, OR across groups), 200 results per page |
| CRM | `get_crm_objects` | Fetch by IDs, max 100 per request |
| CRM | `manage_crm_objects` | Create or update records and activities, create associations. Checks write access first; shows a proposed-changes summary and needs explicit user confirmation before any create or update; call `tool_guidance` first for associations and labels |
| CRM | `query_crm_data` | SQL with HubSpot extensions: filter, aggregate, sort. No joins, column aliases, subqueries, association traversal or currency conversion. Call `tool_guidance` first; confirm names with `search_properties` |
| CRM | `search_owners` | Find owners by name, email or owner ID (owner IDs and user IDs differ). Max 100 results |
| CRM | `search_properties` | Keyword search over property definitions, max 5 keywords |
| CRM | `get_properties` | Full definitions incl. types and enumeration options (large; ask by name) |
| CRM | `manage_custom_properties` | Create custom properties |
| CRM | `manage_custom_pipelines` | Create custom pipelines; on free tools, edit the default pipeline only |
| CRM | `manage_association_labels` | Create and edit association labels |
| CRM | `manage_custom_object_types` | Create and edit custom object types |
| CRM | `manage_object_type_renames` | Rename HubSpot-defined objects or reset names |
| CRM | `manage_object_type_activations` | Activate eligible HubSpot-defined objects |
| CRM | `query_segments` | Find segments (incl. deleted), read definition and usage, list members, preview filter counts |
| CRM | `manage_segment` | Create, edit, convert static/dynamic, delete, restore, add/remove static members, manage exclusions. Explicit confirmation before each write |
| Marketing | `get_campaign_attribution_reports` | Closed-won deal attribution only; long-running with polling; `tool_guidance` first |
| Marketing | `read_campaign_data` | Campaign analytics, asset metrics, contact data |
| Marketing | `manage_campaign_objects` | Create or update campaigns, owners, asset associations. Needs confirmation |
| Marketing | `manage_marketing_email` | List templates, subscription types, from addresses; create, update, clone drafts; read, edit, preview content; A/B variants |
| Marketing | `get_marketing_email_analytics` | Aggregate stats, email health by MX group, per-contact delivery for one send |
| Marketing | `get_aeo_metrics`, `manage_aeo_prompts`, `manage_aeo_recommendations` | AEO metrics, tracked prompts (create), recommendation status updates. Marketing Hub Pro or Enterprise |
| Marketing | `search_intent_signals` | Search buyer intent signals, list signal types, aggregate by company |
| Social | `get_social_channels`, `read_social_posts`, `get_social_post_analytics` | Read channels, posts, analytics |
| Social | `manage_social_posts` | Create, update, cancel posts (needs the `social.publish` scope; `social.read` and `social.edit` are read-only) [T1] |
| CMS | `manage_landing_page` | Create, edit, style, publish, clone, inspect. Sequential writes. Confirmation before create-from-template, publish, restore |
| CMS | `manage_website_page` | Same for website pages plus navigation menus. Built-in connectors only (not custom) |
| CMS | `manage_blog_post` | Create (as draft), update, publish (needs description and author), inspect. Built-in connectors only |
| CMS | `get_content_analytics_report` | Totals, time series, aggregates, viewer lookups |
| CMS | `render_asset` | Read-only preview card. Built-in connectors only |
| Conversations | `search_conversations`, `get_conversation_channel_metadata`, `search_communications` | Read threads and messages; list inboxes and channels; full-text search over calls, emails, notes, meetings, conversations, KB articles, some files |
| Automation | `get_sequences`, `get_sequence_enrollments` | Read sequences (with steps) and enrollments |
| Automation | `manage_sequence_enrollments` | Enroll or unenroll up to 10 contacts at a time, with preview, personalization prompts and sender choice |
| Automation | `manage_sequences` | Create and update sequences, preview before saving |
| Automation | `get_sales_templates`, `manage_sales_templates` | Read, create, update sales email templates |
| Reports | `manage_saved_reports` | List, fetch, draft from a `query_crm_data` result, save after confirmation. Built-in Claude and ChatGPT connectors only |
| General | `tool_guidance` | Usage guidance for tools (no HubSpot data) |
| General | `submit_feedback` | Feedback to HubSpot |

There is no workflow tool and no record delete or merge tool in the list [T2]. The capability reference also shows no MCP coverage for workflows, imports and exports, files, HubDB, forms, webhooks or audit logs [T7].

### 2.4 Data coverage

- Read: contacts, companies, deals, tickets, leads, users, appointments, courses, listings, projects, services, custom objects, segments; revenue objects (carts, invoices, orders, line items, products, quotes, subscriptions) in BETA; calls, emails, meetings, notes, tasks; content, campaigns, marketing events; content analytics; communication content; conversations; marketing emails and analytics; social; account data; AEO [T1].
- The server is built on the CRM search API and has no vector search [T1].
- Write: CRM records (contacts, companies, deals, tickets, leads, line items, products, appointments, courses, listings, projects, services, custom objects), activities, CMS content, campaigns, email drafts, pipelines, custom properties, association labels, custom objects, object renames, quotes (BETA, needs the `manage revenue objects` optional scope and Revenue Hub Pro or Enterprise), segments, AEO, social [T1].
- Writes respect conditional field logic, including custom pipeline stage validations [T1].

### 2.5 Sensitive data limits

- If the account has Sensitive Data turned on, conversation data is blocked from the MCP server. This restriction is MCP-specific and does not apply to the standard CRM APIs [T1].
- A Super Admin can grant the HubSpot connector for Claude read-only access to sensitive properties and engagements during installation [T1].
- Conversations access also follows inbox restrictions: help desk conversations are visible to all users; restricted conversations inbox threads are only queryable by the allowed users [T1].

### 2.6 Confirmation model

- Writes are confirmation-gated per tool: `manage_crm_objects` (proposed-changes summary plus explicit confirmation), `manage_segment` (each write), `manage_campaign_objects`, CMS publish and restore, blog create and publish, sequence enrollments (preview), `manage_sequences` (preview), `manage_saved_reports` (no save until confirmed) [T2].
- Unconfirmed (inference): the confirmation is a conversational step that the client and user complete. A fully autonomous agent that auto-approves gets no extra protection from it, so our skills should still do their own read-before-write and dry-run reasoning.

### 2.7 Limits

- Search: 5 filter groups x 6 filters, 200 per page; `get_crm_objects` 100 IDs; `search_owners` 100 results; `search_properties` 5 keywords. The tool definitions in your client are the most current source if they differ [T1].
- No bulk import or export tools; use the imports and exports APIs [T1].
- Same rate limits as OAuth REST calls; the burst limit is tracked per connector per account; no extra per-user or per-tool MCP limits [T1].
- Audit: creates and updates through HubSpot's built-in connectors are attributed to both the user and the connector in the audit log [T1].

## 3. Agent CLI (`hubspot`, BETA)

### 3.1 Status and history

- Beta. Commands, flags and behaviour may change without notice; writes can permanently delete live data; use `--dry-run` and a sandbox [T5].
- Public beta announced 23 Jun 2026 [T21]. The first releases in the public GitHub repo are dated 2 Jul 2026 (v0.9.0, v0.10.0) [T6].
- Release notes that change behaviour [T6]:
  - v0.11.0 (11 Aug): segments, `objects count`, `objects history`, property options commands; automatic 429 retry with backoff.
  - v0.13.0 (3 Sep): sequences read (Sales Hub Pro+, `automation.sequences.read`); association list pagination; `WAF_BLOCKED` error code.
  - v0.14.0 (9 Sep): conversations group; irreversible operations always need dry-run then confirm, at any row count.
  - v0.15.0 (22 Sep): `query` (HubSQL), analytics traffic, buyer-intent, marketing forms read, IN and NOT_IN filters; owners and activities list accept OAuth.
  - v0.16.0 (19 Oct): lead-scoring commands; marketing forms writes; `hubspot mcp tool list|get|execute` (calls remote MCP tools; read-only run immediately, others go through dry-run, digest, confirm; needs `auth login`); `--sort`/`--sort-dir`; search defaults to newest first; workflows and non-GDPR object deletes accept user OAuth; properties delete and batch-archive now require a service key; `--verbose` shows `correlationId`.
  - v0.17.0 (29 Oct): `work` commands; multi-portal support (`HUBSPOT_PORTAL_ID`, `ACCOUNT_AMBIGUOUS`, `auth list`, `logout --all`, `PORTAL_MISMATCH`, `PORTAL_UNVERIFIED`).
  - v0.18.0 (2 Nov): `headless-api` (see 3.6); the CLI app requests 27 more optional scopes.

### 3.2 Install (documented, do not run from this toolkit)

- macOS/Linux: `curl -fsSL https://api.hubapi.com/hub/cli/backend/hub-cli/latest/install.sh | sh`; Windows: `irm https://api.hubapi.com/hub/cli/backend/hub-cli/latest/install.ps1 | iex`. Single binary, no runtime dependencies; adds itself to `PATH`; check with `hubspot --version` [T5].
- Skills: `npx skills add hubspot/agent-cli-skills`, then `npx skills update` [T5][T17]. (The repo README writes it as `npx skills hubspot/agent-cli-skills` [T18].)
- Upgrade: `hubspot upgrade`; pin behaviour with `HUBSPOT_NO_AUTO_UPGRADE=1`. Uninstall: remove `~/.hubspot` and `~/.config/hubspot`, then the `PATH` entry [T5].
- Claude Cowork on Team/Enterprise: an org owner must allow egress to `api.hubapi.com` [T5].
- Safety rule applies: this is a `curl | sh` installer. Our toolkit documents it; it does not run it.

### 3.3 Auth modes

| Mode | How | Scope of access | Notes |
|---|---|---|---|
| Standard | `hubspot auth login` (browser OAuth, auto refresh; `hubspot auth logout`) | The user's own permissions, same as the UI | Some account-level metadata, schema, relationship, activity and destructive operations are not supported with OAuth alone [T5] |
| Admin | `export HUBSPOT_ACCESS_TOKEN=pat-...` (or `~/.hubspot/.env`, `~/.config/hubspot/.env`) | Whatever the service key's scopes allow | Used before cached OAuth; `unset` to go back. Broader permissions and no per-user audit trail [T5] |

- `hubspot whoami`: with OAuth shows user, account ID and scopes; with a token, only the account ID [T5].
- Missing scope: OAuth, run `hubspot auth login --force`; token, edit the key's scopes [T5].
- Error `User level OAuth token is not allowed for this endpoint` means switch to a service key [T5].
- Digest-gated commands may ask for `hubspot auth login` even in Admin mode: sign in once and keep the token set [T5].
- App Governance (Beta): Super Admins control who can connect the CLI via **Settings > Integrations > Connected Apps > Approved apps > HubSpot Agent CLI**. It does not control the binary or service keys [T5].
- `work` commands refuse service keys on purpose [T5][T18].

### 3.4 Command groups

Pattern `hubspot <noun> <verb>`; `--help` at any level is authoritative; default output JSONL (`--format json|table` available) [T5]. Groups in the guide: `objects`, `pipelines`, `properties`, `associations`, `owners`, `workflows`, `views`, `schemas`, `activities`, `reports`, `history`, `feedback`, `segments` (alias `lists`), `conversations`, `sequences`, `query`, `imports`, `analytics`, `marketing`, `buyer-intent`, `work`, plus `auth`, `whoami`, `upgrade`, `help` [T5]. Not in the guide's list but in release notes: `lead-scoring` (v0.16.0), `mcp tool` (v0.16.0), `headless-api` (v0.18.0) [T6]. The capability reference also links a `lead-scoring` section [T7].

Notable commands and flags [T5]:

- `objects types|list|get|search|create|update|merge|upsert|delete`. `--filter "email=jane@example.com"`, `"amount>10000 AND dealstage=closedwon"`, `~` for token contains. `--properties a,b` (see the conflict in 3.8). Mutations read JSONL on stdin.
- `pipelines list|get|create|update|delete|stages|stages-get|stages-create|stages-update|stages-delete`.
- `properties list|get|create|update|delete|batch-read|batch-create|batch-archive`.
- `associations list|create|delete|batch-read|batch-delete|batch-delete-labels|labels-*|limits-*`.
- `schemas list|get|create|update|delete` (custom objects; guide says Admin mode).
- `workflows list|get|create|update|delete` (v4 flows; update and delete need a safety digest).
- `views`, `activities list`, `activities transcript get|delete`, `activities emails threads get`, `reports create|list|get|fetch-dataset|insights|clone|favorite|unfavorite|delete`, `history` (local audit log of destructive operations).
- Filter operators taught by the skills: `=`, `!=`, `>`, `>=`, `<`, `<=`, `~` (CONTAINS_TOKEN, whole words), `@=` (IN), `@!=` (NOT_IN), bare `name` (has property), `!name` (no value). Max 5 `--filter` groups, 6 conditions each, 18 total [T18 audience-targeting].

### 3.5 Safety model: dry-run, digest, confirm

- Every write supports `--dry-run`; dry-run output is shape-compatible with the next command's input [T5].
- Irreversible operations (delete, merge, update, upsert, association deletes and limit updates, metadata deletes) always need dry-run, then `--digest <hash> --confirm <value>`, at any row count (v0.14.0) [T6][T18 bulk-operations].
- Confirm values: single update or delete = the record ID; batch = the row count; upsert = row count always; merge = secondary ID or pair count; metadata deletes = the target name (schema name, workflow name, report name) [T18].
- Digests expire after 300 seconds (`expires_in_seconds 300`; the inbox triage skill says 5 minutes). Mint each digest right before use [T18].
- Error codes to handle: `digest_required`, `confirm_mismatch`, `digest_expired`; `--force` is deprecated and ignored [T18].
- Creates are "additive" and never digest-gated; their `--dry-run` is a plain preview [T18 sales-execution].
- `hubspot history` is an audit log only; it cannot restore anything [T18].
- Conflict: the guide's "bulk delete bounced contacts" example pipes straight into `objects delete` without a dry-run [T5]; since v0.14.0 that would stop at `digest_required` [T6].

### 3.6 `headless-api` (BETA, gated)

- Added in v0.18.0 (2 Nov 2026): `hubspot headless-api list`, `get`, `execute`, `suggest`, "for calling HubSpot endpoints that have no native command". Read-only endpoints run immediately; every other endpoint goes through dry-run, digest and confirm. Behind a beta: request access at `https://app.hubspot.com/portal-recommend/l?slug=product-updates/&rollout=360912` [T6].
- The 27 extra optional scopes include `marketing.campaigns.write`, `crm.objects.goals.*`, `crm.objects.forecasts.read`, `crm.schemas.forecasts.read`, `marketing.email.*`, `marketing.aeo.*`, `brand_identity.read`, commerce and schema scopes, `work.access`, `reporting.full.admin`, `business_units_view.read`, `crm.objects.partner-clients.read` [T6].
- Not documented in the Agent CLI guide as of 28 Dec 2026 [T5]. Unconfirmed: exact flags, which endpoints are exposed, and whether it honours service keys. Check `hubspot headless-api --help` on a machine where the install has been approved.

### 3.7 Limits and known gaps

- Rate limits: the CLI retries 429s with backoff (v0.11.0) [T6]; the underlying API limits still apply [T23].
- Search and list return at most 100 rows per call; a result of exactly 100 is almost always truncated; paginate with `--after` until `meta.next` is empty [T18 sales-reporting, bulk-operations].
- `activities list` defaults to 100 and has no `--after` cursor, so long histories cannot be paged [T18 communication-history].
- Conversations list commands cap at 100 per page and show the cursor only in `--format json` (`.meta.next`); a `--format jsonl` redirect silently truncates [T18 conversation-inbox-triage].
- Sequences are read-only in the CLI; it cannot create sequences or enroll contacts [T18 deal-management, customer-retention].
- `--gdpr` deletes need a service key (the GDPR endpoint rejects user OAuth) [T18 quote-to-cash, bulk-operations].
- Quotes created by the CLI are always DRAFT; share links, PDFs, approval routing and invoice creation need the UI [T18 quote-to-cash].
- `workflows list` reads `/automation/v4/flows` only; classic `/automation/v3/workflows` are not returned (an empty list is not a scope error) [T18 workflow-automation].
- `workflows create --dry-run` makes no API call and does not validate the body; `update --dry-run` does reject a missing `revisionId` [T18 workflow-automation].

### 3.8 Conflicts inside HubSpot's own CLI material

| Topic | Source A | Source B |
|---|---|---|
| `--properties` output shape | Guide: flattens to top-level `prop_<name>` fields [T5] | Skills: nested `.properties.<name>` (sales-reporting says so explicitly; crm-lookup, audience-targeting, bulk-operations use it) [T18] |
| Custom object schemas auth | Guide: `schemas list/get/create` require Admin mode (service key) [T5] | custom-object-management skill: list, get, create, update work under OAuth or a service key; only delete is service-key-only [T18] |
| `pipelines` under OAuth | Guide auth table: read and write supported with OAuth [T5] | sales-reporting skill: `hubspot pipelines` is app-token-only and 403s under user OAuth [T18] |
| `owners list` under OAuth | Guide and v0.15.0: supported with owner read access [T5][T6]; sales-reporting agrees [T18] | conversation-inbox-triage skill: returns `403 This endpoint does not support user-level OAuth tokens`, needs a service key [T18] |
| Workflows scope | Guide: `automation` scope [T5] | v4 OpenAPI: `workflows.read/write/delete` or `workflows.all.*`. Not a real conflict: `automation` is the legacy scope and maps to `workflows.all.*` in HubSpot's granular scope migration (see workflows-v4.md section 2) |

Treat `--help` output and a sandbox test as the tie-breaker; the skills repo itself says `--help` is authoritative [T18].

## 4. Developer MCP server

- Local stdio server that runs `hs mcp start`; registered under the name `HubSpotDev` [T9].
- Needs `hs` CLI 8.2.0 or newer (`npm install -g @hubspot/cli`) [T9].
- Setup: `hs mcp setup`, pick clients (Claude Code, Codex CLI, Cursor, Gemini CLI, VS Code with `code` on PATH, Devin, OpenCode; others get manual JSON), choose standalone mode (uses `npx @hubspot/cli`, optional version pin, for machines without global npm), choose skills `hubspot-new-app` and `hubspot-fix-build` (installed to `~/.claude/skills` or `~/.agents/skills`), restart the client [T9].
- Tools [T10]:
  - Docs: `guided-walkthrough-cli`, `search-docs`, `fetch-doc`, `search-knowledge-base`, `submit-feedback`.
  - Projects: `get-feature-config-schema` (platform 2025.2+), `get-build-status`, `get-build-logs`, `create-project` (auth type and distribution cannot change after the first upload), `add-feature-to-project`, `validate-project`, `upload-project` and `deploy-project` (both use your default CLI account unless the project names one), `find-projects`.
  - Account and apps: `auth-account`, `create-test-account` (returns a personal access key, treat as a secret; unspecified hubs default to Enterprise), `get-api-usage-patterns-by-app-id`, `get-apps-info`.
  - CMS: `create-cms-template`, `create-cms-module` (HubL or React), `get-cms-serverless-function-logs`; `list-cms-serverless-functions` and `list-cms-remote-contents` are superseded by `hs cms function list` and `hs cms list`.
- Boundary: this server builds apps and CMS assets; it is not for CRM data (that is the remote server) [T1].

## 5. `hs` developer CLI

- `@hubspot/cli`, the developer platform CLI for building apps, themes and modules. HubSpot's skills repo stresses it is distinct from the `hubspot` agent CLI [T18].
- Local auth: `hs accounts auth` or `hs init`, which stores a personal access key used by CLI commands [T11].
- Used for projects (`hs project create`), CMS (`hs cms list`, `hs cms function list`) and the developer MCP server (`hs mcp setup`, `hs mcp start`) [T9][T10].
- User-level apps need CLI 8.15.0 and `platformVersion` 2026.09 [T16].
- Not read in full: the install page (https://developers.hubspot.com/docs/developer-tooling/local-development/hubspot-cli/install-the-cli). Unconfirmed beyond the npm command above.

## 6. Service keys

- Status: the replacement for creating new legacy private apps. Legacy private app creation ended 28 Sep 2026 for accounts created on or after that date and 26 Oct 2026 for older accounts; existing legacy private apps keep working until the September 2027 enforcement [T13][T14][T22]. HubSpot still labels service keys "public beta" (Fall 2026 Spotlight) and the doc title carries "(BETA)" [T15][T12].
- Who can create and manage: Super Admins and users with the Developer tools access permission [T12].
- Create: **Development > Keys > Service keys > Create service key**, name it, **Add new scope**, tick scopes (search with "Find a scope"), **Update**, review ("Summary of selected scopes"), **Create**, confirm [T12]. The changelogs give the path as **Settings > Integrations > Service Keys** [T13][T15]; the UI path has moved, so search settings if neither matches.
- Use: **Show**, **Copy**; send as `Authorization: Bearer pat-na1-...` [T12].
- Scopes are object-specific (for example `crm.objects.contacts.read`) and can be edited after creation [T12].
- Activity logging: **View logs** on the key's page shows recent requests [T12]; the changelog calls this built-in activity logging [T13]. In Agent CLI Admin mode there is no per-user audit trail [T5].
- Rotation [T12]:
  - Automatic rotation is off by default; turn it on per key for every 3, 6 or 12 months; manual rotation is disabled while it is on; Super Admins and Developer tools users get emails when it rotates and before the old key expires.
  - Manual: **Rotate > Rotate and expire now** (compromise) or **Rotate and expire later** (old key expires in 7 days; **Expire now** or **Cancel rotation**, which revokes the new key). HubSpot recommends rotating every six months.
- Delete: type the key's name to confirm [T12].
- Limits: same as privately distributed apps (Free/Starter 100 requests per 10 s and 250,000 per day; Professional 190 per 10 s and 625,000 per day; Enterprise 190 per 10 s and 1,000,000 per day) [T12][T23].
- Combined cap: 100 project-based apps, service keys and MCP connectors per account [T12][T3].
- Cannot: authenticate webhooks, make calls inside UI extensions, or use other developer platform features. Only REST API requests [T12].
- Sequences API: only works for user-level apps, so a service key cannot enroll contacts in sequences via REST [T20].

## 7. Project-based apps: static auth vs OAuth

| | Static auth | OAuth |
|---|---|---|
| Use when | One account only | More than one account, marketplace or allowlisted [T11] |
| Config (`app-hsmeta.json`) | `"distribution": "private"`, `"auth": {"type": "static", ...}` [T11] | `"auth": {"type": "oauth", "redirectUrls": [...]}`, `"distribution": "marketplace"` or `"private"` (private = up to 10 allowlisted accounts at a time) [T11] |
| Token | Static access token in the app settings [T11] | Per-install access token from your own hosted OAuth backend [T11] |
| Scopes | `requiredScopes`, `optionalScopes`, `conditionallyRequiredScopes` [T11] | Same fields [T11] |
| User-level | Not supported [T16] | Supported with `isUserLevel: true` [T16] |

- Pick carefully: the developer MCP `create-project` tool says auth type and distribution cannot be changed after the first upload [T10].
- Apps (unlike service keys) can use webhooks, UI extensions, serverless functions, custom workflow actions and other platform features [T12][T16].
- Client secrets can be rotated for project-based apps, legacy public apps and MCP auth apps [T11].
- Client credentials tokens (app-level, short expiry) are used for the webhooks journal (`developer.webhooks_journal.*`) and, from 2027-03, developer logs and secrets APIs [T11].

## 8. User-level apps

- Requires `platformVersion` 2026.09 and CLI 8.15.0; set `"isUserLevel": true`; OAuth only [T16]. GA in platform 2026.09 per the Fall 2026 Spotlight [T15].
- Each user installs and gets access limited to their own permissions; actions show as `[User] via [app name]` in audit logs [T16].
- Existing account-level apps cannot be migrated; create a new app [T16].
- Not supported for user-level apps: app cards, serverless functions, webhooks (v3, v4), custom workflow actions, agent tools, app events, app objects, CMS, SCIM. APIs and app pages are partial [T16].
- Some APIs only work for user-level apps, notably the 2026-09 Sequences API [T20].

## 9. HubSpot's official skills

HubSpot publishes two collections: plugin skills for agents using the remote MCP server (`hubspot/hubspot-mcp-plugins`) and Agent CLI skills (`hubspot/agent-cli-skills`) [T17]. The developer MCP setup adds two more (`hubspot-new-app`, `hubspot-fix-build`) [T9].

### 9.1 `hubspot/agent-cli-skills` (19 skills) [T18]

`bulk-operations` is the foundation; every other skill assumes it.

| Skill | Purpose | Key rules and gotchas it teaches |
|---|---|---|
| `bulk-operations` | JSONL pipes, batch read, pagination, dry-run/digest/confirm, `history` | `hubspot --help` is authoritative; run `objects types` first; never `xargs` one process per ID; batch get about 100 IDs; list/search max 100 per call, so paginate; irreversible ops always need dry-run, digest, confirm; confirm values (ID, row count, name); digest TTL 300 s; `history` cannot restore; `--gdpr`, association create/delete/labels/limits and schema delete are service-key-only server side |
| `audience-targeting` | Build contact segments | One `--filter` = AND group, several = OR; `~` is whole-word token match, no regex; prefer `@=` for enum lists (one condition); "none of these or empty" needs two groups because NOT_IN skips empty values; firmographics live on companies; `associations list` pages at 100 and truncates silently; `buyer-intent` needs OAuth (no service keys) |
| `communication-history` | Activity history and pre-call briefs | `activities list` rows are flat with ISO timestamps; filter on `lastModified` for point-in-time; `--activity-type` filters kind (`--type` is now object type); default limit 100 and no cursor; transcript delete is digest-gated |
| `conversation-history-brief` | Conversation threads for a contact across inboxes | `threads list` needs `--inbox-id` (loop all inboxes); page with `--format json` and `.meta.next`; threads carry `originalChannelId`, not a channel type; subject is not guaranteed; check `text` and `richText` |
| `conversation-inbox-triage` | Audit, assign and archive inbox threads | Same paging trap; no server-side status filter; actor IDs look like `A-<id>`; archive is a per-thread dry-run then confirm; preview and get approval for the whole candidate set before archiving; drive loops from a file, not a pipe; digests expire in 5 minutes |
| `crm-data-quality` | Find incomplete records, normalise, dedupe | `!name` = no value, bare `name` = has value; paginate before dedupe; merge is irreversible (confirm = secondary ID or pair count); HubSpot-defined read-only options are rejected; recovery is restoring the secondary from the recycle bin |
| `crm-lookup` | Find records and traverse associations | email and domain are exact match, lowercase them; `~` misses substrings ("acme" does not match "AcmeCorp"); plural object names in `--from`; associations list then one batched `objects get` |
| `custom-object-management` | Custom object schemas | Delete removes the schema and all its records, confirm = schema name; update only patches labels and description; auth claim conflicts with the guide (see 3.8) |
| `customer-retention` | Find inactive customers, create follow-up tasks | Verify each property exists first (schema is portal-specific); `notes_last_contacted` vs `hs_last_sales_activity_date`; subscription status enums are portal-specific; no native churn score; `objects history --properties lifecyclestage` shows what changed a value |
| `data-enrichment` | Match external data by email or domain | Use `objects upsert --id-property email` (or `domain`), not search-then-create; lowercase keys; CLI batches 100 rows per call; output order matches input; verified search cap of 5 OR groups (`400 too many filterGroups`) |
| `deal-management` | Deal lifecycle | Pipeline and stage IDs are portal-specific, discover every run; associations must be built from `objects create` output (two passes, abort on any failed create); `hs_is_closed` and `hs_is_closed_won` are read-only; `lifecyclestage` is forward-only; `closedate` is `YYYY-MM-DD` |
| `quote-to-cash` | Products, quotes, line items, invoices | Invoices, subscriptions, orders, carts show an empty `objectTypeId` and 403 without the right scope; CLI quotes are DRAFT; `discount` is writable, `hs_total_discount` is computed; share links, PDFs, approvals, invoice creation are UI-only |
| `sales-execution` | Log calls, notes, meetings, tasks | Activities are invisible in the UI until associated; `hs_timestamp` is written in Unix ms; a task's `hs_timestamp` is its due date; read enums with `properties options-list` |
| `sales-reporting` | Briefings, pipeline snapshots, win/loss | Every property value is a string; numeric blanks can be `null` or `""`; exactly 100 rows means truncated; won/lost from stage metadata or `hs_is_closed_won` |
| `team-ownership` | Assign and audit owners | Resolve owner IDs from email every time (portal-specific); no teams object, group client-side; reassign = search, reshape, dry-run, confirm |
| `ticket-resolution` | Ticket intake, triage, close | Stage IDs and enum options (`hs_ticket_priority`, `hs_ticket_category`, `hs_resolution`) are portal-specific; closing = closed stage plus a valid `hs_resolution` value, HubSpot computes the rest |
| `visitor-identification` | Conversations visitor tokens | Pro or Enterprise; scope `conversations.visitor_identification.tokens.create`; 12-hour token; server-side only. Outdated: still says to add the scope to a "private app" under Settings > Integrations > Private Apps, which new accounts can no longer create |
| `work` | HubSpot Work projects and tables | OAuth only; write stored `values`, speak in `labels`; done = the table's `doneValue`; writes can fire Work agents and notify people; comments and records cannot be edited or deleted from the CLI; 100 records per call; send only changed values |
| `workflow-automation` | List, create, update, delete v4 workflows | No search command (list then jq); classic v3 workflows not returned; v4 pages at 100; create needs `type`, `flowType: WORKFLOW`, `objectTypeId`; easiest path is copying a similar workflow; update is a full PUT with `revisionId` and `type`; a partial body wipes the enrollment trigger; delete confirm = workflow name; deleted workflows cannot be restored via API; the repo's example flows are placeholders |

### 9.2 `hubspot/hubspot-mcp-plugins` [T19]

Two Claude plugins, both bundling the HubSpot MCP server at `https://mcp.hubspot.com/anthropic`. Documented installs: Claude Code `/plugin marketplace add hubspot/hubspot-mcp-plugins` then `/plugin install hubspot-sales@hubspot-claude-plugins`, or `npx skills add hubspot/hubspot-mcp-plugins` for other agents [T17]; the repo README shows `/install-plugin https://github.com/HubSpot/hubspot-mcp-plugins` [T19]. Every skill warns that tool names may change and to look for alternates [T19].

HubSpot Sales plugin (9 skills, plus agents `account-research.md` and `brief-fetcher.md`, whose bodies I did not review):

| Skill | Purpose | Key rules and gotchas |
|---|---|---|
| `hubspot` | Main entry and connection check | Checks the connection with `get_organization_details`; offers `suggest_connectors` when HubSpot is not connected; record links use `https://[uiDomain]/contacts/[portalId]/[objectType]/[id]` |
| `call-prep` | Pre-call brief | Ask only "who's the call with?" first; disambiguate multiple matches; find deals via an `associations.contact` filter; save the brief as a note (`hs_note_body`, `hs_timestamp`) associated to contact and deal; fall back to calendar and email for unknown contacts |
| `contact-lookup` | Read-only contact snapshot | Last 3 notes, open tasks, deals; flag last contact over 60 days; omit empty sections; end with the record link |
| `daily-brief` | Prioritised daily plan | Never auto-creates tasks; suggestions only, created after "add all"; filter results to the user's `hubspot_owner_id`; dedupe suggestions against existing tasks |
| `follow-up` | Draft outreach | Drafts only; opens HubSpot's compose panel via `?interaction=email&initialEmailSubject=...&initialEmailBody=...` (percent-encoding, no `+`); does not save a note; next-stage logic must use the deal's own pipeline (portals have several); ask before any stage change |
| `import-contacts` | Import from CSV, paste or connectors | Map columns and confirm properties exist; drop internal-domain emails; dedupe with `email IN` searches in batches of 50; confirmation widget before any write; batches of 50; associate or create companies; cap history notes at 100; never create speculative deals |
| `log-call` | Log a call and update records | One confirm block before writing; stage resolution is fail-closed (pipeline-specific stages, never guess); always creates a follow-up task; reports partial failures |
| `onboarding` | First-run setup | Read the `total` field, never count returned rows; HubSpot pre-populates 2 sample contacts; never show placeholder IDs to the user |
| `pipeline-pulse` | Pipeline snapshot | Excludes closedwon/closedlost; stalled = 21+ days since last modified; suggests tasks, creates only on reply |

HubSpot Partner plugin (3 skills, for Solutions Partner portals; every skill reads PARTNER_CLIENT, object `0-145`):

| Skill | Purpose | Key rules and gotchas |
|---|---|---|
| `book-pulse` | Book-of-business snapshot | Read-only, never edits or contacts anyone; check PARTNER_CLIENT access first and pick the right connector; count the whole active book (follow pagination, state partial coverage); `hs_next_renewal_date` does not roll forward; past dates are "verify", never "overdue"; use the record URL the tool returns, never build one from `hs_portal_id` |
| `renewal-radar` | Upcoming renewals per Hub | Read-only; do not filter on `hs_next_renewal_date IS NOT NULL`; per-Hub renewal fields; MRR fields are account-level; the Contract Manager is the coordination contact; check for an existing renewal deal before suggesting a new one |
| `expansion-opportunities` | Expansion signals | Body not reviewed. Per `book-pulse`, it uses the ML field `hs_revenue_signals` plus seat, credit and contact capacity, and pulls signal explanations on demand |

### 9.3 Developer MCP skills

`hubspot-new-app` (plan and create an app project) and `hubspot-fix-build` (find and fix a failed build), installed by `hs mcp setup` [T9].

## 10. Routing table: which interface for which job

| Operator job | Prefer | Why |
|---|---|---|
| Look up a record or answer a CRM question in chat | Remote MCP (`search_crm_objects`, `get_crm_objects`, `query_crm_data`) | Acts as the user with their permissions; no keys to manage [T1][T2] |
| Same, from a terminal agent or script | Agent CLI `objects search/get`, or our REST catalog | JSONL output, batch reads [T5] |
| Create or update a handful of records with a human watching | Remote MCP `manage_crm_objects` | Built-in proposed-changes confirmation [T2] |
| Bulk update, reassign, upsert (100+ rows) | Agent CLI with dry-run, digest, confirm; or our REST executor on batch endpoints | MCP has no bulk tools; CLI guard forces a preview [T1][T6] |
| Large import or export | REST imports and exports APIs (CLI has `imports`, not exports) | MCP explicitly has none [T1][T5] |
| Unattended or scheduled jobs (nightly sync, monitors) | REST with a service key | MCP needs a signed-in user [T1]; CLI `work` refuses service keys [T5] |
| Merge duplicates | Agent CLI `objects merge` (digest) or REST merge, after a read and a human OK | Irreversible; no MCP merge tool [T2][T18] |
| GDPR permanent delete | REST GDPR endpoint or CLI `--gdpr` with a service key | User OAuth is rejected [T18] |
| Custom properties, pipelines, labels, custom objects | MCP (create and edit) for small changes; CLI Admin mode or REST for scripted ones | Schema writes often need account-level access [T1][T5] |
| Create or edit standard workflows | REST v4 flows or CLI `workflows` (v4), always created OFF and verified in the UI | No MCP workflow tool [T2][T7]. v4 APIs go unsupported on 30 Mar 2027, so keep the version switchable; see workflows-v4.md |
| Agent Hub workflows | REST 2027-03-beta Workflows API | It applies only to Agent Hub workflows [T24] |
| Enroll contacts in a sequence | MCP `manage_sequence_enrollments` (10 at a time, with preview) or REST Sequences API from a user-level app | CLI cannot enroll; REST sequences reject account-level apps [T2][T18][T20] |
| Marketing email drafts | MCP `manage_marketing_email` or REST | Publishing via REST needs Marketing Hub Enterprise or the transactional add-on (see api-gotchas.md) |
| Website pages and blog posts | MCP built-in connectors, or REST | Custom connectors lack the website page and blog tools [T2] |
| Inbox triage | Agent CLI `conversations` (mind the paging trap) | MCP conversation tools are read-only [T2][T18] |
| Reports | CLI `reports`, or MCP `manage_saved_reports` in Claude or ChatGPT built-in connectors | Saved-report tool is built-in only [T2][T5] |
| HubSpot Work projects and tables | Agent CLI `work` (OAuth) | Only interface listed [T7] |
| An endpoint with no native command | Our generic REST catalog; CLI `headless-api` only where the account has beta access | `headless-api` is gated [T6] |
| Build an app, theme or module | `hs` CLI plus developer MCP | Not a CRM data tool [T9][T10] |
| UI-only tasks (creating service keys and MCP connectors, App Governance, quote PDFs and share links, editing new-editor forms, final workflow checks) | Computer use in app.hubspot.com, or hand to a human | No API path in the sources above [T3][T12][T18] |
