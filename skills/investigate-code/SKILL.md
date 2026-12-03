---
name: investigate-code
description: >
  Perform a focused code investigation to answer a question or validate a hypothesis. Traces call chains, maps data flow with class diagrams, checks ownership, identifies external system boundaries, and produces a structured findings report. Use when you need to deeply understand how a piece of code works before making changes, or when investigating a bug, design question, or cross-system interaction. Triggers: "investigate", "how does X work", "trace the call chain for", "validate my hypothesis that", "who owns", "what happens when".
---

# Investigate Code

When asked to investigate code, read [references/report-template.md](references/report-template.md) first. The template defines the shape of the deliverable; use it as the plan for what evidence to gather. Investigate however you would normally; just make sure the report you produce matches the template.

The deliverable is analysis only. Do not modify production or test code.

## Inputs

- `question` - a question to answer OR a hypothesis to validate.
- `output_path` - absolute path where the findings report must be saved.
- `file_paths` (optional) - known file paths pre-identified by the caller.

If `question` or `output_path` are missing, stop and ask before proceeding.

## Rules

1. Read the template first. Plan the investigation around the evidence each section requires.
2. After reading the template and before gathering evidence, decide whether the template fits. If a different shape would serve the question materially better (e.g. a perf question that needs a Hot Paths section the template lacks; a "who owns X" question where most sections would be empty), say so to the user with a one-line proposal for the better shape and wait for direction. Adapt the template only with the user's explicit ok. Do not flag minor awkwardness; only flag genuine shape misfit.
3. Trace as deep as the question requires, not a fixed number of levels. The Call Chain section is the floor, not the ceiling.
4. Be explicit about confidence. The template's split between Code-confirmed and Assumed is mandatory; never collapse one into the other.
5. Load the text-generation skill before writing the report. Load the mermaid skill before drawing any diagram.
6. Do not invent an output path. Use the one provided.
7. Do not modify production or test code.

## Output

Save the report to `output_path`. Return a one-paragraph summary covering: answer to the question, key surprises, confidence level, open questions.
