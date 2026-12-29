---
title: "Workflow recipes: 18 proven builds with trigger, actions, branches and exit"
area: marketing-automation-cms
topics:
  - speed-to-lead
  - lead rotation
  - lead status and first-contact stamps
  - lifecycle stage automation
  - MQL handoff from lead scores
  - nurture (funding and loans)
  - reactivation and post-install reviews (solar)
  - newsletter onboarding
  - re-engagement and sunset
  - internal notifications
  - data hygiene
  - deal creation and deal stage automation
tiers:
  - "Most recipes: any Professional or Enterprise hub that includes workflows (Marketing, Sales, Service, Data, Smart CRM, Revenue Hub)"
  - "Recipes that send automated marketing email: Marketing Hub Professional or Enterprise"
  - "Rotate record to owner: Sales Hub or Service Hub Professional or Enterprise with paid seats"
  - "Format data action: Data Hub Professional or Enterprise"
  - "Customer feedback surveys: Service Hub (consultant says a Service Hub license is needed; confirm tier in the account)"
  - "Lead scores used as triggers: Marketing Hub or Sales Hub Professional or Enterprise"
  - "Marketing Hub Starter: only simple form workflows (up to 10 actions), so most recipes need an upgrade or a manual process"
sources:
  - https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers
  - https://knowledge.hubspot.com/workflows/create-workflows
  - https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder
  - https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools
  - https://knowledge.hubspot.com/workflows/edit-records-using-workflows
  - https://knowledge.hubspot.com/records/use-lifecycle-stages
  - https://knowledge.hubspot.com/workflows/choose-your-workflow-actions
  - https://knowledge.hubspot.com/workflows/format-your-data-with-workflows
  - https://knowledge.hubspot.com/marketing-email/analyze-marketing-email-recipients
  - https://knowledge.hubspot.com/properties/hubspots-default-contact-properties
  - https://blog.hubspot.com/customers/create-sunset-policy-improve-email-engagement-metrics
  - https://knowledge.hubspot.com/account/understand-marketing-contacts-billing
  - https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool
  - https://policy.hubspot.com/trust-safety
  - https://www.youtube.com/watch?v=fRmzKKpuhxQ
  - https://www.youtube.com/watch?v=ODQxoGG3CC4
  - https://www.youtube.com/watch?v=JfEc7kqVXao
  - https://www.youtube.com/watch?v=nc0vUcHg0lA
  - https://www.youtube.com/watch?v=-xAhD02yxJ4
  - https://www.youtube.com/watch?v=d_rVr9l-iUg
  - https://www.youtube.com/watch?v=sz3z_3ZiToI
  - https://www.youtube.com/watch?v=GRVmC56BAhY
  - https://www.youtube.com/watch?v=1puVrT7jqwQ
  - https://www.youtube.com/watch?v=sjAkl8pwLgg
  - https://www.youtube.com/watch?v=vW65jPIBXZ4
  - https://www.youtube.com/watch?v=4IEH21UN0lA
  - https://www.youtube.com/watch?v=TT3BAy5LtQY
updated: 2026-12-28
---

# Workflow recipes

Each recipe lists object, trigger, re-enrollment, actions, branches and exit (goal, unenrollment or end). They work in the legacy workflows tool and in the Agent Hub workflow builder unless noted. Design rules, builder differences and the API route are in `workflows-design.md`. Property names in `code` are suggestions; create them before building, and check the account for an existing property that does the same job.

"Source" lines say where a recipe comes from. "Official" means HubSpot documentation. "Consultant" means a partner or creator, with timestamp. "Adapted" means the shape comes from the cited source but the client-specific details (funding, solar) are our design.

## What good looks like

1. **Every recipe has a named exit.** A goal, an unenrollment rule or a clear end. Why: nurture and alert workflows without exits keep firing after the person converted (HubSpot Academy, https://www.youtube.com/watch?v=sjAkl8pwLgg at 6:10, sets the goal before turning the nurture on).
2. **Time-critical recipes use event triggers.** Form submitted, property value changed, meeting booked. Why: filter triggers with re-enrollment are checked periodically and can miss fast changes (Matt Stefan, Hubjoy, consultant: https://www.youtube.com/watch?v=ODQxoGG3CC4 at 2:49).
3. **Run-once recipes stamp a property.** Set "First contacted date" or "Reactivation sent date" in the workflow and require it to be unknown in the trigger. Why: stops repeat runs when the trigger property updates again (Hubjoy, consultant, at 6:05).
4. **Lifecycle stage only moves forward; use lead status for back-and-forth.** Official: workflows, imports, forms and the API can only set a later lifecycle stage; to go backward you must clear the value first (HubSpot KB: https://knowledge.hubspot.com/workflows/edit-records-using-workflows and https://knowledge.hubspot.com/records/use-lifecycle-stages). Consultant: lifecycle stages are designed to only move forward; use lead status for where someone is in the sales process (Dan Saavedra, MergeYourData: https://www.youtube.com/watch?v=JfEc7kqVXao at 0:56 and 1:22). Why: backward moves corrupt funnel reporting.
5. **Guard creation recipes against duplicates.** Before "Create deal", check that the contact has no open deal (HubSpot Hacks, consultant: https://www.youtube.com/watch?v=-xAhD02yxJ4 at 3:10). Why: duplicate deals inflate pipeline and confuse owners.
6. **Use teams for rotation.** Rotate to a HubSpot team rather than named users so that hiring or leaving changes only the team (HubSpot Hacks, consultant: https://www.youtube.com/watch?v=fRmzKKpuhxQ at 2:44). Why: rotations that name users break silently when someone leaves.
7. **Use a sequence for one-to-one follow-up and a workflow for designed, timed emails.** Consultant (CJ Mau, The Gist): sequences send one-to-one emails and stop when the contact replies or books; workflows send styled marketing emails at a set rate regardless (https://www.youtube.com/watch?v=vW65jPIBXZ4 at 8:31 to 9:08). Why: a "nurture" that should stop on reply belongs in a sequence.
8. **Internal alerts must be rare and actionable.** One task or notification per real event, with the reason in the title. Why: reps mute noisy alerts, which kills speed-to-lead.

## Use cases: the recipes

### 1. Speed-to-lead for a funding application

- **Object:** Contact. **Trigger:** event, form submission on "Funding application" (any page). **Re-enrollment:** on, so every new application alerts.
- **Actions:**
  1. Branch: Contact owner is known? If no, Rotate record to owner among the "Funding advisors" team (see recipe 2).
  2. Create task "Call new funding application now", due immediately, high priority, assigned to contact owner.
  3. Send internal notification (in-app or email) to the owner with amount requested, funding type and phone.
  4. Send the confirmation email ("We got your application, here is what happens next").
  5. Delay 15 minutes (business hours only).
  6. Branch: `First contacted date` is unknown and Lead status is still New. If yes, notify the sales manager and create a second task for them.
- **Exit:** ends after the escalation branch. Lead status and first-contact stamps come from recipe 3.
- **Source:** Adapted. Consultant (Amplexo, https://www.youtube.com/watch?v=d_rVr9l-iUg at 2:21 and 2:49): shorten the form to a work email, enrich the rest, and have someone call within 60 seconds. Amplexo credits its "within 60 seconds" conversion figures to Harvard Business Review (description and 0:30); we could not verify that attribution, so do not quote the numbers to clients.

### 2. Lead rotation by territory or deal size

- **Object:** Contact. **Trigger:** filter, Contact owner is unknown AND Lifecycle stage is Lead or MQL (or chain from recipe 1). **Re-enrollment:** on Contact owner becoming unknown.
- **Branches:** Solar installer: by `State/Region` (for example NSW, QLD, other) or by postcode band for service areas. Funding business: by `Funding amount requested` (above an agreed threshold to senior advisors).
- **Actions per branch:** Rotate record to owner among the branch's team, only if the record has no owner. Fallback branch: assign to a named queue owner and notify the manager.
- **Exit:** ends.
- **Source:** Consultant (HubSpot Hacks, https://www.youtube.com/watch?v=fRmzKKpuhxQ at 1:59 to 2:44): evenly rotate leads, use territories or teams. Official: Rotate record to owner needs Sales Hub or Service Hub Professional or Enterprise and paid seats (HubSpot KB: https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools). Without it, use Edit record to set Contact owner per branch.

### 3. First-contacted stamp and lead status

- **Object:** Contact. **Trigger:** filter, Last contacted is known AND `First contacted date` is unknown. **Re-enrollment:** off (the stamp makes it run once).
- **Actions:** Edit record `First contacted date` = date of this step. Branch: Lead status is New or unknown, then set Lead status = Attempting to contact.
- **Companion workflow:** Meeting booked (or Last meeting booked date is known) sets Lead status = Connected. A logged "Not interested" call outcome sets Lead status = Unqualified.
- **Exit:** ends.
- **Source:** Consultant (Hubjoy, https://www.youtube.com/watch?v=ODQxoGG3CC4 at 6:05) for the stamp; consultant (MergeYourData, https://www.youtube.com/watch?v=JfEc7kqVXao at 0:33 and 2:10) for automating lead statuses 90 percent or more of the time.

### 4. Lifecycle stage on form submission

- **Object:** Contact. **Trigger:** event, form submission on quote or contact forms. **Re-enrollment:** not needed (forward-only setting is harmless if repeated).
- **Actions:** Edit record Lifecycle stage = Lead. For newsletter-only forms use Subscriber in a separate workflow.
- **Exit:** ends.
- **Backward moves (recycling a lost deal to Lead):** only with a documented reason. Edit record with "Clear existing property value", then a second Edit record that sets the earlier stage (HubSpot KB: https://knowledge.hubspot.com/workflows/edit-records-using-workflows).
- **Source:** Consultant (ClearPivot, https://www.youtube.com/watch?v=nc0vUcHg0lA, naming at 0:50). Also check the account's lifecycle sync settings for deals and leads before adding a workflow that duplicates them.

### 5. MQL handoff from the lead score

- **Object:** Contact. **Trigger:** filter, combined score fit part at or above the agreed fit threshold AND engagement part at or above the engagement threshold AND Lifecycle stage is Subscriber or Lead. **Re-enrollment:** off.
- **Actions:** Edit record Lifecycle stage = Marketing qualified lead; if no owner, rotate (recipe 2); create task "Review MQL" due in 1 business day with the score breakdown in the notes; internal notification.
- **Exit:** ends.
- **Source:** Official: lead scoring tool properties can be used in workflows and segments (HubSpot KB: https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool). Thresholds and fit/engagement design are in `lead-scoring.md`.

### 6. Funding and loans nurture

- **Object:** Contact. **Trigger:** filter, Lifecycle stage is Lead AND `Funding interest` is known AND Number of associated open deals is 0 (or event: form "Funding guide download"). **Re-enrollment:** off.
- **Suppression segments:** customers, open deals, Unsubscribed from all email, `Do not contact` = true, competitors and brokers.
- **Branches:** value-based on `Funding interest` (working capital, equipment finance, invoice finance, property-backed loan). Each branch runs 4 emails:
  1. Day 0: what lenders look at and the documents checklist.
  2. Day 2: one short case study in the same industry.
  3. Day 5: common reasons applications stall and how to fix them.
  4. Day 9: book a call with an advisor (meetings link).
  Use Go to action to send all branches into one shared final step.
- **Goal:** Meeting booked OR associated deal reaches "Application submitted to lender" or later. Contacts who meet the goal leave the nurture.
- **Exit:** goal, or end after the last email; then hand the remaining contacts to the monthly newsletter.
- **Compliance:** only contacts who opted in on your own forms. HubSpot prohibits purchased, rented, borrowed or appended lists (HubSpot Trust and Safety: https://policy.hubspot.com/trust-safety), which matters for MCA and loan lead lists bought from aggregators.
- **Source:** Adapted from HubSpot Academy (https://www.youtube.com/watch?v=sjAkl8pwLgg at 1:50 for a measurable goal, 5:10 for spacing with delays, 6:10 for the workflow goal).

### 7. Application document chase (deal-based)

- **Object:** Deal. **Trigger:** event, Deal stage changed to "Documents requested". **Re-enrollment:** on (a file can return to this stage).
- **Actions:** create task for the deal owner; delay 2 business days; branch `Bank statements received` is not true: send the documents reminder to the associated contact (automated email, Marketing Hub Pro+) or create a task to send a one-to-one template; delay 3 business days; same branch again: create a manager task "File stalled at documents".
- **Exit (unenrollment):** deal stage moves past "Documents requested" (legacy: unenroll records that no longer meet the triggers; Agent Hub: Rules tab).
- **Source:** Adapted from HubSpot Hacks' open-deal-without-next-step pattern (https://www.youtube.com/watch?v=fRmzKKpuhxQ at 8:31).

### 8. Create a deal when a meeting is booked (guarded)

- **Object:** Contact. **Trigger:** meetings-link booking (meeting links count as form submissions, so a form submission trigger on the meetings link works) AND (associated deal "is open" is not 1 OR Number of associated deals is unknown). **Re-enrollment:** on, so a returning customer can get a new deal later.
- **Actions:** Create deal in the right pipeline and stage (funding: "Discovery call booked"; solar: "Site assessment booked"), owner = contact owner, associate with contact and company.
- **Exit:** ends.
- **Source:** Consultant (HubSpot Hacks, https://www.youtube.com/watch?v=fRmzKKpuhxQ at 6:00 and 6:35); open-deal guard from HubSpot Hacks' deal automation video (https://www.youtube.com/watch?v=-xAhD02yxJ4 at 3:10 to 4:40).

### 9. Open deal with no next step

- **Object:** Deal. **Trigger:** filter, deal is open AND Next activity date is unknown. **Re-enrollment:** on Next activity date becoming unknown.
- **Actions:** create task for the deal owner "Schedule the next step".
- **Exit:** ends.
- **Source:** Consultant (HubSpot Hacks, https://www.youtube.com/watch?v=fRmzKKpuhxQ at 8:31 and 10:55). Next activity date fills automatically when a future task, call or meeting exists.

### 10. Closed won to onboarding

- **Object:** Deal. **Trigger:** event, Deal stage changed to Closed won. **Re-enrollment:** off (deals close won once, per HubSpot Hacks at 15:17).
- **Actions (solar installer):** create a ticket in an "Installation" pipeline or tasks for site inspection, network connection application, compliance paperwork and handover; set `Install booked` date when known.
- **Actions (funding business):** set `Funded date` = date of step and `Renewal review date` = 6 months later (used by a later renewal workflow); create the onboarding task.
- **Lifecycle:** check whether the deal lifecycle sync already sets associated contacts and companies to Customer; only add Edit record Lifecycle stage = Customer if it does not.
- **Exit:** ends.
- **Source:** Consultant (HubSpot Hacks, https://www.youtube.com/watch?v=fRmzKKpuhxQ at 13:08 and 15:17).

### 11. Post-install review request (solar installer)

- **Object:** Deal or contact. **Trigger:** Deal stage changed to "Installed, awaiting review". **Re-enrollment:** off.
- **Actions:** delay 2 days; send a customer satisfaction survey by email (Service Hub feedback surveys). Branch on the response: happy, send "Could you review us on Google?" with the review link; neutral or unhappy, create a ticket or task for the service manager to call within 1 business day.
- **Exit:** ends. Contacts who answered "happy" also join a segment used for referrals and recipe 12.
- **Source:** Consultant (HubSpot Excellence, Jasper, certified HubSpot consultant: https://www.youtube.com/watch?v=sz3z_3ZiToI at 1:00 for the "completed, awaiting review" stage, 1:29 to 2:04 for the survey, 3:08 for follow-up questions to unhappy customers, 3:54 for the Google review link, 8:24 for the survey-response segment).

### 12. Solar customer reactivation

- **Object:** Contact. **Trigger:** filter or schedule (first Monday of each month), `Install date` is more than 24 months ago AND no open deal AND marketing contact AND not unsubscribed from the "Customer updates" subscription type AND `Reactivation sent date` is unknown or older than 12 months. **Re-enrollment:** on `Reactivation sent date`.
- **Actions:** stamp `Reactivation sent date`; email 1 "Is your system still performing?" (inverter check, panel cleaning); delay 7 days; email 2 battery or system upgrade offer (only claims and rebates the client has confirmed); delay 7 days; email 3 referral ask.
- **Branches:** after each email, if the contact clicked the upgrade link, create a deal in an "Upgrades" pipeline and a call task for the owner, then leave the workflow.
- **Goal:** meeting booked or deal created.
- **Consent guard (Australia):** add `Consent basis` is known to the trigger and leave out contacts with no clear basis. ACMA penalised SpinTel $653,400 in Nov 2026 for win-back emails to former customers sent without consent (ACMA: https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers). Details in `marketing-contacts-and-compliance.md`.
- **Source:** Adapted from HubSpot Excellence's review, reactivate, repeat series (https://www.youtube.com/watch?v=sz3z_3ZiToI at 8:24 and 9:35).

### 13. Newsletter subscriber onboarding (small list, about 500 contacts)

- **Object:** Contact. **Trigger:** event, form submission on the newsletter form, where the form asks for consent to the "Newsletter" subscription type. **Re-enrollment:** off.
- **Actions:** Edit record Lifecycle stage = Subscriber (forward only, so existing customers are not downgraded); welcome email that states what they will get and how often; delay 3 days; one "best of" email; then the contact simply receives the monthly newsletter, which is sent to an active segment of everyone subscribed to "Newsletter".
- **Exit:** ends.
- **Source:** Consultant (The Gist, CJ Mau, Strategic HubSpot Tutorial series: https://www.youtube.com/watch?v=GRVmC56BAhY at 0:46 to 1:04 for creating the subscription type, 6:19 for a short welcome nurture before the monthly send); HubSpot Excellence (https://www.youtube.com/watch?v=1puVrT7jqwQ at 5:14) for attaching subscription types to forms.

### 14. Re-engagement and sunset

- **Object:** Contact. **Trigger:** filter, marketing contact AND `Sends since last engagement` is at least 8 AND no form submission in the last 180 days. **Re-enrollment:** off.
- **Actions:** send "Do you still want our emails?" with one clear "Yes, keep me" link (a click counts as engagement); delay 14 days. Branch: `Sends since last engagement` is still at least 9 (no open or click), then add to a static "Sunset" segment and Set marketing contact status to non-marketing. Else end.
- **Why 8:** HubSpot's own graymail suppression treats contacts as unengaged after 11 emails without engagement if they never engaged, or 16 if they engaged before, when "Don't send to unengaged contacts" is on (HubSpot KB: https://knowledge.hubspot.com/marketing-email/analyze-marketing-email-recipients). Running your own check earlier gives one last chance before they go silent. HubSpot's sunset guidance also suggests building on `Sends since last engagement` and `Last marketing email open date` and not treating website visits as email interest (HubSpot customer blog: https://blog.hubspot.com/customers/create-sunset-policy-improve-email-engagement-metrics).
- **Billing:** a contact set to non-marketing stays a marketing contact until the next marketing contact update (HubSpot KB: https://knowledge.hubspot.com/account/understand-marketing-contacts-billing).
- **Exit:** ends.
- **Context:** a vendor speaker at UNBOUND 2026 (ZeroBounce, vendor view) claims about 28 percent of email lists go bad every year (https://www.youtube.com/watch?v=TT3BAy5LtQY at 10:26).

### 15. Hard bounce cleanup

- **Object:** Contact. **Trigger:** filter, Marketing emails bounced is at least 1 AND Email hard bounce reason is known. **Re-enrollment:** off.
- **Actions:** branch: has an open deal or ticket? If yes, task for the owner "Get a working email address". If no, Set marketing contact status to non-marketing and add to a "Hard bounced, review for deletion" segment.
- **Exit:** ends.
- **Source:** Consultant (Neighbourhood Co., https://www.youtube.com/watch?v=4IEH21UN0lA at 1:35 to 2:32): build a list of hard-bounced contacts and remove them so they stop hurting deliverability.

### 16. High-intent page alert for owned contacts

- **Object:** Contact. **Trigger:** filter, page view where URL contains `/pricing` (funding: `/apply` or `/rates`; solar: `/battery` or `/quote`) AND Contact owner is known AND `Last intent alert date` is unknown or more than 7 days ago. **Re-enrollment:** on the page view.
- **Actions:** stamp `Last intent alert date`; create task "Viewed pricing page" due immediately for the contact owner.
- **Exit:** ends.
- **Source:** Consultant (HubSpot Hacks, https://www.youtube.com/watch?v=fRmzKKpuhxQ at 4:25 to 6:00). The 7-day stamp is our addition to keep alerts rare.

### 17. Data hygiene: names, states and phones

- **Object:** Contact. **Trigger:** event, Created date is known, or property value changed on First name, State/Region or Phone number. **Re-enrollment:** on those changes.
- **Actions with Data Hub Pro+:** Format data to capitalize First name and Last name, then Edit record to write the result (Format data alone does not update the record) (HubSpot KB: https://knowledge.hubspot.com/workflows/choose-your-workflow-actions and https://knowledge.hubspot.com/workflows/format-your-data-with-workflows).
- **Actions without Data Hub:** value-based branches on State/Region ("New South Wales", "nsw", "N.S.W." to "NSW"), then Edit record.
- **Exit:** ends.

### 18. Unsubscribe to sales alignment

- **Object:** Contact. **Trigger:** event, Unsubscribed from all email changed to true. **Re-enrollment:** on.
- **Actions:** notify the contact owner; unenroll from sequences; Edit record Lead status = Unqualified only if no open deal exists.
- **Exit:** ends.
- **Source:** Our design; check the unsubscribe and consent rules in `marketing-contacts-and-compliance.md` before using one-to-one email afterwards.

## How to do it in HubSpot

**Legacy workflows tool:** Automation > Workflows > Create workflow > From scratch > pick the object (Contact for 1 to 6 and 11 to 18; Deal for 7, 9, 10). Set the trigger, open Settings for re-enrollment and unenrollment, add actions with "+", add a Goal (contact workflows), review the enrollment list, choose "No, only enroll records that meet the triggers after it's turned on" unless back-filling is intended, then Turn on (HubSpot KB: https://knowledge.hubspot.com/workflows/create-workflows).

**Agent Hub builder:** Agents > Agent Hub > Create > Workflow. Add trigger, Rules tab for re-enrollment and unenrollment, add actions, Publish changes, choose "Only start runs when records become eligible after publishing" (HubSpot KB: https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder).

**API (new Workflows API, beta):** `POST /automation/workflows/2027-03-beta/workflows` with the definition as a flat `actions` list, validate, then publish async with `enrollExisting: false`. See `workflows-design.md` for the full call order and scopes.

**Build order for a new portal:** create the custom properties and subscription types first, then teams (for rotation), then recipes 3, 4, 2, 1 (data and routing before alerts), then 8 to 10 (deals), then marketing recipes (6, 12 to 15) once the sending domain is authenticated.

## Pitfalls

- Recipe 1 without recipe 3: there is no reliable "has this lead been contacted" flag, so escalations fire on everyone.
- Rotating leads to named users instead of a team.
- A reactivation workflow that ignores open deals or recent purchases, so new customers get "we miss you" emails.
- Using page-view triggers without a stamp, creating a task on every visit.
- Moving lifecycle stage backward to "reset" contacts, which breaks funnel reports (MergeYourData at 1:52).
- Sending re-engagement emails to contacts already suppressed by graymail rules, then wondering why nobody got them.
- Building recipe 6 on a purchased or "aged lead" list.

## Agent notes

- Confirm tier and seats before choosing actions: Rotate record to owner, Format data, automated marketing email, feedback surveys and lead scores all have tier requirements.
- Confirm custom properties exist (`First contacted date`, `Funding interest`, `Install date`, `Reactivation sent date`, `Last intent alert date`). Create them through the properties API or UI before building; never guess internal names.
- Externally visible: recipes 1, 6, 7, 11 to 14 send emails to customers. Get explicit approval for the email content, the sender, the subscription type and the enrollment choice. Publish with existing records excluded by default.
- Irreversible or billing-related: recipes 14 and 15 set non-marketing status and recipe 18 changes lead status. Show the operator the count of affected contacts first.
- After turning on, check the first 3 to 5 enrollments in the action log and confirm tasks reached the right owner.
- For Australian clients, set workflow execution windows in the account's time zone and avoid SMS recipes: HubSpot's native SMS is US and Canada only.

## Sources

- HubSpot KB: Create legacy workflows, https://knowledge.hubspot.com/workflows/create-workflows
- HubSpot KB: Agent Hub workflows, https://knowledge.hubspot.com/workflows/create-agentic-workflows-in-the-modern-builder
- HubSpot KB: Optimize processes with workflows, https://knowledge.hubspot.com/workflows/optimize-processes-with-workflows-and-other-tools
- HubSpot KB: Edit records using legacy workflows, https://knowledge.hubspot.com/workflows/edit-records-using-workflows
- HubSpot KB: Use lifecycle stages, https://knowledge.hubspot.com/records/use-lifecycle-stages
- HubSpot KB: Choose your workflow actions, https://knowledge.hubspot.com/workflows/choose-your-workflow-actions
- HubSpot KB: Format your data with workflows, https://knowledge.hubspot.com/workflows/format-your-data-with-workflows
- HubSpot KB: Analyze marketing email recipients (graymail thresholds), https://knowledge.hubspot.com/marketing-email/analyze-marketing-email-recipients
- HubSpot KB: Default contact properties (Sends since last engagement), https://knowledge.hubspot.com/properties/hubspots-default-contact-properties
- HubSpot customer blog: Create a sunset policy (2025), https://blog.hubspot.com/customers/create-sunset-policy-improve-email-engagement-metrics
- HubSpot KB: Marketing contacts billing, https://knowledge.hubspot.com/account/understand-marketing-contacts-billing
- HubSpot KB: Lead scoring tool, https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool
- HubSpot Trust and Safety, https://policy.hubspot.com/trust-safety
- Video: HubSpot Hacks, 7 Must Have HubSpot Workflows for Sales (Jul 2024), https://www.youtube.com/watch?v=fRmzKKpuhxQ
- Video: Matt Stefan, Hubjoy, How to Create HubSpot Workflows (Sep 2026), https://www.youtube.com/watch?v=ODQxoGG3CC4
- Video: MergeYourData, Automate Lifecycle Stages and Lead Statuses, https://www.youtube.com/watch?v=JfEc7kqVXao
- Video: ClearPivot, Automate Lifecycle Stages using Workflows, https://www.youtube.com/watch?v=nc0vUcHg0lA
- Video: HubSpot Hacks, Stop Creating Deals by Hand (Sep 2025), https://www.youtube.com/watch?v=-xAhD02yxJ4
- Video: Amplexo, speed-to-lead, https://www.youtube.com/watch?v=d_rVr9l-iUg
- Video: HubSpot Excellence, Post-Service Automation, https://www.youtube.com/watch?v=sz3z_3ZiToI
- Video: The Gist, How to Set Up a Newsletter Subscription System (Mar 2025), https://www.youtube.com/watch?v=GRVmC56BAhY
- Video: HubSpot Excellence, HubSpot Email Marketing Tutorial 2026, https://www.youtube.com/watch?v=1puVrT7jqwQ
- Video: HubSpot Academy, Lead Nurturing with Marketing Automation, https://www.youtube.com/watch?v=sjAkl8pwLgg
- Video: The Gist, HubSpot Automation and Workflow FAQs, https://www.youtube.com/watch?v=vW65jPIBXZ4
- Video: Neighbourhood Co., Improve email deliverability, https://www.youtube.com/watch?v=4IEH21UN0lA
- Video: UNBOUND 2026, Email list decay (ZeroBounce, vendor), https://www.youtube.com/watch?v=TT3BAy5LtQY
