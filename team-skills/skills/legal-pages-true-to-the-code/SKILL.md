---
name: legal-pages-true-to-the-code
description: Use when writing, reviewing or publishing the privacy policy, cookie page, terms, legal notice or similar public pages of a website or app, or when checking whether a code or provider change makes a sentence on such a page false. Treats each sentence as a claim to prove in code or with the operator, keeps unfinished pages from being served, and compares language versions. Not for deciding which pages the law requires, and not for internal policies or marketing copy.
---

# Make every sentence on a legal page true

A legal page written from a template describes a product that does not exist. A page written from
the code goes wrong more quietly: each sentence is nearly true. This Skill treats every sentence
as a claim with evidence, makes it impossible to serve an unfinished page by accident, and ties
the page to the pull request that changes the behaviour.

**Evidence.** Reviews of drafts against code, settings and live provider responses. The record is
private. The examples here and in
[references/sentence-checklist.md](references/sentence-checklist.md) are patterns to test in any
product and describe none. How often they occur is not known.

## 1. Inventory what happens, then write

Three sources, because each one misses what another shows:

- **Code**: every write to a cookie, local storage, database, log or third party; every deletion
  and its schedule; every form field; every place that can refuse a request.
- **Configuration**: provider regions, retention settings, backup schedules, flags, feature keys.
- **What really arrives**: storage and network recorded in a browser, signed out and then signed
  in, or at least the provider's live response. Reading the code misses what a library sets by
  itself.

Use live systems, dashboards and accounts only where access was given, with a test account, and
keep personal data and secrets out of the notes. What you could not open goes on the must-confirm
list below as unverified. An item found in one source and missing in the others is an open
question, not a detail.

## 2. Put each sentence in one of four classes

| Class | Example | What it needs |
| --- | --- | --- |
| The code proves it | "We delete unused exports after 30 days" | File and line, or the setting, plus the test that would fail |
| A person must keep it | "We answer within 10 days" | Someone able to do it alone, on a bad week. Otherwise weaken it |
| Only the operator knows it | Company name, address, which contract was signed | A row on the **must-confirm list**. Never invented, never "typical" |
| The law gives it | A right of the reader, where to complain, a legal basis | The article in force and the date it was read. Not opened: must-confirm list |

Keep the table beside the draft (template in the reference), outside public repositories if it
names internal settings or contracts. Ask the operator about a sentence that fits no class;
usually it promises nothing and can go. Expect a long must-confirm list. Publishing before it is
answered is publishing guesses.

## 3. Distrust the words that promise more than the code

*at most, never, all, only, always, encrypted, deleted, not received, anonymous, on every page.*
For each one, look for the case that breaks it: copies, logs, renewals, signed-out visitors, a
component further down that refuses. The reference lists pairs to test. Weaken the sentence or
change the code; do not leave the gap for later.

## 4. Make the unfinished page impossible to serve

Three outcomes, on any stack: a draft cannot be reached by the public; a missing operator detail
blocks publication; a published version can be traced. An application with its own build can do it
as below. On a CMS or a static site, find the equivalent, and do not add infrastructure without
agreement.

- Each document has a version and a state. Production serves **published** only. A draft returns
  "not found" and nothing links to it. Previews show it with visible stand-in values.
- Operator details live in server configuration, read in one place. A missing required value keeps
  the page closed; an unknown placeholder is an error. An optional value removes its whole line,
  so no "Phone: " is left hanging. Client code cannot import the documents or these details.
- Keeping a page that prints a person's identity out of search results limits discovery; the page
  is still public. First read the identification rule in force: some require easy and permanent
  access, and whether hiding the page from search satisfies them may be open. Keep a visible link
  in any case.
- The text of a published version does not change. A test holds its hash; a correction is a new
  version with a date. The operator may still withdraw a page that exposes someone.
- Run the checks over drafts too. While nothing is published, a test that loops over published
  documents checks nothing and passes.

## 5. Check the languages against each other

If there is more than one language, a parity test can compare sections, links and placeholders. It
cannot see that "for signed-in users" exists in one of them only: same shape, different promise.
So one reader goes through the pair sentence by sentence, looking for qualifiers, numbers,
negations and dates. State which version prevails, and check that the law lets you choose.

## 6. Keep it true afterwards

- A pull request that changes a described behaviour updates the sentence in the same pull
  request. Reviewers ask: which sentence does this change make false?
- When one sentence is corrected, search for the same claim in every other place: the other
  language, the other documents, footers, forms, e-mails, the FAQ, and machine-readable files such
  as `security.txt`. A contact address corrected on the page and not in the file is a new error.
- Look again when a provider changes its terms or a library changes major version.

## Before publishing

A review returns the table, the sentences that fail with a replacement for each, and the
must-confirm list. Publishing is the operator's decision. Before it:

- Every must-confirm row has an answer from the operator, in writing.
- Every class-one sentence has its evidence at the commit being deployed.
- The production build was opened: published pages answer, drafts do not, no stand-in is visible.
- Someone who did not write the pages, or a separate pass if there is nobody, read them for untrue
  sentences, not for style.

This Skill does not say which pages or statements a country requires. Take that from the primary
texts in force, or from a professional.
