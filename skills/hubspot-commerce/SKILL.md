---
name: hubspot-commerce
description: Handle HubSpot Revenue Hub (relaunched from Commerce Hub in June 2026) - products and price books, line items, quotes, invoices, payments, subscriptions, payment links and contracts. Use for quoting, billing records and commerce setup. Every money action needs a named human's approval.
---

# hubspot-commerce

Read the [commerce rules](references/guide.md) first, then the [field notes](references/field-notes.md). Package location: [installation](references/installation.md).

Money actions are external and often irreversible: sharing or publishing a quote, sending an invoice, charging a stored card, retrying a payment, refunding, cancelling or pausing a subscription, creating a payment link and changing a contract. An agent drafts; a named human approves with the amount, currency, recipient and due date shown. `hshub` asks for the dry-run digest on contract, payment and subscription actions, but a quote goes live through a status property it cannot detect, so treat every quote status change as external.

Pre-flight every time: the payment processor is connected and fits the country (HubSpot Payments is US, UK and Canada only; Australian accounts use Stripe), the deal currency is right, the products exist in the library, and the approval rules that will apply are known.
