#!/usr/bin/env python3
"""Source of hubspot_hub/data/capabilities.json (the routing table behind `hshub route`).

Edit the rows here, then run this script: it checks every API search against the catalog,
every MCP tool against HubSpot's official tool list and every dashboard key against the
dashboard map, and refuses to write a table with broken references.

best: api | hubspot_mcp | dashboard | agent_cli (the preferred surface for the job).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hubspot_hub import catalog  # noqa: E402

MCP_TOOLS = {  # https://developers.hubspot.com/docs/apps/developer-platform/build-apps/remote-mcp-server-tools (archived Dec 2026)
    'get_user_details', 'get_organization_details', 'manage_onboarding', 'discover_hubspot_schema', 'search_crm_objects',
    'get_crm_objects', 'manage_crm_objects', 'query_crm_data', 'search_owners', 'search_properties', 'get_properties',
    'manage_custom_properties', 'manage_custom_pipelines', 'manage_association_labels', 'manage_custom_object_types',
    'manage_object_type_renames', 'manage_object_type_activations', 'query_segments', 'manage_segment',
    'get_campaign_attribution_reports', 'read_campaign_data', 'manage_campaign_objects', 'manage_marketing_email',
    'get_marketing_email_analytics', 'get_aeo_metrics', 'manage_aeo_prompts', 'manage_aeo_recommendations', 'search_intent_signals',
    'get_social_channels', 'read_social_posts', 'get_social_post_analytics', 'manage_social_posts', 'manage_landing_page',
    'manage_website_page', 'manage_blog_post', 'get_content_analytics_report', 'render_asset', 'search_conversations',
    'get_conversation_channel_metadata', 'search_communications', 'get_sequences', 'get_sequence_enrollments',
    'manage_sequence_enrollments', 'manage_sequences', 'get_sales_templates', 'manage_sales_templates', 'manage_saved_reports',
    'tool_guidance', 'submit_feedback'}

def cap(area, capability, best, skill, keywords, api_search=None, mcp=(), cli=(), dashboard=(), gap=None, playbooks=(), notes=None, risk=None):
    row = dict(area=area, capability=capability, best=best, skill=skill, keywords=list(keywords))
    if api_search: row['api_search'] = api_search
    if mcp: row['hubspot_mcp'] = list(mcp)
    if cli: row['agent_cli'] = list(cli)
    if dashboard: row['dashboard'] = list(dashboard)
    if gap: row['gap'] = gap
    if playbooks: row['playbooks'] = list(playbooks)
    if notes: row['notes'] = notes
    if risk: row['risk'] = risk
    return row

CRM = 'playbook:crm-data-admin-reporting/'
MKT = 'playbook:marketing-automation-cms/'
SSC = 'playbook:sales-service-commerce-ai/'
MIG = 'playbook:ghl-to-hubspot-migration/'

ROWS = [
    # CRM data
    cap('crm', 'Find, read and search records', 'api', 'hubspot-crm', ['find', 'search', 'lookup', 'read', 'get', 'contact', 'company', 'deal', 'ticket', 'record', 'filter', 'email'],
        'search objects', ['search_crm_objects', 'get_crm_objects', 'query_crm_data'], ['objects search', 'objects get', 'objects list'], playbooks=[CRM + 'data-model-and-objects'],
        notes='CRM search: 5 requests per second, 200 per page, 10,000 results per query. query_crm_data answers aggregate questions in SQL without joins.'),
    cap('crm', 'Create, update or upsert records', 'api', 'hubspot-crm', ['create', 'update', 'upsert', 'edit', 'change', 'set', 'property', 'value', 'bulk', 'batch', 'record'],
        'objecttype batch upsert', ['manage_crm_objects'], ['objects create', 'objects update', 'objects upsert'],
        notes='Upsert by a unique property (email, or a custom unique ID) to avoid duplicates; batch 100 per request.'),
    cap('crm', 'Merge duplicate records', 'dashboard', 'hubspot-crm', ['merge', 'duplicate', 'duplicates', 'dedupe', 'deduplicate'],
        'merge contacts', (), ['objects merge'], playbooks=[CRM + 'imports-exports-data-quality'], risk='irreversible',
        notes='Review pairs in the manage duplicates tool; merges cannot be undone. API merge needs the confirm digest.'),
    cap('crm', 'Delete or restore records', 'dashboard', 'hubspot-crm', ['delete', 'remove', 'archive', 'restore', 'recycle', 'bin', 'undo'],
        'archive contacts', (), ['objects delete'], risk='destructive',
        gap='Restoring deleted records is done in the recycling bin in the UI; GDPR delete is permanent.'),
    cap('crm', 'Create and manage properties and property groups', 'api', 'hubspot-crm', ['property', 'properties', 'field', 'custom', 'dropdown', 'group', 'calculated', 'rollup'],
        'properties', ['search_properties', 'get_properties', 'manage_custom_properties'], ['properties list', 'properties create', 'properties update'],
        playbooks=[CRM + 'properties-and-naming'], notes='Calculation and rollup properties are configured in the UI when the API options do not cover them.'),
    cap('crm', 'Custom objects and object schema', 'api', 'hubspot-crm', ['custom', 'object', 'schema', 'objects', 'model', 'data', 'type'],
        'schemas', ['manage_custom_object_types', 'discover_hubspot_schema', 'manage_object_type_activations', 'manage_object_type_renames'], ['schemas list', 'schemas create'],
        playbooks=[CRM + 'data-model-and-objects'], notes='Custom objects need an Enterprise subscription.'),
    cap('crm', 'Associations and association labels', 'api', 'hubspot-crm', ['associate', 'association', 'associations', 'link', 'label', 'labels', 'relationship', 'primary'],
        'associations labels', ['manage_association_labels', 'manage_crm_objects'], ['associations list', 'associations create', 'associations labels-create'],
        notes='v4 association endpoints go unsupported 30 Mar 2027; use /crm/associations/2026-09.'),
    cap('crm', 'Who changed a value (property history)', 'api', 'hubspot-crm',
        ['changed', 'change', 'changes', 'history', 'previous', 'overwrote', 'overwritten', 'value', 'values', 'stage', 'owner', 'status', 'when'],
        'read object', ['get_crm_objects'],
        notes='Read the record with propertiesWithHistory=PROPERTY (any object\'s read operation) for every past value with its timestamp and source; '
              'then the audit log CRM data tab filtered by actor (hubspot-admin), workflow history, then integration logs.'),
    cap('crm', 'Pipelines and stages', 'api', 'hubspot-crm', ['pipeline', 'pipelines', 'stage', 'stages', 'deal', 'ticket', 'probability'],
        'pipelines', ['manage_custom_pipelines', 'discover_hubspot_schema'], ['pipelines list', 'pipelines create', 'pipelines stages-create'],
        playbooks=[CRM + 'pipelines-design']),
    cap('crm', 'Lifecycle stages and lead status', 'dashboard', 'hubspot-crm', ['lifecycle', 'stage', 'lead', 'status', 'mql', 'sql', 'customer', 'subscriber'],
        'properties', ['manage_crm_objects'], playbooks=[CRM + 'lifecycle-and-lead-status'],
        notes='The lifecycle stage property is a pipeline in recent accounts; changing stage order is a settings task.'),
    cap('crm', 'Segments (lists)', 'api', 'hubspot-crm', ['list', 'lists', 'segment', 'segments', 'static', 'active', 'dynamic', 'membership'],
        'lists memberships', ['query_segments', 'manage_segment'], playbooks=[CRM + 'segments-lists']),
    cap('crm', 'Import records from a file', 'dashboard', 'hubspot-crm', ['import', 'csv', 'spreadsheet', 'upload', 'file', 'migrate'],
        'imports', (), playbooks=[CRM + 'imports-exports-data-quality', MIG + 'migration-playbook'],
        notes='The import tool maps columns and associations interactively; the Imports API repeats a known mapping.'),
    cap('crm', 'Export records', 'api', 'hubspot-crm', ['export', 'download', 'backup', 'csv', 'extract'], 'exports', (), (),
        notes='Exports run asynchronously and email a link in the UI; the API returns a status and file link.'),
    cap('crm', 'Data quality and duplicate management', 'dashboard', 'hubspot-crm', ['quality', 'clean', 'cleanup', 'format', 'issues', 'hygiene', 'duplicate', 'prevent', 'stop', 'avoid', 'dirty'],
        'data quality', (), (), playbooks=[CRM + 'imports-exports-data-quality', CRM + 'governance-and-portal-audit']),
    cap('crm', 'Log activities: notes, calls, emails, meetings, tasks', 'api', 'hubspot-crm', ['note', 'notes', 'call', 'calls', 'task', 'tasks', 'meeting', 'activity', 'log', 'timeline', 'engagement', 'sms', 'communication'],
        'create note', ['manage_crm_objects', 'search_communications'], ['objects create'],
        notes='Set hs_timestamp to the real activity time; SMS and WhatsApp history use the communications object.'),
    cap('crm', 'Record page layouts, views and workspaces', 'dashboard', 'hubspot-crm', ['view', 'views', 'layout', 'record', 'page', 'sidebar', 'card', 'workspace', 'columns'],
        playbooks=[CRM + 'views-and-workspaces'], gap='Record layouts, saved views and workspaces are configured in the UI.'),
    # Automation
    cap('automation', 'Read and audit workflows', 'api', 'hubspot-workflows', ['workflow', 'workflows', 'automation', 'audit', 'list', 'triggers', 'actions'],
        'flows', (), (), playbooks=[MKT + 'workflows-design'], notes='Workflows APIs are previews (v4 flows and the 2027-03-beta workflows API); read definitions before editing.'),
    cap('automation', 'Build or edit a workflow', 'dashboard', 'hubspot-workflows', ['build', 'create', 'workflow', 'automation', 'automate', 'trigger', 'enrollment', 'branch', 'delay', 'action'],
        'create workflow', (), (), playbooks=[MKT + 'workflows-design', MKT + 'workflow-recipes'],
        notes='Use the editor for most builds; the beta API can create flows with supported actions. Keep new workflows off until tested.'),
    cap('automation', 'Enroll or unenroll records in a workflow', 'api', 'hubspot-workflows', ['enroll', 'unenroll', 'enrollment', 'workflow', 'trigger', 'run'],
        'enroll workflow', (), (), risk='externally visible', notes='Enrolling can send emails or texts; confirm the workflow actions first.'),
    cap('automation', 'Sequences: enroll and manage', 'api', 'hubspot-sales', ['sequence', 'sequences', 'cadence', 'outreach', 'enroll', 'follow', 'up'],
        'sequences enroll', ['get_sequences', 'get_sequence_enrollments', 'manage_sequence_enrollments', 'manage_sequences'], (),
        risk='externally visible', notes='Sequences send from the enrolling user\'s connected inbox; enrollment needs a Sales or Service Hub seat.'),
    cap('automation', 'Custom workflow actions and code', 'dashboard', 'hubspot-workflows', ['custom', 'code', 'webhook', 'action', 'javascript', 'python', 'extension'],
        'actions', (), (), notes='Custom coded actions need Data Hub Professional or Enterprise; custom workflow actions for many portals need an app.'),
    # Marketing
    cap('marketing', 'Marketing email drafts and content', 'api', 'hubspot-marketing', ['email', 'emails', 'newsletter', 'draft', 'template', 'marketing', 'campaign'],
        'marketing email', ['manage_marketing_email', 'get_marketing_email_analytics'], (), playbooks=[MKT + 'marketing-email']),
    cap('marketing', 'Send or schedule a marketing email', 'dashboard', 'hubspot-marketing', ['send', 'schedule', 'blast', 'email', 'publish'],
        'marketing email', (), (), risk='externally visible', notes='Check recipients (marketing contacts only), subscription type and suppression lists before sending.'),
    cap('marketing', 'Transactional email', 'api', 'hubspot-marketing', ['transactional', 'receipt', 'password', 'single', 'send', 'smtp'],
        'single send', (), (), notes='Needs the transactional email add-on.'),
    cap('marketing', 'Forms', 'api', 'hubspot-marketing', ['form', 'forms', 'submission', 'submissions', 'capture', 'signup', 'embed'],
        'forms', (), (), playbooks=[MKT + 'forms-and-capture']),
    cap('marketing', 'Campaigns and attribution', 'hubspot_mcp', 'hubspot-marketing', ['campaign', 'campaigns', 'attribution', 'roi', 'utm', 'source'],
        'campaigns', ['manage_campaign_objects', 'read_campaign_data', 'get_campaign_attribution_reports'], (), playbooks=[MKT + 'campaigns-and-attribution']),
    cap('marketing', 'Lead scoring', 'dashboard', 'hubspot-marketing', ['score', 'scoring', 'lead', 'fit', 'engagement'], 'lead scoring', (), (), playbooks=[MKT + 'lead-scoring']),
    cap('marketing', 'Social posts', 'hubspot_mcp', 'hubspot-marketing', ['social', 'post', 'linkedin', 'facebook', 'instagram', 'twitter', 'schedule'],
        mcp=['get_social_channels', 'read_social_posts', 'get_social_post_analytics', 'manage_social_posts'], risk='externally visible',
        gap='No public REST API for social publishing; use HubSpot\'s MCP server (social.publish scope) or the dashboard.'),
    cap('marketing', 'Ads', 'dashboard', 'hubspot-marketing', ['ads', 'ad', 'google', 'facebook', 'meta', 'linkedin', 'audience', 'retargeting'],
        gap='Ads accounts, audiences and campaigns are managed in the dashboard.'),
    cap('marketing', 'Marketing events', 'api', 'hubspot-marketing', ['event', 'events', 'webinar', 'attendance', 'registration'], 'marketing events'),
    cap('marketing', 'Subscription types and email preferences', 'api', 'hubspot-marketing', ['subscription', 'subscriptions', 'unsubscribe', 'opt', 'consent', 'preferences', 'gdpr'],
        'subscriptions', (), (), risk='compliance'),
    cap('marketing', 'AEO (answer engine optimization)', 'hubspot_mcp', 'hubspot-ai', ['aeo', 'answer', 'engine', 'chatgpt', 'share', 'voice', 'prompts', 'ai', 'search'],
        'aeo', ['get_aeo_metrics', 'manage_aeo_prompts', 'manage_aeo_recommendations'], notes='Marketing Hub Professional or Enterprise.'),
    # CMS
    cap('cms', 'Website and landing pages', 'api', 'hubspot-cms', ['page', 'pages', 'landing', 'website', 'site', 'publish', 'content'],
        'landing pages', ['manage_landing_page', 'manage_website_page', 'render_asset', 'get_content_analytics_report'], (), playbooks=[MKT + 'landing-pages-website-blog'], risk='externally visible'),
    cap('cms', 'Blog posts', 'api', 'hubspot-cms', ['blog', 'post', 'posts', 'article', 'author', 'tag'], 'blog post', ['manage_blog_post'], playbooks=[MKT + 'landing-pages-website-blog'], risk='externally visible'),
    cap('cms', 'HubDB tables', 'api', 'hubspot-cms', ['hubdb', 'table', 'tables', 'rows', 'database', 'dynamic'], 'hubdb rows'),
    cap('cms', 'URL redirects', 'api', 'hubspot-cms', ['redirect', 'redirects', 'url', 'mapping', '301', 'slug'], 'url redirects', risk='externally visible'),
    cap('cms', 'Domains', 'api', 'hubspot-cms', ['domain', 'domains', 'dns', 'ssl', 'subdomain'], 'domains', gap='Connecting a domain and DNS records is done in the dashboard and at the DNS host.'),
    cap('cms', 'Files', 'api', 'hubspot-cms', ['file', 'files', 'upload', 'image', 'images', 'pdf', 'asset'], 'upload file'),
    cap('cms', 'Themes, templates and modules (source code)', 'api', 'hubspot-cms', ['theme', 'template', 'module', 'source', 'code', 'design', 'hubl', 'css'],
        'source code', notes='HubSpot\'s developer CLI (hs) is outside code: use the Source Code API, or install hs only with the owner\'s yes.'),
    cap('cms', 'Knowledge base articles', 'dashboard', 'hubspot-service', ['knowledge', 'base', 'article', 'articles', 'help', 'center', 'docs'], 'knowledge base'),
    # Sales
    cap('sales', 'Deals and deal pipeline work', 'api', 'hubspot-sales', ['deal', 'deals', 'opportunity', 'pipeline', 'close', 'closing', 'closed', 'won', 'lost', 'amount', 'month', 'quarter'],
        'search deals', ['search_crm_objects', 'manage_crm_objects'], ['objects search', 'objects update'], playbooks=[SSC + 'deal-pipeline-management']),
    cap('sales', 'Leads and prospecting', 'api', 'hubspot-sales', ['lead', 'leads', 'prospect', 'prospecting', 'workspace', 'outbound', 'sdr'],
        'leads', ['search_crm_objects', 'manage_crm_objects'], playbooks=[SSC + 'leads-and-prospecting']),
    cap('sales', 'Quotes', 'dashboard', 'hubspot-commerce', ['quote', 'quotes', 'quoting', 'cpq', 'proposal', 'esign', 'signature', 'deal'], 'quote', (), (),
        notes='HubSpot\'s MCP quotes tool is beta and needs Revenue Hub Professional or Enterprise plus the manage revenue objects scope.'),
    cap('sales', 'Meetings scheduler links', 'api', 'hubspot-sales', ['meeting', 'meetings', 'calendar', 'booking', 'scheduler', 'appointment', 'link'], 'scheduler meetings'),
    cap('sales', 'Forecasting and goals', 'dashboard', 'hubspot-reporting', ['forecast', 'forecasting', 'quota', 'goal', 'goals', 'target'], 'goal targets'),
    cap('sales', 'Sales email templates and snippets', 'hubspot_mcp', 'hubspot-sales', ['template', 'templates', 'snippet', 'snippets', 'sales', 'email'],
        mcp=['get_sales_templates', 'manage_sales_templates']),
    cap('sales', 'Calling and call records', 'api', 'hubspot-sales', ['call', 'calling', 'phone', 'dialer', 'recording', 'transcript'], 'calls',
        ['search_communications'], notes='Calling providers integrate through the calling extensions SDK; transcripts through the transcriptions API.'),
    cap('sales', 'Text contacts (SMS)', 'dashboard', 'hubspot-sales', ['sms', 'text', 'texting', 'a2p', '10dlc', 'twilio', 'mms'],
        playbooks=[MIG + 'migration-playbook', MIG + 'when-to-keep-ghl', MKT + 'marketing-contacts-and-compliance'],
        notes='1:1 texting needs the Sales and Service SMS add-on ($75 a month) on Sales or Service Hub Professional or Enterprise; '
              'campaign texts need the Marketing SMS add-on on Marketing Hub Professional or Enterprise. US numbers only, a new A2P 10DLC '
              'registration, 3 numbers on Professional and 5 on Enterprise. SMS-heavy teams often text through a marketplace app or keep '
              'GoHighLevel for texting: read migration-playbook section 6 before recommending a route.'),
    # Service
    cap('service', 'Tickets', 'api', 'hubspot-service', ['ticket', 'tickets', 'support', 'case', 'issue', 'sla'], 'tickets', ['search_crm_objects', 'manage_crm_objects'], ['objects search']),
    cap('service', 'Help desk and inbox conversations', 'hubspot_mcp', 'hubspot-service', ['inbox', 'conversation', 'conversations', 'chat', 'help', 'desk', 'message', 'thread', 'whatsapp', 'sms'],
        'conversations', ['search_conversations', 'get_conversation_channel_metadata'], notes='Accounts with Sensitive Data on block conversation data in the MCP server.'),
    cap('service', 'Chatflows and bots', 'dashboard', 'hubspot-service', ['chatflow', 'chatflows', 'bot', 'chatbot', 'live', 'chat', 'website', 'widget'],
        gap='Chatflows and bots are built in the dashboard.'),
    cap('service', 'Feedback surveys', 'dashboard', 'hubspot-service', ['survey', 'surveys', 'nps', 'csat', 'ces', 'feedback'], 'feedback submissions'),
    cap('service', 'Customer portal and SLAs', 'dashboard', 'hubspot-service', ['portal', 'customer', 'sla', 'slas', 'routing'],
        gap='Customer portal, SLA and routing settings are dashboard tasks.'),
    # Commerce
    cap('commerce', 'Products, line items and price books', 'api', 'hubspot-commerce', ['product', 'products', 'line', 'item', 'items', 'price', 'sku', 'catalog'], 'products'),
    cap('commerce', 'Invoices', 'api', 'hubspot-commerce', ['invoice', 'invoices', 'billing', 'bill'], 'invoices', risk='money'),
    cap('commerce', 'Payments, subscriptions and payment links', 'dashboard', 'hubspot-commerce', ['payment', 'payments', 'subscription', 'subscriptions', 'checkout', 'stripe', 'charge', 'refund', 'link'],
        'payment links', risk='money', notes='Read payment and subscription records by API; refunds and payment processor setup happen in the dashboard.'),
    # Reporting
    cap('reporting', 'Reports and dashboards', 'dashboard', 'hubspot-reporting', ['report', 'reports', 'dashboard', 'dashboards', 'chart', 'kpi', 'metric', 'analytics'],
        'reports', ['manage_saved_reports', 'query_crm_data'], notes='Build in the report builder; answer one-off questions with query_crm_data or CRM search.'),
    cap('reporting', 'Content and traffic analytics', 'hubspot_mcp', 'hubspot-reporting', ['traffic', 'analytics', 'views', 'sessions', 'conversion', 'content'],
        mcp=['get_content_analytics_report', 'get_marketing_email_analytics']),
    # Admin
    cap('admin', 'Users, teams and permissions', 'dashboard', 'hubspot-admin', ['user', 'users', 'team', 'teams', 'permission', 'permissions', 'seat', 'seats', 'role', 'access', 'invite'],
        'users', ['get_organization_details', 'get_user_details'], playbooks=[CRM + 'users-teams-permissions'], risk='access',
        notes='The user provisioning API creates users and sets roles; permission sets and seats are easier to check in the dashboard.'),
    cap('admin', 'Service keys and apps', 'dashboard', 'hubspot-admin', ['key', 'keys', 'token', 'service', 'private', 'app', 'apps', 'integration', 'api'],
        gap='Service keys and apps are created in Development in the dashboard (Super Admin or Developer tools permission).', risk='access'),
    cap('admin', 'Audit logs and login history', 'api', 'hubspot-admin', ['audit', 'log', 'logs', 'history', 'login', 'security', 'activity'], 'audit logs'),
    cap('admin', 'Account details and API usage', 'api', 'hubspot-admin', ['account', 'portal', 'usage', 'limits', 'timezone', 'currency', 'hub', 'id'], 'account details', ['get_organization_details']),
    cap('admin', 'Portal audit and governance', 'dashboard', 'hubspot-admin', ['audit', 'governance', 'cleanup', 'review', 'health', 'portal'],
        playbooks=[CRM + 'governance-and-portal-audit']),
    cap('admin', 'Sandboxes', 'dashboard', 'hubspot-admin', ['sandbox', 'sandboxes', 'test', 'staging', 'deploy'], gap='Sandboxes are an Enterprise feature managed in the dashboard.'),
    cap('admin', 'Brands (business units) and currencies', 'api', 'hubspot-admin', ['brand', 'brands', 'business', 'unit', 'units', 'currency', 'currencies'], 'business units'),
    cap('admin', 'Webhooks', 'api', 'hubspot-admin', ['webhook', 'webhooks', 'subscription', 'events', 'notify'], 'webhooks',
        notes='Webhooks need an app (not a service key).'),
    # AI
    cap('ai', 'Breeze agents and AI features', 'dashboard', 'hubspot-ai', ['breeze', 'agent', 'agents', 'ai', 'assistant', 'copilot', 'customer', 'prospecting'],
        gap='Breeze agents are configured in the dashboard.'),
    cap('ai', 'Connect an AI assistant to HubSpot (MCP)', 'hubspot_mcp', 'hubspot-ai', ['mcp', 'connector', 'claude', 'chatgpt', 'gemini', 'copilot', 'oauth'],
        mcp=['get_user_details', 'discover_hubspot_schema', 'tool_guidance'], notes='Remote server https://mcp.hubspot.com, OAuth 2.1 with PKCE, acts as the signed-in user. In Claude, switch on the HubSpot '
              'connector in the Claude app (claude.ai/directory/hubspot); Claude Code then lists it as claude.ai HubSpot. A hand-added '
              'claude mcp add entry cannot authenticate (no dynamic client registration, Dec 2026). Other clients need a custom MCP '
              'connector (Development > MCP Connectors: client ID and secret).'),
    # Migration
    cap('migration', 'Migrate from GoHighLevel or another CRM', 'api', 'hubspot-migration', ['migrate', 'migration', 'ghl', 'gohighlevel', 'highlevel', 'move', 'switch', 'history', 'transfer'],
        'imports', (), (), playbooks=[MIG + 'migration-playbook', MIG + 'concept-map', MIG + 'when-to-keep-ghl', MIG + 'consultants']),
]

DASHBOARD = {
    'Find, read and search records': ['contacts', 'companies', 'deals', 'tickets', 'object_index'],
    'Create, update or upsert records': ['contact_record', 'object_record'],
    'Merge duplicate records': ['duplicates'],
    'Delete or restore records': ['object_index'],
    'Create and manage properties and property groups': ['properties'],
    'Custom objects and object schema': ['data_model', 'custom_object_index'],
    'Associations and association labels': ['data_model'],
    'Who changed a value (property history)': ['object_record', 'audit_log'],
    'Pipelines and stages': ['pipelines_deals', 'pipelines_tickets', 'pipelines_other'],
    'Lifecycle stages and lead status': ['properties', 'data_model'],
    'Segments (lists)': ['segments', 'segment_detail'],
    'Import records from a file': ['imports'],
    'Export records': ['exports_log'],
    'Data quality and duplicate management': ['data_quality', 'duplicates'],
    'Log activities: notes, calls, emails, meetings, tasks': ['contact_record', 'tasks', 'calls'],
    'Record page layouts, views and workspaces': ['record_customization', 'object_index'],
    'Read and audit workflows': ['workflows', 'agent_hub_workflows'],
    'Build or edit a workflow': ['agent_hub_workflows', 'workflow_editor'],
    'Enroll or unenroll records in a workflow': ['workflows'],
    'Sequences: enroll and manage': ['sequences'],
    'Custom workflow actions and code': ['workflow_editor'],
    'Marketing email drafts and content': ['marketing_email', 'email_editor'],
    'Send or schedule a marketing email': ['marketing_email'],
    'Transactional email': ['marketing_email'],
    'Forms': ['forms', 'form_editor'],
    'Campaigns and attribution': ['campaigns', 'attribution_reports'],
    'Lead scoring': ['lead_scoring'],
    'Social posts': ['social'],
    'Ads': ['ads'],
    'Marketing events': ['marketing_events'],
    'Subscription types and email preferences': ['subscription_types', 'privacy_consent'],
    'AEO (answer engine optimization)': ['aeo'],
    'Website and landing pages': ['website_pages', 'landing_pages', 'page_editor'],
    'Blog posts': ['blog', 'blog_settings'],
    'HubDB tables': ['hubdb'],
    'URL redirects': ['domains'],
    'Domains': ['domains', 'email_sending_domain'],
    'Files': ['files'],
    'Themes, templates and modules (source code)': ['design_manager'],
    'Knowledge base articles': ['knowledge_base'],
    'Deals and deal pipeline work': ['deals', 'deals_board', 'deal_record'],
    'Leads and prospecting': ['leads', 'sales_workspace', 'prospecting_agent'],
    'Quotes': ['quotes'],
    'Meetings scheduler links': ['meetings'],
    'Forecasting and goals': ['forecast'],
    'Sales email templates and snippets': ['message_templates', 'snippets'],
    'Calling and call records': ['calls', 'calling_settings'],
    'Tickets': ['tickets', 'ticket_record', 'help_desk'],
    'Help desk and inbox conversations': ['help_desk', 'inbox'],
    'Text contacts (SMS)': ['sms'],
    'Chatflows and bots': ['chatflows'],
    'Feedback surveys': ['feedback_surveys'],
    'Customer portal and SLAs': ['customer_portal'],
    'Products, line items and price books': ['products'],
    'Invoices': ['invoices'],
    'Payments, subscriptions and payment links': ['payments', 'subscriptions', 'payment_links'],
    'Reports and dashboards': ['reports_list', 'dashboards', 'report_builder', 'data_studio'],
    'Content and traffic analytics': ['traffic_analytics'],
    'Users, teams and permissions': ['users_teams', 'permission_sets'],
    'Service keys and apps': ['service_keys', 'legacy_apps', 'dev_overview', 'connected_apps'],
    'Audit logs and login history': ['audit_log'],
    'Account details and API usage': ['account_defaults', 'account_billing'],
    'Portal audit and governance': ['data_quality', 'audit_log', 'properties'],
    'Sandboxes': ['sandboxes'],
    'Brands (business units) and currencies': ['currencies'],
    'Webhooks': ['dev_projects'],
    'Breeze agents and AI features': ['agent_hub', 'customer_agent', 'prospecting_agent', 'agent_builder', 'breeze_assistant'],
    'Connect an AI assistant to HubSpot (MCP)': ['mcp_connectors'],
    'Migrate from GoHighLevel or another CRM': ['imports', 'data_model'],
}
for _row in ROWS:
    _row['dashboard'] = DASHBOARD.get(_row['capability'], _row.get('dashboard', []))

def main():
    ops_ok = []; problems = []
    playbook_ids = {('playbook:' + p.relative_to(ROOT / 'knowledge' / 'playbooks').with_suffix('').as_posix())
                    for p in (ROOT / 'knowledge' / 'playbooks').rglob('*.md')}
    dash_path = ROOT / 'hubspot_hub' / 'data' / 'dashboard_pages.json'
    dash_keys = {p['key'] for p in json.loads(dash_path.read_text()).get('pages', [])} if dash_path.exists() else None
    for r in ROWS:
        if r.get('api_search') and not catalog.find(r['api_search']):
            problems.append(f"{r['capability']}: api_search '{r['api_search']}' finds nothing")
        for t in r.get('hubspot_mcp', []):
            if t not in MCP_TOOLS:
                problems.append(f"{r['capability']}: unknown MCP tool {t}")
        for p in r.get('playbooks', []):
            if p not in playbook_ids:
                problems.append(f"{r['capability']}: missing playbook {p}")
        if dash_keys is not None:
            for k in r.get('dashboard', []):
                if k not in dash_keys:
                    problems.append(f"{r['capability']}: unknown dashboard page {k}")
        if r.get('api_search'):
            r['top_operations'] = [o['id'] for o in catalog.find(r['api_search'])[:3]]
        ops_ok.append(r)
    if problems:
        print('\n'.join(problems)); sys.exit(1)
    out = dict(version=1, surfaces=dict(
        api='hshub ops / hshub schema / hshub call (documented REST API, dry run first)',
        hubspot_mcp="HubSpot's remote MCP server at https://mcp.hubspot.com (OAuth as the signed-in user; in Claude, the Claude app's HubSpot connector)",
        agent_cli="HubSpot's Agent CLI 'hubspot' (beta; install only with the owner's yes)",
        dashboard='Computer use in app.hubspot.com (skill hubspot-browser, hshub open)'), capabilities=ops_ok)
    (ROOT / 'hubspot_hub' / 'data' / 'capabilities.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    print(f'{len(ops_ok)} capabilities written')

if __name__ == '__main__':
    main()
