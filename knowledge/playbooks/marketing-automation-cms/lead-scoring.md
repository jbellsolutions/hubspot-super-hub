---
title: "Lead scoring: the current lead scoring tool, fit vs engagement, decay and handoff"
area: marketing-automation-cms
topics:
  - lead scoring tool (Marketing > Lead Scoring)
  - fit, engagement and combined scores
  - groups, limits, negative points
  - score decay
  - thresholds and A/B/C 1/2/3 labels
  - MQL handoff
  - legacy score property sunset
tiers:
  - "Lead scoring tool: Marketing Hub Professional or Enterprise, or Sales Hub Professional or Enterprise"
  - "Contact scores: Marketing Hub only. Company scores: Marketing Hub or Sales Hub. Deal scores: Sales Hub only (combined by default)"
  - "AI-generated contact engagement or fit scores: Marketing Hub Enterprise"
  - "Using scores in routing workflows: any hub with Professional workflows; Rotate record to owner needs Sales or Service Hub Pro+ with seats"
sources:
  - https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool
  - https://knowledge.hubspot.com/scoring/build-lead-scores
  - https://knowledge.hubspot.com/scoring/build-combined-scores
  - https://knowledge.hubspot.com/scoring/score-leads-based-on-high-impact-events
  - https://knowledge.hubspot.com/properties/set-up-score-properties-to-qualify-leads
  - https://community.hubspot.com/t/closed-ama-ask-us-anything-about-legacy-scoring-sunset-july-28-august-1/136797
  - https://www.youtube.com/watch?v=ZKZT1QwGR8I
  - https://www.youtube.com/watch?v=K2LUHYj0WSQ
  - https://www.youtube.com/watch?v=WilDbJzwqLg
updated: 2026-12-28
---

# Lead scoring

**Status as of 28 Dec 2026 (official):** the old "HubSpot score" style score properties are gone. New score properties could not be created from 1 May 2025, could not be edited from 1 Jul 2025, and stopped updating on 31 Aug 2025 (HubSpot KB: https://knowledge.hubspot.com/properties/set-up-score-properties-to-qualify-leads). HubSpot said legacy scores freeze at their final values and any segments, workflows and apps that reference them keep using the frozen values (HubSpot Community AMA, July 2025: https://community.hubspot.com/t/closed-ama-ask-us-anything-about-legacy-scoring-sunset-july-28-august-1/136797). The replacement is the **lead scoring tool** at Marketing > Lead Scoring (HubSpot KB: https://knowledge.hubspot.com/scoring/build-lead-scores, updated 18 Nov 2026). Any advice that tells you to edit "Settings > Properties > HubSpot score" is pre-2025 and obsolete.

## What good looks like

1. **Separate fit from engagement.** Official: fit scores use property values (job title, company size, revenue, region); engagement scores use events (page views, form fills, email clicks, meetings); combined scores hold both and write three properties: total, fit and engagement (HubSpot KB: https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool and https://knowledge.hubspot.com/scoring/build-combined-scores). Consultant (On The Fuze): two scores let you tell "interested but wrong fit" from "perfect fit but not ready yet" (https://www.youtube.com/watch?v=K2LUHYj0WSQ at 2:33 to 3:20). Why: a single blended number hides why someone scored high, so sales chases tyre-kickers.
2. **Route by the 2x2, not by one number.** Consultant (On The Fuze, at 3:20 to 4:10): high fit and high engagement go to sales now; high fit and low engagement go to nurture; low fit and high engagement get automated handling or are ignored; low fit and low engagement are database clutter. Official equivalent: the threshold property labels records A to C for fit and 1 to 3 for engagement (A1 is best, C3 worst) (HubSpot KB: https://knowledge.hubspot.com/scoring/build-lead-scores). Why: each quadrant needs a different action.
3. **Weight real intent much higher than opens.** Official example: a booked meeting worth 10, a completed meeting 20, a started call 15, but a marketing email open only 2 and a link click 5 (HubSpot KB: https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool). HubSpot's own MQL example gives 15 points to a click on a demo page or pricing ad and 2 points to an email open (HubSpot KB: https://knowledge.hubspot.com/scoring/build-lead-scores). Why: opens are noisy (privacy features and bots), clicks and meetings are deliberate.
4. **Cap groups so one behavior cannot max the score.** Official: each group can have a limit, and the overall score has a limit; in HubSpot's example sales engagement is capped at 60 and marketing engagement at 40 (same KB). Use "Score every time" vs "Limit to" on individual rules to stop repeated page views from inflating the score (HubSpot KB: https://knowledge.hubspot.com/scoring/build-lead-scores). Why: a student who reads 40 blog posts should not look like a buyer.
5. **Use negative points for disqualifiers.** Official: subtract points, for example a good-fit company in a region you do not serve (HubSpot KB overview). Consultant (HubSpot Hacks): add negative rules in the property groups, start with a -100 to 100 range if this is your first score (https://www.youtube.com/watch?v=ZKZT1QwGR8I at 2:29 to 2:52 and 5:39). Why: exclusions keep the top of the list clean.
6. **Turn on decay for engagement.** Official: decay reduces an event's points based on how long ago it happened, at intervals of 1, 3, 6 or 12 months (30-day months), with a percentage you choose; decay does not work on rules that filter by frequency or timeframe (HubSpot KB overview and build-lead-scores). HubSpot's example uses 50 percent decay every three months. Consultant (Weidert Group): decay is better than hard timeframes for engagement scores (https://www.youtube.com/watch?v=WilDbJzwqLg at 2:46 to 3:20). Why: last year's webinar attendance should not make someone an MQL today.
7. **Score only the records that matter.** Official: choose "Score all" with exclusion segments, or "Score specific" segments only (HubSpot KB: build-lead-scores). Exclude customers (for acquisition scores), staff, partners and competitors. Why: keeps distributions meaningful and reports honest.
8. **Test and preview before turning on.** Official: use "Test a contact" and "Preview distribution" before "Review and turn on"; drafts save automatically (HubSpot KB: build-lead-scores). Why: a score where 80 percent of contacts are "High" is useless.
9. **Act on thresholds, not exact numbers.** Official: HubSpot's MQL example defines High 70 to 100, Medium 40 to 69 and Low 0 to 39, then enrolls contacts in a routing workflow when the threshold property is High, with re-enrollment off (HubSpot KB: build-lead-scores). Why: teams can agree on bands; exact numbers change every time you tune.
10. **Review quarterly against closed deals.** Use score history and score performance views, and a custom report of score band vs deal created and won (HubSpot KB: build-lead-scores, "Moving forward" section). Consultant (On The Fuze) claims new lead scoring setups improved MQL to SQL conversion by 22 percent (https://www.youtube.com/watch?v=K2LUHYj0WSQ at 1:12); we could not verify the source of that figure. Why: scoring models drift as offers and channels change.

## Use cases

### Funding and loans, contact combined score

- **Fit group (property rules), cap 50:**
  - `Time in business` 2 years or more: +15; 6 to 24 months: +8; under 6 months: -15.
  - `Monthly revenue` band at or above the lender minimum: +15; below: -10.
  - `Industry` in lender-friendly list: +10; in restricted industries the client's lenders decline: -25.
  - `Funding amount requested` within product range: +10.
  - Country or state outside where the client can lend: -50.
  - Self-declared `Credit band` fair or better: +5 (use only if the client collects it with consent and a clear purpose).
- **Engagement group (event rules), cap 50, 50 percent decay every 3 months:**
  - Funding application form submitted: +25 (limit to one count).
  - Meeting booked: +20.
  - Viewed `/apply` or `/rates` pages: +5 each, limit 10.
  - Used the repayment calculator (form or custom event): +10.
  - Marketing email click: +3, limit 9. Email open: +1, limit 3.
- **Negative signals:** job seekers (careers page views or "student" values), competitor and broker email domains, "Just researching" answers.
- **Actions:** A1 and A2 go to the speed-to-lead and MQL recipes (`workflow-recipes.md` recipes 1 and 5). B or C with high engagement get a sequence from an advisor. A3 stays in the funding nurture.

### Solar installer, contact combined score

- **Fit:** `Homeowner` yes: +20, renter: -30; postcode in service area: +20, outside: -50; property type house or townhouse: +10, apartment: -10; quarterly power bill above the agreed band: +10; existing solar without battery (upgrade fit): +10.
- **Engagement (decay 50 percent every 3 months):** quote form submitted: +30; battery or savings calculator used: +15; battery page views: +5 each, limit 15; newsletter click: +3, limit 9.
- **Use:** A1 triggers a call task within the hour; A2 and A3 get the battery nurture; existing customers are excluded from this acquisition score and get the reactivation workflow instead.

### Company and deal scores

- Company fit or engagement scores (Marketing or Sales Hub) work for B2B borrowers in funding and lending; engagement for companies rolls up associated contacts' events with Sum, Average, Min or Max aggregation (HubSpot KB: build-lead-scores, association settings).
- Deal scores (Sales Hub only) combine deal properties and associated contact behavior, for example decision-maker attended a meeting in the last 14 days (HubSpot KB: build-lead-scores use cases).

## How to do it in HubSpot

1. Click **More** if shown, then **Marketing > Lead Scoring** (HubSpot KB: https://knowledge.hubspot.com/scoring/build-lead-scores).
2. **Create score** (or **Create score with AI**, contact AI scores need Marketing Hub Enterprise). Choose the object: Contacts (Marketing Hub only), Companies, Deals (Sales Hub only). Choose Fit, Engagement or Combined, then **Create**.
3. Name the score with a convention, for example `Contact | Funding | Combined | v1`.
4. Click **+ Add property group** (fit) and **+ Add event group** (engagement), or **Discover AI rules** to get suggestions from high-impact events (HubSpot KB: https://knowledge.hubspot.com/scoring/score-leads-based-on-high-impact-events). Set the **Score limit** and each group's limit.
5. For each event rule: event type, **Filter event**, optional timeframe and frequency, add or subtract points, **Score every time** or **Limit to**, and the **Decay scores** toggle.
6. Open the **Contacts** (or Companies or Deals) tab to choose which records are scored.
7. Open **Settings**: rename the score properties if needed (label, internal name, group), then **Score thresholds** to set the A/B/C and 1/2/3 bands.
8. **Test a contact**, **Preview distribution**, then **Review and turn on**.
9. Build the routing workflow on the threshold property (recipe 5 in `workflow-recipes.md`) and a saved view filtered to High for reps.

**Limit options conflict (flag):** the build-lead-scores KB lists score limits from -100/100 up to -10,000/10,000, while the build-combined-scores KB says customizing the maximum of a combined score is Marketing Hub Enterprise only, from 100 to 500. HubSpot Hacks shows combined limits per group and says you can go up to 10,000 (https://www.youtube.com/watch?v=ZKZT1QwGR8I at 2:13 to 2:29). Check what the account's editor allows before promising a scale.

**API and agent route:** we found no documented public endpoint for creating or editing lead score definitions. Score values are ordinary read-only properties, so agents can read them with the CRM objects and search APIs (watch the 5 requests per second search limit) and use them in segments and workflows. Building and changing the score itself is a UI task (computer use).

## Pitfalls

- Still relying on the frozen legacy score: segments and workflows that reference it will never change again. Search the account for the old property in segments, workflows, reports and views.
- Scoring opens heavily, so newsletter readers flood sales.
- No decay, so scores only go up and every old contact eventually becomes an MQL.
- Scoring customers in an acquisition score.
- Using "Lifecycle stage is MQL" as the only output, with no task or owner, so nobody acts.
- Tuning the score every week. Collect 60 to 90 days of outcomes first.
- Trusting vendor stats in tutorials (for example the 22 percent claim above) as benchmarks.

## Agent notes

- Check subscriptions first: contact scores need Marketing Hub Pro+; a Sales Hub-only portal can score companies and deals but not contacts.
- Before changing a live score, record the current rules (screenshot or written export), because the change recalculates every scored record and can push many contacts across a threshold at once. That can trigger routing workflows and emails. Pause or review dependent workflows first.
- Thresholds feed workflows. When you raise or lower a band, estimate how many records will newly qualify by previewing the distribution, and tell the operator.
- Read score properties through the API by their internal names from the score's Settings tab; do not assume `hubspotscore`, which is the legacy property.
- Keep sensitive fit data (credit band, income) only if the client has a lawful reason and consent to collect it; do not invent fields from enrichment for funding leads.

## Sources

- HubSpot KB: Overview of the lead scoring tool (updated 16 Nov 2026), https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool
- HubSpot KB: Build lead scores (updated 18 Nov 2026), https://knowledge.hubspot.com/scoring/build-lead-scores
- HubSpot KB: Build combined scores, https://knowledge.hubspot.com/scoring/build-combined-scores
- HubSpot KB: AI insights for high-impact events (updated 14 Aug 2026), https://knowledge.hubspot.com/scoring/score-leads-based-on-high-impact-events
- HubSpot KB: Legacy score properties and sunset dates, https://knowledge.hubspot.com/properties/set-up-score-properties-to-qualify-leads
- HubSpot Community: Legacy scoring sunset AMA (July 2025), https://community.hubspot.com/t/closed-ama-ask-us-anything-about-legacy-scoring-sunset-july-28-august-1/136797
- Video: HubSpot Hacks, HubSpot Lead Scoring Explained: Setup, Thresholds, and Sales Handoff (Jul 2026), https://www.youtube.com/watch?v=ZKZT1QwGR8I
- Video: On The Fuze, 2026 HubSpot Lead Scoring Tutorial (Mar 2026), https://www.youtube.com/watch?v=K2LUHYj0WSQ
- Video: Weidert Group, How To Use HubSpot's New Lead Scoring Tool (Jul 2025), https://www.youtube.com/watch?v=WilDbJzwqLg
