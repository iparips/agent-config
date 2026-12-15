---
created: 2026-12-15
updated: 2026-12-15
---

# Design: Trimming The Sdd Route

## Goal

After a small feature's acceptance criteria, the model suggests skipping the design and waits for a yes. A build with no design follows the requirements, and its review still runs and checks against them.

The change is text in two skills. The replacement text lives in the topic files:

- [3-sdd-build-text.md](3-sdd-build-text.md) - the sdd edits a design-less build and its review read
- [4-sdd-routing-text.md](4-sdd-routing-text.md) - the size scale, the sizing stop and the index value
- [5-code-review-text.md](5-code-review-text.md) - every edit to the code-review skill's Self-Review and its template
- [6-unit-tests.md](6-unit-tests.md) - a paper run of each changed workflow
- [7-decisions.md](7-decisions.md) - D3 to D5, closed by this design

## Behaviour Change

| Concern                               | Today                                     | New                                                                                        |
|---------------------------------------|-------------------------------------------|--------------------------------------------------------------------------------------------|
| Sizes                                 | Simple or complex, a list in the glossary | Small, simple or complex: one list read at two thresholds, in references/feature-size.md   |
| Sizing a small feature                | One line saying simple                    | One line saying small, suggesting the design be skipped, then a wait for the user's answer |
| Stops in the requirements stage       | Decisions, then parked findings           | Decisions, the skip suggestion, then parked findings                                       |
| What a build follows                  | The design                                | The build spec: the design, or the requirements where the design was skipped               |
| Build order                           | The design's                              | The design's, or the requirements' In Scope list, top to bottom                            |
| A choice nobody made, met mid-build   | Goes to 2-design/decisions.md             | The same with a design; with none, the build stops and writes the design                   |
| A build that spreads past one package | Carries on                                | With the design skipped, stops and writes the design                                       |
| Build Notes departures                | From the design                           | From the build spec                                                                        |
| The build review's spec               | Requirements and design docs              | The same, or the requirements alone where spec_folder holds no design doc                  |
| Self-review delta check               | Design delta, against the design doc      | Spec delta, against the design doc or the requirements                                     |
| A parked build finding                | 2-design/decisions.md                     | The build spec's decisions file                                                            |
| Index Design row                      | A date, or no                             | Also skipped, with the reason under Findings                                               |
| The build's review                    | Always runs                               | Always runs; never offered for skipping                                                    |

## Behaviour Sequence

```mermaid
sequenceDiagram
    participant User
    participant Session as Session [sdd]
    participant Reviewer as Reviewer [sdd subagent]
    participant ReviewSession as ReviewSession [code-review]

    Session->>Session: write requirements and acceptance criteria
    alt "Today"
        Session->>Session: size simple or complex
        Session->>Reviewer: review requirements
        Session->>Session: write design, review it, build from it
        Session->>ReviewSession: hand over
        Note over ReviewSession: spec is requirements and design
    else "New"
        Note over Session: sizing on one scale, small only below
        rect rgba(46, 160, 67, 0.35)
        Session->>User: suggest skipping the design
        User-->>Session: yes or no
        end
        Session->>Reviewer: review requirements
        alt "Yes"
            rect rgba(46, 160, 67, 0.35)
            Session->>Session: mark Design skipped in index
            Session->>Session: build in In Scope order
            end
            opt "Outgrows small"
                Note over Session: an unmade choice, or a second package
                rect rgba(46, 160, 67, 0.35)
                Session->>Session: write design, review it, build on
                end
            end
            Session->>ReviewSession: hand over
            Note over ReviewSession: spec is the build spec
        else "No"
            Session->>Session: write design, review it, build from it
            Session->>ReviewSession: hand over
        end
    end
```

Green: calls the change adds.

## The Build Spec

One glossary term carries the choice, so no workflow forks: the build spec is the design, or the requirements and acceptance criteria where the user agreed to skip the design. Its decisions file is that stage's. [7-decisions.md](7-decisions.md) D3 holds why.

Each concern stays in the file that owns it today and names the build spec there:

- Order: build-workflow.md step 2 - the design's build order, or the requirements' In Scope list.
- Build Notes: review-notes-format.md - departures from the build spec.
- Review's spec: code-review's Self-Review step 5 and its template. code-review never names sdd, so it says the requirements alone where spec_folder holds no design doc.
- Parked findings: review-workflow.md step 2 and review-prompt-format.md - the build spec's decisions file.

The one true fork is the requirement's own: with no design, a choice the requirements did not settle stops the build to write the design, rather than going to a decisions file. It is one step of build-workflow.md.

## Build Order

Each step leaves the skills consistent on its own, and is one commit, per the Build workflow. Adding feature-size.md inside an existing skill needs no installer re-run, since the skill's directory is the link.

1. code-review, per [5-code-review-text.md](5-code-review-text.md). It only widens what the review accepts as its spec, so it reads true before sdd changes. Check: grep -rn "design" skills/code-review finds each remaining line naming the design doc as one of two specs, none as the only one.
2. sdd build side, per [3-sdd-build-text.md](3-sdd-build-text.md): the Build spec glossary entry, build-workflow.md, build-prompt-format.md, review-workflow.md, review-prompt-format.md, decisions-file-format.md, and review-notes-format.md's Build Notes line. Check: grep -rn "2-design/decisions" skills/sdd finds no line a design-less build would follow.
3. sdd routing, per [4-sdd-routing-text.md](4-sdd-routing-text.md): feature-size.md, the sizes glossary entry, the Rules stop, the Build and Write Implementation Prompt triggers, 1-requirements/workflow.md, and review-notes-format.md's index value. This is the step that lets a design be skipped, so it lands last.
4. Whole-change checks: run each paper run in [6-unit-tests.md](6-unit-tests.md) against the edited text; every edited file passes the text-generation skill's Formatting section and stays within 120 lines; every new relative link resolves; no bullet in sdd runs past two sentences. The acceptance criteria need a fresh session, so they are the user's once the build lands.

## Out Of Scope

- Skipping any document but the design and its review. D2 settled that the acceptance criteria are always written, and D1 that the build's review always runs.
- Existing specs. A spec already past sizing keeps the route it is on.

## References

- [../1-requirements/1-requirements.md](../1-requirements/1-requirements.md), and D1 and D2 in [../1-requirements/3-decisions.md](../1-requirements/3-decisions.md)
- skills/sdd/SKILL.md: line 30 (Simple feature), 35 (after Spec root), 84 (Build triggers), 96 (Write Implementation Prompt), 112 (the further stop)
- skills/sdd/references/1-requirements/workflow.md: lines 12 and 14 (steps 6 and 8)
- skills/sdd/references/3-build/build-workflow.md: lines 3, 6, 7 (opening, steps 2 and 3)
- skills/sdd/references/review-workflow.md: line 9; 3-build/review-prompt-format.md: line 14
- skills/sdd/references/decisions-file-format.md: line 11; 3-build/build-prompt-format.md: lines 5 and 22
- skills/sdd/references/review-notes-format.md: lines 21 and 58
- skills/code-review/SKILL.md: lines 52, 54, 78, 81, 87
- skills/code-review/references/self-review-template.md: lines 3, 43, 49 to 52, 62, 63
