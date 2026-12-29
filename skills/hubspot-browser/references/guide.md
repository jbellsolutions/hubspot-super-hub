# Computer execution

Status: general procedure built from HubSpot's knowledge base and developer docs. No
selectors, coordinates or signed-in flows in this package have been live-verified on a
specific account. Capture evidence when you validate them.

1. **Discover your tools.** Use the browser or computer-use tools actually configured in
   this session. Do not invent tool names.
2. **Sign in as the right person.** Use the existing logged-in browser profile when one
   exists. For login, SSO, two-factor codes, passkeys or CAPTCHA, hand the step to the
   account holder. Never bypass a challenge or copy cookies or tokens out of the browser.
3. **Confirm the account.** The portal ID is in the URL right after the tool name
   (`app.hubspot.com/contacts/12345678/...`). The account menu (top right, account name)
   shows the account name and Hub ID and lets the user switch accounts. Partner and agency
   users often see many portals: check before every session, and after any redirect.
   EU-hosted accounts use `app-eu1.hubspot.com` (set `HSHUB_APP_HOST`).
4. **Get the route.** `hshub open PAGE --id RECORD_ID` gives the URL, the menu path and the
   matching help articles. `https://app.hubspot.com/l/...` short links open the right page
   in whichever account the user is signed into: confirm the Hub ID after they load.
5. **Read before acting.** Search the archive for the task (`hshub docs search "..."
   --kind kb`) and read the article. HubSpot renames menus regularly (Lists became Segments,
   Commerce became Revenue, Breeze became Agents, new workflows moved to Agent Hub).
6. **Prefer roles and labels.** Use accessibility roles, labels and visible text for
   clicks and typing. For canvases (workflow editor, email and page editors) use fresh
   screenshots and re-take one after every navigation or layout change. Never reuse old
   coordinates.
7. **One meaningful action at a time.** Act, wait for the visible result, check it, then
   continue. Many HubSpot panels slide in from the right and autosave; others need an
   explicit Save, Apply, or Review and publish.
8. **Save and publish deliberately.** Draft, Save, Publish, Turn on and Schedule are
   different states. Turning on a workflow can enroll existing records if that option is
   chosen; publishing a page or sending an email is externally visible. Get the user's
   go-ahead for those unless the task already authorized them.
9. **Read back.** Reload the resource and compare values with what you intended. Capture
   the URL, the resource ID and its state (draft, published, on or off, scheduled).
10. **Test end to end** with a controlled test record and check the evidence HubSpot keeps
    (record timeline, workflow history, email send details, submissions).

## Bulk actions in index views

Index pages (contacts, companies, deals, tickets, custom objects) allow selecting all
matching records and then editing a property, assigning an owner, enrolling in a
sequence or workflow, exporting or deleting. Before any bulk action:

- Apply the filters, then read the record count HubSpot shows and compare it with the
  task. "Select all N records" can be far more than the visible page.
- Prefer the API (batch endpoints) for edits over a few hundred records: it is
  reproducible and leaves a precise task record.
- Deleting records sends them to the recycling bin, where they can be restored for a
  limited period; merges cannot be undone. Get explicit approval for deletes and merges.

## Recovery

If an action seems stuck, take a screenshot and read the state before retrying. Search
for the resource by name before creating another one. Resume partially built
resources instead of duplicating them. If a save, publish or send outcome is uncertain,
check the resource's history or status first. If a menu or button is missing, stop the
dependent step and report exactly what you saw (it is usually a permission, seat or
subscription limit). Never switch to an unrelated account to make it appear.

Use one browser profile per portal and person. Scale data work through the API, not
dozens of tabs.
