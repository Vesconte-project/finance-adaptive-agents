# Evidence table and sentence checklist

## Evidence table

One row for each sentence that states a fact or a promise.

| id | sentence (each language) | class | evidence | breaks if | checked at |
| --- | --- | --- | --- | --- | --- |
| P-12 | "We keep server logs for 14 days" / … | code | `logging/config.ts:31`, provider setting read on screen | someone raises the setting; logs copied elsewhere | commit, date |
| P-19 | "We reply within one month" / … | person | operator agreed | operator is away | date |
| N-02 | "{operator name}, {address}" / … | operator | must confirm | — | open |

`breaks if` is the useful column. If it cannot be filled in, nobody has understood the sentence.

## Must-confirm list

Kind of fact, where it is printed, who can answer, answer, date. Usual kinds: legal identity and
contact details; contracts and data-processing terms signed with each provider; plan and region of
each account; settings visible only in a dashboard; who reads the contact mailbox; ages and
countries served; which language prevails; date in force.

## Sentences that are often nearly true

Patterns to test in any product.

| Draft sentence | What could break it | Look at |
| --- | --- | --- |
| "We store something only when you sign in" | A library writes on the first page load | A signed-out session in a clean browser |
| "This stays in your browser; our servers do not receive it" | The value travels in a header, a query string or a server render | The network record, not the storage code |
| "Your session lasts 7 days" | Activity renews it | Renewal code, and the lifetimes the server really sends |
| "The cookie is deleted after a year" | The validity ends, but the stored file or server row stays | Who deletes the row, and when |
| "It is kept until you delete it" | Browsers cap cookie lifetimes and clear script storage earlier | Current limits of each browser, with date |
| "You can do X with your account" | A flag opens it and a component further down refuses | The **last** component that can say no |
| "Write to us at …" | Another address in a machine-readable file or a form | Search all addresses in the repository |
| Same section in two languages | A qualifier exists in one of them | Read in pairs; a structure test passes |

## Third-party facts

A sentence about a provider ("stores data in the EU", "acts as our processor") rests on that
provider's document for **your** plan. Record document, version, plan and date. When two of the
provider's own documents disagree, the sentence stays on the must-confirm list.
