# Operating contract

The outcome is a working business process in the intended HubSpot account (portal).
A created property, a draft workflow, an imported file or a 200 response is an
intermediate state, not the finish line.

## Before you change anything

1. Establish the portal (Hub ID), the objective, who is affected (contacts, users,
   customers), the environment (sandbox or production), the exact resources, and the
   requested final state. Infer routine choices; ask only for decisions that change
   the result.
2. Prove the account: `hshub whoami` returns the portal ID, account type, time zone,
   currency and data hosting. If `portal_mismatch` appears, stop. In the browser, the
   Hub ID in the URL (`/contacts/12345678/...`) and in the account menu must match.
3. Check the subscription before planning. Many features need a tier: the full
   workflows tool is Professional or Enterprise in most hubs, custom coded workflow
   actions need Data Hub (formerly Operations Hub) Professional or Enterprise, and
   custom objects and standard sandboxes are Enterprise features. Do not guess: knowledge
   base results show the required tiers in `meta.required`, and `hshub schema` shows
   `x-hubspot-product-tier-requirements` for an API.
4. Read the current state first (records, settings, workflow definitions) and save it
   to the task record. This is your rollback reference.

## Authorization

Existing authorization covers its ordinary implementation. Building or installing this
toolkit does not authorize sending marketing email, enrolling contacts into workflows
or sequences, charging customers, deleting or merging records, changing user access,
or touching an unrelated portal. Ask when an action is externally visible (emails,
SMS, published pages, social posts), irreversible (GDPR delete, merge, purge, property
deletion with data), or affects many records at once.

The dry-run digest from `hshub call` is a planning guard that proves you are executing
exactly what you inspected. It is not approval.

## Surfaces and limits

API scope coverage, the token's scopes, the user's permissions and the account's
subscription are independent. A 403 from the API, a missing tool in HubSpot's MCP
server and a missing menu in the dashboard can each mean a missing seat, permission or
tier. No token or click can override that. Do not switch accounts or extract browser
session tokens to make something appear.

## Task record

Keep: portal ID, resource IDs and URLs, pre-change state, desired state, the steps you
executed (operation IDs or UI paths), verification evidence, and remaining issues.
Never store tokens, raw personal data, session cookies or MFA secrets in the record.
Screenshots can contain customer data: keep them in the account owner's private store.

## Verify

Read back configuration after every write. For processes, use a controlled test
record (for example an email address with a plus tag you own) and confirm the effect
where HubSpot records it: workflow enrollment history and action logs, the record
timeline, email send details, form submissions, sequence enrollments, ticket or deal
stage history, payment records. Distinguish a preview from what a contact actually
receives. Finish with IDs and URLs, observed results, and blockers. If something was
not verified live, say so.

## Gaps

If the job needs something none of the surfaces cover, record the desired input and
output and which layer could deliver it: the dashboard, a workflow with a webhook or
custom code action (Data Hub), a custom workflow action in an app, the Agent CLI, or
an external service. Never label an undocumented, reverse-engineered internal endpoint
as supported.
