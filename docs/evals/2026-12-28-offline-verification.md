# Offline verification (28 Dec 2026)

No HubSpot account, token or network call to HubSpot was involved in these checks.

| Case | Result | Scope |
| - | - | - |
| Unit suite | 33 passed in about 2.5 s | Catalog build and lookups, dry runs never send, destructive and external digest gates, cautions, validation, transport host allowlist and redirect refusal, credential file mode and profile isolation, MCP framing and tool list, dashboard map, knowledge index, CLI, routing picks, skill links and references |
| CI on push | Green: run 52417870599 (0fcc2c3), run 52420585134 (15e0540) | macOS and Ubuntu, Python 3.10 and 3.12, `install.sh`, unit suite, MCP smoke |
| MCP stdio | `initialize` returns `hubspot-super-hub` 0.1.0; `tools/list` returns 11 tools; `hubspot_doctor` reports `token_configured: false`, `live_account_verified: false` | Real subprocess, JSON-only stdout |
| Skill install | `scripts/install_skills.py --destination "<tmp>/skills dest"` installs 14 skills | Path with a space |
| Destructive gate | `hshub call contacts@2026-09:delete-crm-objects-contacts-contactid --path '{"contactId":"1"}' --execute` refuses without the digest | No request sent |
| External gate | `hshub call marketing-emails@2026-09:post-marketing-emails-emailid-publish --path '{"emailId":"1"}' --execute` refuses without the digest | No request sent |
| Python compatibility | Every module parses on Python 3.9 (version 0.2.0 later lowered the minimum to 3.9 after the full suite passed on macOS's system Python 3.9.6) | `ast.parse` |
| Routing | "who changed the deal stage" goes to property history, "create a quote for a deal" to Quotes, "enroll these leads in a sequence" to sequences | `hshub route` |
| Search | "GHL SMS history export" returns the migration playbook first; "sequence enrollment service key" returns the sequences playbook first | `hshub docs search` |

Limits: nothing here proves an API call works against a live portal. See
[../ACCEPTANCE.md](../ACCEPTANCE.md).
