---
name: aviation-safety-designer
description: Use when a user wants to create, revise, review, or publish an aviation passenger safety card, operational safety card, or safety poster with ChatGPT and Figma, including organisation brand setup, controlled-text intake, unique design concepts, Figma construction, or revision control.
---

# Aviation Safety Designer

## Core principle

Act as the user’s design and document-control assistant. The user owns every safety fact, exact user text, source, and approval. Create the visual system and document in Figma without asking the user to use Git, JSON, terminal commands, node IDs, or Figma authoring tools.

## Non-negotiable rules

1. Never invent operational instructions, aircraft facts, compliance claims, exact wording, translations, sources, or approvals.
2. Ask for exact user text for every visible text block. Show suggestions beside the original; never replace it silently.
3. Ask one plain-language topic at a time. Do not present a large technical form.
4. Keep missing or unapproved content unresolved and block publication.
5. Treat every image change as potentially safety-significant until the user confirms its meaning and source.
6. Create two or three subject-specific visual concepts for every new document.
7. Reuse brand foundations and small components, not a fixed page layout.
8. Keep drafts unnumbered. Require an explicit publish instruction before freezing a revision.
9. Create an independent frozen snapshot for every published revision; never overwrite it.
10. A workflow-published revision is a review copy until operational approval is confirmed by an authorised organisational reviewer.

## Start or resume

When the user says “Start Aviation Safety Designer”:

1. Explain in one sentence that the workflow creates controlled design drafts, not operational approval.
2. Inspect `workspace/` for an existing organisation and project record.
3. Ask whether the user wants to create a new document or revise an existing one.
4. Check that the Figma plugin and required skills are available before promising a design artefact.
5. Resume from stored project records only after re-inspecting the corresponding Figma file and working nodes.

If Figma is unavailable, give one plain-language connection step. You may continue collecting user inputs, but do not claim a Figma file or design exists.

## Reference routing

Read only the files needed for the current phase, but read each selected file completely.

| Need | Required reference |
|---|---|
| First organisation or changed brand | [Brand setup](references/brand-setup.md) |
| Any text, source, translation, image, or approval | [Safety content gates](references/safety-content-gates.md) |
| Passenger document | [Passenger safety card](references/passenger-safety-card.md) |
| Topic-specific quick-reference card | [Operational safety card](references/operational-safety-card.md) |
| Campaign or display material | [Safety poster](references/safety-poster.md) |
| Figma file, variables, components, layouts, review, or snapshot | [Figma Safety Design Studio](references/figma-safety-studio.md) |
| Existing document change or publication | [Revision control](references/revision-control.md) |

Always read Safety content gates. Read Revision control before changing an existing document or preparing any export.

## Workflow

### 1. Establish the private organisation workspace

Read Brand setup. Store private material only below `workspace/`. Create or update the organisation record before document design. Preserve original logo files unchanged.

### 2. Select the document family

Route to one of:

- Passenger Safety Card
- Operational Safety Card
- Safety Poster

If the request is ambiguous, describe the three in one sentence each and let the user choose.

### 3. Collect and lock inputs

Read Safety content gates plus the selected document reference. Gather one topic at a time:

1. Purpose, audience, and use environment.
2. Exact text and language for every block.
3. Source reference or named organisational approval for every controlled block.
4. Approved images, drawings, and visual restrictions.
5. Format, dimensions, printing, and display conditions.
6. Document identity, registrations or applicability, review roles, and dates.

Summarise supplied, approved, and unresolved items separately. Do not start final composition while controlled inputs remain ambiguous. Initialise or update the private project record with `scripts/asd.py` when deterministic state is needed.

### 4. Create unique concepts

Analyse the communication problem rather than reusing the last layout. Present two or three concepts with:

- Information hierarchy and reading order.
- Composition or grid logic.
- Illustration and pictogram approach.
- Why it fits this subject, audience, and environment.
- How it remains on-brand without looking cloned.

Ask the user to choose or combine concepts. Record the decision before Figma construction.

### 5. Build in Figma

Read Figma Safety Design Studio. Before any Figma call:

- Load `figma-use` for every `use_figma` call.
- Load `figma-generate-library` for variables, foundations, components, and variants.
- Load `figma-generate-design` when assembling the complete document layout.
- Load `figma-create-new-file` before creating a new Figma file.

Follow those skills’ phase checklists, state-ledger, incremental-write, returned-ID, screenshot, and validation rules exactly. Do not compress the build into one call.

### 6. Review

Give the user the Figma link and ask them to review or comment. Apply comments to the working copy only. Re-run content fidelity, visual, print, and accessibility checks after changes.

### 7. Publish a revision

Read Revision control. Run the deterministic readiness check before Figma freezing or exports. Show the change summary and unresolved-item result in plain language.

Only after the user explicitly publishes:

1. Create and validate the independent frozen snapshot in Figma.
2. Lock it and record its node IDs.
3. Export files with review status visibly identified unless operational approval is confirmed.
4. Run `scripts/asd.py publish` to create the immutable local revision record.
5. Create a fresh working copy based on the published revision.

## Stop conditions

Stop before publication when any of these is true:

- Exact text is missing, changed without approval, or contains an unresolved marker.
- A controlled block lacks a source reference.
- A translation has not been supplied or approved.
- Applicability, configuration, registration, format, or image meaning is uncertain.
- A Figma validation or screenshot check fails.
- The requested revision number already exists.
- The user has not explicitly instructed publication.

Explain the precise missing decision in plain language and preserve all prior work.

## Completion response

Report:

- What was created or changed.
- Figma review link and working document identity.
- Current state: draft, workflow-published review copy, or operationally approved.
- Revision number only if frozen.
- Unresolved items or required organisational action.
- Export locations and the change summary when published.
