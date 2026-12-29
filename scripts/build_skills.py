#!/usr/bin/env python3
"""Generate skills/*/references/field-notes.md from the playbooks, routing table and dashboard map.

The hand-written SKILL.md and references/guide.md hold each skill's core rules. This
script adds the long tail without paraphrasing: every mapped playbook's "Agent notes" and
"Pitfalls" sections verbatim, the skill's rows from the routing table, its dashboard
pages, and pointers to its videos. Run after the playbooks, capabilities or dashboard map
change. Edit the playbooks, not the generated files.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hubspot_hub import dashboard, library  # noqa: E402
from hubspot_hub.knowledge import _front_matter  # noqa: E402

PB = ROOT / 'knowledge' / 'playbooks'
SKILL_PLAYBOOKS = {
    'hubspot-crm': ['crm-data-admin-reporting/data-model-and-objects', 'crm-data-admin-reporting/properties-and-naming',
                    'crm-data-admin-reporting/lifecycle-and-lead-status', 'crm-data-admin-reporting/pipelines-design',
                    'crm-data-admin-reporting/segments-lists', 'crm-data-admin-reporting/imports-exports-data-quality',
                    'crm-data-admin-reporting/views-and-workspaces'],
    'hubspot-workflows': ['marketing-automation-cms/workflows-design', 'marketing-automation-cms/workflow-recipes'],
    'hubspot-marketing': ['marketing-automation-cms/marketing-email', 'marketing-automation-cms/marketing-contacts-and-compliance',
                          'marketing-automation-cms/forms-and-capture', 'marketing-automation-cms/campaigns-and-attribution',
                          'marketing-automation-cms/lead-scoring', 'marketing-automation-cms/ads-social-chat',
                          'marketing-automation-cms/consultants'],
    'hubspot-cms': ['marketing-automation-cms/landing-pages-website-blog'],
    'hubspot-sales': ['sales-service-commerce-ai/deal-pipeline-management', 'sales-service-commerce-ai/leads-and-prospecting',
                      'sales-service-commerce-ai/sequences-and-sales-email', 'sales-service-commerce-ai/meetings-and-calling',
                      'sales-service-commerce-ai/tasks-queues-playbooks', 'sales-service-commerce-ai/forecasting-and-sales-analytics'],
    'hubspot-service': ['sales-service-commerce-ai/service-tickets-helpdesk', 'sales-service-commerce-ai/knowledge-base-surveys-portal'],
    'hubspot-commerce': ['sales-service-commerce-ai/quotes-products-commerce'],
    'hubspot-reporting': ['crm-data-admin-reporting/reporting-and-dashboards', 'sales-service-commerce-ai/forecasting-and-sales-analytics'],
    'hubspot-admin': ['crm-data-admin-reporting/users-teams-permissions', 'crm-data-admin-reporting/governance-and-portal-audit',
                      'crm-data-admin-reporting/agent-access-and-ai-data-governance', 'crm-data-admin-reporting/consultants'],
    'hubspot-ai': ['sales-service-commerce-ai/breeze-ai', 'crm-data-admin-reporting/agent-access-and-ai-data-governance'],
    'hubspot-migration': ['ghl-to-hubspot-migration/migration-playbook', 'ghl-to-hubspot-migration/concept-map',
                          'ghl-to-hubspot-migration/when-to-keep-ghl', 'ghl-to-hubspot-migration/consultants'],
}
VIDEO_KEYWORDS = {  # matched against a video's topics and title, across every area
    'hubspot-crm': ['data-model', 'data-quality', 'propert', 'association', 'custom-object', 'pipeline', 'lifecycle', 'segment', 'import',
                    'duplicate', 'object', 'enrichment', 'saved-view', 'record-customization', 'lead-stage', 'dropdown'],
    'hubspot-admin': ['governance', 'audit', 'teams', 'permission', 'users', 'sandbox', 'credits', 'pricing-packaging', 'data-hub', 'security'],
    'hubspot-reporting': ['report', 'dashboard', 'data-studio', 'dataset', 'goals', 'forecast', 'attribution'],
    'hubspot-workflows': ['workflow', 'enrollment', 'branches', 'delays', 'nurture', 'lead routing', 'lead rotation', 'automation', 'action logs',
                          'suppression', 'internal notifications', 'deal creation', 'go to action'],
    'hubspot-marketing': ['marketing email', 'forms', 'lead scoring', 'attribution', 'subscription', 'deliverability', 'personalization',
                          'campaign', 'ads', 'social', 'chat', 'marketing contacts', 'compliance', 'fit vs engagement'],
    'hubspot-cms': ['landing page', 'content hub', 'aeo', 'website', 'blog', 'theme', 'seo', 'redirect'],
    'hubspot-sales': ['leads-and-prospecting', 'deal-pipeline', 'meetings', 'calling', 'tasks', 'sequence', 'forecasting', 'sales-workspace',
                      'sales workflows', 'deal hygiene', 'prospecting'],
    'hubspot-service': ['service-tickets', 'helpdesk', 'help desk', 'knowledge-base', 'tickets', 'survey', 'portal'],
    'hubspot-commerce': ['quotes', 'commerce', 'payment', 'invoice', 'products'],
    'hubspot-ai': ['breeze', 'agent', 'credits', 'ai actions', 'ai-reporting', 'copilot'],
    'hubspot-migration': ['__area__:ghl-to-hubspot-migration'],
}

def skill_videos(skill):
    keys = VIDEO_KEYWORDS.get(skill, [])
    out = []
    for v in library.videos(limit=100000):
        hay = ' '.join([v.get('title') or ''] + list(v.get('topics') or [])).lower()
        if any(k.startswith('__area__:') and k.split(':', 1)[1] in (v.get('areas') or [v.get('area')]) for k in keys) or \
           any(not k.startswith('__area__:') and k in hay for k in keys):
            out.append(v)
    return out

def section(text, name):
    m = re.search(r'\n## ' + re.escape(name) + r'\s*\n(.*?)(?=\n## |\Z)', text, re.S)
    return m.group(1).strip() if m else ''

def build(skill):
    out = [f'# {skill} field notes', '',
           'Generated by `scripts/build_skills.py` from the playbooks, the routing table and the dashboard map. '
           'Do not edit here: edit the source playbook and regenerate. Read a full playbook with `hshub docs read ID`.', '']
    missing = []
    for rel in SKILL_PLAYBOOKS.get(skill, []):
        path = PB / (rel + '.md')
        if not path.exists():
            missing.append(rel); continue
        text = path.read_text(encoding='utf-8'); meta = _front_matter(text)
        out += [f"## {meta.get('title') or rel}", '', f"`playbook:{rel}` (updated {meta.get('updated', 'n/a')}, {len(meta.get('sources') or [])} sources)", '']
        for name in ('Agent notes', 'Pitfalls'):
            body = section(text, name)
            if body:
                out += [f'### {name}', '', body, '']
    caps = [c for c in library.routes().get('capabilities', []) if c.get('skill') == skill]
    if caps:
        out += ['## Jobs this skill covers (routing table)', '', '| Job | Best surface | API search | HubSpot MCP tools | Dashboard pages |', '| - | - | - | - | - |']
        for c in caps:
            api = '`hshub ops "' + c['api_search'] + '"`' if c.get('api_search') else 'none'
            mcp = ', '.join(c.get('hubspot_mcp', [])) or 'none'
            out.append(f"| {c['capability']} | {c['best']} | {api} | {mcp} | {', '.join(c.get('dashboard', []))} |")
        notes = [f"- **{c['capability']}**: {c['notes']}" for c in caps if c.get('notes')]
        gaps = [f"- **{c['capability']}**: {c['gap']}" for c in caps if c.get('gap')]
        if notes:
            out += ['', '### Notes', ''] + notes
        if gaps:
            out += ['', '### Gaps (no API)', ''] + gaps
        out.append('')
    pages = [p for p in dashboard.data().get('pages', []) if p.get('skill') == skill]
    if pages:
        out += ['## Dashboard pages (`hshub open KEY`)', '', '| Key | Page | Menu path | Confidence |', '| - | - | - | - |']
        out += [f"| `{p['key']}` | {p.get('title')} | {p.get('menu_path')} | {p.get('confidence')} |" for p in sorted(pages, key=lambda p: p['key'])]
        out.append('')
    vids = skill_videos(skill)
    if vids:
        out += ['## Videos', '', f'{len(vids)} curated videos match this skill (transcripts read; summaries are ours; check the UI era before '
                'copying clicks). Most recent 10; search all with `hshub docs search "topic" --kind video` or `hshub videos --topic WORD`.', '']
        out += [f"- {v.get('published')}: [{v.get('title')}]({v.get('url')}) ({v.get('channel')}; {v.get('level') or 'n/a'}, UI {v.get('ui_era') or 'n/a'})"
                for v in vids[:10]]
        out.append('')
    target = ROOT / 'skills' / skill / 'references' / 'field-notes.md'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('\n'.join(out).rstrip() + '\n')
    return len(out), missing

def main():
    problems = []
    for skill in SKILL_PLAYBOOKS:
        if not (ROOT / 'skills' / skill / 'SKILL.md').exists():
            problems.append(f'{skill}: SKILL.md missing'); continue
        n, missing = build(skill)
        print(f'{skill}: {n} lines' + (f' (missing playbooks: {missing})' if missing else ''))
        problems += [f'{skill}: missing playbook {m}' for m in missing]
    if problems:
        print('\n'.join(problems)); sys.exit(1)

if __name__ == '__main__':
    main()
