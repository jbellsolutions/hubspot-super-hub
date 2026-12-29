---
title: "Quotes, products and payments in Revenue Hub (formerly Commerce Hub)"
area: sales-service-commerce-ai
topics:
  - Revenue Hub (Commerce Hub relaunched June 2026)
  - product library and line items
  - CPQ quotes, templates, approvals, e-signature
  - contracts, change and renewal quotes
  - invoices, reminders, credit memos, refunds
  - subscriptions and proration
  - payment links
  - HubSpot Payments vs Stripe
  - Revenue Agent (collections)
tiers:
  - "Name: Commerce Hub was relaunched as Revenue Hub in June 2026; older material says Commerce Hub"
  - "CPQ quotes: Revenue Hub subscription and an assigned Revenue seat to create and edit quotes (HubSpot KB)"
  - "Quote approvals: standard approvals on Revenue Hub Professional or Enterprise; advanced (workflow-based) approvals on Revenue Hub Enterprise (HubSpot KB)"
  - "Contracts: manual contracts with any subscription; automatic contracts from accepted quotes need Revenue Hub (HubSpot KB, updated 2026-04-14)"
  - "Invoices: every plan including free tools; payment links and simple subscriptions on free and Starter tools; tiered pricing and price books on Revenue Hub Professional or Enterprise (On The Fuze, 2026)"
  - "HubSpot Payments: businesses located in the US, UK or Canada with a same-country bank account and a paid HubSpot subscription; collects USD, CAD, GBP. Everyone else uses Stripe (HubSpot KB)"
sources:
  - https://knowledge.hubspot.com/payment-processing/set-up-payments
  - https://knowledge.hubspot.com/payment-processing/payments-frequently-asked-questions
  - https://knowledge.hubspot.com/payment-processing/hubspot-payments-how-to-prepare-for-underwriting
  - https://knowledge.hubspot.com/payment-processing/connect-your-stripe-account-as-a-payment-processor-in-hubspot
  - https://knowledge.hubspot.com/quotes/create-and-send-quotes
  - https://knowledge.hubspot.com/quotes/set-up-quote-approvals
  - https://knowledge.hubspot.com/quotes/manage-quote-approvals
  - https://knowledge.hubspot.com/quotes/quote-approval-use-cases-and-commonly-used-properties
  - https://knowledge.hubspot.com/account-management/overview-of-approvals-in-hubspot
  - https://knowledge.hubspot.com/contracts/understand-contracts-in-hubspot
  - https://knowledge.hubspot.com/contracts/set-up-contracts
  - http://developers.hubspot.com/docs/api-reference/latest/crm/objects/quotes/guide
  - http://developers.hubspot.com/docs/api-reference/latest/crm/objects/invoices/guide
  - https://www.youtube.com/watch?v=REIbp2iH9wI
  - https://www.youtube.com/watch?v=hd1ANqJ0z8I
  - https://www.youtube.com/watch?v=bhxhsSovyzo
  - https://www.youtube.com/watch?v=SpTNE9PMa3k
  - https://www.youtube.com/watch?v=IMi8GCDIhuE
  - https://www.youtube.com/watch?v=-9NZHoOKAt4
  - https://www.youtube.com/watch?v=n2wm_nAcsuU
  - https://www.youtube.com/watch?v=XTcRn7_7Neg
  - https://www.youtube.com/watch?v=vR99LdGonJU
  - https://www.youtube.com/watch?v=HdFqno7wXS4
  - https://www.youtube.com/watch?v=hskg8VuRrBs
  - https://www.youtube.com/watch?v=78SqDS0Zf94
updated: 2026-12-28
---

# Quotes, products and payments in Revenue Hub (formerly Commerce Hub)

Labels: **[Official]** = HubSpot KB, developer docs, pricing or HubSpot-run sessions. **[Consultant]** = partner or creator opinion. Fees and promotions change often; quoted figures are as stated by the source on its date.

**Naming.** Commerce Hub became a separately sold hub at INBOUND 2025 (The Gist, https://www.youtube.com/watch?v=vR99LdGonJU at 00:00) and was relaunched as **Revenue Hub** in June 2026: CPQ, billing and payments as one connected system with a new contract object (HubSpot Admin HUG with the Revenue Hub product team, https://www.youtube.com/watch?v=REIbp2iH9wI at 05:00 to 12:00). The left navigation now shows a Revenue menu (Revenue > Quotes, Invoices, Subscriptions, Payment links) in late-2026 videos (On The Fuze, https://www.youtube.com/watch?v=IMi8GCDIhuE at 02:00).

## What good looks like

1. **Build a clean product library before the first quote.** [Consultant] Every quote, contract and invoice reads from the product library: one row per product, and always fill billing frequency (or MRR never populates), unit cost (margin) and tax category; import from CSV with one row per product to avoid duplicates (On The Fuze, https://www.youtube.com/watch?v=bhxhsSovyzo at 04:00 to 07:00 and 10:00). Why: reps who cannot find a product type a custom line item, which skips pricing, breaks tax and ruins product reporting.

2. **Set currency on the deal, before quoting.** [Consultant] The currency is set by the deal, not the quote; add currencies in Settings > Account defaults > Currency first (On The Fuze, same video at 08:00). A wrong deal currency leaves you stuck on a missing-currency alert (same video at 11:00).

3. **Choose the processor by country.** [Official] HubSpot Payments is only for businesses located and operating in the US, UK or Canada, with a bank account in the same country and a paid HubSpot subscription; others should use Stripe as the payment processor (HubSpot KB: https://knowledge.hubspot.com/payment-processing/set-up-payments and https://knowledge.hubspot.com/payment-processing/payments-frequently-asked-questions). HubSpot Payments collects in USD, CAD and GBP (HubSpot KB: https://knowledge.hubspot.com/payment-processing/hubspot-payments-how-to-prepare-for-underwriting). [Consultant] With Stripe you keep Stripe's rates and HubSpot adds a platform fee on top; On The Fuze quotes 0.75% and recommends HubSpot Payments for large invoices where it is available because its fees are capped (https://www.youtube.com/watch?v=bhxhsSovyzo at 02:00; https://www.youtube.com/watch?v=IMi8GCDIhuE at 12:00). On The Fuze described two different promotional fee waivers in September 2026 videos, so check HubSpot's current fee terms before you advise a client.

4. **Use CPQ templates, lock the legal parts, leave line items open.** [Consultant] Settings > Objects > Quotes > Open template library offers standard, change, renewal and legacy templates; lock modules such as terms and conditions so reps cannot remove them, and leave line items editable (On The Fuze, https://www.youtube.com/watch?v=SpTNE9PMa3k at 03:00 and 06:00). Set the global quote style first so every template inherits the brand (HubSpot Hacks, https://www.youtube.com/watch?v=n2wm_nAcsuU at 03:00). Legacy custom-coded quote templates cannot be selected once an account uses the new quotes; rebuild before you need to send (The Gist, https://www.youtube.com/watch?v=HdFqno7wXS4 at 03:00).

5. **Turn on approvals once more than one person quotes.** [Official] Standard approvals let up to 10 approvers review quotes that match property filters (amount, discount, SKU, billing frequency, owner); advanced workflow-based approvals need Revenue Hub Enterprise; standard and advanced cannot be on at the same time (HubSpot KB: https://knowledge.hubspot.com/quotes/set-up-quote-approvals; use cases: https://knowledge.hubspot.com/quotes/quote-approval-use-cases-and-commonly-used-properties). Quote approvals are listed for Revenue Hub Professional or Enterprise (HubSpot KB: https://knowledge.hubspot.com/account-management/overview-of-approvals-in-hubspot). Why: discount control protects margin and renewal pricing.

6. **Use e-signature for anything that becomes a contract, and publish only when the buyer is ready.** [Consultant] Acceptance options are print and sign, e-signature, or accept without signature; On The Fuze cites e-signature limits of 25 per user per month on Professional and 50 on Enterprise, counted when you publish with e-sign on, even if the buyer never signs, and a recall plus re-create costs another one (https://www.youtube.com/watch?v=SpTNE9PMa3k at 10:00 and 11:00). Keep quote PDFs under 40 MB (same video at 11:00).

7. **Connect signature to billing and contracts.** [Consultant] Enable billing on the quote so signing auto-creates invoices and subscriptions, with automatic collection (card on file) or manual collection; a Super Admin can switch on automatic contract creation from accepted quotes, after which the newest published quote is the deal's primary quote and sets the deal amount (On The Fuze, same video at 05:00, 13:00 and 15:00). [Official] Manual contracts work with any subscription; automatic contracts from accepted quotes need Revenue Hub; automatic invoices and collection need HubSpot Payments or Stripe connected (HubSpot KB: https://knowledge.hubspot.com/contracts/understand-contracts-in-hubspot). Accepting a quote can immediately produce the first invoice and a pay-now checkout (HubSpot Admin HUG, https://www.youtube.com/watch?v=REIbp2iH9wI at 24:00).

8. **Automate collections, keep a human on the plan.** [Consultant] Invoice reminders (Settings > Objects > Invoices > Automation) default to the due date, 7 days after and 14 days after; Breeze can rank risky invoices and draft follow-ups, but you still send (On The Fuze, https://www.youtube.com/watch?v=IMi8GCDIhuE at 08:00 and 09:00). [Official] Revenue Agent prioritizes open invoices by risk, writes personalized reminders, pauses outreach when a billing dispute appears, can work invoices synced from other billing systems, and you approve its collection plan before reminders go out (HubSpot, https://www.youtube.com/watch?v=hskg8VuRrBs at 19:30; https://www.youtube.com/watch?v=hd1ANqJ0z8I at 18:30).

9. **Never delete money records; credit and refund instead.** [Consultant] Use credit memos to reduce an invoice balance (full or partial) and issue refunds from the payment record; refunds do not return the original transaction fee and take 5 to 10 business days to reach the buyer (On The Fuze, https://www.youtube.com/watch?v=IMi8GCDIhuE at 10:00 and 11:00). Why: a clean audit trail is what finance and accountants need.

10. **Handle subscriptions with proration, not new subscriptions.** [Consultant] Prorate mid-cycle seat or price changes via Actions > Edit subscription (only on active subscriptions); pause stops future invoices; cancel ends immediately and emails the customer; buyers get a 14-day reminder before each charge by default (On The Fuze, https://www.youtube.com/watch?v=-9NZHoOKAt4 at 04:00 to 07:00). Change quotes prorate automatically (HubSpot Admin HUG, https://www.youtube.com/watch?v=REIbp2iH9wI at 30:00).

11. **Align sales and finance and sync the books.** [Consultant] Agree definitions and processes with finance before building complex quote and payment workflows (Neighbourhood, https://www.youtube.com/watch?v=XTcRn7_7Neg at 25:30). QuickBooks and Xero sync through HubSpot's data sync integration (On The Fuze, https://www.youtube.com/watch?v=IMi8GCDIhuE at 15:00). Revenue Hub is built for services, subscriptions and digital products, not physical-goods e-commerce with live shipping and inventory (On The Fuze, https://www.youtube.com/watch?v=bhxhsSovyzo at 01:00).

## Use cases

**Funding and loans, setter-closer.**
- Loan offers come from lenders, so CPQ quotes are rarely the right tool for the funding itself. Track offers on the deal (offer amount, lender, term, factor or rate) or in a custom object if one deal can have several offers.
- Use invoices for what the business legitimately bills, for example referral commission invoiced to a lender company record, and let reminders and Revenue Agent chase late commission payments.
- Before using payment links to collect any upfront fee from a borrower, check the rules for charging fees in your market and product type; this is a compliance question, not a HubSpot setting.
- US business, so HubSpot Payments is available if the business qualifies under underwriting; Stripe is the alternative.

**Solar installer in Australia.**
- Products: system packages (for example a 6.6 kW panel package), inverter, battery, installation, switchboard upgrade, and an incentive discount line. Fill unit cost to see margin per job.
- Quote: CPQ template with locked terms and warranty text, e-signature acceptance, and a deposit payment through Stripe, because HubSpot Payments is not available to Australian businesses (HubSpot KB). Payment on booking pages also needs Stripe outside the US per HubSpot Mentors (https://www.youtube.com/watch?v=78SqDS0Zf94 at 22:30).
- Invoices: deposit invoice at signature, final invoice after installation; sync to Xero.
- Tax: confirm how GST is applied in your HubSpot tax settings and keep it consistent with Xero; get your accountant to sign off before the first live invoice.
- Tier reality: CRM plus Marketing Hub does not include CPQ quotes. Invoices and payment links are available on any plan (On The Fuze), but CPQ quotes need Revenue Hub with Revenue seats for the reps who quote.

## How to do it in HubSpot

**1. Payments processor.** Settings > Account management > Payments account > Set up payments; choose HubSpot Payments (US, UK, Canada) or connect Stripe; complete the application with tax ID, ownership and bank details; HubSpot Payments underwriting usually takes 2 to 3 days (On The Fuze, https://www.youtube.com/watch?v=bhxhsSovyzo at 03:00 and 04:00; HubSpot KB: https://knowledge.hubspot.com/payment-processing/connect-your-stripe-account-as-a-payment-processor-in-hubspot).

**2. Currency and products.** Settings > Account defaults > Currency; Revenue > Products to create or import products with price per currency, billing frequency, unit cost and tax category; tiered pricing and price books on Professional or Enterprise (On The Fuze, same video at 06:00 to 08:00; price books auto-associated by rules per the HubSpot Admin HUG, https://www.youtube.com/watch?v=REIbp2iH9wI at 20:00).

**3. Quote templates and settings.** Settings > Objects > Quotes > Open template library > Create new quote template; Approvals tab for approvals; Setup tab for contract settings (automatic contracts) (On The Fuze, https://www.youtube.com/watch?v=SpTNE9PMa3k at 02:00, 14:00 and 15:00).

**4. Create and share a quote.** Deal record > Quotes card > Create > Create quote (not the Legacy option) > pick the template > fill parties, line items, billing, terms, payments, acceptance > Preview > Share. If approval is required, Request approval with notes; the quote moves to Pending approval (HubSpot KB: https://knowledge.hubspot.com/quotes/create-and-send-quotes). Track status in Revenue > Quotes (tabs: all, expiring soon, sent pending acceptance, pending approval).

**5. Invoices, subscriptions, payment links.** Revenue > Invoices (create one-time invoices or convert a deal to an invoice or subscription from the record's invoices card); Settings > Objects > Invoices > Automation for reminders; Revenue > Subscriptions (Actions: edit with proration, pause, cancel, update payment method, edit next billing date); Revenue > Payment links (one-time or recurring line items, optional deal creation, checkout limits and expiry) (On The Fuze, https://www.youtube.com/watch?v=IMi8GCDIhuE and https://www.youtube.com/watch?v=-9NZHoOKAt4).

**API route (2026-09).**
- Quotes: `POST /crm/objects/2026-09/quotes` with at least `hs_title`, `hs_expiration_date` and `hs_template_type` set to `CPQ_QUOTE`; associate to the deal, line items and template with `/crm/objects/2026-09/quote/{quoteId}/associations/default/{toObjectType}/{toObjectId}` (HubSpot developer docs: http://developers.hubspot.com/docs/api-reference/latest/crm/objects/quotes/guide).
- Invoices: `GET /crm/objects/2026-09/invoices`, drafts with `POST /crm/objects/2026-09/invoices/batch/create`, associations with `PUT /crm/objects/2026-09/invoices/{invoiceId}/associations/default/{toObjectType}/{toObjectId}`; some associations are required before an invoice can move to Open (HubSpot developer docs: http://developers.hubspot.com/docs/api-reference/latest/crm/objects/invoices/guide).
- Line items and products follow the same CRM objects pattern (line items are object type `0-8`). The Revenue Hub team says APIs exist for quotes, contracts, orders, invoices and payment links, with MCP and CLI coverage rolling out (HubSpot Admin HUG, https://www.youtube.com/watch?v=REIbp2iH9wI at 10:00).

**MCP.** Quotes are in beta on the remote MCP server; use it to draft quotes for human review, not to share them.

## Pitfalls

- Product library duplicates and vague names, which push reps to custom line items.
- Missing billing frequency (no MRR), missing unit cost (no margin), missing tax category (automated tax cannot classify).
- Wrong deal currency discovered at quote time.
- Publishing with e-signature too early and burning signatures; a PDF opened from the email attachment does not count as a quote view (On The Fuze, https://www.youtube.com/watch?v=SpTNE9PMa3k at 14:00).
- Changing pricing on a sent quote requires recalling, editing and re-sending it (Neighbourhood, https://www.youtube.com/watch?v=XTcRn7_7Neg at 15:00).
- Buy-now-pay-later payment methods carry high fees; enable them on purpose (HubSpot Hacks, https://www.youtube.com/watch?v=n2wm_nAcsuU at 09:00).
- Building a subscription from the record's blank subscription builder and expecting quote data to carry over (On The Fuze, https://www.youtube.com/watch?v=-9NZHoOKAt4 at 03:00).
- Assuming HubSpot Payments works in Australia; it does not.
- Older content: anything titled "Commerce Hub" or showing the Sales Hub quote builder predates the June 2026 Revenue Hub relaunch; pre-2024 videos such as HubSpot Hacks' 2023 "How to Create a Quote in HubSpot" (https://www.youtube.com/watch?v=dNdO9vrp_mI) and HubSpot's 2023 payment links and invoices videos (https://www.youtube.com/watch?v=GfK_4v1oUtE, https://www.youtube.com/watch?v=J1MpTUOuGPk) show retired screens.

## Agent notes

- **Money actions are external and often irreversible:** sharing or publishing a quote, sending an invoice, charging a stored card, issuing a refund, cancelling or pausing a subscription, and creating payment links. An agent drafts; a named human approves with the amount, currency, recipient and due date shown.
- **Pre-flight checks:** processor connected and in the right country; deal currency correct; products exist in the library (no custom line items unless approved); approval rules that will apply; e-signature quota left this month.
- **Contracts and renewals:** automatic contract creation is a Super Admin setting that applies to all future quotes; do not toggle it without approval.
- **Editing products** may not change existing quotes or subscriptions; verify downstream records after any price change instead of assuming.
- **API details:** quotes need `hs_template_type` `CPQ_QUOTE`; draft invoices need required associations before they can move to Open. Read the record back after every write.
- **Rate limits:** batch invoice creation; respect 100 or 190 requests per 10 seconds per app.

## Sources

- HubSpot KB, Set up HubSpot payments: https://knowledge.hubspot.com/payment-processing/set-up-payments
- HubSpot KB, HubSpot payments FAQ: https://knowledge.hubspot.com/payment-processing/payments-frequently-asked-questions
- HubSpot KB, Prepare for underwriting (USD, CAD, GBP): https://knowledge.hubspot.com/payment-processing/hubspot-payments-how-to-prepare-for-underwriting
- HubSpot KB, Connect Stripe as a payment processor: https://knowledge.hubspot.com/payment-processing/connect-your-stripe-account-as-a-payment-processor-in-hubspot
- HubSpot KB, Create and send quotes: https://knowledge.hubspot.com/quotes/create-and-send-quotes
- HubSpot KB, Set up quote approvals: https://knowledge.hubspot.com/quotes/set-up-quote-approvals
- HubSpot KB, Manage quote approvals: https://knowledge.hubspot.com/quotes/manage-quote-approvals
- HubSpot KB, Quote approval use cases: https://knowledge.hubspot.com/quotes/quote-approval-use-cases-and-commonly-used-properties
- HubSpot KB, Overview of approvals: https://knowledge.hubspot.com/account-management/overview-of-approvals-in-hubspot
- HubSpot KB, Understand contracts (2026-04-14): https://knowledge.hubspot.com/contracts/understand-contracts-in-hubspot
- HubSpot KB, Set up contracts: https://knowledge.hubspot.com/contracts/set-up-contracts
- HubSpot developer docs, Quotes API: http://developers.hubspot.com/docs/api-reference/latest/crm/objects/quotes/guide
- HubSpot developer docs, Invoices API: http://developers.hubspot.com/docs/api-reference/latest/crm/objects/invoices/guide
- HubSpot Admin HUG, Commerce Hub Became Revenue Hub (2026-06-25): https://www.youtube.com/watch?v=REIbp2iH9wI
- HubSpot, Contract to Cash, UNBOUND 2026 (2026-11-02): https://www.youtube.com/watch?v=hd1ANqJ0z8I
- On The Fuze, How to Set Up Payments in HubSpot (2026-09-01): https://www.youtube.com/watch?v=bhxhsSovyzo
- On The Fuze, Quotes into Contracts (2026-09-15): https://www.youtube.com/watch?v=SpTNE9PMa3k
- On The Fuze, Invoicing Tutorial (2026-09-21): https://www.youtube.com/watch?v=IMi8GCDIhuE
- On The Fuze, Subscriptions and Payment Links (2026-09-28): https://www.youtube.com/watch?v=-9NZHoOKAt4
- HubSpot Hacks, Revenue Hub quotes (2026-10-07): https://www.youtube.com/watch?v=n2wm_nAcsuU
- Neighbourhood, Commerce Hub Deep Dive, Brisbane HUG (2026-02-18): https://www.youtube.com/watch?v=XTcRn7_7Neg
- The Gist, Commerce Hub Explained (2026-02-09): https://www.youtube.com/watch?v=vR99LdGonJU
- The Gist, What Happened to Custom Quote Templates? (2026-03-23): https://www.youtube.com/watch?v=HdFqno7wXS4
- HubSpot, What's New in Sales Hub, UNBOUND 2026: https://www.youtube.com/watch?v=hskg8VuRrBs
- HubSpot Mentors, Meeting Scheduler (payments on booking outside the US): https://www.youtube.com/watch?v=78SqDS0Zf94
