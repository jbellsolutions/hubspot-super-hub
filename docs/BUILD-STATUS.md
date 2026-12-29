# Build status (28 Dec 2026, version 0.2.2)

## Shipped in this checkout

- One-step installer (`install.sh` / `install.py`): Python 3.9+ standard library only (the
  `python3` that ships with macOS works), no pip, no network, no prompts. It builds the
  index, installs the 14 skills, registers the MCP server with Claude Code and self-tests.
  [AGENTS.md](../AGENTS.md) is the hand-off spec an agent follows after a user pastes the link.
- `hshub` CLI and a stdio MCP server with 11 `hubspot_*` tools. `hshub connect --from-clipboard`
  saves the key a user copied in HubSpot without the agent ever seeing it.
- API catalog from HubSpot's public OpenAPI spec index (464 specs fetched, 0 errors):
  4,058 operations in 140 domains. Tracks follow HubSpot's own labels: 1,630 latest
  (2026-09), 1,428 beta (2027-03-beta and previews), 1,000 legacy (v1 to v4); 497 exact
  duplicates are hidden from default search.
- HubSpot docs: 4,376 developer docs pages (4 fetch errors), 84 developer changelog posts
  since 1 Jan 2025, and the English knowledge base (1,388 of 1,904 articles, 73 percent; see
  blockers). The private copy holds the text; the public copy ships 5,939 titles, links
  and plan requirements (`knowledge/doc-links.jsonl`, including 91 HubSpot pages the playbooks
  cite that the archive lacked) and reads pages live on demand, including any HubSpot docs or
  help page by URL.
- 37 playbooks in four areas, 127 curated videos with transcripts read, a 124-page dashboard
  map across 5 data-center hosts, a 69-job routing table, and 14 skills with generated field
  notes.
- Safety: dry run by default; destructive and external operations need the digest of a dry
  run of the identical request; per-endpoint cautions in every plan; allowlisted API hosts,
  no redirects, retries only for GET and HEAD, path validation; hidden credential prompt into
  a 0600 file; client profiles never inherit the parent environment's token.
- Public export (`scripts/export_public.py`, owner's copy only) that leaves out the HubSpot
  docs text, the search index, credentials and private notes, then refuses to finish if a
  private name or secret is found.

## 0.2.2 (28 Dec 2026): first-timer pass

Checked as a non-technical owner would meet it: Claude Code in a fresh home folder, given only
the one-line setup, installed and tested it and gave the plain-English ready message. Changes:
the connect steps name every click and the exact read-only scope names to tick (each checked
against the API catalog by a test); if a service key can't read the account details (that
needs HubSpot's basic `oauth` scope), `whoami` proves the key with a one-record contacts search
and the owner reads the Hub ID from HubSpot (`hshub connect --set-portal HUB_ID`); what to do if
the owner pastes a key into the chat; the installer and `hshub` fall back to Windows' `py`
launcher; the PowerShell block falls back to `python`; README says to approve each step and to
start a new chat afterwards; CI runs the README and PowerShell setup blocks exactly as written.
In 1 of 5 test chats where the owner pasted a key, the agent sent them to Private Apps; the
connect steps and the operator skill now say to use a service key and never a private app. In
another, a bare "here is my key" never opened the HubSpot skill, so the MCP server now hands
Claude Code always-on instructions for that case (use the operator skill, never use a pasted
key, service key steps, the connect command's full path).

## 0.2.1 (28 Dec 2026): fixes from the independent install review

A second agent ran Claude Code with the README's one-line setup (verdict: pass with issues, no
blockers). Fixed: HubSpot's own connector is now set up in the Claude app (HubSpot's sign-in
server has no dynamic client registration, so a hand-added Claude Code entry could not
authenticate); routing understands word forms ("duplicated", "texting") and has a texting row;
docs search fills up with partial matches; live reads cover any HubSpot docs or help URL;
`hshub open` gives the menu path before an account is connected (`--portal` added); the MCP
server picks up a key saved mid-session; the clipboard connect accepts only `pat-` keys; empty
or relative XDG paths are ignored; the install block refuses to pull a folder that holds
another repository; the "ready" message is plain English.

## Validation performed (offline)

| Check | Result |
| - | - |
| `python3 -m unittest discover -s tests` | 38 passed on Python 3.9.6 (macOS system) and 3.15: catalog, executor gates and cautions, transport, credentials, MCP, dashboard map, knowledge index, link-only docs and live reads, clipboard connect, installer, export privacy gate, CLI, routing, skill references |
| GitHub Actions "Verify toolkit" (Ubuntu 3.9 and 3.12, macOS 3.12, Windows 3.12, plus a stock-Mac job on `/usr/bin/python3` with a clean PATH: installer, tests, MCP smoke) | See the Actions tab of each repository |
| MCP stdio handshake | Server `hubspot-super-hub` 0.1.0, 11 tools; `hubspot_doctor` reports `live_account_verified: false` |
| Skill install into a temp folder whose path has a space | 14 skills installed |
| Gates | A contact delete and a marketing email publish both refuse `--execute` without the digest |

Details: [evals/2026-12-28-offline-verification.md](evals/2026-12-28-offline-verification.md).

## Not verified (needs a live account and the owner's OK)

- No HubSpot account has been connected. Every API path, scope and response shape comes from
  HubSpot's published specs and docs. Run [ACCEPTANCE.md](ACCEPTANCE.md) on a test or sandbox
  account first.
- Dashboard map: 87 pages are documented by HubSpot, 32 are inferred from patterns and 5 come
  from community posts. None has been opened in a signed-in session.
- HubSpot's remote MCP server has not been connected from here.
- HubSpot's Agent CLI and developer CLI are documented, not installed (outside code needs the
  owner's yes).

## External blockers

- Knowledge base: Cloudflare challenged the first pass after 423 of 1,904 English articles
  and a slower resume (one request every 4 seconds, honest user agent) after 965 more. Both
  stopped at the challenge instead of evading it. 516 articles are still missing, mostly
  social, data management, prospecting, Customer Agent, CTAs, knowledge base, customer
  feedback and tasks. A third pass after a 20 minute cool-down, at one request every
  8 seconds with those categories first, was challenged on its first request (28 Dec,
  20:49 ET) and saved nothing. Run logs are in `knowledge/ingest/`. All fetching ran in a
  keyless throwaway cloud sandbox, which has been destroyed. Options: retry another day from
  a fresh sandbox at the same slow pace, or accept 73 percent and read missing articles live
  on knowledge.hubspot.com when a task needs one.
- Developer docs: 4 of 4,380 pages failed to fetch.

## Known conflicts in HubSpot's own sources (flagged where they matter)

- v4 end of support: 30 Mar 2027 in the changelogs, Sept 2027 in the migration guide. The
  toolkit uses the earlier date.
- Service key menu path: Development > Keys > Service keys in the docs, Settings >
  Integrations > Service Keys in older changelogs.
- Workflow JSON: `dataSources` required by the schema but read-only per HubSpot's CLI; delay
  type `0-1` vs `0-35`; HubSpot's create example turns the workflow on.
- Legacy standard sandboxes: 30 Apr 2026 in the KB, 16 Mar 2026 in a partner video.
- Tier details that differ between KB, pricing pages and partner material (Customer Agent
  trial, Prospecting Agent tier, quote approvals, contracts) are marked in the playbooks.
