---
name: "gate"
description: "Prepare the human's gate request from an assembled change package."
disable-model-invocation: true
---
<!-- fiducial:begin -->
# Process: Gate

Prepare the human's gate request from an assembled change package.
Classification, authority and release approval are [R0534, R0535].

1. Open one tracker issue for the pending change and label it `human-gate`.
   Derive its body from the change package using the template below; re-derive
   any field that has drifted from its source.
2. Link the issue from the change package. Where the issue can be
   opened, confirm before presenting the change that it is open and linked.
3. Announce the pending gate in chat with the notification template below.
4. If the issue cannot be opened, present its derived body in chat in place of
   the issue pointer. The human's explicit go in chat then releases the change.
   Record the go and the derived body in the decision log and the change
   package, and open the issue afterwards, already closed, once the tracker is
   reachable.

For the Chief of Staff in decision sessions:

Take the `human-gate` issue as canonical for the existence and state of a pending gate, and the change package as canonical for its evidence.

## Issue body

~~~markdown
Intent: <from the change package>
Evidence summary: <from the change package>
Verification boundary: <from the change package>
Known gaps: <from the change package>
Blocked until a go: <the release or other gated action>
~~~

## Chat notification

`<change> is in the consequential class; gate: <issue pointer>. Go/no-go?`

Keep evidence in the issue body. When opening the issue failed, substitute
the full derived body for `<issue pointer>`.

Provenance: DEC-001280; R0551, R0552, R0553, R0558, R0560, R1039; retained judgment cited above.

## Definitions

**decision session** — A decision session triages, decides, and produces the artifacts that direct and record work — plans, subagent prompts, session records, tracker updates. It reads freely and writes those artifacts; the changes a plan specifies happen elsewhere, in the session that runs it. The boundary is role in the flow, not capability: a decision session may hold a clone and may commit.
<!-- fiducial:end -->
