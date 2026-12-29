# Reporting rules

Sources: the `reporting-and-dashboards` and `forecasting-and-sales-analytics` playbooks,
HubSpot's docs in `hshub docs`.

## 1. Pick the route

| Question | Route |
| - | - |
| A quick number with a person in the loop | HubSpot remote MCP `query_crm_data` (SQL-like) or `search_crm_objects` |
| A repeatable number, or one for a script | `hshub crm search` with explicit filters; page with `after` |
| Full history or more than 10,000 rows | Exports API (`exports@2026-09:post-crm-exports-export-async`, 30 per 24 hours) |
| A report or dashboard people will open | The report builder in the UI (`hshub open report_builder`, `hshub open dashboards`), then `manage_saved_reports` on the remote MCP for saved reports |
| Inventory of existing reports and dashboards | `reporting@2027-03-beta` (beta: search reports, tags, favorites, brand assignment) |
| Email, page and traffic analytics | Remote MCP `get_marketing_email_analytics`, `get_content_analytics_report` |
| Goals | `goal-targets@2026-09` |

## 2. Definitions

- Revenue lives on deals (forecasts and deal attribution only work there). Use the closed won
  date for revenue timing and exclude test, duplicate and renewal deals unless asked.
- Say the filters in the answer: "funded deals, close date in December 2026, pipeline New
  funding, excludes renewals".
- Different date properties give different answers (create date, closed won date, became a
  customer date). Name the one used.

## 3. Limits

CRM search: 5 requests per second per account, 200 per page, 10,000 results per query; search
lags writes by a few moments. Use exports for historical pulls. Datasets and the custom report
builder are tier-gated; a unified report builder has been in private beta since Aug 2026, so
UI paths may move.

## 4. Building in the UI

Snapshot before and after, keep new reports in an "Agent drafts" folder until approved, clone
shared dashboards instead of editing them, and check filters, date ranges and pipelines on any
AI-built report before anyone relies on it.

## 5. Forecasts and goals

Reading forecasts is safe. Changing stage probabilities, forecast categories, goals or
submitted forecasts changes commission and board numbers: ask first and record before and
after values.

## 6. Verify a number

Cross-check with a second method (a saved report, an export, or a different filter that
should give the same total) and say how it was checked.
