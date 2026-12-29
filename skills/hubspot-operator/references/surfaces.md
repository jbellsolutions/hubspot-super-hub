# Choosing a surface

| Surface | What it is | Use it for | Watch out for |
| - | - | - | - |
| `hshub` REST (this toolkit) | Every operation in HubSpot's public OpenAPI specs (latest 2026-09, previews, legacy), dry-run by default | Data work, bulk and unattended jobs, settings with an API, anything you must reproduce exactly | Token scopes and tier limits; 100 or 190 requests per 10 s per app; CRM search 5 per second |
| HubSpot remote MCP (`https://mcp.hubspot.com`) | HubSpot's own server, OAuth 2.1 with PKCE, acts as the signed-in user. In Claude: switch on the HubSpot connector in the Claude app (it appears in Claude Code as `claude.ai HubSpot`); don't add it with `claude mcp add` | Conversational reads, quick lookups, reviewed writes with HubSpot's built-in confirmation, SQL-like `query_crm_data`, campaign and email analytics, social posts | Needs a signed-in user (not for unattended jobs); not every capability has a tool; accounts with Sensitive Data on block conversation data |
| HubSpot Agent CLI (`hubspot`, beta) | HubSpot's terminal tool for agents with `--dry-run` digests | Bulk CRM jobs when the owner wants HubSpot's own tool | Installs by piping a script to a shell. It is outside code: install only after the owner says yes, ideally against a sandbox account first. Service-key admin mode reads `HUBSPOT_ACCESS_TOKEN`; this toolkit uses `HSHUB_TOKEN` so the two never share a token by accident |
| Dashboard (computer use, skill hubspot-browser) | Clicking in app.hubspot.com | Authoring with no API (report builder, many workflow actions, chatflows, permission sets, most settings pages), visual checks, anything the user wants to watch | Slow, needs a login, UI changes; confirm the Hub ID before acting |

Rule of thumb: read and write data through the API; author in the dashboard when no
documented API exists; use HubSpot's MCP server when a person is in the loop and the
tool exists; never mix two surfaces on the same write without reading back between them.

## Remote MCP tools by area (official list, Dec 2026)

- Account: `get_user_details`, `get_organization_details`, `manage_onboarding`
- CRM: `discover_hubspot_schema`, `search_crm_objects` (5 groups x 6 filters, 200 per page), `get_crm_objects` (100 IDs), `manage_crm_objects` (shows a proposed change and needs confirmation), `query_crm_data` (SQL subset, no joins), `search_owners`, `search_properties`, `get_properties`, `manage_custom_properties`, `manage_custom_pipelines`, `manage_association_labels`, `manage_custom_object_types`, `manage_object_type_renames`, `manage_object_type_activations`, `query_segments`, `manage_segment`
- Marketing: `get_campaign_attribution_reports`, `read_campaign_data`, `manage_campaign_objects`, `manage_marketing_email`, `get_marketing_email_analytics`, `get_aeo_metrics`, `manage_aeo_prompts`, `manage_aeo_recommendations`, `search_intent_signals`
- Social: `get_social_channels`, `read_social_posts`, `get_social_post_analytics`, `manage_social_posts` (needs `social.publish`)
- CMS: `manage_landing_page`, `manage_website_page`, `manage_blog_post`, `get_content_analytics_report`, `render_asset`
- Conversations: `search_conversations`, `get_conversation_channel_metadata`, `search_communications`
- Automation: `get_sequences`, `get_sequence_enrollments`, `manage_sequence_enrollments`, `manage_sequences`, `get_sales_templates`, `manage_sales_templates`
- Reports: `manage_saved_reports`
- General: `tool_guidance` (call it before association, attribution and SQL tools), `submit_feedback`

Source: `hshub docs read dev:apps/developer-platform/build-apps/remote-mcp-server-tools`.
Tool availability varies by subscription, permissions and connector; run
`discover_hubspot_schema` after connecting.

## Authentication choices

- Service key (beta): Development > Keys > Service keys. Account-level REST access with
  chosen scopes, rotation every 3, 6 or 12 months. Super Admins or users with the
  Developer tools permission create them. Not usable for webhooks, UI extensions or
  other app features. Best default for this toolkit.
- Legacy private app token (`pat-...`): existing ones keep working; new creation was
  disabled on 28 Sep 2026 (new accounts) and 26 Oct 2026 (older accounts).
- Project app on the developer platform: static token for private distribution or OAuth
  for marketplace apps. Needed for webhooks, custom workflow actions and CRM cards.
- OAuth (remote MCP and marketplace apps): acts as a user, respects that user's
  permissions.
