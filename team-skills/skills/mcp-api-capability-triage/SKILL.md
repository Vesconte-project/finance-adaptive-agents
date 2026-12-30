---
name: mcp-api-capability-triage
description: Diagnose a task where an MCP connects but lacks the needed account operation, a service API call fails and it is unclear whether access, credential, account or authorization is the cause, or a provider accepts a credential in one client or account setup and refuses it in another. Choose between an exposed MCP tool, official CLI, and documented API without confusing connectivity, capability, credentials, or authorization.
---

# Choose the actual service access path

An MCP connection proves that a server answered the client, not that it can read or
change the resource the task needs. A configured credential proves neither access
nor permission for a particular operation.

## Resolve the operation before choosing a tool

1. Name the exact resource, instance or environment, and read or write operation.
   Inspect the live MCP tool inventory and schemas. A documentation or SDK-snippet
   tool is not an account-data tool. Capabilities can change; do not rely on a
   remembered list.
2. Prefer an exposed service MCP operation when it covers the task. Otherwise check
   the provider's current CLI and official API documentation for that operation.
   Use the same user-granted scope; a different transport does not widen authority.
   Do not fabricate an endpoint, infer that a secret grants dashboard access, or
   reuse a Development credential against Production.
3. Keep credentials outside repositories. Pass a secret through a protected process
   environment or supported secure input, not a command-line argument or pasted
   tool output. For a read, return only the fields needed to answer the question.
   For a write, inspect the target first and read it back afterward.

## Separate the failure layers

- **Tool absent:** the MCP server does not expose this operation; use an authorized
  documented path or report the capability gap.
- **Network/DNS/TLS failure:** distinguish a confirmed failure before dispatch from
  a timeout or disconnect after a request may have been sent. A sandbox failure
  does not establish that the key or API is invalid. If a write may have reached
  the target, its outcome is **unknown**: reconcile the exact resource or use the
  operation's documented idempotency mechanism before retrying. Without either,
  stop and report the uncertainty. Retry through a different network path only
  within the task's existing authorization; a transport change does not widen it.
- **HTTP 401/403:** check credential, instance, scope, and provider permissions;
  do not automatically rotate or broaden access.
- **HTTP success with wrong data:** confirm instance/environment and resource IDs.
  A valid Development response does not describe Production.
- **Write accepted but effect unclear:** inspect the exact resource and dependent
  deployment/runtime state. Report an unverified result if readback is unavailable.

## When one client works and another is refused

A provider can decide by account, by balance type and by which client the request
says it is. The error may name only one of these. Before rotating a key or asking the
user for a new one:

1. **Compare first.** If any client works with this provider, compare it with the
   failing one: credential type, account or organization, and the names of the
   settings and environment variables each has. Do not print values.
2. **Test the credential alone.** If the task already covers the operation and its
   cost, send one minimal read or cheapest request from the official API path. Success
   clears the credential for that request only. Without that authorization, ask or
   continue with steps 1 and 4.
3. **Inspect the refused request safely.** Prefer the client's own debug output. Use a
   local, authorized capture only if needed. Keep header and field names, drop
   credentials, cookies, message content and unrelated account data, and delete the
   capture afterwards. If that is not possible, stop at the comparison.
4. **Read the provider's rules for that client.** Included or promotional credit can
   exclude products that purchased credit covers.
5. **Confirm with a control.** Only when the operation and the cost of every repeat are
   authorized, repeat an unchanged request that works and vary one optional field at a
   time, because balances and limits can change between attempts. Use reads or
   side-effect-free calls. Do not replay a write as a control unless documented
   idempotency or an authorized isolated environment contains its effect. One changed
   response is only a possible cause.

Do not present a request as another client to get around a refusal. A setting that
changes the declared client can change which balance pays. Report it as an option only
after checking whether the provider allows it, say so when that is unconfirmed, and
leave the choice to the account owner alongside the supported ones, such as another
credential type or purchased credit.

Example, observed in December 2026: a valid key returned "credit balance is too low"
in one chat client while direct API calls passed. The balance was included monthly
credit, which the provider's
[help page](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)
excluded from that kind of client. Replacing the key changed nothing; comparing it
with a working account setup found the difference. Recheck current rules.

In one observed September 2026 Clerk setup, the official Clerk MCP exposed only
documentation and SDK snippets, while the official CLI's `api` command reached the
Backend API with a Development secret. This is an example of a capability boundary,
not a permanent claim about Clerk MCP or proof of Production access. Reinspect the
available tools and keys in the target workspace.

This Skill does not authorize credential changes, external writes, or production
operations. Apply the target repository's rules and the user's granted scope.
