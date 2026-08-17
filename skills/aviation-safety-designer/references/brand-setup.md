# Brand setup

Read this for a new organisation, a changed logo, or a changed brand direction.

## Intake order

Ask one topic at a time:

1. Organisation name and the name users should see on documents.
2. Original logo file. Prefer SVG; accept a high-resolution transparent PNG when SVG is unavailable.
3. Existing brand guide, colours, and fonts.
4. Languages normally used.
5. Preferred visual character and examples the user likes or rejects.
6. Document numbering and revision convention.
7. Reviewer and authorised approval roles.

Do not make the user identify colour codes or font specifications if they do not know them. Inspect supplied assets and propose choices in plain language.

After the answers are confirmed, use `scripts/asd.py init-organisation` to create the private, versioned organisation profile. The agent runs this helper; do not ask the user to run it or edit JSON.

## Logo handling

- Preserve the original file byte-for-byte below `workspace/brand/originals/`.
- Record filename, type, SHA-256, supplied date, and user-stated rights or ownership.
- Do not trace, recolour, crop, redraw, or substitute a logo without showing the result and obtaining approval.
- After approval, create reusable Figma components for full-colour, monochrome, and reversed variants that actually apply.
- Never use an unapproved generated logo.

Use `scripts/asd.py store-brand-asset` for each original logo or brand reference. It copies the original bytes into the private workspace and records the filename, media type, SHA-256 checksum, supplied date, rights statement, and approval state. Never overwrite an existing asset ID or stored original.

## Organisation design language

Create foundations for:

- Brand and safety-supporting colour roles.
- Typography hierarchy and multilingual coverage.
- Spacing, grids, borders, strokes, and corner treatment.
- Illustration anatomy, viewpoint, stroke, fill, and pictogram rules.
- Print, contrast, and minimum-size rules.

The system is a vocabulary, not a fixed template. A new document should look related to existing work without copying its composition.

## Anti-monotony check

Before presenting a new concept, compare it with existing organisational documents:

- Is the reading order driven by this subject?
- Is the grid materially different when the content requires it?
- Are illustrations grounded in supplied references?
- Has decorative “AI” styling replaced communication logic?
- Could the subject be swapped with the previous document without changing the layout? If yes, redesign it.
