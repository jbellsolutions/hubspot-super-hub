# CMS rules

Sources: the `landing-pages-website-blog` playbook, HubSpot's CMS developer docs in
`hshub docs`, and `docs/research/api-gotchas.md`.

## 1. Draft and live

- Website pages and landing pages: `pages@2026-09` (`/cms/pages/2026-09/site-pages`,
  `/landing-pages`). Blog posts: `posts@2026-09` (`/cms/blogs/2026-09/posts`). HubDB:
  `hubdb@2026-09`. Menus and knowledge base articles are in 2027-03-beta.
- Edits go to the draft (`.../draft` operations). Publishing is `.../draft/push-live` or
  `.../schedule` (HubDB: `.../draft/publish`): external, so `hshub` needs the digest.
- HubSpot's remote MCP can also write landing pages, website pages and blog posts
  (`manage_landing_page`, `manage_website_page`, `manage_blog_post`, `render_asset`). Use it
  for drafts with a person in the loop; publish only after approval either way.
- Evidence before asking to publish: preview links plus desktop and mobile screenshots
  (skill hubspot-browser).

## 2. URLs and redirects

- Changing a live slug breaks links and search rankings. Create the redirect first
  (`url-redirects@2026-09:post-cms-url-redirects`), then change the slug, then test the old
  URL.
- Domains: connecting a domain and its DNS records happens in the dashboard (Settings >
  Content > Domains & URLs) and at the DNS host; the API reads domain state.

## 3. Files

- Upload: `files@2026-09:post-files-files` (multipart) with `options.access` and either
  `folderId` or `folderPath`, not both. Private files need a signed URL.
- `DELETE` marks a file deleted but keeps its content privately; the GDPR delete removes it
  permanently within 7 days. Attach a file to a record through a note with
  `hs_attachment_ids`.

## 4. Themes, templates and modules

The source code API (`hshub ops "source code"`) reads and writes design manager files.
HubSpot's `hs` developer CLI is outside code: use it only after the owner says yes. Never
overwrite a theme file without saving the current version first.

## 5. Tier

Smart content and A/B tests on pages need Content Hub Professional or Enterprise (Marketing
Hub Professional gets smart content in email only); memberships and private content need
Content Hub or Service Hub Professional or Enterprise; AEO needs Marketing Hub Professional
or Enterprise or the standalone AEO subscription. Check before planning.

## 6. AEO

HubSpot's remote MCP has `get_aeo_metrics`, `manage_aeo_prompts` and
`manage_aeo_recommendations`; REST is `aeo@2027-03-beta` (beta). Prompt tracking is capped by
plan, so pick prompts that match what customers ask.

## 7. Content rules

- No AI-filled claims about rebates, lending terms, rates, prices or results: ask the client
  for the source and cite it.
- Forms on pages follow hubspot-marketing section 5 (test submission after every change).

## 8. Migrating GoHighLevel funnels

Inventory each funnel page's URL, form and conversion goal; rebuild one page; test the form,
tracking and redirect from the old URL; then repeat. Keep the GHL funnel live until the
HubSpot page is verified (see hubspot-migration).

## 9. Done means

Draft and preview links, screenshots, the redirect list tested, the approval quoted and,
after publishing, the live URL loaded as a logged-out visitor.
