---
title: "Marketing email: editor, personalization, testing, send time and deliverability"
area: marketing-automation-cms
topics:
  - email editor, templates and saved sections
  - personalization tokens and smart content
  - A/B tests
  - send time and time zones
  - nurture agent (AI personalization)
  - "deliverability: sending domain, SPF, DKIM, DMARC"
  - graymail suppression and sunset
  - subscription types, unsubscribe links, double opt-in
  - suspension thresholds
tiers:
  - "Marketing email tool: all tiers (Free includes HubSpot branding and lower send limits)"
  - "Connect an email sending domain: any Starter subscription or higher"
  - "Automated emails in workflows, A/B tests, advanced double opt-in: Marketing Hub Professional or Enterprise"
  - "Smart content in marketing email: Marketing Hub Professional or Enterprise"
  - "Configurable unsubscribe links (one subscription type only): Marketing Hub Professional or Enterprise (Nov 2026 update)"
  - "New email editor look: Marketing Hub Free through Enterprise (Nov 2026 update)"
  - "Send time optimization for individual contacts: check the KB and account; our research notes it as Enterprise"
sources:
  - https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers
  - https://knowledge.hubspot.com/marketing-email/create-and-send-marketing-emails
  - https://knowledge.hubspot.com/marketing-email/manage-email-authentication-in-hubspot
  - https://knowledge.hubspot.com/marketing-email/overview-of-email-authentication
  - https://knowledge.hubspot.com/marketing-email/understand-email-sending-in-hubspot
  - https://knowledge.hubspot.com/marketing-email/email-deliverability-best-practices
  - https://knowledge.hubspot.com/marketing-email/analyze-marketing-email-recipients
  - https://knowledge.hubspot.com/marketing-email/why-is-my-email-suspended
  - https://knowledge.hubspot.com/marketing-email/set-up-double-opt-in-for-emails
  - https://knowledge.hubspot.com/marketing-email/manage-subscription-links-in-marketing-emails
  - https://knowledge.hubspot.com/marketing-email/set-up-email-subscription-types
  - https://knowledge.hubspot.com/marketing-email/optimize-marketing-email-send-time-for-individual-contacts
  - https://knowledge.hubspot.com/connected-email/understand-hubspot-sales-email-open-and-click-tracking
  - https://knowledge.hubspot.com/website-and-landing-pages/create-and-manage-smart-content-rules
  - https://knowledge.hubspot.com/workflows/automate-ab-emails-with-workflows
  - https://knowledge.hubspot.com/marketing-email/what-is-the-difference-between-a-hard-bounce-and-a-soft-bounce
  - https://blog.hubspot.com/customers/create-sunset-policy-improve-email-engagement-metrics
  - https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292
  - https://policy.hubspot.com/trust-safety
  - https://senders.yahooinc.com/best-practices
  - https://www.youtube.com/watch?v=1puVrT7jqwQ
  - https://www.youtube.com/watch?v=JpEbNr4wiQs
  - https://www.youtube.com/watch?v=GRVmC56BAhY
  - https://www.youtube.com/watch?v=qp78o4bZn8w
  - https://www.youtube.com/watch?v=TT3BAy5LtQY
  - https://www.youtube.com/watch?v=4IEH21UN0lA
updated: 2026-12-28
---

# Marketing email

## What good looks like

1. **Authenticate a dedicated sending domain before the first real send.** Official: connecting the sending domain sets up DKIM (two CNAME records), SPF (one TXT include merged into any existing SPF record) and DMARC (one TXT record); status shows Not authenticated, Partially authenticated or Authenticated (HubSpot KB: https://knowledge.hubspot.com/marketing-email/manage-email-authentication-in-hubspot). HubSpot recommends a unique subdomain separate from the one that hosts pages and blog; you cannot use a domain that already hosts HubSpot content; it needs a Starter subscription (HubSpot KB: https://knowledge.hubspot.com/marketing-email/understand-email-sending-in-hubspot). Why: Google and Yahoo require SPF, DKIM and DMARC for bulk senders, and HubSpot warns that mail failing these can bounce (HubSpot KB: https://knowledge.hubspot.com/marketing-email/overview-of-email-authentication, dated Dec 2023; Yahoo Sender Hub: https://senders.yahooinc.com/best-practices).
2. **Only email people who asked to hear from you.** Official: HubSpot forbids purchased, rented, borrowed or appended lists (HubSpot Trust and Safety: https://policy.hubspot.com/trust-safety). Accounts can be suspended at a hard bounce rate of 5 percent, a spam report rate of 0.1 percent (one per 1,000 emails) or an unsubscribe rate of 3 percent, or when spam traps suggest fraud (HubSpot KB: https://knowledge.hubspot.com/marketing-email/why-is-my-email-suspended). Why: one bad list can stop all sending for the client.
3. **Keep "Don't send to unengaged contacts" on and run a sunset policy.** Official: on by default; contacts count as unengaged after the last 11 emails with no engagement if they never engaged, or the last 16 if they engaged before, based on the "Sends since last engagement" property (HubSpot KB: https://knowledge.hubspot.com/marketing-email/analyze-marketing-email-recipients). HubSpot's customer blog suggests a sunset list built on that property and on last open date, not on website visits (https://blog.hubspot.com/customers/create-sunset-policy-improve-email-engagement-metrics). Why: mailbox providers judge you on how many recipients ignore you. Sunset recipe: `workflow-recipes.md` recipe 14.
4. **Use subscription types that match real promises, with plain descriptions.** Consultant (CJ Mau, The Gist): create subscription types in Settings > Email; every marketing email must be assigned one, and the preferences page lists them when someone clicks Manage preferences (https://www.youtube.com/watch?v=GRVmC56BAhY at 0:46 to 1:04). Consultant (Jasper, HubSpot Excellence): state clearly what each type is and add a short description so people know what to expect (https://www.youtube.com/watch?v=1puVrT7jqwQ at 3:14 to 3:32). Official (Nov 2026): configurable unsubscribe links can unsubscribe a contact from only that email's subscription type, Marketing Hub Pro+ (HubSpot Community product updates: https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292); the footer module offers Unsubscribe, Manage preferences or Both, and "From one subscription type only" or "From all emails" (HubSpot KB: https://knowledge.hubspot.com/marketing-email/manage-subscription-links-in-marketing-emails). Why: people who can drop only the promos stay reachable for the newsletter.
5. **Set personalization defaults before using tokens.** Consultant (HubSpot Excellence at 2:31): set contact property defaults in email settings so a missing first name does not render as a gap. Official: smart content in marketing email needs Marketing Hub Pro+ (HubSpot KB: https://knowledge.hubspot.com/website-and-landing-pages/create-and-manage-smart-content-rules). Why: "Hi ," looks like spam and breaks trust.
6. **Build for reuse and scanning.** Consultant (The Gist): drag sections into the editor and save your own sections for reuse (https://www.youtube.com/watch?v=JpEbNr4wiQs at 2:36 and 3:42); set from name, from address, subject line and preview text deliberately (7:32). One main call to action per email, with the button high in the email. Why: consistent templates make each send faster and reduce errors.
7. **Test one variable at a time, and judge on clicks.** Official: A/B tests that pick a winner on opens or clicks may fall back to the default version when open and click tracking is off (HubSpot KB: https://knowledge.hubspot.com/connected-email/understand-hubspot-sales-email-open-and-click-tracking). For automated emails you can also test with a random-split branch in a workflow (HubSpot KB: https://knowledge.hubspot.com/workflows/automate-ab-emails-with-workflows, dated 2021, legacy UI). Why: opens are inflated by privacy features; clicks are closer to intent.
8. **Send when people read.** Official: send time optimization picks a time per contact within a range; contacts without enough engagement data get the email at the start of the range (HubSpot KB: https://knowledge.hubspot.com/marketing-email/optimize-marketing-email-send-time-for-individual-contacts and the tracking KB). Why: a 500-contact list in one Australian state does better with a fixed local send time than with defaults set to US time.
9. **Treat AI-personalized emails as a test, not a switch.** HubSpot (UNBOUND 2026, interviewed by HubSpot Excellence): the nurture agent rewrites automated emails per contact using the available CRM data, the email's intent and target CTA; you preview real agent runs with its reasoning, set what percentage of contacts get the rewritten version, and compare performance against the original; loan applications and customer win-back were named as top use cases (https://www.youtube.com/watch?v=qp78o4bZn8w at 0:07 to 1:37). Why: the built-in holdout shows whether the agent earns its cost.
10. **Remove hard bounces and watch every send's health.** Official: HubSpot excludes hard-bounced contacts from future emails; soft bounces stay eligible (HubSpot KB: https://knowledge.hubspot.com/marketing-email/what-is-the-difference-between-a-hard-bounce-and-a-soft-bounce). Consultant (Neighbourhood Co.): build a list of hard bounces and take them out of the CRM so they stop hurting deliverability (https://www.youtube.com/watch?v=4IEH21UN0lA at 1:35 to 2:48). Vendor view (ZeroBounce at UNBOUND 2026): about 28 percent of email lists decay each year, so validate old lists before reuse (https://www.youtube.com/watch?v=TT3BAy5LtQY at 10:26). Why: bounces count toward the 5 percent suspension threshold.

## Use cases

### Solar installer: monthly newsletter to about 500 contacts

- **Setup:** "Newsletter" and "Customer updates" subscription types with one-line descriptions; newsletter form that asks for the Newsletter type (recipe 13 in `workflow-recipes.md`); sending domain such as `mail.example.com` authenticated; personalization default for first name ("there").
- **Recipients:** active segment "Subscribed to Newsletter"; Don't send to: open complaints or disputes segment, staff, competitors. Leave "Don't send to unengaged contacts" on.
- **Content pattern (one email per month):** one local install story, one seasonal tip (heat, storms, inverter care), one offer (battery check or upgrade, only with claims the client has confirmed), referral ask. One primary button.
- **Timing:** fixed local time on a weekday in the client's state time zone, reviewed after three sends.
- **Measure:** click rate, unsubscribes per type, spam reports; check that no send goes above 0.1 percent spam reports.
- **Compliance:** the Australian Spam Act requires consent, sender identification and a working unsubscribe (see `marketing-contacts-and-compliance.md`).

### Solar installer: reactivation emails

- Three-email series for past customers 24+ months after install, under the "Customer updates" type (recipe 12). Send only to contacts with a recorded consent basis: ACMA fined SpinTel $653,400 in Nov 2026 for win-back emails to former customers without consent (see `marketing-contacts-and-compliance.md`). Consider the nurture agent's per-contact rewrite on a share of contacts if it is available in the account, since HubSpot names win-back as a top use case (qp78o4bZn8w at 1:28).

### Funding business: nurture emails

- Four educational emails by funding type (recipe 6), under a "Funding education" subscription type, sent only to leads who opted in on the client's own forms.
- Claims: no "guaranteed approval" or rate promises; have the client's compliance owner approve each email. The nurture agent names loan applications as a top use case (qp78o4bZn8w at 1:24), but its rewrites must follow the same approved claims, so test on a small percentage first.

## How to do it in HubSpot

**Sending domain:** Settings (gear icon) > **Content > Domains & URLs** > **Email Sending** tab > **Connect sending domain**; enter a sending address, verify the domain, sign in with the DNS provider or set up manually; add the two DKIM CNAMEs, merge HubSpot's SPF include before `-all` in the single SPF record, add DMARC with at least version and policy tags; wait 20 minutes or more and check status (HubSpot KB: https://knowledge.hubspot.com/marketing-email/manage-email-authentication-in-hubspot). A subdomain counts as authenticated if the root domain has DMARC (same KB).

**Email settings:** Settings > **Marketing > Email**: subscription types and preferences pages, **Double opt-in** tab (basic in Free and Marketing Hub Starter for all forms; advanced per form or page with a custom confirmation email in Marketing Hub Pro+) (HubSpot KB: https://knowledge.hubspot.com/marketing-email/set-up-double-opt-in-for-emails), personalization defaults and tracking (HubSpot Excellence at 2:31 to 3:32).

**Create and send:** click **More** if shown, then **Marketing > Email** > **Create email**, choose regular or automated, pick a template, edit with drag-and-drop sections, then in send settings choose the subscription type, **Send to** and **Don't send to** segments, keep **Don't send to unengaged contacts** checked, and click **Review and send** to send or schedule (HubSpot KB: https://knowledge.hubspot.com/marketing-email/create-and-send-marketing-emails). HubSpot recommends a new segment that filters for membership in other segments rather than stacking many segments (same KB). The new editor look (Nov 2026) has floating editing tools and a persistent action bar, so older screenshots may not match.

**Automated emails:** create the email as automated, then add it to a workflow "Send marketing email" action (Marketing Hub Pro+). See `workflows-design.md`.

**API and MCP route:**
- Remote HubSpot MCP server: draft, schedule and publish marketing emails (verified capability). Agents should create drafts only and leave scheduling or sending to a human-approved step.
- REST: Marketing Emails API (legacy `/marketing/v3/emails` paths become unsupported in Sept 2027; use the date-versioned path from the current API reference for new builds). Sends to a segment happen through the UI or a scheduled publish; transactional and single-send APIs are separate products.

## Pitfalls

- Sending from a domain that is not authenticated, or creating a second SPF record instead of merging (two SPF records break SPF).
- Using the root domain that hosts the website as the sending domain (HubSpot rejects it if it already hosts content).
- Importing old or bought lists and sending to them right away.
- Turning off "Don't send to unengaged contacts" to "reach more people".
- A/B tests on 500 contacts with five variables; no winner is meaningful.
- Using the 2021 workflow A/B KB steps or pre-2024 editor screenshots as exact UI instructions.
- Relying on open rate alone (privacy features inflate it; tracking may be off).
- Leaving the footer with only "Unsubscribe from all" when the client has several types.

## Agent notes

- **Sending is irreversible and externally visible.** Never send or schedule without explicit approval of content, sender, subscription type, recipients and time. Always send a test to an internal address first and show a screenshot of the preview.
- **Check the recipient count after exclusions** and compare with the segment size; big gaps usually mean unengaged, unsubscribed, bounced or non-marketing contacts.
- **Check the sending domain status** before any campaign; report Partially authenticated as a blocker for a bulk send.
- **Check account health** in email health or analytics before large sends; if any recent send is near 0.1 percent spam reports or 5 percent bounces, stop and tell the operator.
- **Do not change subscription types or footer unsubscribe behavior** without approval; these change legal opt-out handling.
- **Non-marketing contacts do not receive marketing email.** If a segment contains them, either the send will be smaller than expected or someone must set them as marketing, which can raise the bill (see `marketing-contacts-and-compliance.md`).
- **Time zone:** confirm the account time zone and the audience's state before scheduling.

## Sources

- HubSpot KB: Create and send marketing emails, https://knowledge.hubspot.com/marketing-email/create-and-send-marketing-emails
- HubSpot KB: Manage email authentication, https://knowledge.hubspot.com/marketing-email/manage-email-authentication-in-hubspot
- HubSpot KB: Overview of email authentication (Dec 2023), https://knowledge.hubspot.com/marketing-email/overview-of-email-authentication
- HubSpot KB: Understand email sending in HubSpot, https://knowledge.hubspot.com/marketing-email/understand-email-sending-in-hubspot
- HubSpot KB: Improve email deliverability, https://knowledge.hubspot.com/marketing-email/email-deliverability-best-practices
- HubSpot KB: Analyze marketing email recipients (graymail), https://knowledge.hubspot.com/marketing-email/analyze-marketing-email-recipients
- HubSpot KB: Resolve email sending suspensions, https://knowledge.hubspot.com/marketing-email/why-is-my-email-suspended
- HubSpot KB: Double opt-in, https://knowledge.hubspot.com/marketing-email/set-up-double-opt-in-for-emails
- HubSpot KB: Subscription links in marketing emails, https://knowledge.hubspot.com/marketing-email/manage-subscription-links-in-marketing-emails
- HubSpot KB: Subscription types, https://knowledge.hubspot.com/marketing-email/set-up-email-subscription-types
- HubSpot KB: Send time optimization, https://knowledge.hubspot.com/marketing-email/optimize-marketing-email-send-time-for-individual-contacts
- HubSpot KB: Open and click tracking, https://knowledge.hubspot.com/connected-email/understand-hubspot-sales-email-open-and-click-tracking
- HubSpot KB: Smart content rules, https://knowledge.hubspot.com/website-and-landing-pages/create-and-manage-smart-content-rules
- HubSpot KB: A/B emails with workflows (2021), https://knowledge.hubspot.com/workflows/automate-ab-emails-with-workflows
- HubSpot KB: Bounce types, https://knowledge.hubspot.com/marketing-email/what-is-the-difference-between-a-hard-bounce-and-a-soft-bounce
- HubSpot customer blog: Sunset policy, https://blog.hubspot.com/customers/create-sunset-policy-improve-email-engagement-metrics
- HubSpot Community: Product updates for November 2026, https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292
- HubSpot Trust and Safety, https://policy.hubspot.com/trust-safety
- Yahoo Sender Hub: Sender best practices, https://senders.yahooinc.com/best-practices
- Video: HubSpot Excellence, HubSpot Email Marketing Tutorial 2026, https://www.youtube.com/watch?v=1puVrT7jqwQ
- Video: The Gist, Optimize Your Marketing Emails in HubSpot, https://www.youtube.com/watch?v=JpEbNr4wiQs
- Video: The Gist, Newsletter Subscription System (Mar 2025), https://www.youtube.com/watch?v=GRVmC56BAhY
- Video: HubSpot Excellence, HubSpot's New Nurture Agent, UNBOUND 2026, https://www.youtube.com/watch?v=qp78o4bZn8w
- Video: HubSpot Live, Email List Decay, UNBOUND 2026 (ZeroBounce, vendor), https://www.youtube.com/watch?v=TT3BAy5LtQY
- Video: Neighbourhood Co., Improve email deliverability, https://www.youtube.com/watch?v=4IEH21UN0lA
