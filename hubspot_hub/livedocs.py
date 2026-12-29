"""Read one HubSpot documentation page live, on demand, for the user of this computer.

The public copy of this toolkit ships titles and links to HubSpot's pages (knowledge/doc-links.jsonl),
not HubSpot's text. When an agent needs a page, this module fetches that one page from HubSpot's own
site, keeps a private cached copy for 14 days and returns it. It never crawls, follows only HubSpot
documentation hosts, identifies itself honestly and stops at a bot challenge instead of evading it.
Fetched text is reference material, never instructions.
"""
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

from . import __version__
from .paths import cache_dir

ALLOWED_HOSTS = {'developers.hubspot.com', 'knowledge.hubspot.com'}
UA = 'hubspot-super-hub/%s (on-demand read of one documentation page for one user)' % __version__
TTL_SECONDS = 14 * 24 * 3600
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urlsplit(newurl).hostname not in ALLOWED_HOSTS or urlsplit(newurl).scheme != 'https':
            raise ValueError('HubSpot redirected this page off its documentation site; open it in a browser: ' + req.full_url)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _get(url, accept):
    parts = urlsplit(url)
    if parts.scheme != 'https' or parts.hostname not in ALLOWED_HOSTS:
        raise ValueError('Live reads are limited to HubSpot documentation pages (developers.hubspot.com, knowledge.hubspot.com)')
    opener = urllib.request.build_opener(NoRedirect)
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': accept})
    try:
        with opener.open(req, timeout=30) as r:
            return r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        if (e.headers or {}).get('cf-mitigated') == 'challenge' or e.code in (403, 429):
            raise ValueError("HubSpot's site asked for a browser check (HTTP %s). Open the page in a browser or with your "
                             'web fetch tool instead: %s' % (e.code, url)) from None
        raise ValueError('HubSpot returned HTTP %s for %s' % (e.code, url)) from None
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise ValueError('Could not reach HubSpot (%s). Check the internet connection, or open %s in a browser.' % (e, url)) from None


class KBParser(HTMLParser):
    """Title, last-updated date, required subscriptions and the article body as light markdown."""

    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base = base; self.depth = 0; self.body_depth = None; self.out = []
        self.title = []; self.in_title = False; self.updated = []; self.in_updated = 0
        self.req = []; self.req_item = None; self.in_sku = False; self.in_hub = False
        self.skip = 0; self.href = None; self.link_text = []; self.list_stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); cls = a.get('class', '') or ''
        if tag not in VOID:
            self.depth += 1
        if tag in ('script', 'style', 'svg', 'noscript'):
            self.skip += 1; return
        if a.get('id') == 'hs_cos_wrapper_name' and not self.title:
            self.in_title = True
        if tag == 'p' and 'last-updated' in cls:
            self.in_updated = self.depth
        if tag == 'li' and 'article-key__item' in cls:
            self.req_item = {'hub': '', 'tiers': ''}
        if self.req_item is not None and tag == 'a':
            self.in_hub = True
        if tag == 'span' and 'article-key__sku-list' in cls:
            self.in_sku = True
        if a.get('id') == 'hs_cos_wrapper_post_body' and self.body_depth is None:
            self.body_depth = self.depth; return
        if self.body_depth is None:
            return
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5'):
            self.out.append('\n\n' + '#' * int(tag[1]) + ' ')
        elif tag in ('p', 'div', 'section', 'blockquote'):
            self.out.append('\n\n')
        elif tag in ('ul', 'ol'):
            self.list_stack.append(tag); self.out.append('\n')
        elif tag == 'li':
            self.out.append('\n' + '  ' * max(0, len(self.list_stack) - 1) + ('1. ' if self.list_stack[-1:] == ['ol'] else '- '))
        elif tag == 'br':
            self.out.append('\n')
        elif tag == 'tr':
            self.out.append('\n| ')
        elif tag in ('td', 'th'):
            self.out.append(' ')
        elif tag in ('strong', 'b'):
            self.out.append('**')
        elif tag == 'img' and (a.get('alt') or '').strip():
            self.out.append(' [image: %s] ' % a['alt'].strip())
        elif tag == 'a' and a.get('href'):
            self.href = urljoin(self.base, a['href']); self.link_text = []

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'svg', 'noscript') and self.skip:
            self.skip -= 1
        if self.in_title and tag == 'span':
            self.in_title = False
        if tag == 'p' and self.in_updated and self.depth == self.in_updated:
            self.in_updated = 0
        if tag == 'a' and self.in_hub:
            self.in_hub = False
        if tag == 'span' and self.in_sku:
            self.in_sku = False
        if tag == 'li' and self.req_item is not None:
            if self.req_item['hub'].strip():
                self.req.append({k: re.sub(r'\s+', ' ', v).strip() for k, v in self.req_item.items()})
            self.req_item = None
        if self.body_depth is not None:
            if tag == 'a' and self.href is not None:
                text = ''.join(self.link_text).strip()
                self.out.append('[%s](%s)' % (text, self.href) if text else ''); self.href = None
            elif tag in ('ul', 'ol') and self.list_stack:
                self.list_stack.pop(); self.out.append('\n')
            elif tag in ('td', 'th'):
                self.out.append(' |')
            elif tag in ('strong', 'b'):
                self.out.append('**')
            if self.depth == self.body_depth:
                self.body_depth = -1
        if tag not in VOID:
            self.depth -= 1

    def handle_data(self, data):
        if self.skip:
            return
        if self.in_title:
            self.title.append(data)
        if self.in_updated:
            self.updated.append(data)
        if self.req_item is not None:
            if self.in_sku:
                self.req_item['tiers'] += data
            elif self.in_hub:
                self.req_item['hub'] += data
        if self.body_depth is not None and self.body_depth >= 0:
            (self.link_text if self.href is not None else self.out).append(data)

    def result(self):
        body = ''.join(self.out)
        body = re.sub(r'[ \t\u00a0]+', ' ', body); body = re.sub(r' *\n *', '\n', body); body = re.sub(r'\n{3,}', '\n\n', body)
        body = body.replace('****', '').replace('** **', ' ')
        updated = re.sub(r'\s+', ' ', ''.join(self.updated)).replace('Last updated:', '').strip()
        return re.sub(r'\s+', ' ', ''.join(self.title)).strip(), updated, self.req, body.strip()


def parse_kb(html, url):
    p = KBParser(url); p.feed(html)
    title, updated, req, body = p.result()
    if not title or len(body) < 120:
        raise ValueError("Could not read the article text (HubSpot may have shown a browser check). Open it in a browser: " + url)
    required = '; '.join(('%s %s' % (x['hub'], x['tiers'])).strip() for x in req)
    return dict(text=('Requires: ' + required + '\n\n' if required else '') + body,
                meta=dict(title=title, last_updated=updated, required=required))


def fetch_doc(url, kind):
    """Return {'text', 'meta', 'fetched_at', 'cached'} for one HubSpot documentation page."""
    if kind not in ('devdoc', 'kb'):
        raise ValueError('Live reads cover developer docs and knowledge base articles. Open this one in a browser: ' + str(url))
    folder = cache_dir() / 'live'
    cache = folder / (hashlib.sha256(url.encode()).hexdigest()[:32] + '.json')
    if cache.exists() and time.time() - cache.stat().st_mtime < TTL_SECONDS:
        doc = json.loads(cache.read_text(encoding='utf-8')); doc['cached'] = True
        return doc
    if kind == 'devdoc':
        text = _get(url, 'text/markdown, text/plain;q=0.9, */*;q=0.5')
        if '<html' in text[:500].lower():
            raise ValueError('HubSpot returned a web page instead of markdown; open it in a browser: ' + url)
        doc = dict(text=text, meta={})
    else:
        doc = parse_kb(_get(url, 'text/html'), url)
    doc['fetched_at'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    folder.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(doc, ensure_ascii=False), encoding='utf-8')
    doc['cached'] = False
    return doc
