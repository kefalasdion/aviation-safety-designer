# Revision control

Read this before changing an existing document, freezing a revision, or exporting files.

## States

- **Draft:** editable and unnumbered.
- **Workflow-published review copy:** frozen, numbered, traceable, and visibly marked for review.
- **Operationally approved:** confirmed by an authorised organisational reviewer; the agent cannot grant this status.

Do not call a draft “Revision 1.” Do not infer approval from a user requesting an export.

## Start a change

1. Identify the document and latest frozen revision.
2. Re-inspect its Figma nodes and private project record.
3. Ask what changes, why, and which registrations, languages, formats, or variants are affected.
4. Ask for revised exact text, source, approval, or image reference.
5. Classify the change as visual, editorial, or potentially safety-significant.
6. Create a working copy; never edit the frozen snapshot.

Changing a picture is potentially safety-significant until pose, direction, equipment, sequence, location, and meaning are confirmed.

## Prepare publication

1. Run `scripts/asd.py validate --project PATH`.
2. Compare the new project record with the previous snapshot using `scripts/asd.py diff`.
3. Present wording, asset, registration, language, format, and metadata changes in plain language.
4. Confirm the intended revision number and output state.
5. Wait for an explicit publish instruction.

## Freeze

1. Create the independent frozen snapshot in Figma and verify it.
2. Name and lock it deterministically.
3. Export files. Include `REVIEW` visibly in review-copy filenames and artwork.
4. Run `scripts/asd.py publish` with the project, revision, every export, change reason, change-summary items, affected items, and frozen Figma node IDs. For example:

   ```bash
   scripts/asd.py publish --project PATH --revision N --export FILE --reason "REASON" --change "CHANGE" --affected "AFFECTED ITEM" --frozen-node-id "NODE ID"
   ```

   Repeat `--export`, `--change`, `--affected`, and `--frozen-node-id` when needed.
5. Record Figma file key, frozen node IDs, revision number, timestamp, change reason, affected scope, sources, hashes, and approval state.

The helper refuses to reuse a revision number or overwrite a revision folder. Do not bypass it.

## After publication

Keep the frozen revision unchanged. Create a fresh working copy based on it. If later operational approval is confirmed, record the authorised reviewer and date through a new controlled update; do not rewrite history silently.
