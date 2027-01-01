# Project Index Format

`index.md` follows [../index-format.md](../index-format.md), with these in place of its review table:

```markdown
| Section       | Cold review | Agreed     | State                        |
| ------------- | ----------- | ---------- | ---------------------------- |
| Requirements  | 2026-09-17  | 2026-09-17 | 5 findings: 5 fixed          |
| Wireframes    | -           | 2026-09-18 |                              |
| Architecture  | 2026-09-18  | no         | 3 findings: 3 fixed. P4 open |
| Delivery plan | no          | no         |                              |

| Work item     | Requirements | Design     | Build      | State              |
| ------------- | ------------ | ---------- | ---------- | ------------------ |
| 1. Connecting | 2026-09-22   | 2026-09-23 | 2026-09-25 | Shipped 2026-09-26 |
| 2. Groups     | no           | no         | no         | Not started        |
```

- Agreed is the day the user agreed to the section. The motivation is agreed with the requirements.
- Work items are in the order of the delivery plan. Enabling ones show - under Requirements. A date is when that stage was reviewed.
- Each work item's own index carries its full review table.
- An h2 Outstanding Decisions, above the links to the sections, gathers every open decision of the sections and the features, blocking first: a table of Decision, linked to its heading, Blocking, Holds up and Recommended. With none open, it says so. Its lead-in tells whoever settles or raises a decision to update it in the same edit. A question put to the user only in chat is written as a decision first.
