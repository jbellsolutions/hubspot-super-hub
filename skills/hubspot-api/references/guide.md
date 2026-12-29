# API execution

## Auth

`HSHUB_TOKEN` holds one of: a service key (preferred for account-level REST work), a
project app static token, an OAuth access token, or an existing legacy private app token
(`pat-...`). Save it with `hshub connect --from-clipboard` after the user clicks Copy in HubSpot, or `hshub connect` (hidden prompt) in a terminal; either way the file is mode 0600. Use one
credentials file per portal and select it with `--env-file PATH` or `HSHUB_ENV_FILE`; a
selected profile never inherits the parent's token. `hshub whoami` proves the portal.

Scopes in the catalog are alternatives: HubSpot lists each scope as its own security
requirement, so a token needs one fitting scope (usually the object's `.read` or
`.write`), not all of them. `hshub ops` shows the relevant subset and how many
alternatives exist; `hshub schema` lists them all. Sensitive and highly sensitive
property data need the `*.sensitive.*` or `*.highly_sensitive.*` scopes in addition.

## Request rules

- Requests stay on `api.hubapi.com` (or `api-eu1.hubapi.com` via `HSHUB_API_HOST`) and
  refuse redirects. Paths come from the catalog; path parameters are URL-encoded and
  traversal is rejected.
- Validation checks types, enums and path and query parameters against the spec. Body
  fields the spec marks required are reported in `spec_notes` instead of failing,
  because HubSpot's specs mark fields such as `after`, `sorts` and `associations`
  required when the API accepts them omitted. It is not a full OpenAPI validator.
- GET and HEAD retry up to three times on 429 and 5xx, honoring `Retry-After`. Writes are
  never replayed: a write can succeed even when its response is lost, so read before
  retrying a write.
- Results are one page. Use the operation's `after` cursor (`paging.next.after`).
- Multipart uploads (Files API, imports) use `--files '{"file": "/abs/path.csv"}'` and
  `--body` for the form fields; the files must exist on the machine running hshub.

## Errors

| Status | Meaning | Do |
| - | - | - |
| 400 | Bad body, unknown property, invalid enum value, search over 10,000 results | Read `message` and `errors[]`; check property internal names with `hshub crm properties OBJECT` |
| 401 | Token missing, expired, revoked or rotated | Reconnect; service keys can auto-rotate every 3, 6 or 12 months |
| 403 | Missing scope, user-level permission, or subscription | Compare the operation's scopes with the key; check the tier in the schema |
| 404 | Wrong ID, wrong object type, wrong API host or archived record | Search by a unique property before creating anything new |
| 409 | Conflict, usually a duplicate unique value (email, unique custom property) | Read the existing record and update it instead |
| 207 | Batch with some failures | Read each item's status; retry only the failed inputs |
| 429 | Rate limit (10-second burst, daily, or search 5 per second) | Back off with `Retry-After`; batch and cache instead of looping |

Keep `X-HubSpot-Correlation-Id` (returned in `rateLimit` with each result) when
reporting an API problem to HubSpot.

## Authorization

The dry-run digest proves you are executing exactly what you planned. It is not
permission. Use the user's task scope to decide whether a write, a bulk update, a
destructive call or an external one (anything that reaches customers, the public web or
money) is authorized at all. A plan marked `external: true` gets the same digest gate as a
destructive one.
