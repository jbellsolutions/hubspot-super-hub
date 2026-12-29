# Commerce rules

Sources: the `quotes-products-commerce` playbook, HubSpot's commerce developer docs in
`hshub docs`. Tier rules for contracts and quote approvals conflict between HubSpot sources;
check the account.

## 1. Objects

| Object | ID | Operations |
| - | - | - |
| Products | 0-7 | `products@2026-09` |
| Line items | 0-8 | `line-items@2026-09` |
| Quotes | 0-14 | `quotes@2026-09` |
| Invoices | 0-53 | `invoices@2026-09` |
| Subscriptions | 0-69 | `hshub ops "subscriptions"`; lifecycle actions in `subscription-lifecycle@2027-03-beta` |
| Payments | 0-101 | `hshub ops "commerce payments"` |
| Contracts | KB only lists 0-721 | `crm-contracts@2026-09` records; actions in `hshub ops "contracts" --version beta` |
| Price books | | `price-books@2026-09` (create, items, activate, deactivate, validate) |
| Payment links | | `payment-links@2026-09` |

## 2. Products and line items

Build the product library first. Products cannot be associated with records; deals and
quotes get line items (copies with their own price). Editing a product may not change
existing quotes or subscriptions: verify downstream records after any price change.

## 3. Quotes

- CPQ quotes need a Revenue Hub subscription and an assigned Revenue seat to create and edit.
- `quotes@2026-09:post-crm-objects-quotes` with at least `hs_title`, `hs_expiration_date`
  and `hs_template_type` `CPQ_QUOTE`; associate the deal, line items and template, then read
  the quote back.
- Turn on approvals once more than one person quotes. Sharing or publishing a quote is
  external: approval with the amount, currency, recipient and expiry shown. E-signature has a
  monthly quota; check what is left.

## 4. Invoices and payments

- Draft invoices need their required associations before they can move to Open; sending an
  invoice is external.
- Payment retries (`.../actions/retry/async`) charge the customer again: approval only.
- Refunds, charges against stored cards and processor settings are owner decisions.

## 5. Subscriptions and contracts

- Cancel, pause and unpause (`subscription-lifecycle`) change billing: external, approval
  only. Contract pause, renew, resume, terminate and change acceptance are the same.
- Automatic contract creation is a Super Admin setting that applies to all future quotes;
  never toggle it without approval.

## 6. Done means

The record read back with the right amount, currency, associations and status; for anything
that reached a customer, the approval quoted and the sent document or link recorded.
