# AI rules

Sources: the `breeze-ai` and `agent-access-and-ai-data-governance` playbooks,
`docs/research/official-agent-tooling.md`, and HubSpot's docs in `hshub docs`.

## 1. Names in 2026

The Breeze menu is now Agents; Breeze Studio is Agent Builder; new workflows are built in
Agents > Agent Hub. Breeze Assistant opens on any page with `?openBreezeAssistant=true`.
HubSpot Work is a public beta at `/l/work` that a Super Admin must turn on.

## 2. Agents and credits

| Agent | Where | Cost (since 14 Apr 2026) |
| - | - | - |
| Customer Agent | Service > Customer Agent; chat, email, phone (voice in beta) | 50 credits per resolved conversation |
| Prospecting Agent | Sales Workspace | 100 credits per lead recommended for outreach |
| Inbound Agent | Public beta since 1 Dec 2026 | Free for 14 days from publishing, then credits per qualified or partly qualified lead (rate unconfirmed) |
| Custom agents | Agent Builder | Action units from credits |

HubSpot's sources disagree on trial lengths and some tier gates (Customer Agent trial 28 or
14 days; Prospecting Agent Starter or Professional). Check the account before promising.

Roll-out order: clean data and a current knowledge base first, a credit cap with overages
off, review or approve modes first, then automate low-risk segments. Measure with source
performance and the CX score.

## 3. Guardrails

- Agent guidelines, sources, segments and actions change what customers are told: draft the
  change, get review, apply in the UI and re-run the tests.
- Bought leads and outreach agents: consent first (see hubspot-sales and hubspot-marketing).
- Audit which fields AI can write before trusting a report built on them.

## 4. Connecting an AI assistant (MCP)

- HubSpot's remote MCP server (GA 13 Apr 2026): OAuth 2.1 with PKCE, acts as the signed-in
  user with that user's permissions, 49 tools in 9 groups (list in the hubspot-operator
  skill's surfaces reference), with writes. It has no workflow, delete, merge, import or
  export tools; use `hshub` for those.
- Claude: switch on HubSpot's connector in the Claude app (https://claude.ai/directory/hubspot); Claude Code then lists it as
  `claude.ai HubSpot`. Don't add `https://mcp.hubspot.com` by hand: it has no dynamic client registration (28 Dec 2026). Other clients:
  create a connector at Development > MCP Connectors, then connect `https://mcp.hubspot.com/`
  with its client ID and secret. Connectors cannot choose scopes.
- MCP traffic counts against the account's daily API limit, with the burst limit tracked per
  connector. If the account has Sensitive Data turned on, conversation data is blocked from
  the MCP server (the REST APIs are not affected); a Super Admin can grant HubSpot's Claude
  connector read-only access to sensitive properties and engagements at installation.
- `hshub mcp` is this toolkit's own server (stdio, `hubspot_*` tools) and runs alongside
  HubSpot's: catalog, dry-run calls with guards, local docs, routing and the dashboard map.

## 5. AEO

Answer engine optimization: remote MCP `get_aeo_metrics`, `manage_aeo_prompts`,
`manage_aeo_recommendations`; REST `aeo@2027-03-beta`. Needs Marketing Hub Professional or
Enterprise or the standalone AEO subscription; prompt tracking is capped by plan.

## 6. Identity and data governance

Give each AI agent its own least-privilege identity, record its scopes, approval rules and
credit limits in the client's notes, and stop when a request needs a permission it does not
have. The audit log's actor filter shows agent changes separately from people.
