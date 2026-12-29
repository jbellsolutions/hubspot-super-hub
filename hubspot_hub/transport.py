"""Bounded, fixed-origin HubSpot API transport (standard library only).

Rules: requests stay on an allowlisted HubSpot API host, redirects are refused, only
GET/HEAD are retried (on 429 and transient 5xx, at most three times, honoring
Retry-After), and writes are never replayed automatically. A write can succeed even
when its response is lost: read before retrying.
"""
import json
import mimetypes
import os
import re
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path
from urllib.parse import urlencode, urlsplit

API_HOSTS = {'api.hubapi.com', 'api-eu1.hubapi.com', 'api.hubspot.com'}
RATE_HEADERS = ('X-HubSpot-RateLimit-Daily', 'X-HubSpot-RateLimit-Daily-Remaining', 'X-HubSpot-RateLimit-Interval-Milliseconds',
                'X-HubSpot-RateLimit-Max', 'X-HubSpot-RateLimit-Remaining', 'X-HubSpot-RateLimit-Secondly', 'X-HubSpot-RateLimit-Secondly-Remaining',
                'Retry-After', 'X-HubSpot-Correlation-Id')
PLACEHOLDER_PREFIXES = ('pat-xxxx', 'your-', 'YOUR_', 'xxxx')

class APIError(Exception):
    """HTTP error with a sanitized body (no request headers, no token)."""
    def __init__(self, status, body, headers=None):
        self.status = status; self.body = body; self.headers = headers or {}
        super().__init__(f'HTTP {status}')

def base_url():
    host = os.environ.get('HSHUB_API_HOST', 'api.hubapi.com').strip().lower().removeprefix('https://').rstrip('/')
    if host not in API_HOSTS:
        raise ValueError('HSHUB_API_HOST must be one of: ' + ', '.join(sorted(API_HOSTS)))
    return 'https://' + host

def token():
    value = os.environ.get('HSHUB_TOKEN', '').strip()
    return '' if not value or value.startswith(PLACEHOLDER_PREFIXES) else value

def validate_path(path):
    parsed = urlsplit(path)
    if (not path.startswith('/') or path.startswith('//') or parsed.scheme or parsed.netloc or parsed.query or parsed.fragment
            or '\\' in path or any(x in path.lower() for x in ('..', '%2e', '%2f', '%5c', '\r', '\n'))):
        raise ValueError('Use an API path on the HubSpot API host without query strings or traversal')

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise APIError(code, {'message': 'API redirect refused; check the documented operation path'})

_OPENER = urllib.request.build_opener(_NoRedirect)

def _encode_query(params):
    pairs = []
    for key, value in (params or {}).items():
        if value is None: continue
        if isinstance(value, (list, tuple)):
            pairs.extend((key, _scalar(v)) for v in value)  # HubSpot expects repeated keys, e.g. properties=a&properties=b
        else:
            pairs.append((key, _scalar(value)))
    return urlencode(pairs)

def _scalar(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (dict, list)): return json.dumps(v, separators=(',', ':'))
    return str(v)

def _multipart(fields, files):
    boundary = 'hshub-' + uuid.uuid4().hex
    chunks = []
    for key, value in (fields or {}).items():
        text = json.dumps(value) if isinstance(value, (dict, list, bool)) else str(value)
        chunks.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n'.encode() + text.encode() + b'\r\n')
    for key, paths in (files or {}).items():
        for path_file in paths:
            p = Path(path_file)
            ctype = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
            head = f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"; filename="{p.name}"\r\nContent-Type: {ctype}\r\n\r\n'
            chunks.append(head.encode() + p.read_bytes() + b'\r\n')
    if not chunks: raise ValueError('Multipart request needs body fields or files')
    chunks.append(f'--{boundary}--\r\n'.encode())
    return b''.join(chunks), 'multipart/form-data; boundary=' + boundary

def request(method, path, params=None, body=None, content_type='application/json', files=None, auth_required=True, timeout=60):
    validate_path(path)
    tok = token()
    if auth_required and not tok:
        raise ValueError('HubSpot is not connected yet. Have the user copy a service key in HubSpot, then run: hshub connect --from-clipboard '
                         '(AGENTS.md section 4). In a terminal, hshub connect also works.')
    url = base_url() + path
    query = _encode_query(params)
    if query: url += '?' + query
    headers = {'Accept': 'application/json', 'User-Agent': 'hubspot-super-hub/1.0'}
    if auth_required: headers['Authorization'] = 'Bearer ' + tok
    data = None
    if content_type == 'multipart/form-data':
        data, headers['Content-Type'] = _multipart(body if isinstance(body, dict) else {}, files)
    elif body is not None:
        if content_type == 'application/x-www-form-urlencoded':
            data = urlencode({k: _scalar(v) for k, v in body.items()}).encode(); headers['Content-Type'] = content_type
        else:
            data = json.dumps(body).encode(); headers['Content-Type'] = 'application/json'
    method = method.upper()
    for attempt in range(4):
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with _OPENER.open(req, timeout=timeout) as resp:
                return decode(resp.status, resp.read(), resp.headers)
        except urllib.error.HTTPError as exc:
            raw = exc.read() if hasattr(exc, 'read') else b''
            if method in ('GET', 'HEAD') and exc.code in (429, 502, 503, 504) and attempt < 3:
                delay = (exc.headers or {}).get('Retry-After', '')
                time.sleep(min(30, float(delay)) if re.fullmatch(r'\d+(\.\d+)?', delay or '') else 2 ** attempt)
                continue
            raise APIError(exc.code, _body(raw), _rate(exc.headers)) from None
        except urllib.error.URLError as exc:
            if method in ('GET', 'HEAD') and attempt < 3:
                time.sleep(2 ** attempt); continue
            raise ConnectionError('Network error reaching ' + base_url()) from exc

def _body(raw):
    if not raw: return None
    try: return json.loads(raw)
    except ValueError: return raw.decode('utf-8', 'replace')[:2000]

def _rate(headers):
    if not headers: return {}
    return {k: headers.get(k) for k in RATE_HEADERS if headers.get(k) is not None}

def decode(status, raw, headers):
    result = {'statusCode': status, 'rateLimit': _rate(headers)}
    if raw:
        parsed = _body(raw)
        result['data'] = parsed
    return result
