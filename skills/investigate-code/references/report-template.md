# Investigation report template

Use this as the shape of the deliverable. Each section calls out the evidence it needs; gather that evidence as you investigate so the report writes itself.

```
# Investigation: <Topic>

One sentence: what was investigated and why.

## Answer

### Summary

If the input was a question: state the answer directly, no preamble.
If the input was a hypothesis: state whether it is confirmed, refuted, or partially supported, then give the one-sentence reason.

### Key Findings

- Finding 1
- Finding 2

## Analysis

### Current Behaviour

Short-point description of what the code does today.

### Call Chain

Mermaid sequence diagram tracing the chain as deep as the question requires. Show every collaborator hop relevant to the question, not just the first two levels.

\`\`\`mermaid
sequenceDiagram
    participant Caller
    participant FocalClass
    participant Callee
    Caller->>FocalClass: methodA(TypeX)
    FocalClass->>Callee: methodB(TypeY)
    Callee-->>FocalClass: TypeZ
    FocalClass-->>Caller: TypeZ
\`\`\`

### Data Flow

One class diagram per significant type handoff in the call chain. For each: one prose line, then the diagram. Include enough fields and methods to make the transformation visible.

Caller receives TypeX from the upstream system.

\`\`\`mermaid
classDiagram
    class TypeX {
        +String id
        +List~Item~ items
    }
\`\`\`

(Repeat for each collaborator handoff. Do not skip handoffs.)

### Ownership

- Team: <name>
- Chat channel: <#channel-name> (source: service catalogue / wiki / not found)
- Source: <CODEOWNERS, service catalogue entry, or wiki page URL>

If multiple teams are involved, include a diagram showing components and ownership boundaries:

\`\`\`mermaid
flowchart LR
    subgraph TeamA
        ComponentA
    end
    subgraph TeamB
        ComponentB
    end
    ComponentA --> ComponentB
\`\`\`

## Confidence

Both sub-sections are mandatory. If one is empty, say so explicitly; do not delete the heading.

Code-confirmed (read directly from source):
- <findings based on reading actual code>

Assumed (inferred, not directly verified):
- <findings based on inference or incomplete tracing>

## Open Questions

- Question 1 - what experiment or artefact would resolve it
- Question 2 - same

## Next Steps

External systems requiring further investigation. Distinguish the two cases below; do not merge them.

Repo located - needs local access:
- <system name>: <repo URL> (owner: <team>, <#chat-channel>)
  - What to ask: <specific question to answer once you have local access>

Repo not located - needs manual discovery:
- <system name>: referenced via <import / API call / queue name> in <file>
  - What to find: <what the user needs to locate before re-dispatching>

## References

- <file paths read>
- <relevant issue or ticket URL>
```

## Conventions worth keeping

- Code-confirmed vs Assumed: mandatory split. Without it, a careful trace and a hand-wave look the same in the report.
- Class diagrams: one per type handoff in the call chain. The sequence diagram shows the calls; the class diagrams show what each call carries.
- Next Steps split: repo-located vs repo-not-located. They are different actions for the reader.
- Ownership source: always cite where the team/channel info came from (service catalogue, CODEOWNERS, wiki page URL). Without a source, the next reader cannot refresh it.
