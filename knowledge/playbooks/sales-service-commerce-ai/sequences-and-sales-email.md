---
title: "Sequences and sales email"
area: sales-service-commerce-ai
topics:
  - sequences vs workflows
  - step design (email, call, task, LinkedIn steps)
  - enrollment rules and unenrollment
  - templates, tokens, placeholders, snippets, documents
  - tracking and A/B tests
  - sending limits
  - consent and spam law
tiers:
  - "Sequences: assigned Sales or Service seat on Sales Hub or Service Hub Professional or Enterprise (HubSpot KB and pricing page)"
  - "Daily sequence send limit per user: 500 on Professional, 1,000 on Enterprise, rolling 24 hours (HubSpot KB)"
  - "5,000 sequences per account; enrolling from workflows needs Enterprise (HubSpot pricing page)"
  - "Sequences API: user must hold a Sales Hub or Service Hub Professional or Enterprise seat; user-level app access only"
sources:
  - https://knowledge.hubspot.com/sequences/enroll-contacts-in-a-sequence
  - https://knowledge.hubspot.com/sequences/create-and-edit-sequences
  - https://knowledge.hubspot.com/connected-email/sales-email-send-limits
  - https://knowledge.hubspot.com/sequences/review-and-manage-your-scheduled-sequence-emails
  - https://www.hubspot.com/pricing/sales
  - https://developers.hubspot.com/docs/api-reference/latest/automation/sequences/guide
  - https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email
  - https://www.acma.gov.au/avoid-sending-spam
  - https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
  - https://www.youtube.com/watch?v=-HFAvWMJGUQ
  - https://www.youtube.com/watch?v=oUbr1a3uFqg
  - https://www.youtube.com/watch?v=ZQve-XEs3VE
  - https://www.youtube.com/watch?v=2KRhZyP--TY
  - https://www.youtube.com/watch?v=tviPV3qgHYo
  - https://www.youtube.com/watch?v=fR6mqnUc-Uc
updated: 2026-12-28
---

# Sequences and sales email

Labels: **[Official]** = HubSpot KB, developer docs, pricing or HubSpot-run sessions. **[Consultant]** = partner or creator opinion. Nothing here is legal advice.

## What good looks like

1. **Sequences for rep-owned one-to-one follow-up, workflows for opted-in marketing and customer communication.** [Consultant] Sequences send personal emails from the rep's connected Gmail or Outlook and stop on reply or meeting booked; workflow emails are marketing emails with a footer address, unsubscribe link and HTML, so sales follow-up sent by workflow looks like a newsletter (Hubjoy, https://www.youtube.com/watch?v=-HFAvWMJGUQ at 00:00 to 02:00; The Gist, https://www.youtube.com/watch?v=ZQve-XEs3VE at 03:00 and 04:30). Why: reply rates depend on the email looking and behaving like a person wrote it.

2. **Send from the right inbox.** [Official] Manual enrollment uses the enrolling user's own connected inbox; to send on behalf of another user, enroll through a workflow (HubSpot KB: https://knowledge.hubspot.com/sequences/enroll-contacts-in-a-sequence). [Consultant] Shared team inboxes cannot send sequences (Hubjoy, same video at 01:00). Why: replies must land with the person who owns the relationship.

3. **Design for a reply, not for volume.** [Consultant] Mix automated emails, manual email tasks, call tasks, general tasks and LinkedIn Sales Navigator tasks; reply in thread for follow-ups; run on business days inside a send window (HubSpot Hacks, https://www.youtube.com/watch?v=oUbr1a3uFqg at 02:00 and 12:30). Hubjoy cites up to 10 email templates per sequence and delays up to 90 business days (creator's figures, late 2026, same Hubjoy video at 04:00). Why: short, multi-channel sequences beat long email-only ones.

4. **Make task steps gate the sequence when order matters.** [Consultant] Call tasks pause the sequence until completed by default (HubSpot Hacks, same video at 11:00). Turn on "pause sequence until task is completed" and send sequence tasks to a task queue; manual email tasks only pre-fill the template when worked from a queue (Hubjoy, same video at 03:30). Why: the next email should not go out before the rep made the call it refers to.

5. **Keep templates safe to send.** [Consultant] Name templates by sequence and step number, give every token a fallback, use placeholders that block sending until the rep personalizes them, and use the sender's meeting link token rather than one rep's link in shared templates (HubSpot Hacks, same video at 03:30 and 09:00). Why: a broken token or the wrong booking link is visible to the prospect and cannot be unsent.

6. **Set unenrollment deliberately.** [Consultant] Only replies and meetings booked through the link unenroll automatically; a meeting booked on a call needs a manual unenroll (HubSpot Hacks, same video at 10:30 and 20:30). Turn on unenrolling everyone at the same company when one contact replies or books (Hubjoy, same video at 04:00). [Official] The API exposes the same choice as `sellingStrategy` `LEAD_BASED` or `ACCOUNT_BASED` (HubSpot developer docs: https://developers.hubspot.com/docs/api-reference/latest/automation/sequences/guide).

7. **Respect the limits, they are hard.** [Official] Professional seats can send up to 500 sequence emails per day and Enterprise seats up to 1,000, over a rolling 24 hours, including scheduled emails from earlier and paused enrollments (HubSpot KB: https://knowledge.hubspot.com/connected-email/sales-email-send-limits). If a user is over the limit, the contact is not enrolled, and HubSpot cannot raise the limit; bulk enrollment sends at most three emails per minute (HubSpot KB: https://knowledge.hubspot.com/sequences/enroll-contacts-in-a-sequence). The API allows 1,000 enrollments per account inbox per day (HubSpot developer docs). A contact can be in only one sequence at a time (HubSpot KB, enroll page). [Consultant] HubSpot Hacks cites bulk enrollment of up to 50 contacts at a time on Professional and 100 on Enterprise (same video at 20:30, verify in your account).

8. **Measure replies, meetings and clicks, not opens.** [Consultant] Single opens are unreliable because security scanners open mail; dynamic sequences should branch on clicks or repeated opens, and A/B tests should change one variable at a time (HubSpot Hacks, same video at 14:00 and 16:00).

9. **One-to-one is not a legal exemption.** [Consultant] The Gist describes sequence emails as one-to-one emails and warns never to import bought lists and send marketing email to them (https://www.youtube.com/watch?v=ZQve-XEs3VE at 06:00). [Official, regulator] In Australia you need consent before sending a commercial electronic message, you cannot email someone to ask for consent, and you must be able to prove consent (ACMA: https://www.acma.gov.au/avoid-sending-spam). In the US, CAN-SPAM covers all commercial email, individual or bulk, with no B2B exception (FTC: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business). [Official] HubSpot does not allow purchased or third-party lists in marketing email (HubSpot KB: https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email). Why: one-to-one sending changes deliverability, not the law.

10. **Let AI draft, keep a human on send until it is trained.** [Official] Breeze Assistant drafts follow-ups from CRM data, prior threads and templates and inserts them into the email composer (HubSpot Academy, https://www.youtube.com/watch?v=tviPV3qgHYo at 02:00). [Consultant] Let AI draft, not send, until company knowledge, ideal customer profile and tone are loaded and outputs are reviewed (The Gist, https://www.youtube.com/watch?v=fR6mqnUc-Uc at 04:30). Prospecting Agent can run sequence-mode outreach with email, call and LinkedIn steps (HubSpot Academy, https://www.youtube.com/watch?v=2KRhZyP--TY at 03:45).

## Use cases

**Funding and loans, setter-closer.**
- "Application started, not finished" (setter): Day 0 email with the application link and a short checklist, Day 0 call task, Day 1 email reply-in-thread, Day 2 call task, Day 4 email with FAQs (how long funding takes, documents needed), Day 6 break-up email. Unenroll on reply or meeting.
- "Documents missing" (setter): call task first, then a reply-in-thread email listing exactly which statements are missing; pause until the call task is done.
- "Offer presented, no decision" (closer): call task within 24 hours, then two short emails. Enroll from the closer's own inbox.
- Compliance: applicants who filled in the form have a relationship with the business, but SMS and calls have their own rules (for example TCPA in the US for calls and texts); confirm the form's consent wording covers email follow-up before automating.
- GoHighLevel migration: GHL "workflows" that send sales follow-ups usually map to HubSpot sequences, not HubSpot workflows; GHL SMS steps have no native sequence step in HubSpot, so plan an integration or keep SMS as task steps.

**Solar installer in Australia with bought leads.**
- Call-first sequence for bought leads: Day 0 call task (high priority, queue "New bought leads"), Day 0 short email only if the vendor's consent covers the installer, Day 1 call task, Day 3 email with a local case study, Day 7 call task, Day 10 break-up email.
- "Quote sent" sequence after the site assessment: Day 2 call task, Day 4 email answering the top three objections (battery payback, warranty, installation timeline), Day 9 final check-in.
- Tier reality: sequences need Sales Hub Professional seats for each rep; Marketing Hub alone does not include them. Without seats, use tasks and call queues, not marketing email, for bought leads.

## How to do it in HubSpot

**Build a sequence (UI).**
1. Sales > Sequences (if More appears in the nav, More > Sales > Sequences) (HubSpot KB: https://knowledge.hubspot.com/sequences/review-and-manage-your-scheduled-sequence-emails).
2. Create sequence, then add steps: automated email, manual email task, call task, general task, LinkedIn tasks (HubSpot Hacks, https://www.youtube.com/watch?v=oUbr1a3uFqg at 02:00).
3. Settings: business days only, send window, threaded follow-ups, task reminders, unenroll criteria including company-level unenroll (same video at 12:30; Hubjoy at 04:00).
4. Check the Scheduled tab for the "Email limit and usage" report before large enrollments (HubSpot KB, scheduled emails page).

**Enroll.** From the contact record or the sequence (Enroll contacts). Workflow action "Enroll in a sequence" needs Enterprise; Professional can auto-enroll through simpler automation on form submission or page view (HubSpot Hacks, same video at 17:30). Avoid workflow enrollment for recently imported cold leads, very large batches or contacts selected by non-personalized criteria (HubSpot KB enroll page guidance).

**Templates, snippets, documents.** Build templates with tokens and placeholders, snippets for reusable paragraphs and documents for tracked attachments; their menu location moved in the 2024 navigation redesign, so follow current KB articles rather than older videos.

**API route (2026-09).** From the HubSpot developer docs (https://developers.hubspot.com/docs/api-reference/latest/automation/sequences/guide):
- List a user's sequences: `GET /automation/sequences/2026-09?limit=#&userId={userId}`; list all: `GET /automation/sequences/2026-09/serviceaccounts/sequences`.
- Get one: `GET /automation/sequences/2026-09/serviceaccounts/sequences/{sequenceId}`.
- Create: `POST /automation/sequences/2026-09/serviceaccounts/sequences` (name, settings, steps, dependencies required).
- Update: `PUT .../serviceaccounts/sequences/{sequenceId}` replaces the whole sequence; fields you omit reset to defaults, so GET first.
- Delete: `DELETE .../serviceaccounts/sequences/{sequenceId}`.
- Enroll: `POST /automation/sequences/2026-09/serviceaccounts/enrollments` with `sequenceId`, `contactId` and `senderEmail` (must be a connected inbox).
- Enrollment status: `GET /automation/sequences/2026-09/enrollments/contact/{contactId}`.
- Scopes: `automation.sequences.read` and `automation.sequences.enrollments.write`. The docs say these endpoints only work for apps with user-level access, not account-level apps, so confirm whether your Service Key or project app qualifies before building.
- No unenroll endpoint is documented; unenroll in the UI or with a workflow action.

**MCP and Agent CLI.** The remote MCP server supports sequence writes; the HubSpot Agent CLI (`hubspot`, beta) is read-only for sequences, so use it only to inspect.

## Pitfalls

- Enrolling from a shared inbox or an admin's inbox on behalf of reps.
- Hitting the daily limit mid-batch: over-limit contacts silently do not enroll (HubSpot KB).
- The email signature is fixed at enrollment; changing the default later does not update queued emails (HubSpot KB enroll page).
- PUT updates through the API that omit fields and wipe settings.
- Treating opens as intent.
- Meetings booked by phone that leave the contact enrolled.
- Marketing-email workflows used for sales follow-up (Hubjoy).
- Older content: HubSpot's own 2023 video "How To Use HubSpot Sequences" (https://www.youtube.com/watch?v=sQ9YWijEMJ0) shows the pre-2024 navigation; use it for concepts only.

## Agent notes

- **Enrollment sends real email and cannot be recalled once sent.** An agent prepares an enrollment list with reasons and gets human approval; it never enrolls on its own initiative.
- **Pre-enrollment checks per contact:** consent source present (mandatory for bought leads), not a customer unless the sequence is for customers, no open deal owned by another rep, not already enrolled (`GET .../enrollments/contact/{contactId}`), valid email, and the sender's remaining daily limit.
- **Sender:** `senderEmail` must be the owning rep's connected inbox; never substitute the integration user's inbox.
- **Edits:** GET the full definition before any PUT. Prefer building new versions over editing a live sequence with active enrollments.
- **Unenroll:** not in the documented API; plan a UI step or workflow, and log it.
- **Rate limits:** 1,000 API enrollments per inbox per day, plus the general 100 or 190 requests per 10 seconds per app.

## Sources

- HubSpot KB, Enroll contacts in a sequence: https://knowledge.hubspot.com/sequences/enroll-contacts-in-a-sequence
- HubSpot KB, Create and edit sequences: https://knowledge.hubspot.com/sequences/create-and-edit-sequences
- HubSpot KB, Sending limits for connected email accounts: https://knowledge.hubspot.com/connected-email/sales-email-send-limits
- HubSpot KB, Review and manage scheduled sequence emails: https://knowledge.hubspot.com/sequences/review-and-manage-your-scheduled-sequence-emails
- HubSpot pricing, Sales Hub: https://www.hubspot.com/pricing/sales
- HubSpot developer docs, Sequences API (2026-09, last modified 2026-12-03): https://developers.hubspot.com/docs/api-reference/latest/automation/sequences/guide
- HubSpot KB, Understand opt-in consent for email: https://knowledge.hubspot.com/marketing-email/understand-opt-in-consent-for-email
- ACMA, Avoid sending spam: https://www.acma.gov.au/avoid-sending-spam
- FTC, CAN-SPAM Act compliance guide for business: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- Hubjoy, How to Automate Sales Follow-Up with HubSpot Sequences (2026-11-16): https://www.youtube.com/watch?v=-HFAvWMJGUQ
- HubSpot Hacks, HubSpot Sequences Setup Guide (2026-08-21): https://www.youtube.com/watch?v=oUbr1a3uFqg
- The Gist, Sequences vs Workflows (2026-07-27): https://www.youtube.com/watch?v=ZQve-XEs3VE
- HubSpot Academy, Prospecting Agent (2026-06-22): https://www.youtube.com/watch?v=2KRhZyP--TY
- HubSpot Academy, Breeze Assistant: Run Your Full Sales Day (2026-06-18): https://www.youtube.com/watch?v=tviPV3qgHYo
- The Gist, HubSpot AI: Breeze, Agents, Agent Hub (2026-08-24): https://www.youtube.com/watch?v=fR6mqnUc-Uc
