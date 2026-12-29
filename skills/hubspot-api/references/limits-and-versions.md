# Limits and versions (verified against HubSpot's docs archived Dec 2026)

## Versions

- Date-based versions since 30 Mar 2026: paths look like `/crm/objects/2026-09/contacts`.
  `2026-09` is the current GA target. `2027-03-beta` is a developer preview. Each dated
  version gets an 18-month support window.
- `2027-03` changes going live 11 Jan 2027 (only for 2027-03 endpoints): full batch
  archive returns 200 with a body instead of 204; batch item errors carry an integer
  `status`; any batch with failed items returns 207; 5xx or 429 inside a batch now
  return that status instead of 207; async task responses omit `completedAt` until done
  and always include `links.status`; `Deprecation`, `Link` and (for betas) `Sunset`
  headers announce retirements.
- Legacy semantic versions: v4 (for example `/crm/v4/associations`) goes unsupported on
  30 Mar 2027; v1 to v3 go unsupported in Sept 2027. Unsupported versions may keep
  working for a while but lose stability guarantees. Migrate to 2026-09.
- Some APIs mark an older version as their latest (Forms v3, Lists 2026-03) and some
  exist only as previews (workflows v4 and the newer workflows API, forecasts). The
  catalog follows HubSpot's own labels: `hshub ops` shows latest plus preview-only APIs.
- On 3 Dec 2026 HubSpot announced it is deleting 44 sunset CRM properties from the API
  (for example contact `currentlyinworkflow`, `ownername`,
  `hs_feedback_last_nps_rating` (use `hs_feedback_last_nps_rating_number`), lead
  `hs_lead_title` (use `hs_lead_name`)). Requests naming them may error. Full table:
  `hshub docs read changelog:remove-sunset-crm-object-properties-from-the-api`.

Changelog: `hshub docs search "QUERY" --kind changelog`.

## Rate limits

| App type | Tier | Per 10 seconds | Per day |
| - | - | - | - |
| Private apps, service keys, private project apps | Free, Starter | 100 per app | 250,000 per account |
| | Professional | 190 per app | 625,000 per account |
| | Enterprise | 190 per app | 1,000,000 per account |
| | With API limit increase (max two) | 250 per app | +1,000,000 per account each |
| Marketplace (public OAuth) apps | any | 110 per installed account | n/a |

The daily limit is shared by all private apps in the account. Some endpoints are exempt
(certain transactional single-send and source code endpoints), but heavy use can still
return 5xx. Source: `hshub docs read dev:developer-tooling/platform/usage-guidelines`.

## CRM search limits

5 requests per second per account; at most 200 records per page; request body up to
3,000 characters; 10,000 results per query (paging past it returns 400); at most 5
`filterGroups` with up to 6 `filters` each and 18 filters in total. Filters inside a
group are ANDed, groups are ORed. New or updated records can take a few moments to
appear. Archived records never appear. Phone search uses
`hs_searchable_calculated_*` properties: leave out the country code. Source:
`hshub docs read dev:api-reference/latest/crm/search-the-crm`.

## Other limits worth knowing

- Batch endpoints take up to 100 inputs per request (check the operation's guide).
- The remote MCP server's `get_crm_objects` takes up to 100 IDs; `search_crm_objects`
  follows the search limits above.
- Association counts per record depend on the object and subscription (HubSpot's
  technical limits page); association limits can be configured per label.
- Up to 1,000 webhook subscriptions per app; up to 20 legacy private apps per account.
