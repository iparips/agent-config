# Acceptance Criteria Format

The checks a person runs to know the feature works. One file per spec, written
against the requirements once the decisions are settled, then revisited when the
design's unit-test plan says what the suite already covers.

It is the only home for acceptance criteria. Requirements carry no Test
Scenarios section, and the build order carries no Verifying section: both move
here, so there is one answer to "how do I know it works" rather than three.

## Location

`4-acceptance-criteria.md` in the spec folder: after the decisions it rests on, and before the
design. These checks verify the requirements, so they belong beside them; the
design carries its own unit-test plan, per
[../design/unit-tests-format.md](../design/unit-tests-format.md).

## What Belongs Here

Key checks only, three to six. The bar is that a person has to do it: the unit
suite cannot reach the thing, or can reach it but cannot judge the result.

Typical reasons a check lands here:

- It needs a real service, key or account that a test double stands in for.
- It needs a device, a platform, or a permission prompt.
- The outcome is a judgement rather than an assertion: whether a model behaved
  sensibly, whether a meter is legible, whether a delay feels wrong.
- It crosses the whole system, where a unit test sees one hop.

What does not belong: anything the suite already asserts. A manual step
restating a unit test is a step nobody runs twice.

## Shape

An h2 for the setup shared by every check, then one h3 per check, naming the
behaviour asserted. Under each, a fenced `gherkin` block.

````markdown
## Setup

- A folder with at least one markdown note
- A configured API key

### An empty tab unbinds the session

```gherkin
Given a session bound to a note
When  the user opens a tab holding no file
Then  the panel header names no note
```
````

- Given / When / Then, with And or But for extra clauses. No `Scenario:` or
  `Feature:` lines - the heading is the name.
- One behaviour per check; split a compound Then into two checks.
- Write the When as something a person does, not something a class is called
  with. A tester follows it without knowing the codebase.
- Where a check needs setup the others do not, that goes in its Given rather
  than the shared list.

Numbered steps are for a procedure with an order that matters and no single
assertion. Prefer Gherkin: it scans, and the Then is the thing being claimed.

## Platforms

Where behaviour differs by platform, say which platforms a check runs on and
what differs. Do not repeat the same check three times: one check, a line naming
the platforms, and a line on what would differ if one fails.

## What Failure Means

Where a check has a known likely cause, name it in one line under the expected
result. A tester who sees a frozen meter and reads "this is a suspended audio
context, not a dead microphone" reports something useful; one who does not files
"meter broken".

Only where the cause is genuinely known from the design or an assumption. A
guess here costs more than silence.

## Length

The text-generation skill's file limit, as for every other artefact. A file
near it has usually drifted into a test plan, and the unit test plan in the
design already owns that level.
