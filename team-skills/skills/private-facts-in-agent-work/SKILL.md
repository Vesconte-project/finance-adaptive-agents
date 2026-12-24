---
name: private-facts-in-agent-work
description: Use when agents prepare documents, forms, pages or files that need one real person's identity, address, tax number, contact details or family details. Keeps the values out of prompts, repositories, issues, searches, links and logs, says how real values may enter, and checks the whole surface before handover. Not for ordinary e-mail or contact lists, product user data, or scanning a repository for credentials.
---

# Keep a person's private facts out of agent work

The usual failure is small. An agent copies a private fact into a place that keeps it: a prompt, a
commit, a search query, a file name, a note to another agent. Nobody meant to publish it, and it
cannot be taken back.

**Evidence.** Working practice from one body of agent work. Nobody measured how often a value leaks
with or without it.

## While working

1. **Use placeholders from the first prompt.** `[NAME]`, `[ADDRESS]`, `[ID NUMBER]` in prompts,
   drafts, repositories, issues, commits and messages between agents. An agent that never
   receives a value cannot leak it. Ask for the *kind* of value ("is the address a home?") when
   that is all the work needs.
2. **Real values enter in one of two ways.** The person types them into a file that was delivered
   to them or, for a website, sets them in private server configuration. Do not ask for them in
   chat only to fill a blank. If a value arrives anyway, do not repeat it: write the placeholder
   from then on.
3. **By default nothing private leaves in a request.** No name, brand, domain, number or address in
   a search query, URL, form, user agent or issue title. Search for the rule, not for the person's
   case. The exception is one value to one destination that the person has approved.
4. **Know what publishes.** A public repository, its history, a preview link, a source map, a
   variable with a public prefix and any value imported by browser code are publication. Code
   comments and commit messages count too.
5. **A record brings its content with it.** An agent that opens an invoice, a ticket or a
   repository history has the names inside it in context. Read only what the person opened to you.
   Where it matters, the person redacts or exports it first.

## Before handing over

- **Check the whole surface**: the diff, file names, document metadata, screenshots (tabs, account
  menus), captured logs, and the notes other agents left in shared folders.
- **Look for the value and for its parts**: surname, postcode, last digits. The person runs that
  search locally, with the patterns kept out of logs and shell history; otherwise the search
  becomes the leak. The agent can search for shapes instead (e-mail, telephone, tax number,
  postcode) and report file and count, never the match.
- **Deliver as a file**, not as a link to a shared page, unless the person chooses the place.
- **Say what was not checked.**

If a value has already gone out, tell the person at once: where it is, since when, and who can see
it. Deleting the line does not remove it from the history, a cache or a log.
