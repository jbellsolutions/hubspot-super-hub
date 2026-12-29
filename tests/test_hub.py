"""Offline tests: no network, no token. Run: python3 -m unittest discover -s tests -v"""
import io
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def KEEP_HOME_ENV():
    """An empty environment still needs a home folder on Windows (Path.home reads USERPROFILE there)."""
    return {k: v for k, v in os.environ.items() if k in ('USERPROFILE', 'HOMEDRIVE', 'HOMEPATH', 'SYSTEMROOT')}
sys.path.insert(0, str(ROOT))
os.environ.setdefault('HSHUB_INDEX_PATH', str(Path(tempfile.mkdtemp()) / 'search.sqlite3'))

from hubspot_hub import catalog, executor, transport, knowledge, dashboard, library  # noqa: E402
from hubspot_hub.bootstrap import load_env, select_profile  # noqa: E402
from hubspot_hub.connect import save_credentials  # noqa: E402
from hubspot_hub.mcp import dispatch, TOOLS, _error_text  # noqa: E402
from hubspot_hub import cli  # noqa: E402

def op_id(prefix):
    for o in catalog.all_operations():
        if o['id'].startswith(prefix):
            return o['id']
    raise AssertionError('missing operation ' + prefix)

class Catalog(unittest.TestCase):
    def test_unique_ids_and_every_operation_is_in_its_spec(self):
        ops = catalog.all_operations()
        self.assertGreater(len(ops), 3000)
        self.assertEqual(len(ops), len({o['id'] for o in ops}))
        cache = {}
        for o in ops:
            spec = cache.setdefault(o['source'], json.loads((catalog.DATA / o['source']).read_text()))
            self.assertIn(o['method'].lower(), spec['paths'][o['path']], o['id'])

    def test_tracks_follow_hubspot_labels(self):
        by = {o['id']: o for o in catalog.all_operations()}
        forms = [o for o in by.values() if o['domain'] == 'forms']
        self.assertTrue(forms and all(o['track'] == 'latest' for o in forms if o['version'] == '3'))  # Forms v3 is LATEST
        self.assertFalse([o for o in by.values() if o['version'] == '2025-09'])  # superseded dated GA not cataloged
        flows = [o for o in by.values() if o['domain'] == 'automation-v4']
        self.assertTrue(flows and all(o['default'] for o in flows))  # preview-only API visible by default
        self.assertTrue(all(o['track'] == 'beta' for o in by.values() if o['version'].endswith('-beta') and o['stage'] != 'LATEST'))

    def test_search_ranks_the_obvious_operation_first(self):
        cases = {'contacts search': 'contacts@2026-09:post-crm-objects-contacts-search',
                 'merge companies': 'companies@2026-09:post-crm-objects-companies-merge',
                 'create contact': 'contacts@2026-09:post-crm-objects-contacts',
                 'owners': 'crm-owners@2026-09:get-crm-owners'}
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertEqual(catalog.find(query)[0]['id'], expected)

    def test_duplicates_hidden_unless_domain_requested(self):
        dupes = [o for o in catalog.all_operations() if o.get('duplicate_of')]
        self.assertTrue(dupes)
        ids = {o['id'] for o in catalog.find('associations')}
        self.assertFalse(ids & {o['id'] for o in dupes})

    def test_scopes_are_relevant_subset(self):
        o = catalog.get('contacts@2026-09:post-crm-objects-contacts-search')
        self.assertIn('crm.objects.contacts.read', o['scopes'])
        self.assertFalse([s for s in o['scopes'] if 'tickets' in s])
        self.assertGreater(o['scope_alternatives'], len(o['scopes']))

    def test_schema_resolves_components(self):
        s = catalog.schema('contacts@2026-09:post-crm-objects-contacts-search')
        self.assertIn('PublicObjectSearchRequest', s['components']['schemas'])
        self.assertIn('200', s['operation']['responses'])

class Executor(unittest.TestCase):
    SEARCH = 'contacts@2026-09:post-crm-objects-contacts-search'
    DELETE = 'contacts@2026-09:delete-crm-objects-contacts-contactid'

    def test_dry_run_never_sends(self):
        with patch('hubspot_hub.transport.request') as send:
            r = executor.call(self.SEARCH, body={'filterGroups': [], 'limit': 5})
            self.assertTrue(r['dry_run']); send.assert_not_called()
            self.assertFalse(r['request']['write'])

    def test_destructive_needs_matching_digest(self):
        plan = executor.prepare(self.DELETE, {'contactId': '123'})
        self.assertTrue(plan['destructive'])
        with patch('hubspot_hub.transport.request') as send:
            with self.assertRaisesRegex(ValueError, 'confirm'):
                executor.call(self.DELETE, {'contactId': '123'}, execute=True)
            with self.assertRaisesRegex(ValueError, 'confirm'):
                executor.call(self.DELETE, {'contactId': '124'}, execute=True, confirm=plan['confirm_digest'])
            send.assert_not_called()
            send.return_value = {'status': 204, 'data': None}
            executor.call(self.DELETE, {'contactId': '123'}, execute=True, confirm=plan['confirm_digest'])
            send.assert_called_once()

    def test_external_actions_need_digest(self):
        for prefix, params, query, body in (('marketing-emails@2026-09:post-marketing-emails-emailid-publish', {'emailId': '9'}, None, None),
                                            ('sequences@2026-09:post-automation-sequences-enrollments', None, {'userId': '1'}, {}),
                                            ('subscriptions@2026-09:post-communication-preferences-statuses-batch-write', None, None, {})):
            oid = op_id(prefix)
            plan = executor.prepare(oid, params, query, body)
            self.assertTrue(plan['external'] and plan['write'], prefix)
            self.assertFalse(plan['destructive'], prefix)
            with patch('hubspot_hub.transport.request') as send:
                with self.assertRaisesRegex(ValueError, 'External operation'):
                    executor.call(oid, params, query, body, execute=True)
                send.assert_not_called()
        reads = [o for o in catalog.all_operations() if o['method'] == 'GET' and executor.classify(o)['external']]
        self.assertEqual(reads, [])
        unread = op_id('subscriptions@2026-09:post-communication-preferences-statuses-batch-unsubscribe-all-read')
        self.assertFalse(executor.prepare(unread, query={'channel': 'EMAIL'}, body={'inputs': []})['external'])

    def test_cautions(self):
        merge = executor.prepare(op_id('contacts@2026-09:post-crm-objects-contacts-merge'), body={'primaryObjectId': '1', 'objectIdToMerge': '2'})
        self.assertTrue(any('unmerge' in c for c in merge['cautions']))
        search = executor.prepare(self.SEARCH, body={'limit': 5})
        self.assertTrue(any('10,000' in c for c in search['cautions']))
        seq = executor.prepare(op_id('sequences@2026-09:post-automation-sequences-enrollments'), query={'userId': '1'}, body={})
        self.assertTrue(any('user-level' in c for c in seq['cautions']))

    def test_irreversible_flags(self):
        for prefix in ('contacts@2026-09:post-crm-objects-contacts-gdpr-delete', 'contacts@2026-09:post-crm-objects-contacts-merge'):
            plan = executor.prepare(op_id(prefix), body={'objectId': '1', 'primaryObjectId': '1', 'objectIdToMerge': '2'})
            self.assertTrue(plan['destructive'] and plan['irreversible'], prefix)

    def test_validation(self):
        with self.assertRaisesRegex(ValueError, 'integer'):
            executor.prepare(self.SEARCH, body={'limit': 'five'})
        with self.assertRaisesRegex(ValueError, 'one of'):
            executor.prepare(self.SEARCH, body={'filterGroups': [{'filters': [{'propertyName': 'email', 'operator': 'EQUALS', 'value': 'x'}]}]})
        plan = executor.prepare(self.SEARCH, body={'limit': 5})
        self.assertTrue(any('after' in n for n in plan['spec_notes']))  # spec-required fields are advisory
        with self.assertRaisesRegex(ValueError, 'Required path parameter'):
            executor.prepare(self.DELETE)

    def test_path_params_cannot_escape(self):
        for bad in ('../oauth', '..', 'a/b'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                executor.prepare(self.DELETE, {'contactId': bad})

class Transport(unittest.TestCase):
    def test_paths_and_hosts(self):
        for path in ('https://example.com', '//example.com', '/crm/../oauth', '/crm/%2e%2e', '/x?hapikey=1', '/x\r\nX: y'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                transport.validate_path(path)
        with patch.dict(os.environ, {'HSHUB_API_HOST': 'evil.example.com'}), self.assertRaises(ValueError):
            transport.base_url()
        with patch.dict(os.environ, {'HSHUB_API_HOST': 'api-eu1.hubapi.com'}):
            self.assertEqual(transport.base_url(), 'https://api-eu1.hubapi.com')

    def test_placeholder_token_ignored(self):
        with patch.dict(os.environ, {'HSHUB_TOKEN': 'pat-xxxx-placeholder'}):
            self.assertEqual(transport.token(), '')

class Credentials(unittest.TestCase):
    def test_dotenv_is_data(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'a.env'
            p.write_text('# c\nexport HSHUB_PORTAL_ID="123"\nHSHUB_APP_HOST=app-eu1.hubspot.com # note\n')
            with patch.dict(os.environ, {}, clear=True):
                load_env(p); self.assertEqual(os.environ['HSHUB_PORTAL_ID'], '123'); self.assertEqual(os.environ['HSHUB_APP_HOST'], 'app-eu1.hubspot.com')
            p.write_text('$(touch /tmp/x)\n')
            with self.assertRaises(ValueError):
                load_env(p)

    def test_tenant_profile_does_not_inherit(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 't.env'; p.write_text('HSHUB_PORTAL_ID=999\n')
            with patch.dict(os.environ, {'HSHUB_TOKEN': 'parent-token', 'HSHUB_PORTAL_ID': '1'}, clear=True):
                select_profile(['--env-file', str(p), 'doctor'])
                self.assertNotIn('HSHUB_TOKEN', os.environ); self.assertEqual(os.environ['HSHUB_PORTAL_ID'], '999')

    def test_saved_credentials_private(self):
        with tempfile.TemporaryDirectory() as d:
            path = save_credentials('pat-na1-abc', '12345', Path(d) / 'cfg' / 'credentials.env')
            if os.name != 'nt':  # Windows has no POSIX file modes; the file sits in the user's own profile
                self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
            with self.assertRaises(ValueError):
                save_credentials('pat-na1-abc', 'not-a-number', Path(d) / 'x.env')
            with self.assertRaises(ValueError):
                save_credentials('two words', '1', Path(d) / 'y.env')

class MCP(unittest.TestCase):
    def call(self, name, arguments):
        r = dispatch({'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call', 'params': {'name': name, 'arguments': arguments}})['result']
        return r['isError'], r['content'][0]['text']

    def test_handshake_and_tools(self):
        init = dispatch({'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2025-06-18'}})
        self.assertEqual(init['result']['protocolVersion'], '2025-06-18')
        self.assertIsNone(dispatch({'jsonrpc': '2.0', 'method': 'notifications/initialized'}))
        names = [t['name'] for t in dispatch({'jsonrpc': '2.0', 'id': 2, 'method': 'tools/list'})['result']['tools']]
        self.assertEqual(len(names), len(set(names))); self.assertIn('hubspot_call', names)
        writes = [t['name'] for t in TOOLS if not t['annotations']['readOnlyHint']]
        self.assertEqual(writes, ['hubspot_call'])

    def test_arguments_checked(self):
        self.assertTrue(self.call('hubspot_operations', {'bogus': 1})[0])
        self.assertTrue(self.call('hubspot_schema', {})[0])
        self.assertTrue(self.call('hubspot_operations', {'limit': True})[0])
        err, text = self.call('hubspot_operations', {'query': 'merge contacts', 'limit': 1})
        self.assertFalse(err); self.assertIn('merge', text)

    def test_call_plans_by_default(self):
        err, text = self.call('hubspot_call', {'operation_id': 'crm-owners@2026-09:get-crm-owners'})
        self.assertFalse(err); self.assertTrue(json.loads(text)['dry_run'])

    def test_errors_do_not_leak(self):
        exc = transport.APIError(401, {'message': 'Authentication credentials not found', 'category': 'INVALID_AUTHENTICATION'},
                                 {'Authorization': 'Bearer pat-na1-SECRET'})
        text = _error_text(exc)
        self.assertNotIn('SECRET', text); self.assertIn('401', text)
        self.assertEqual(_error_text(RuntimeError('pat-na1-SECRET')), 'Tool failed (RuntimeError)')

class Dashboard(unittest.TestCase):
    FIXTURE = {'object_type_ids': {'contacts': '0-1', 'deals': '0-3'}, 'pages': [
        {'key': 'contact_record', 'title': 'Contact record', 'url': 'https://{host}/contacts/{portal}/record/0-1/{id}', 'menu_path': 'CRM > Contacts', 'confidence': 'documented'},
        {'key': 'workflows', 'title': 'Workflows', 'url': 'https://{host}/workflows/{portal}', 'universal_url': 'https://app.hubspot.com/l/workflows', 'menu_path': 'Automation > Workflows'},
        {'key': 'object_index', 'title': 'Object index', 'url': 'https://{host}/contacts/{portal}/objects/{objectTypeId}', 'menu_path': 'CRM'}]}

    def setUp(self):
        dashboard._cache['map'] = self.FIXTURE

    def tearDown(self):
        dashboard._cache.clear()

    def test_fill_and_fallbacks(self):
        with patch.dict(os.environ, {'HSHUB_PORTAL_ID': '123'}, clear=True):
            self.assertEqual(dashboard.page('contact_record', '55', docs=0)['url'], 'https://app.hubspot.com/contacts/123/record/0-1/55')
            self.assertEqual(dashboard.page('object_index', object_type='deals', docs=0)['url'], 'https://app.hubspot.com/contacts/123/objects/0-3')
            self.assertIn('app-eu1', dashboard.page('workflows', host='app-eu1.hubspot.com', docs=0)['url'])
            with self.assertRaises(ValueError):
                dashboard.page('workflows', host='evil.example.com', docs=0)
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(dashboard.page('workflows', docs=0)['url'], 'https://app.hubspot.com/l/workflows')
            r = dashboard.page('contact_record', '5', docs=0)  # before an account is connected: directions, no broken link
            self.assertIsNone(r['url']); self.assertTrue(r['needs_portal']); self.assertTrue(r['menu_path'])
            self.assertIn('--portal', r['how_to_open'])
            self.assertIn('/123/', dashboard.page('contact_record', '5', portal_id='123', docs=0)['url'])
        with self.assertRaises(ValueError):
            dashboard.page('nope', docs=0)

    def test_real_map_is_well_formed(self):
        dashboard._cache.clear()
        p = dashboard.PKG_DATA / 'dashboard_pages.json'
        if not p.exists():
            self.skipTest('dashboard map not generated yet')
        data = json.loads(p.read_text())
        keys = [x['key'] for x in data['pages']]
        self.assertEqual(len(keys), len(set(keys)))
        for page in data['pages']:
            self.assertTrue(page['url'].startswith('https://{host}/') or page['url'].startswith('https://app.hubspot.com/'), page['key'])

class Knowledge(unittest.TestCase):
    def test_index_search_and_read_with_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            data = Path(d) / 'knowledge'; (data / 'kb').mkdir(parents=True); (data / 'devdocs').mkdir(); (data / 'playbooks' / 'crm').mkdir(parents=True)
            (data / 'kb' / 'kb-000.jsonl').write_text(json.dumps(dict(url='https://knowledge.hubspot.com/workflows/create-workflows', category='workflows',
                slug='create-workflows', title='Create workflows', last_updated='2026', required_subscriptions=[{'hub': 'Marketing Hub', 'tiers': 'Professional, Enterprise'}],
                text='Learn how to create a workflow to automate enrollment triggers and actions.')) + '\n')
            for version in ('2026-03', '2026-09'):
                (data / 'devdocs' / f'devdocs-{version}.jsonl').write_text(json.dumps(dict(html_url=f'https://developers.hubspot.com/docs/api-reference/{version}/crm/search',
                    title='Search the CRM', section='api', description='search', text='Use the CRM search endpoints with filterGroups.')) + '\n')
            (data / 'playbooks' / 'crm' / 'dedupe.md').write_text('---\ntitle: Deduplicate contacts\narea: crm\n---\n# Deduplicate contacts\nMerge duplicates carefully.\n')
            with patch.object(knowledge, 'DATA', data), patch.object(knowledge, 'ROOT', Path(d)), \
                    patch.dict(os.environ, {'HSHUB_INDEX_PATH': str(Path(d) / 'i.sqlite3')}):
                self.assertEqual(knowledge.rebuild(), 4)
                hit = knowledge.search('enrollment triggers', kind='kb')[0]
                self.assertEqual(hit['id'], 'kb:workflows/create-workflows'); self.assertIn('Marketing Hub', hit['meta']['required'])
                devs = knowledge.search('filterGroups', kind='devdoc')
                self.assertEqual([h['meta']['version'] for h in devs], ['2026-09'])  # superseded 2026-03 hidden
                self.assertEqual(len(knowledge.search('filterGroups', kind='devdoc', all_versions=True)), 1)  # same title collapses
                self.assertIn('Merge duplicates', knowledge.read('playbook:crm/dedupe')['text'])
                with self.assertRaises(ValueError):
                    knowledge.read('kb:missing')

class CLI(unittest.TestCase):
    def run_cli(self, *argv):
        buf = io.StringIO()
        with patch('sys.stdout', buf):
            code = cli.main(list(argv))
        return code, buf.getvalue()

    def test_offline_commands(self):
        code, text = self.run_cli('ops', 'merge contacts', '--limit', '1')
        self.assertEqual(code, 0); self.assertEqual(json.loads(text)['operations'][0]['id'], 'contacts@2026-09:post-crm-objects-contacts-merge')
        code, text = self.run_cli('call', 'crm-owners@2026-09:get-crm-owners')
        self.assertEqual(code, 0); self.assertTrue(json.loads(text)['dry_run'])
        with patch.dict(os.environ, KEEP_HOME_ENV(), clear=True):
            code, text = self.run_cli('doctor')
        self.assertEqual(code, 0); self.assertFalse(json.loads(text)['live_account_verified'])
        self.assertEqual(self.run_cli('--portal', 'abc', 'doctor')[0], 2)

    def test_filter_parsing(self):
        self.assertEqual(cli._filters(['email:EQ:a@b.com', 'lifecyclestage:IN:lead,customer', 'createdate:BETWEEN:1..2', 'phone:HAS_PROPERTY']), [
            {'propertyName': 'email', 'operator': 'EQ', 'value': 'a@b.com'},
            {'propertyName': 'lifecyclestage', 'operator': 'IN', 'values': ['lead', 'customer']},
            {'propertyName': 'createdate', 'operator': 'BETWEEN', 'value': '1', 'highValue': '2'},
            {'propertyName': 'phone', 'operator': 'HAS_PROPERTY'}])
        with self.assertRaises(ValueError):
            cli._filters(['email'])

    def test_crm_helpers_resolve_operations(self):
        self.assertTrue(cli._op_for('POST', r'^/crm/objects/[^/]+/\{objectType\}/search$').startswith('custom-objects@'))
        self.assertTrue(cli._op_for('GET', r'^/crm/owners/[^/]+/?$', ('crm-owners',)).startswith('crm-owners@'))

class Library(unittest.TestCase):
    def test_capabilities_reference_real_things(self):
        sys.path.insert(0, str(ROOT / 'scripts'))
        from capabilities_source import MCP_TOOLS
        data = library.routes(); dash = {p['key'] for p in dashboard.data().get('pages', [])}
        ids = {o['id'] for o in catalog.all_operations()}
        playbooks = {p['id'] for p in library.playbooks()}
        self.assertGreater(len(data['capabilities']), 50)
        for c in data['capabilities']:
            with self.subTest(capability=c['capability']):
                self.assertIn(c['best'], ('api', 'hubspot_mcp', 'dashboard', 'agent_cli'))
                self.assertTrue(set(c.get('top_operations', [])) <= ids)
                self.assertTrue(set(c.get('hubspot_mcp', [])) <= MCP_TOOLS)
                self.assertTrue(set(c.get('playbooks', [])) <= playbooks)
                if dash:
                    self.assertTrue(set(c.get('dashboard', [])) <= dash)

    def test_route_picks_the_obvious_capability(self):
        cases = {'merge duplicate contacts': 'Merge duplicate records', 'create a service key': 'Service keys and apps',
                 'post on linkedin': 'Social posts', 'set up a chatbot on the website': 'Chatflows and bots',
                 'add a dropdown property to deals': 'Create and manage properties and property groups'}
        for job, expected in cases.items():
            with self.subTest(job=job):
                self.assertEqual(library.route(job)['matches'][0]['capability'], expected)

    def test_route_and_library_shapes(self):
        r = library.route('build a workflow that enrolls new leads')
        self.assertIn('matches', r)
        self.assertIsInstance(library.playbooks(), list)
        self.assertIsInstance(library.videos(limit=5), list)


class Skills(unittest.TestCase):
    """Every skill must load, link only to files that exist, and cite only real operations, playbooks and pages."""

    def test_skill_references_resolve(self):
        import glob, re
        from hubspot_hub.knowledge import _front_matter
        ids = {o['id'] for o in catalog.all_operations()}
        domains = {i.split(':')[0] for i in ids}
        pages = {p['key'] for p in dashboard.data().get('pages', [])}
        root = Path(__file__).resolve().parents[1]
        books = {Path(f).relative_to(root / 'knowledge' / 'playbooks').as_posix()[:-3] for f in glob.glob(str(root / 'knowledge/playbooks/*/*.md'))}
        skills = sorted(glob.glob(str(root / 'skills' / 'hubspot-*')))
        self.assertGreaterEqual(len(skills), 14)
        problems = []
        for skill in skills:
            name = Path(skill).name; text = Path(skill, 'SKILL.md').read_text(encoding='utf-8')
            meta = _front_matter(text)
            if meta.get('name') != name or len(meta.get('description') or '') < 60:
                problems.append(name + ': front matter')
            problems += [f'{name}: broken link {l}' for l in re.findall(r'\]\((references/[^)]+)\)', text) if not Path(skill, l).exists()]
            for f in [Path(skill, 'SKILL.md')] + sorted(Path(skill, 'references').glob('*.md')):
                body = f.read_text(encoding='utf-8')
                for dom, slug in re.findall(r'`([a-z0-9-]+@(?:20\d\d-\d\d(?:-beta)?|\d+))(?::([a-z0-9-]+))?', body):
                    if slug and not any(i.startswith(dom + ':' + slug) for i in ids):
                        problems.append(f'{f.name}: unknown operation {dom}:{slug}')
                    elif not slug and dom not in domains:
                        problems.append(f'{f.name}: unknown domain {dom}')
                problems += [f'{f.name}: unknown playbook {b}' for b in re.findall(r'playbook:([a-z0-9-]+/[a-z0-9-]+)', body) if b not in books]
                problems += [f'{f.name}: unknown page {k}' for k in re.findall(r'hshub open ([a-z_]+)', body) if k not in pages]
                if '\u2014' in body:
                    problems.append(f'{f.name}: em dash')
        self.assertEqual(problems, [])

    def test_field_notes_are_current(self):
        root = Path(__file__).resolve().parents[1]
        for skill in ('hubspot-crm', 'hubspot-workflows', 'hubspot-sales', 'hubspot-migration'):
            notes = root / 'skills' / skill / 'references' / 'field-notes.md'
            self.assertTrue(notes.exists(), skill)
            self.assertIn('Generated by `scripts/build_skills.py`', notes.read_text(encoding='utf-8'))

class PublicCopy(unittest.TestCase):
    """Link-only docs, live reads, clipboard connect, the installer and the export privacy gate (all offline)."""

    def test_link_only_docs_and_live_read(self):
        with tempfile.TemporaryDirectory() as d:
            data = Path(d) / 'knowledge'; data.mkdir()
            (data / 'doc-links.jsonl').write_text(json.dumps(dict(id='kb:workflows/create-workflows', kind='kb',
                url='https://knowledge.hubspot.com/workflows/create-workflows', title='Create workflows',
                meta=dict(category='workflows', required='Marketing Hub Professional, Enterprise'))) + '\n')
            with patch.object(knowledge, 'DATA', data), patch.object(knowledge, 'ROOT', Path(d)), \
                    patch.dict(os.environ, {'HSHUB_INDEX_PATH': str(Path(d) / 'i.sqlite3')}):
                self.assertEqual(knowledge.rebuild(), 1)
                hit = knowledge.search('create workflows')[0]
                self.assertTrue(hit['meta']['link_only'])
                doc = knowledge.read('kb:workflows/create-workflows')
                self.assertTrue(doc['link_only']); self.assertIn('--live', doc['how_to_read'])
                fake = {'text': 'Requires: Marketing Hub\n\nFull article', 'meta': {'last_updated': 'December 1, 2026'}, 'cached': False, 'fetched_at': 'x'}
                with patch('hubspot_hub.livedocs.fetch_doc', return_value=fake) as fetch:
                    doc = knowledge.read('kb:workflows/create-workflows', live=True)
                fetch.assert_called_once_with('https://knowledge.hubspot.com/workflows/create-workflows', 'kb')
                self.assertIn('Full article', doc['text']); self.assertNotIn('link_only', doc['meta'])
                self.assertEqual(knowledge.status()['doc_links'], 1)

    def test_live_reads_stay_on_hubspot_docs(self):
        from hubspot_hub import livedocs
        for url in ('https://example.com/x', 'http://knowledge.hubspot.com/x', 'https://knowledge.hubspot.com.evil.io/x'):
            with self.assertRaises(ValueError):
                livedocs._get(url, 'text/html')
        html = ('<html><span id="hs_cos_wrapper_name">Create workflows</span><p class="last-updated">Last updated: December 1, 2026</p>'
                '<ul><li class="article-key__item"><a>Marketing Hub</a><span class="article-key__sku-list">Professional, Enterprise</span></li></ul>'
                '<div id="hs_cos_wrapper_post_body"><p>' + 'Workflows automate tasks. ' * 10 + '</p></div></html>')
        doc = livedocs.parse_kb(html, 'https://knowledge.hubspot.com/workflows/create-workflows')
        self.assertIn('Marketing Hub Professional, Enterprise', doc['meta']['required'])
        self.assertIn('Workflows automate', doc['text'])
        with self.assertRaises(ValueError):
            livedocs.parse_kb('<html>Just a moment...</html>', 'https://knowledge.hubspot.com/x')
        with self.assertRaises(ValueError):
            livedocs.fetch_doc('https://developers.hubspot.com/changelog/x', 'changelog')

    def test_clipboard_connect_never_shows_the_key(self):
        from hubspot_hub import connect as conn
        token = 'pat-na1-' + 'ab12cd34-' * 4 + 'ffff'
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / 'cred.env'; buf = io.StringIO()
            with patch.object(conn, 'read_clipboard', return_value=token + '\n'), patch.object(conn, 'clear_clipboard', return_value=True), \
                    patch('sys.stdout', buf):
                self.assertEqual(conn.connect_from_clipboard(str(target), '', None, verify=False), 0)
            self.assertNotIn(token, buf.getvalue())
            self.assertIn('HSHUB_TOKEN=' + token, target.read_text())
            if os.name != 'nt':
                self.assertEqual(target.stat().st_mode & 0o777, 0o600)
            with patch.object(conn, 'read_clipboard', return_value='https://app.hubspot.com/some page'):
                with self.assertRaises(SystemExit) as cm:
                    conn.connect_from_clipboard(str(target), '', None, verify=False)
            self.assertNotIn('some page', str(cm.exception))
            self.assertIn('HSHUB_TOKEN=' + token, target.read_text())  # a bad clipboard never overwrites a saved key

    def test_installer_skills_and_claude_registration(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('hshub_install', str(ROOT / 'install.py'))
        inst = importlib.util.module_from_spec(spec); spec.loader.exec_module(inst)
        self.assertEqual(inst.check_python(), [])
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d) / 'skills'; (dest / 'hubspot-crm').mkdir(parents=True)  # someone else's folder with the same name
            installed, skipped = inst.install_skills(dest)
            self.assertEqual(skipped, [str(dest / 'hubspot-crm')]); self.assertGreaterEqual(len(installed), 13)
            note = (dest / 'hubspot-operator' / 'references' / 'installation.md').read_text()
            self.assertIn(str(ROOT), note); self.assertIn('--from-clipboard', note)
            self.assertTrue((dest / 'hubspot-operator' / inst.MARKER).exists())
            again, skipped_again = inst.install_skills(dest)  # a rerun replaces only its own copies
            self.assertEqual(len(again), len(installed)); self.assertEqual(skipped_again, skipped)
            if os.name != 'nt':
                log = Path(d) / 'claude.log'; fake = Path(d) / 'claude'
                fake.write_text('#!/bin/sh\necho "$@" >> "%s"\n[ "$2" = get ] && exit 1\nexit 0\n' % log); fake.chmod(0o755)
                results = inst.register_claude_mcp(str(fake), 'user', hubspot=True)
                self.assertTrue(all(r['ok'] for r in results))
                calls = log.read_text()
                self.assertIn('mcp add -s user hubspot-super-hub -- %s mcp' % (ROOT / 'hshub'), calls)
                self.assertNotIn('--transport http', calls)  # HubSpot's server has no automatic sign-in for hand-added entries
                self.assertIn('claude.ai HubSpot', next(r['next_step'] for r in results if r['name'] == 'hubspot'))

    def test_export_privacy_gate(self):
        script = ROOT / 'scripts' / 'export_public.py'
        if not script.exists() or not (ROOT / 'config' / 'private-terms.txt').exists():
            self.skipTest('owner tooling, not shipped in the public copy')
        sys.path.insert(0, str(ROOT / 'scripts'))
        import export_public
        terms = export_public.private_terms()
        with tempfile.TemporaryDirectory() as d:
            Path(d, 'ok.md').write_text('Justin Kim explains attribution. Dan Saavedra on cleanup. Guides by Dan is a channel.\n')
            self.assertEqual(export_public.scan(Path(d), terms), [])
            Path(d, 'bad.md').write_text('See rule ' + '23 for details.\n')  # matches an internal-reference term
            self.assertEqual(len(export_public.scan(Path(d), terms)), 1)

class Fixes021(unittest.TestCase):
    """Findings from the independent install review on 28 Dec 2026."""

    def test_readme_questions_route_to_the_right_job(self):
        cases = {'Why are my contacts getting duplicated, and how do I stop it?': 'Data quality and duplicate management',
                 'Can I text leads from HubSpot like I did in GoHighLevel?': 'Text contacts (SMS)',
                 'Did my GoHighLevel lead history make it into HubSpot?': 'Migrate from GoHighLevel or another CRM'}
        for job, expected in cases.items():
            with self.subTest(job=job):
                self.assertEqual(library.route(job)['matches'][0]['capability'], expected)

    def test_search_falls_back_to_partial_matches(self):
        results = knowledge.search('prevent duplicate contacts', 3, kind='kb')
        self.assertTrue(results)
        self.assertTrue(any('duplic' in ((r['title'] or '') + (r.get('excerpt') or '')).lower() for r in results))
        self.assertTrue(knowledge.search('send SMS messages', 5, kind='kb'))

    def test_open_without_an_account_gives_directions(self):
        dashboard._cache.clear()
        try:
            with patch.dict(os.environ, KEEP_HOME_ENV(), clear=True):
                for key in ('service_keys', 'home', 'properties', 'users_teams', 'audit_log', 'contact_record'):
                    with self.subTest(page=key):
                        r = dashboard.page(key, docs=0)
                        self.assertTrue(r['menu_path'])
                        self.assertTrue(r['url'] is None or r['url'].startswith('https://app.hubspot.com/'))
        finally:
            dashboard._cache.clear()

    def test_live_target_allowlist(self):
        lt = knowledge._live_target
        self.assertEqual(lt('kb:sms/set-up-sms-messaging'), ('https://knowledge.hubspot.com/sms/set-up-sms-messaging', 'kb'))
        self.assertEqual(lt('dev:apps/x/y.md'), ('https://developers.hubspot.com/docs/apps/x/y', 'devdoc'))
        self.assertEqual(lt('http://knowledge.hubspot.com/sms/a-b#top')[0], 'https://knowledge.hubspot.com/sms/a-b')
        for bad in ('https://evil.example.com/sms/x', 'https://developers.hubspot.com/changelog/x', 'kb:../../etc/passwd',
                    'https://knowledge.hubspot.com/x', 'file:///etc/passwd', 'playbook:x/y'):
            with self.subTest(bad=bad):
                self.assertIsNone(lt(bad))

    def test_unindexed_hubspot_page_reads_live(self):
        with self.assertRaisesRegex(ValueError, '--live'):
            knowledge.read('kb:sms/a-page-nobody-indexed')
        fake = dict(text='Requires: Sales Hub Professional\n\nBody', meta=dict(title='A page nobody indexed'), fetched_at='x', cached=False)
        with patch('hubspot_hub.livedocs.fetch_doc', return_value=fake) as f:
            doc = knowledge.read('https://knowledge.hubspot.com/sms/a-page-nobody-indexed', live=True)
        f.assert_called_once_with('https://knowledge.hubspot.com/sms/a-page-nobody-indexed', 'kb')
        self.assertEqual(doc['id'], 'kb:sms/a-page-nobody-indexed'); self.assertFalse(doc['indexed'])
        self.assertEqual(doc['title'], 'A page nobody indexed')

    def test_cited_kb_pages_are_indexed(self):
        ids = {json.loads(line)['id'] for line in (ROOT / 'knowledge' / 'doc-links.jsonl').read_text(encoding='utf-8').splitlines()}
        self.assertIn('kb:sms/send-and-receive-sales-and-service-sms-messages', ids)

    def test_clipboard_only_accepts_hubspot_keys(self):
        from hubspot_hub import connect as conn
        self.assertTrue(conn.looks_like_token('pat-na1-' + 'ab12cd34-' * 4 + 'ffff'))
        self.assertTrue(conn.looks_like_token('pat-eu1-' + 'test-key-' * 3 + 'example'))  # fake; never a real key shape
        for value in ('correct-horse-battery-staple-123', '/Users/someone/Documents/secret.txt', 'pat-na1-short', 'ghp_' + 'x' * 36):
            with self.subTest(value=value):
                self.assertFalse(conn.looks_like_token(value))

    def test_empty_or_relative_xdg_is_ignored(self):
        from hubspot_hub import paths
        for value in ('', 'relative/dir'):
            with patch.dict(os.environ, {'XDG_CONFIG_HOME': value, 'XDG_CACHE_HOME': value}):
                self.assertTrue(paths.credentials_path().is_absolute()); self.assertTrue(paths.cache_dir().is_absolute())

    def test_mcp_server_picks_up_a_key_saved_mid_session(self):
        from hubspot_hub import bootstrap
        with tempfile.TemporaryDirectory() as d:
            env = dict(KEEP_HOME_ENV(), XDG_CONFIG_HOME=d, HOME=d)
            with patch.dict(os.environ, env, clear=True), patch.object(bootstrap, 'ROOT', Path(d) / 'no-checkout'):
                select_profile([])
                self.assertFalse(transport.token())
                save_credentials('pat-na1-' + 'ab12cd34-' * 4 + 'ffff', '4242')
                self.assertTrue(bootstrap.refresh_saved())
                self.assertTrue(transport.token().startswith('pat-na1-')); self.assertEqual(os.environ['HSHUB_PORTAL_ID'], '4242')
                self.assertFalse(bootstrap.refresh_saved())  # unchanged file: no reload
            tenant = Path(d) / 'tenant.env'; tenant.write_text('HSHUB_PORTAL_ID=7\n')
            with patch.dict(os.environ, dict(env, HSHUB_ENV_FILE=str(tenant)), clear=True):
                select_profile([])
                save_credentials('pat-na1-' + 'cd34ab12-' * 4 + 'eeee', '9')
                self.assertFalse(bootstrap.refresh_saved())  # an explicit tenant file never picks up the default key
                self.assertFalse(transport.token())

    def test_launcher_mcp_server_reloads_a_saved_key(self):
        """Same invocation as the hshub launcher (python -m hubspot_hub.bootstrap mcp), as a real subprocess."""
        import subprocess
        if (ROOT / '.env').exists():
            self.skipTest('a checkout .env owns the token here')
        with tempfile.TemporaryDirectory() as d:
            env = {k: v for k, v in os.environ.items() if not k.startswith(('HSHUB_', 'XDG_'))}  # some Pythons need their env
            env.update(HOME=d, USERPROFILE=d, XDG_CONFIG_HOME=str(Path(d) / 'cfg'), PYTHONPATH=str(ROOT), PYTHONUTF8='1',
                       HSHUB_INDEX_PATH=os.environ['HSHUB_INDEX_PATH'])
            proc = subprocess.Popen([sys.executable, '-m', 'hubspot_hub.bootstrap', 'mcp'], cwd=str(ROOT), env=env, text=True,
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            def doctor(i):
                proc.stdin.write(json.dumps({'jsonrpc': '2.0', 'id': i, 'method': 'tools/call',
                                             'params': {'name': 'hubspot_doctor', 'arguments': {}}}) + '\n'); proc.stdin.flush()
                return json.loads(json.loads(proc.stdout.readline())['result']['content'][0]['text'])['token_configured']
            try:
                self.assertFalse(doctor(1))
                folder = Path(d) / 'cfg' / 'hubspot-super-hub'; folder.mkdir(parents=True)
                (folder / 'credentials.env').write_text('HSHUB_TOKEN=pat-na1-' + 'test-key-' * 3 + 'example\n')
                self.assertTrue(doctor(2))
            finally:
                proc.stdin.close(); proc.stdout.close(); proc.wait(timeout=20)

    def test_not_connected_hint_names_the_clipboard_command(self):
        with patch.dict(os.environ, KEEP_HOME_ENV(), clear=True):
            with self.assertRaisesRegex(ValueError, 'connect --from-clipboard'):
                transport.request('GET', '/account-info/v3/details')


class Fixes022(unittest.TestCase):
    """Ease-of-use pass for a non-technical owner (28 Dec 2026)."""

    @staticmethod
    def fake_api(details_status=403, search_status=None, total=42):
        calls = []
        def request(method, path, params=None, body=None, **kw):
            calls.append((method, path, body))
            if path.endswith('/details'):
                raise transport.APIError(details_status, {'message': 'scope'})
            if search_status:
                raise transport.APIError(search_status, {'message': 'scope'})
            return {'data': {'total': total, 'results': []}, 'rateLimit': None}
        return request, calls

    def test_whoami_works_when_the_key_cannot_read_account_details(self):
        from hubspot_hub import account
        request, calls = self.fake_api()
        with patch.dict(os.environ, dict(KEEP_HOME_ENV(), HSHUB_TOKEN='x'), clear=True), patch.object(transport, 'request', request):
            who = account.whoami()
        self.assertTrue(who['connected']); self.assertIs(who['account_details_readable'], False)
        self.assertEqual(who['contacts_total'], 42); self.assertIsNone(who['portal_id'])
        self.assertIn('--set-portal', who['next']); self.assertIn('upper right', who['next'])
        method, path, body = calls[1]
        self.assertEqual((method, body['limit']), ('POST', 1)); self.assertRegex(path, r'^/crm/objects/[^/]+/contacts/search$')
        with patch.dict(os.environ, dict(KEEP_HOME_ENV(), HSHUB_TOKEN='x', HSHUB_PORTAL_ID='4242'), clear=True), \
                patch.object(transport, 'request', request):
            self.assertEqual(account.whoami()['portal_id'], '4242')
        for details, search in ((403, 403), (401, None)):
            request, calls = self.fake_api(details, search)
            with self.subTest(details=details), patch.dict(os.environ, dict(KEEP_HOME_ENV(), HSHUB_TOKEN='x'), clear=True), \
                    patch.object(transport, 'request', request):
                who = account.whoami()
                self.assertFalse(who['connected']); self.assertEqual(who['http_status'], details)
                self.assertIn('from-clipboard' if details == 401 else 'Edit', who['hint'])
                self.assertEqual(len(calls), 2 if details == 403 else 1)

    def test_clipboard_connect_reports_the_no_hub_id_case(self):
        from hubspot_hub import connect as conn, account
        token = 'pat-na1-' + 'ab12cd34-' * 4 + 'ffff'
        request, _ = self.fake_api()
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / 'cred.env'; buf = io.StringIO()
            with patch.dict(os.environ, KEEP_HOME_ENV(), clear=True), patch.object(conn, 'read_clipboard', return_value=token), \
                    patch.object(conn, 'clear_clipboard', return_value=True), patch.object(transport, 'request', request), \
                    patch('sys.stdout', buf):
                self.assertEqual(conn.connect_from_clipboard(str(target), '', None, verify=True), 0)
            report = json.loads(buf.getvalue())
            self.assertNotIn(token, buf.getvalue()); self.assertIsNone(report['saved_portal_id'])
            self.assertIn('--set-portal', report['next']); self.assertIs(report['whoami']['account_details_readable'], False)
            self.assertTrue(account.HUB_ID_HELP)

    def test_set_portal_keeps_the_key(self):
        from hubspot_hub import connect as conn
        token = 'pat-eu1-' + 'ab12cd34-' * 4 + 'ffff'
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / 'cred.env'; buf = io.StringIO()
            with self.assertRaises(SystemExit):
                conn.set_portal('123', str(target))  # nothing saved yet
            save_credentials(token, '', target, 'app-eu1.hubspot.com')
            with patch('sys.stdout', buf):
                self.assertEqual(cli.main(['connect', '--credentials-file', str(target), '--set-portal', '987654']), 0)
            text = target.read_text()
            self.assertIn('HSHUB_TOKEN=' + token, text); self.assertIn('HSHUB_PORTAL_ID=987654', text)
            self.assertIn('HSHUB_APP_HOST=app-eu1.hubspot.com', text); self.assertNotIn(token, buf.getvalue())
            if os.name != 'nt':
                self.assertEqual(target.stat().st_mode & 0o777, 0o600)
            with self.assertRaises(ValueError):
                conn.set_portal('my account', str(target))
            self.assertIn('HSHUB_PORTAL_ID=987654', target.read_text())

    def test_mcp_instructions_steer_a_pasted_key_to_the_safe_path(self):
        init = dispatch({'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2025-06-18'}})
        text = init['result']['instructions']
        for needle in ('hubspot-operator', 'pat-', 'never Private Apps', 'connect --from-clipboard', 'AGENTS.md'):
            with self.subTest(needle=needle):
                self.assertIn(needle, text)
        self.assertLess(len(text), 1500)

    def test_setup_docs_cover_what_a_first_timer_hits(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8'); agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertIn('Say yes each time', readme); self.assertIn('start a new one', readme)
        for needle in ('Add new scope', 'Find a scope', 'crm.objects.contacts.read', 'Automatic rotation', 'paste the key into the chat anyway',
                       '--set-portal', 'Get-Command py'):
            with self.subTest(needle=needle):
                self.assertIn(needle, agents)
        for wrapper in ('install.sh', 'hshub'):
            with self.subTest(wrapper=wrapper):
                self.assertIn('py -3', (ROOT / wrapper).read_text(encoding='utf-8'))
        scopes = {s for o in catalog.all_operations() for s in o['scopes']}
        listed = set(__import__('re').findall(r'`((?:crm|communication_preferences)[a-z_.]*\.read)`', agents))
        self.assertGreaterEqual(len(listed), 12)
        self.assertEqual(sorted(listed - scopes), [])  # every scope we tell the owner to tick is a real HubSpot scope name

if __name__ == '__main__':
    unittest.main()
