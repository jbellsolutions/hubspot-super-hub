# Capabilities

Generated from `hubspot_hub/data/capabilities.json`, the routing table behind `hshub route` and MCP `hubspot_route`. Each row names the preferred surface, then the alternatives.

| Area | Capability | Best surface | API search | HubSpot MCP tools | Dashboard pages | Skill |
| - | - | - | - | - | - | - |
| admin | Account details and API usage | api | `account details` | `get_organization_details` | `account_defaults`, `account_billing` | hubspot-admin |
| admin | Audit logs and login history | api | `audit logs` | none | `audit_log` | hubspot-admin |
| admin | Brands (business units) and currencies | api | `business units` | none | `currencies` | hubspot-admin |
| admin | Portal audit and governance | dashboard | none | none | `data_quality`, `audit_log`, `properties` | hubspot-admin |
| admin | Sandboxes | dashboard | none | none | `sandboxes` | hubspot-admin |
| admin | Service keys and apps | dashboard | none | none | `service_keys`, `legacy_apps`, `dev_overview`, `connected_apps` | hubspot-admin |
| admin | Users, teams and permissions | dashboard | `users` | `get_organization_details`, `get_user_details` | `users_teams`, `permission_sets` | hubspot-admin |
| admin | Webhooks | api | `webhooks` | none | `dev_projects` | hubspot-admin |
| ai | Breeze agents and AI features | dashboard | none | none | `agent_hub`, `customer_agent`, `prospecting_agent`, `agent_builder`, `breeze_assistant` | hubspot-ai |
| ai | Connect an AI assistant to HubSpot (MCP) | hubspot_mcp | none | `get_user_details`, `discover_hubspot_schema`, `tool_guidance` | `mcp_connectors` | hubspot-ai |
| automation | Build or edit a workflow | dashboard | `create workflow` | none | `agent_hub_workflows`, `workflow_editor` | hubspot-workflows |
| automation | Custom workflow actions and code | dashboard | `actions` | none | `workflow_editor` | hubspot-workflows |
| automation | Enroll or unenroll records in a workflow | api | `enroll workflow` | none | `workflows` | hubspot-workflows |
| automation | Read and audit workflows | api | `flows` | none | `workflows`, `agent_hub_workflows` | hubspot-workflows |
| automation | Sequences: enroll and manage | api | `sequences enroll` | `get_sequences`, `get_sequence_enrollments`, `manage_sequence_enrollments`, `manage_sequences` | `sequences` | hubspot-sales |
| cms | Blog posts | api | `blog post` | `manage_blog_post` | `blog`, `blog_settings` | hubspot-cms |
| cms | Domains | api | `domains` | none | `domains`, `email_sending_domain` | hubspot-cms |
| cms | Files | api | `upload file` | none | `files` | hubspot-cms |
| cms | HubDB tables | api | `hubdb rows` | none | `hubdb` | hubspot-cms |
| cms | Knowledge base articles | dashboard | `knowledge base` | none | `knowledge_base` | hubspot-service |
| cms | Themes, templates and modules (source code) | api | `source code` | none | `design_manager` | hubspot-cms |
| cms | URL redirects | api | `url redirects` | none | `domains` | hubspot-cms |
| cms | Website and landing pages | api | `landing pages` | `manage_landing_page`, `manage_website_page`, `render_asset`, `get_content_analytics_report` | `website_pages`, `landing_pages`, `page_editor` | hubspot-cms |
| commerce | Invoices | api | `invoices` | none | `invoices` | hubspot-commerce |
| commerce | Payments, subscriptions and payment links | dashboard | `payment links` | none | `payments`, `subscriptions`, `payment_links` | hubspot-commerce |
| commerce | Products, line items and price books | api | `products` | none | `products` | hubspot-commerce |
| crm | Associations and association labels | api | `associations labels` | `manage_association_labels`, `manage_crm_objects` | `data_model` | hubspot-crm |
| crm | Create and manage properties and property groups | api | `properties` | `search_properties`, `get_properties`, `manage_custom_properties` | `properties` | hubspot-crm |
| crm | Create, update or upsert records | api | `objecttype batch upsert` | `manage_crm_objects` | `contact_record`, `object_record` | hubspot-crm |
| crm | Custom objects and object schema | api | `schemas` | `manage_custom_object_types`, `discover_hubspot_schema`, `manage_object_type_activations`, `manage_object_type_renames` | `data_model`, `custom_object_index` | hubspot-crm |
| crm | Data quality and duplicate management | dashboard | `data quality` | none | `data_quality`, `duplicates` | hubspot-crm |
| crm | Delete or restore records | dashboard | `archive contacts` | none | `object_index` | hubspot-crm |
| crm | Export records | api | `exports` | none | `exports_log` | hubspot-crm |
| crm | Find, read and search records | api | `search objects` | `search_crm_objects`, `get_crm_objects`, `query_crm_data` | `contacts`, `companies`, `deals`, `tickets`, `object_index` | hubspot-crm |
| crm | Import records from a file | dashboard | `imports` | none | `imports` | hubspot-crm |
| crm | Lifecycle stages and lead status | dashboard | `properties` | `manage_crm_objects` | `properties`, `data_model` | hubspot-crm |
| crm | Log activities: notes, calls, emails, meetings, tasks | api | `create note` | `manage_crm_objects`, `search_communications` | `contact_record`, `tasks`, `calls` | hubspot-crm |
| crm | Merge duplicate records | dashboard | `merge contacts` | none | `duplicates` | hubspot-crm |
| crm | Pipelines and stages | api | `pipelines` | `manage_custom_pipelines`, `discover_hubspot_schema` | `pipelines_deals`, `pipelines_tickets`, `pipelines_other` | hubspot-crm |
| crm | Record page layouts, views and workspaces | dashboard | none | none | `record_customization`, `object_index` | hubspot-crm |
| crm | Segments (lists) | api | `lists memberships` | `query_segments`, `manage_segment` | `segments`, `segment_detail` | hubspot-crm |
| crm | Who changed a value (property history) | api | `read object` | `get_crm_objects` | `object_record`, `audit_log` | hubspot-crm |
| marketing | AEO (answer engine optimization) | hubspot_mcp | `aeo` | `get_aeo_metrics`, `manage_aeo_prompts`, `manage_aeo_recommendations` | `aeo` | hubspot-ai |
| marketing | Ads | dashboard | none | none | `ads` | hubspot-marketing |
| marketing | Campaigns and attribution | hubspot_mcp | `campaigns` | `manage_campaign_objects`, `read_campaign_data`, `get_campaign_attribution_reports` | `campaigns`, `attribution_reports` | hubspot-marketing |
| marketing | Forms | api | `forms` | none | `forms`, `form_editor` | hubspot-marketing |
| marketing | Lead scoring | dashboard | `lead scoring` | none | `lead_scoring` | hubspot-marketing |
| marketing | Marketing email drafts and content | api | `marketing email` | `manage_marketing_email`, `get_marketing_email_analytics` | `marketing_email`, `email_editor` | hubspot-marketing |
| marketing | Marketing events | api | `marketing events` | none | `marketing_events` | hubspot-marketing |
| marketing | Send or schedule a marketing email | dashboard | `marketing email` | none | `marketing_email` | hubspot-marketing |
| marketing | Social posts | hubspot_mcp | none | `get_social_channels`, `read_social_posts`, `get_social_post_analytics`, `manage_social_posts` | `social` | hubspot-marketing |
| marketing | Subscription types and email preferences | api | `subscriptions` | none | `subscription_types`, `privacy_consent` | hubspot-marketing |
| marketing | Transactional email | api | `single send` | none | `marketing_email` | hubspot-marketing |
| migration | Migrate from GoHighLevel or another CRM | api | `imports` | none | `imports`, `data_model` | hubspot-migration |
| reporting | Content and traffic analytics | hubspot_mcp | none | `get_content_analytics_report`, `get_marketing_email_analytics` | `traffic_analytics` | hubspot-reporting |
| reporting | Reports and dashboards | dashboard | `reports` | `manage_saved_reports`, `query_crm_data` | `reports_list`, `dashboards`, `report_builder`, `data_studio` | hubspot-reporting |
| sales | Calling and call records | api | `calls` | `search_communications` | `calls`, `calling_settings` | hubspot-sales |
| sales | Deals and deal pipeline work | api | `search deals` | `search_crm_objects`, `manage_crm_objects` | `deals`, `deals_board`, `deal_record` | hubspot-sales |
| sales | Forecasting and goals | dashboard | `goal targets` | none | `forecast` | hubspot-reporting |
| sales | Leads and prospecting | api | `leads` | `search_crm_objects`, `manage_crm_objects` | `leads`, `sales_workspace`, `prospecting_agent` | hubspot-sales |
| sales | Meetings scheduler links | api | `scheduler meetings` | none | `meetings` | hubspot-sales |
| sales | Quotes | dashboard | `quote` | none | `quotes` | hubspot-commerce |
| sales | Sales email templates and snippets | hubspot_mcp | none | `get_sales_templates`, `manage_sales_templates` | `message_templates`, `snippets` | hubspot-sales |
| sales | Text contacts (SMS) | dashboard | none | none | `sms` | hubspot-sales |
| service | Chatflows and bots | dashboard | none | none | `chatflows` | hubspot-service |
| service | Customer portal and SLAs | dashboard | none | none | `customer_portal` | hubspot-service |
| service | Feedback surveys | dashboard | `feedback submissions` | none | `feedback_surveys` | hubspot-service |
| service | Help desk and inbox conversations | hubspot_mcp | `conversations` | `search_conversations`, `get_conversation_channel_metadata` | `help_desk`, `inbox` | hubspot-service |
| service | Tickets | api | `tickets` | `search_crm_objects`, `manage_crm_objects` | `tickets`, `ticket_record`, `help_desk` | hubspot-service |

## Known gaps

- **Delete or restore records**: Restoring deleted records is done in the recycling bin in the UI; GDPR delete is permanent.
- **Record page layouts, views and workspaces**: Record layouts, saved views and workspaces are configured in the UI.
- **Social posts**: No public REST API for social publishing; use HubSpot's MCP server (social.publish scope) or the dashboard.
- **Ads**: Ads accounts, audiences and campaigns are managed in the dashboard.
- **Domains**: Connecting a domain and DNS records is done in the dashboard and at the DNS host.
- **Chatflows and bots**: Chatflows and bots are built in the dashboard.
- **Customer portal and SLAs**: Customer portal, SLA and routing settings are dashboard tasks.
- **Service keys and apps**: Service keys and apps are created in Development in the dashboard (Super Admin or Developer tools permission).
- **Sandboxes**: Sandboxes are an Enterprise feature managed in the dashboard.
- **Breeze agents and AI features**: Breeze agents are configured in the dashboard.
