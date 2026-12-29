# Marketing rules

Sources: the `marketing-automation-cms` playbooks (email, contacts and compliance, forms,
campaigns, lead scoring, ads, social and chat), HubSpot's developer docs and KB in
`hshub docs`, and `docs/research/api-gotchas.md`.

## 1. What counts as external

Sending or scheduling email, publishing a form, CTA, pop-up, page or social post, enrolling
contacts, changing subscription status, launching or changing ads, turning on a chatflow or
an AI agent. In `hshub` these operations carry `external: true` and need `--confirm` with the
dry-run digest; the digest is not approval, the owner's yes is.

## 2. Marketing contacts and billing

- Only marketing contacts receive marketing email. Imports should arrive as non-marketing
  unless the owner decides otherwise.
- Setting contacts as marketing, raising the maximum or importing with marketing status can
  move the account to a higher contact tier until renewal. Show the count and the tier impact
  first; never set contacts as marketing in bulk on your own.

## 3. Consent and subscriptions

- Every contact needs a recorded consent basis (source, timestamp, wording); keep one
  subscription type per purpose.
- Communication preferences API: `subscriptions@2026-09` (definitions, status batch read and
  write, unsubscribe all). Status writes and unsubscribes are external and legally loaded:
  approval only, and never resubscribe someone who opted out.
- US: CAN-SPAM covers one-to-one commercial email too. Australia: the Spam Act needs
  consent, unsubscribes processed within 5 business days and links that work for 30 days;
  win-back email to former customers without consent has drawn ACMA penalties.
- Bought, rented or appended lists are banned by HubSpot's policy. This is the main risk for
  lending lead lists: call tasks only unless consent covers the business.

## 4. Marketing email

- Drafts: `marketing-emails@2026-09:post-marketing-emails` needs at least `name`, `subject`
  and `templatePath`; use `folderIdV2`. Not for one-to-one sales email (log those as email
  activities; see hubspot-sales).
- Publishing (`...-emailid-publish`) sends or schedules for real and needs Marketing Hub
  Enterprise or the transactional email add-on; most sends to segments happen in the UI.
- Before any send: a test to an internal address with a screenshot of the preview, the
  recipient count after exclusions compared with the segment size, the sending domain fully
  authenticated (SPF, DKIM, DMARC; treat "partially authenticated" as a blocker), and recent
  sends below HubSpot's suspension thresholds (5 percent hard bounces, 0.1 percent spam
  reports, 3 percent unsubscribes). Stop and tell the owner if any is close.
- Transactional email (`*single-email/send`) is an add-on and is external.

## 5. Forms

- There is no forms API in 2026-09. HubSpot's spec index labels Forms v3 as the latest and
  has a 2027-03-beta Forms API. Only legacy-editor forms can be changed through the API;
  forms built in the updated editor are read-only there (PATCH and PUT return 403).
- Server-side submissions go through the legacy v3 submit endpoint with the page URL, page
  name and the visitor's `hubspotutk` cookie, or attribution breaks.
- Check which editor a form uses before editing. Progressive and dependent fields are
  legacy-only; the updated editor uses conditional logic.
- After any change: one test submission with an internal address, then confirm the contact
  was created or updated, consent recorded, workflow enrolled and owner notified; delete or
  label the test contact.

## 6. Campaigns and attribution

- The campaigns tool shuts down on 1 Feb 2027 and moves to Marketing Studio. Inventory
  campaigns first (names, dates, UTM values, assets). HubSpot's remote MCP has
  `manage_campaign_objects`, `read_campaign_data` and `get_campaign_attribution_reports`.
- Creating a campaign is internal; publishing its assets is external. Never change a live
  campaign's UTM value without telling the owner.
- Deal and revenue attribution need Marketing Hub Enterprise. Current models: first touch,
  last touch, linear, time decay and empirical (older videos teach U, W and J shapes).

## 7. Lead scoring

- Contact scores need Marketing Hub Professional or Enterprise; a Sales Hub-only portal can
  score companies and deals, not contacts.
- API: `lead-scoring@2027-03-beta` (beta). Publishing a score draft recalculates every scored
  record and can push many contacts across a threshold at once, firing routing workflows and
  emails: record the current rules, preview the distribution and pause dependent workflows
  first. Read score properties by the internal names on the score's Settings tab; do not
  assume `hubspotscore` (legacy).

## 8. Ads, social, chat, AI agents

- Ads spend real money and audience syncs send personal data to ad networks: read-only
  reporting and audience preparation unless approved. Auto-tracking defaults disagree between
  sources; check the toggle in the account.
- Social has no public REST API. Use HubSpot's remote MCP (`get_social_channels`,
  `read_social_posts`, `manage_social_posts`, `get_social_post_analytics`); draft, then
  schedule only after approval.
- Chatflows and the customer or inbound agent are public: preview test, check the HubSpot
  Credits balance, start in review modes (see hubspot-ai).

## 9. Done means

A draft link or preview screenshot, the exact recipients and counts, the approval quoted, and
for anything sent, the send record and first results read back.
