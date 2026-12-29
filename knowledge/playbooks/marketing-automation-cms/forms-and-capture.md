---
title: "Forms and capture: HubSpot forms, non-HubSpot forms, conditional fields, spam and CTAs"
area: marketing-automation-cms
topics:
  - updated form editor vs legacy forms
  - conditional logic, progressive and dependent fields
  - non-HubSpot (collected) forms
  - "spam protection: reCAPTCHA, blocked domains, spam index"
  - form automations (simple workflows)
  - "CTAs: pop-ups, banners, slide-ins, embedded buttons"
  - legacy pop-up forms and legacy CTA status
tiers:
  - "Forms, embedding, reCAPTCHA and consent options: all plans"
  - "Block free email providers or specific domains: Marketing Hub or Content Hub Starter, Professional, Enterprise"
  - "Conditional logic in the updated editor: Marketing Hub or Content Hub Professional or Enterprise"
  - "Progressive and dependent fields: legacy form editor only (check the tier in the account)"
  - "Redirect a form to a scheduling page: Sales Hub or Service Hub Enterprise"
  - "Form automations: Free one email; Marketing Hub Starter one simple workflow per form up to 10 actions; Marketing Hub Pro+ several workflows per form"
  - "One CTA in many campaigns: Marketing Hub Professional or Enterprise (Nov 2026 update)"
sources:
  - https://knowledge.hubspot.com/forms/create-and-edit-forms
  - https://knowledge.hubspot.com/forms/use-progressive-fields-in-forms
  - https://knowledge.hubspot.com/forms/use-dependent-form-fields
  - https://knowledge.hubspot.com/forms/use-non-hubspot-forms
  - https://knowledge.hubspot.com/forms/non-hubspot-forms-faq
  - https://knowledge.hubspot.com/forms/convert-non-hubspot-forms-into-hubspot-forms
  - https://knowledge.hubspot.com/forms/prevent-spam-form-submissions
  - https://knowledge.hubspot.com/forms/verify-form-submissions-with-recaptcha-v3
  - https://knowledge.hubspot.com/forms/block-form-submissions-from-specific-email-domains
  - https://knowledge.hubspot.com/forms/form-automations
  - https://knowledge.hubspot.com/ctas/create-calls-to-action
  - http://knowledge.hubspot.com/ctas/add-ctas-to-your-pages
  - https://knowledge.hubspot.com/forms/pop-up-forms-faq
  - https://developers.hubspot.com/changelog/update-legacy-cta-sunset
  - https://developers.hubspot.com/changelog/update-for-legacy-cta-editor-sunset
  - https://community.hubspot.com/t/new-beta-form-editor-and-developer-functionality/115704
  - https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292
  - https://www.youtube.com/watch?v=5RNtNAGau8k
  - https://www.youtube.com/watch?v=jX6dRH-gNDg
  - https://www.youtube.com/watch?v=DG2Ow8TT450
  - https://www.youtube.com/watch?v=d_rVr9l-iUg
  - https://www.youtube.com/watch?v=1puVrT7jqwQ
updated: 2026-12-28
---

# Forms and capture

**Editor status (official):** HubSpot now has an updated form editor and the legacy editor. Progressive fields are "not supported in the updated form editor" (HubSpot KB: https://knowledge.hubspot.com/forms/use-progressive-fields-in-forms), and dependent fields are documented for the legacy editor only (https://knowledge.hubspot.com/forms/use-dependent-form-fields). In the updated editor, conditional logic does the job of dependent fields (https://knowledge.hubspot.com/forms/create-and-edit-forms). Forms built in the new editor also drop legacy developer features: custom embed code options, global form events and jQuery manipulation (HubSpot Developer Community, Sept 2024: https://community.hubspot.com/t/new-beta-form-editor-and-developer-functionality/115704). Tutorials that show progressive fields in the old form editor are legacy UI.

## What good looks like

1. **Ask only what the next step needs.** Consultant (Amplexo): for inbound demo or quote requests, cut the form to a work email and enrich the rest, then call fast (https://www.youtube.com/watch?v=d_rVr9l-iUg at 2:21). Consultant (On The Fuze) quotes big gains for forms under five fields and a bounce spike when you ask for a phone number (https://www.youtube.com/watch?v=DG2Ow8TT450 at 12:34); treat those numbers as unverified, the direction is the useful part. Why: each extra field costs conversions; the CRM can collect the rest later.
2. **Use conditional logic to keep long forms short for each visitor.** Official: show or hide fields, text, images, headings and form steps, or redirect after submission; up to 200 rules with 10 conditions each; it cannot be applied to reCAPTCHA, email consent or legacy data privacy elements (HubSpot KB: https://knowledge.hubspot.com/forms/create-and-edit-forms). Why: one form can qualify funding type or solar property type without showing every question.
3. **Turn on layered spam protection.** Official: use reCAPTCHA (v2 challenge or v3 invisible) for bots, block free or disposable email providers and specific domains for low-quality leads, and review the spam submissions index, which keeps spam out of your contacts (HubSpot KB: https://knowledge.hubspot.com/forms/prevent-spam-form-submissions and https://knowledge.hubspot.com/forms/verify-form-submissions-with-recaptcha-v3). The reCAPTCHA sensitivity setting applies to all forms using it. Why: spam contacts inflate marketing contact billing and wreck reports.
4. **Do not block free email domains on consumer forms.** Blocking needs Marketing Hub or Content Hub Starter+ and makes visitors enter a different address (HubSpot KB: https://knowledge.hubspot.com/forms/block-form-submissions-from-specific-email-domains). Why: homeowners and many small-business borrowers use Gmail; blocking them throws away real leads. Use blocking on B2B-only forms or for disposable domains.
5. **Capture consent on the form, per subscription type.** Add the email consent element for the right subscription type (for example Newsletter) and keep the privacy text. Consultant (HubSpot Excellence): attach subscription types to sign-up forms (https://www.youtube.com/watch?v=1puVrT7jqwQ at 5:14). Why: consent evidence lives on the contact and drives who can be emailed. See `marketing-contacts-and-compliance.md`.
6. **Every form has an owner, a follow-up and a destination.** Official: Free sends one email per form; Marketing Hub Starter allows one simple workflow per form with up to 10 actions; Starter or above without Marketing Hub gets three actions; Marketing Hub Pro+ allows several workflows per form with unlimited actions (HubSpot KB: https://knowledge.hubspot.com/forms/form-automations). Consultant (On The Fuze): for a lead magnet, the form submission workflow sends the asset almost instantly (https://www.youtube.com/watch?v=DG2Ow8TT450 at 14:17 to 14:57). Why: a form with no follow-up wastes peak intent.
7. **Prefer native HubSpot forms; use non-HubSpot forms only when you must.** Official limits of non-HubSpot forms: depends on the tracking code loading; a submit click with failing validation creates partial plus complete submissions; all submissions from the same cookie go to one contact even with different emails; the form must be static HTML inside `<form>` tags, not in an iframe, without JavaScript bound to submit, and present at page load; single-page apps usually fail; 10,000 non-HubSpot forms per account (HubSpot KB: https://knowledge.hubspot.com/forms/use-non-hubspot-forms and https://knowledge.hubspot.com/forms/non-hubspot-forms-faq). Why: the cookie rule can merge two people into one contact. You can convert an external form into a HubSpot form with the same fields (https://knowledge.hubspot.com/forms/convert-non-hubspot-forms-into-hubspot-forms).
8. **Use the CTA tool for pop-ups, banners and slide-ins.** Official: legacy pop-up forms are sunset; from 4 Jun 2025 they could not be created or edited and from 15 Aug 2025 live ones were unpublished automatically (HubSpot KB: https://knowledge.hubspot.com/forms/pop-up-forms-faq). The CTA tool has a Pop-ups tab (banner, pop-up box, slide-in) and an Embeds and Buttons tab (embedded, embedded image); external sites need the tracking code or the WordPress plugin; up to 100 embedded CTAs per page (HubSpot KB: https://knowledge.hubspot.com/ctas/create-calls-to-action and http://knowledge.hubspot.com/ctas/add-ctas-to-your-pages). Consultant (Yodelpop Marketing): drag a form module into a pop-up and create the form inside the pop-up tool (https://www.youtube.com/watch?v=jX6dRH-gNDg at 1:19 to 2:12). Why: pop-ups with an embedded form are the fastest newsletter growth lever on a small site.
9. **Place the form where the decision happens.** Consultant (On The Fuze): for lead magnets, put the form above the fold on desktop and right under the hero on mobile, followed by social proof (https://www.youtube.com/watch?v=DG2Ow8TT450 at 10:48). Why: visitors should not hunt for the form.
10. **Name and organize forms by purpose.** Pattern: `[Site] | [Purpose] | [Version]`, for example `Acme | Battery quote | v2`. Why: workflow triggers, attribution and spam reviews all depend on knowing which form is which.

## Use cases

- **Funding business, application form (multi-step):** step 1 email, name, mobile; step 2 funding type (dropdown); conditional logic shows "Monthly revenue", "Time in business" and "Industry"; step 3 amount requested and consent. reCAPTCHA v3 on; do not block free domains; disposable domains blocked. Workflow: recipe 1 speed-to-lead. Redirect qualified answers to a meetings page (Sales or Service Hub Enterprise for native redirect to scheduling page; otherwise send the booking link by email).
- **Solar installer, battery quote form:** postcode, homeowner yes/no, property type, current solar yes/no; conditional logic reveals "Existing inverter brand" only if solar is yes; thank-you page with the next steps and a booking link. Out-of-area postcodes still submit but get a polite "we don't service your area yet" redirect.
- **Solar installer, newsletter pop-up:** CTA pop-up box after a scroll or time trigger on blog posts, with a two-field form (email, first name) and Newsletter consent; recipe 13 sends the welcome.
- **Existing WordPress or GoHighLevel forms during migration:** turn on non-HubSpot form capture only as a stopgap; plan to replace with embedded HubSpot forms (On The Fuze shows the three ways to publish a form: HubSpot page, embed code, or shareable link: https://www.youtube.com/watch?v=5RNtNAGau8k at 5:36).

## How to do it in HubSpot

- **Create a form:** click **More** if shown, then **Marketing > Forms** > **Create form**; build in the updated editor; use the Style tab for colors, fonts and buttons (On The Fuze, 5RNtNAGau8k at 4:25); add conditional logic rules (Marketing or Content Hub Pro+); set the thank-you message or redirect; publish by HubSpot page module, embed code or share link (HubSpot KB: https://knowledge.hubspot.com/forms/create-and-edit-forms).
- **Spam settings:** Settings > **Marketing > Forms** > **Submissions Settings** tab for reCAPTCHA sensitivity (HubSpot KB: https://knowledge.hubspot.com/forms/verify-form-submissions-with-recaptcha-v3); blocked domains per form or at account level (HubSpot KB: https://knowledge.hubspot.com/forms/block-form-submissions-from-specific-email-domains). Nov 2026: you can hide the reCAPTCHA badge, and a statement shows instead (all hubs and tiers) (HubSpot Community product updates: https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292).
- **Form automations:** open the form, Automation tab, add the follow-up email or simple workflow actions (HubSpot KB: https://knowledge.hubspot.com/forms/form-automations).
- **Non-HubSpot forms:** Marketing > Forms, non-HubSpot forms settings, turn on collection for the domain; then review each captured form's field mapping (HubSpot KB: https://knowledge.hubspot.com/forms/use-non-hubspot-forms).
- **CTAs:** Marketing > CTAs (Yodelpop shows the CTAs menu at 0:34) > **Create** > Pop-ups or Embeds and Buttons > template > edit, set targeting and display triggers > publish (HubSpot KB: https://knowledge.hubspot.com/ctas/create-calls-to-action).
- **Legacy CTAs:** HubSpot first said new CTAs could not be made in the legacy editor from Q1 2025 and that existing legacy CTAs keep working with analytics (https://developers.hubspot.com/changelog/update-legacy-cta-sunset). The later changelog says the editor sunset dates (1 Sep and 30 Nov 2025) were postponed and both editors stay available until a new timeline (https://developers.hubspot.com/changelog/update-for-legacy-cta-editor-sunset). Build all new CTAs in the new tool regardless.
- **API route:** the Forms API (legacy v3 paths become unsupported in Sept 2027; check the date-versioned Forms endpoints for new builds) can create forms and submit data server-side, which is the reliable route for custom or single-page-app sites instead of non-HubSpot form capture. Submissions sent through the API should include the page URL, page name and the visitor's `hubspotutk` cookie so analytics and attribution work.

## Pitfalls

- Following progressive-field or dependent-field tutorials on a form built in the updated editor.
- Turning on "Always create contacts for new email address" and expecting progressive fields to work (they cannot be used together) (HubSpot KB: https://knowledge.hubspot.com/forms/use-progressive-fields-in-forms).
- Custom JavaScript that relied on legacy global form events breaking after a form is rebuilt in the new editor.
- Non-HubSpot forms on a shared office computer merging submissions from several people into one contact.
- Blocking Gmail on a consumer lead form.
- Pop-ups that fire immediately on mobile and cover the page.
- Forgetting the thank-you path: the visitor's intent is highest right after submitting (On The Fuze, DG2Ow8TT450 at 24:59, mistake 4).

## Agent notes

- Check which editor a form uses before editing; legacy and updated forms have different features and APIs.
- Publishing a form, CTA or pop-up is externally visible on the client's site. Get approval, preview on mobile, and test-submit once with an internal address, then delete or mark the test contact.
- Changing reCAPTCHA sensitivity applies to all forms; tell the operator.
- After any form change, run a test submission and confirm: contact created or updated, consent recorded, workflow enrolled, owner notified.
- When migrating from GoHighLevel, map each GHL form field to an existing HubSpot property before rebuilding; do not create duplicate properties for "Phone 2" style fields without checking.
- For spam spikes, look at the spam submissions index first; do not delete contacts in bulk without an export and approval.

## Sources

- HubSpot KB: Create and customize forms (updated editor), https://knowledge.hubspot.com/forms/create-and-edit-forms
- HubSpot KB: Progressive fields (legacy forms), https://knowledge.hubspot.com/forms/use-progressive-fields-in-forms
- HubSpot KB: Dependent fields (legacy editor), https://knowledge.hubspot.com/forms/use-dependent-form-fields
- HubSpot KB: Use non-HubSpot forms, https://knowledge.hubspot.com/forms/use-non-hubspot-forms
- HubSpot KB: Non-HubSpot forms FAQ, https://knowledge.hubspot.com/forms/non-hubspot-forms-faq
- HubSpot KB: Convert non-HubSpot forms, https://knowledge.hubspot.com/forms/convert-non-hubspot-forms-into-hubspot-forms
- HubSpot KB: Prevent and filter spam in form submissions (Aug 2025), https://knowledge.hubspot.com/forms/prevent-spam-form-submissions
- HubSpot KB: reCAPTCHA v3 and sensitivity (Sep 2026), https://knowledge.hubspot.com/forms/verify-form-submissions-with-recaptcha-v3
- HubSpot KB: Block email domains (Sep 2026), https://knowledge.hubspot.com/forms/block-form-submissions-from-specific-email-domains
- HubSpot KB: Form automations, https://knowledge.hubspot.com/forms/form-automations
- HubSpot KB: Create CTAs, https://knowledge.hubspot.com/ctas/create-calls-to-action
- HubSpot KB: Add CTAs to your content, http://knowledge.hubspot.com/ctas/add-ctas-to-your-pages
- HubSpot KB: Pop-up forms (legacy) FAQ, https://knowledge.hubspot.com/forms/pop-up-forms-faq
- HubSpot Developers changelog: Legacy CTA sunset (revised Mar 2025), https://developers.hubspot.com/changelog/update-legacy-cta-sunset
- HubSpot Developers changelog: Legacy CTA editor sunset postponed, https://developers.hubspot.com/changelog/update-for-legacy-cta-editor-sunset
- HubSpot Developer Community: New form editor and developer functionality (Sep 2024), https://community.hubspot.com/t/new-beta-form-editor-and-developer-functionality/115704
- HubSpot Community: Product updates for November 2026, https://community.hubspot.com/t/hubspot-product-updates-for-november-2026/166292
- Video: On The Fuze, HubSpot Beginner's Tutorial: Create and Customize Forms, https://www.youtube.com/watch?v=5RNtNAGau8k
- Video: Yodelpop Marketing, HubSpot CTA tool for pop-ups, banners and slide-ins, https://www.youtube.com/watch?v=jX6dRH-gNDg
- Video: On The Fuze, How To Create a Landing Page on HubSpot (2026), https://www.youtube.com/watch?v=DG2Ow8TT450
- Video: Amplexo, speed-to-lead, https://www.youtube.com/watch?v=d_rVr9l-iUg
- Video: HubSpot Excellence, Email Marketing Tutorial 2026, https://www.youtube.com/watch?v=1puVrT7jqwQ
