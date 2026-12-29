---
title: "Marketing contacts and compliance: billing, consent, unsubscribes, Spam Act, CAN-SPAM and TCPA"
area: marketing-automation-cms
topics:
  - marketing vs non-marketing contacts and billing
  - update dates, tier upgrades and maximum marketing contacts
  - data privacy settings, legal basis and consent banners
  - subscription types and unsubscribe handling
  - list sources and HubSpot acceptable use
  - Australian Spam Act 2003 basics
  - US CAN-SPAM and TCPA basics
  - SMS consent and HubSpot SMS limits
tiers:
  - "Marketing contact status and billing: Marketing Hub Starter, Professional, Enterprise (subscriptions that include marketing contacts)"
  - "Data privacy settings and consent banners: all accounts (Super Admin or Edit account defaults permission)"
  - "Workflow actions to set marketing status or SMS subscription status: Professional or Enterprise workflows"
  - "HubSpot SMS: add-on, US and Canada phone numbers only"
sources:
  - https://knowledge.hubspot.com/account/understand-marketing-contacts-billing
  - https://knowledge.hubspot.com/records/marketing-contacts
  - https://knowledge.hubspot.com/records/default-marketing-statuses-for-created-contacts
  - https://knowledge.hubspot.com/privacy-and-consent/how-do-i-turn-on-gdpr-functionality-in-my-hubspot-account
  - https://knowledge.hubspot.com/contacts/how-can-i-track-lawful-basis-of-processing-in-hubspot
  - https://knowledge.hubspot.com/privacy-and-consent/set-up-a-consent-banner-with-the-new-editor
  - https://knowledge.hubspot.com/privacy-and-consent/understand-consent-banner-types
  - https://knowledge.hubspot.com/forms/add-notice-and-consent-information-to-your-hubspot-form
  - https://knowledge.hubspot.com/marketing-email/set-up-email-subscription-types
  - https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email
  - https://knowledge.hubspot.com/marketing-email/manage-subscription-links-in-marketing-emails
  - https://knowledge.hubspot.com/marketing-email/why-is-my-email-suspended
  - https://knowledge.hubspot.com/sms/set-up-sms-messaging
  - https://knowledge.hubspot.com/sms/send-automated-sms-messages-using-workflows
  - http://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
  - https://policy.hubspot.com/trust-safety
  - https://www.acma.gov.au/avoid-sending-spam
  - https://www.acma.gov.au/sites/default/files/2024-05/Fact%20sheet%20-%20email%20and%20SMS%20unsubscribe%20rules.pdf
  - https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages
  - https://www.acma.gov.au/sites/default/files/2026-11/SpinTel%20Spam%20investigation%20report_Redacted.pdf
  - https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
  - https://www.fcc.gov/robocalls-rules-callers
  - https://media.ca11.uscourts.gov/opinions/pub/files/202410277.pdf
  - https://www.fcc.gov/edoc/412929
  - https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers
  - https://www.youtube.com/watch?v=fu3YQivFwdY
  - https://www.youtube.com/watch?v=XGjT8TJvrhM
updated: 2026-12-28
---

# Marketing contacts and compliance

This is operating guidance for HubSpot settings, not legal advice. Each client's compliance owner or lawyer should approve consent wording and list sources.

## What good looks like

1. **Only contacts you actually market to are marketing contacts.** Official: marketing contacts are the ones you engage through HubSpot marketing tools (marketing email, ads) and they count toward your contact tier and cost; non-marketing contacts are not billed (HubSpot KB: https://knowledge.hubspot.com/account/understand-marketing-contacts-billing, read 28 Dec 2026). Marketing status is required for marketing email, contact segment audiences in the ads tool and workflow marketing actions such as Send email and Add to or Remove from ads audiences (HubSpot KB: https://knowledge.hubspot.com/records/marketing-contacts). Consultant (Centric Squared): if HubSpot costs feel too high, marketing contacts are usually where the issue is (https://www.youtube.com/watch?v=XGjT8TJvrhM, description and opening). Why: CRM-only contacts such as vendors, lenders, installers and old leads cost money as marketing contacts and do nothing.
2. **Understand tier upgrades before any import or form change.** Official: if you exceed your tier "by even one marketing contact" you are upgraded to the next tier and billed for it until renewal, even if the count drops; HubSpot does not downgrade mid-term (same billing KB). Why: one careless import of 2,000 old GoHighLevel contacts as marketing can lock in a higher bill for a year.
3. **Set a maximum number of marketing contacts.** Official: Super Admins or users with Modify Billing permission can set a maximum in Account & Billing > Marketing Contacts; once reached, new contacts from imports and automated features are set as non-marketing, and admins, workflow owners and form owners get an email (same billing KB). Why: it is the only hard stop against surprise upgrades.
4. **Plan non-marketing changes around the update date.** Official: setting a contact to non-marketing takes effect on the next update date; until then "Marketing contact until next update" shows Yes. Monthly subscriptions update on the renewal day each month; yearly subscriptions update on the first of each month (same billing KB). Why: a cleanup run the day after the update date saves nothing for almost a month.
5. **Check which tools create marketing contacts by default.** Official: some tools automatically set new contacts as marketing; adjust the defaults per tool and restrict which users can set contacts as marketing (HubSpot KB: https://knowledge.hubspot.com/records/default-marketing-statuses-for-created-contacts, linked from the billing KB). Consultant (On The Fuze): marketing contacts explained as part of its Marketing Hub masterclass (https://www.youtube.com/watch?v=fu3YQivFwdY). Why: forms, ads lead sync and integrations can quietly add marketing contacts.
6. **Turn on data privacy settings when you serve people covered by GDPR or similar laws.** Official: Settings > Privacy & Consent > Data privacy settings toggle; then use "Recommended next steps to stay compliant" to limit marketing emails to contacts with consent to communicate (HubSpot KB: https://knowledge.hubspot.com/privacy-and-consent/how-do-i-turn-on-gdpr-functionality-in-my-hubspot-account). Once on, data privacy options on new forms become mandatory, and form consent sets "Legal basis for processing contact's data" to freely given consent (HubSpot KB: https://knowledge.hubspot.com/forms/add-notice-and-consent-information-to-your-hubspot-form). Why: HubSpot then records the legal basis per contact, which is your evidence.
7. **Use a cookie consent banner that matches your audience.** Official: banner types are Notification, Opt-in (optionally by category) and Opt-out; set up under Settings > Privacy & Consent > Cookies tab; older accounts were migrated to the v2 banner editor from 11 May 2026 (HubSpot KB: https://knowledge.hubspot.com/privacy-and-consent/understand-consent-banner-types and https://knowledge.hubspot.com/privacy-and-consent/set-up-a-consent-banner-with-the-new-editor). Why: an opt-in banner stops HubSpot cookies until consent, which affects analytics and attribution, so choose deliberately.
8. **Never use bought, rented or appended lists.** Official: HubSpot's Trust and Safety rules forbid sending to purchased, rented, borrowed or appended lists, and accounts are suspended at 5 percent hard bounces, 0.1 percent spam reports or 3 percent unsubscribes (https://policy.hubspot.com/trust-safety; HubSpot KB: https://knowledge.hubspot.com/marketing-email/why-is-my-email-suspended). Why: for a funding business, aged MCA lead lists are the most common way to lose sending ability.
9. **Make unsubscribing easy and immediate.** Official HubSpot: every marketing email needs at least one subscription management link; footers can offer unsubscribe, manage preferences or both, scoped to one subscription type or all emails (HubSpot KB: https://knowledge.hubspot.com/marketing-email/manage-subscription-links-in-marketing-emails). HubSpot applies unsubscribes automatically. Legal: Australia requires unsubscribes actioned within 5 working days, free, working for at least 30 days after sending, and without login or extra personal information (ACMA fact sheet: https://www.acma.gov.au/sites/default/files/2024-05/Fact%20sheet%20-%20email%20and%20SMS%20unsubscribe%20rules.pdf). The US requires opt-outs honored within 10 business days and an opt-out that works for at least 30 days (FTC: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business). Why: HubSpot's automatic handling covers HubSpot sends, but not other tools. Sync opt-outs to any other sender (GoHighLevel during migration, SMS tools, one-to-one email).
10. **Treat SMS consent separately from email consent.** Official: form notice and consent elements collect consent for marketing email only, not SMS (HubSpot KB: https://knowledge.hubspot.com/forms/add-notice-and-consent-information-to-your-hubspot-form). For HubSpot SMS, a separate, optional, unchecked SMS consent checkbox is required on forms, and workflows can set the SMS subscription status with a legal basis (HubSpot KB: https://knowledge.hubspot.com/sms/set-up-sms-messaging and https://knowledge.hubspot.com/sms/send-automated-sms-messages-using-workflows). HubSpot SMS supports US and Canada numbers only (HubSpot KB: http://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging). Why: SMS rules are stricter (TCPA in the US, Spam Act in Australia), and HubSpot cannot send native SMS in Australia.

## Law basics as they relate to HubSpot settings

### Australia: Spam Act 2003

- **Consent:** express (the person knowingly agreed) or inferred (they gave you their address and would reasonably expect marketing, for example an existing customer); keep a record of who gave express consent, when and how (business.gov.au, Jul 2026: https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages; ACMA: https://www.acma.gov.au/avoid-sending-spam). ACMA describes inferred consent as arising from the conduct and business relationship, not from an explicit request, and says withdrawal of consent takes effect 5 business days after an unsubscribe request (ACMA SpinTel investigation report, 2026: https://www.acma.gov.au/sites/default/files/2026-11/SpinTel%20Spam%20investigation%20report_Redacted.pdf).
- **Former customers are the trap (enforcement, Nov 2026).** ACMA found that SpinTel sent more than 32,000 marketing emails to former customers between July and September 2025 urging them to come back, without consent; the investigation report counts at least 32,389 sent without inferred consent and 5 sent more than 5 business days after an unsubscribe. SpinTel paid a $653,400 penalty and gave an enforceable undertaking (ACMA, 4 Nov 2026: https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers; report linked above). Lesson for reactivation campaigns: do not assume every past customer still carries inferred consent for win-back offers. Record the consent basis per contact, leave contacts with no clear basis out of the series, and treat any email that promotes an upgrade, battery or service as commercial, since one promotional part makes the message commercial (ACMA fact sheet below).
- **Identify the sender** and include accurate contact details in every commercial message (ACMA).
- **Unsubscribe:** clear, free, actioned within 5 working days, works for 30 days (ACMA fact sheet above).
- **HubSpot settings:** subscription types ("Newsletter", "Customer updates", "Offers"); for past customers with inferred consent, record it in a property such as `Consent basis = Inferred (customer since YYYY)` and a note of the source; footer includes the business name and address; use the "Customer updates" type for reactivation; SMS through a marketplace integration with its own consent capture, since HubSpot SMS is US and Canada only.

### United States: CAN-SPAM (email)

- Accurate header information and non-deceptive subject lines; identify the message as an ad (unless the recipient gave prior affirmative consent); include a valid physical postal address; clear opt-out; honor opt-outs within 10 business days; each violating email can cost up to $53,088 (FTC: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business).
- **HubSpot settings:** company address in the email footer settings; a real from name and reply-to; subscription types per content type; never disguise marketing email as one-to-one email.

### United States: TCPA (calls and texts)

- FCC rules require prior express written consent for autodialed or prerecorded telemarketing calls and consent for autodialed calls or texts to wireless numbers (FCC: https://www.fcc.gov/robocalls-rules-callers).
- The FCC's 2023 "one-to-one" consent rule (one seller per consent) was vacated by the Eleventh Circuit on 24 Jan 2025 (Insurance Marketing Coalition v. FCC: https://media.ca11.uscourts.gov/opinions/pub/files/202410277.pdf) and removed by the FCC in a 14 Jul 2025 order (DA-25-621) after the court's mandate took effect on 30 Apr 2025 (FCC: https://www.fcc.gov/edoc/412929). Trade summaries report further FCC changes to consent revocation rules effective 25 Nov 2026; we did not verify these against the FCC order, so counsel should confirm current revocation handling.
- **HubSpot settings:** a separate SMS consent checkbox with seller-specific wording on your forms; store consent text, date and source URL on the contact; if using HubSpot SMS (US numbers), register the numbers and use SMS subscription types; when migrating from GoHighLevel, import SMS opt-in and opt-out status, never assume consent from an email opt-in.

## Use cases

- **Solar installer, ~500 newsletter contacts:** set customers and opted-in subscribers as marketing; set suppliers, installers and duplicate records as non-marketing before the next update date; keep "Customer updates" for inferred-consent customers and "Newsletter" for express opt-ins; reactivation only to "Customer updates" subscribers.
- **Funding business, GHL migration:** import only contacts with documented opt-in as marketing; everything else imports as non-marketing and can still be worked by sales one-to-one within law; set a maximum marketing contacts number before the first import; carry over unsubscribes and SMS opt-outs as a suppression import first, so no one who opted out gets re-mailed.
- **Lead aggregators (funding and loans):** leads bought from aggregators are not usable for HubSpot marketing email under HubSpot's rules. Work them through sales calls with TCPA-compliant consent and invite them to opt in on the business's own form; only then mark them marketing.

## How to do it in HubSpot

- **Review billing and set a maximum:** account name (top right) > **Account & Billing** > **Marketing Contacts**: current count, next update date, set maximum, view tier pricing; or create the default **Marketing Contacts** dashboard in Reporting > Dashboards (HubSpot KB billing).
- **Set marketing status:** select contacts in the contacts index and set as marketing or non-marketing; in workflows use the set marketing contact status action (Pro+); on import choose the marketing status for the file.
- **Data privacy:** Settings > **Privacy & Consent** > Data privacy settings toggle; add notice and consent elements to forms.
- **Cookie banner:** Settings > **Privacy & Consent** > **Cookies** tab > domain > create or edit banner.
- **Subscription types and footer:** Settings > **Marketing > Email** (subscription types and preferences pages); email footer settings for company address.
- **SMS (US/Canada only):** register numbers per the SMS KB; add an SMS consent checkbox on forms; workflow "set SMS subscription status" with legal basis.
- **API route:** the Communication Preferences (subscriptions) API reads and updates subscription status per contact; marketing contact status can be set through CRM contact updates where the API supports it, but check the current API reference before bulk changes because they affect billing. Imports through the API follow the same marketing status choice.

## Pitfalls

- Importing a GoHighLevel export with "marketing" as default, triggering an automatic tier upgrade.
- Cleaning up non-marketing contacts the day after the update date.
- Using one "Marketing information" subscription type for everything, so every unsubscribe is total.
- Treating an email opt-in as SMS consent.
- Re-importing previously unsubscribed people as new contacts (their subscription status must be imported too).
- Assuming HubSpot's data privacy settings make a client compliant without the client's legal review.
- Following 2023-2024 TCPA articles that describe the one-to-one rule as in force.

## Agent notes

- **Billing actions:** never set contacts as marketing in bulk, change the maximum, or import with marketing status without showing the operator the count and the tier impact first. A single extra contact over the tier can upgrade billing until renewal.
- **Irreversible or legal actions:** unsubscribing contacts, changing subscription types, turning data privacy settings on or off, and deleting contacts (GDPR deletion is permanent) need explicit approval.
- **Before any send:** confirm subscription type, consent basis for the segment, and that the segment excludes non-marketing contacts on purpose.
- **Evidence:** store consent source, timestamp and wording on the contact (properties or notes) when importing from another system.
- **Australia:** do not plan native HubSpot SMS for Australian accounts; if SMS is needed, recommend a marketplace SMS integration and confirm it records Spam Act consent and handles STOP replies.
- **Read-only first:** for audits, read marketing status counts via reports or the API, export lists, and present recommendations before changing anything.

## Sources

- HubSpot KB: Marketing contacts billing (read 28 Dec 2026), https://knowledge.hubspot.com/account/understand-marketing-contacts-billing
- HubSpot KB: Understand marketing contacts, https://knowledge.hubspot.com/records/marketing-contacts
- HubSpot KB: Default marketing statuses for created contacts, https://knowledge.hubspot.com/records/default-marketing-statuses-for-created-contacts
- HubSpot KB: Data privacy settings, https://knowledge.hubspot.com/privacy-and-consent/how-do-i-turn-on-gdpr-functionality-in-my-hubspot-account
- HubSpot KB: Legal basis of processing, https://knowledge.hubspot.com/contacts/how-can-i-track-lawful-basis-of-processing-in-hubspot
- HubSpot KB: Consent banners (v2 editor), https://knowledge.hubspot.com/privacy-and-consent/set-up-a-consent-banner-with-the-new-editor
- HubSpot KB: Consent banner types, https://knowledge.hubspot.com/privacy-and-consent/understand-consent-banner-types
- HubSpot KB: Data privacy and consent on forms, https://knowledge.hubspot.com/forms/add-notice-and-consent-information-to-your-hubspot-form
- HubSpot KB: Subscription types, https://knowledge.hubspot.com/marketing-email/set-up-email-subscription-types
- HubSpot KB: Opt-in consent for email, https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email
- HubSpot KB: Subscription links, https://knowledge.hubspot.com/marketing-email/manage-subscription-links-in-marketing-emails
- HubSpot KB: Email sending suspensions, https://knowledge.hubspot.com/marketing-email/why-is-my-email-suspended
- HubSpot KB: Set up SMS messaging, https://knowledge.hubspot.com/sms/set-up-sms-messaging
- HubSpot KB: SMS in workflows, https://knowledge.hubspot.com/sms/send-automated-sms-messages-using-workflows
- HubSpot KB: Register phone numbers for SMS (US and Canada), http://knowledge.hubspot.com/sms/register-phone-numbers-for-sms-messaging
- HubSpot Trust and Safety, https://policy.hubspot.com/trust-safety
- ACMA: Avoid sending spam, https://www.acma.gov.au/avoid-sending-spam
- ACMA: Email and SMS unsubscribe rules fact sheet, https://www.acma.gov.au/sites/default/files/2024-05/Fact%20sheet%20-%20email%20and%20SMS%20unsubscribe%20rules.pdf
- business.gov.au: Promoting your business by email or text (Jul 2026), https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages
- ACMA: SpinTel spam investigation report (2026), https://www.acma.gov.au/sites/default/files/2026-11/SpinTel%20Spam%20investigation%20report_Redacted.pdf
- ACMA: SpinTel pays $653K penalty for spamming former customers (4 Nov 2026), https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers
- FTC: CAN-SPAM compliance guide, https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- FCC: Robocall rules for callers, https://www.fcc.gov/robocalls-rules-callers
- Eleventh Circuit: Insurance Marketing Coalition v. FCC (24 Jan 2025), https://media.ca11.uscourts.gov/opinions/pub/files/202410277.pdf
- FCC: One-to-one consent rule removed (order DA-25-621, 14 Jul 2025), https://www.fcc.gov/edoc/412929
- Video: On The Fuze, HubSpot Marketing Contacts Explained (Jun 2025), https://www.youtube.com/watch?v=fu3YQivFwdY
- Video: Centric Squared, HubSpot marketing contacts and billing, https://www.youtube.com/watch?v=XGjT8TJvrhM
