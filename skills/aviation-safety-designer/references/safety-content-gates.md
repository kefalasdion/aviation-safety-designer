# Safety content gates

Read this for every project and revision.

## Exact-text rule

Ask for the exact user text for every visible element, including headings, instructions, captions, warnings, poster messages, calls to action, contacts, footers, QR labels, and translations.

Store each block separately with:

- Stable block ID.
- Language.
- Exact supplied text.
- Source reference or named organisational decision.
- Approval status.

Never invent controlled wording. Never silently shorten, rewrite, translate, or correct it.

## Suggestions

You may identify clarity, spelling, hierarchy, or length concerns. Present:

| Supplied text | Optional suggestion | Reason | Decision |
|---|---|---|---|

Keep the supplied version active until the user explicitly approves the replacement. Record the decision and source.

## Sources

A source reference may be an uploaded controlled document, an approved organisational text block, or a named decision by the authorised content owner. Do not imply that a source is valid merely because it exists.

Do not infer operational facts from a registration, aircraft photograph, previous design, public website, or generic industry knowledge.

## Images and diagrams

Ask what each image must communicate and which approved reference governs it. Replacing an image is potentially safety-significant because pose, direction, equipment, location, sequence, or emphasis can change meaning.

Default to constructed vector artwork and technical diagrams. Do not use photorealistic generated imagery or a generated approximation of aircraft equipment as source truth.

## Translation

The user must supply or explicitly approve every translation. A model-generated translation is a suggestion and remains unresolved until approved.

## Publication gate

Block publication when any of these remains:

- Empty or placeholder text.
- `[MISSING]`, `[UNRESOLVED]`, or `[REQUIRES CONFIRMATION]`.
- Missing or unknown source reference.
- Text approval status other than approved.
- Unconfirmed image meaning or applicability.
- Unapproved translation.
- Unresolved registration, configuration, dimension, reviewer, or export requirement.

Use `scripts/asd.py validate` before preparing a frozen Figma snapshot.
