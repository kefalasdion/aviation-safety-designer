# Figma Safety Design Studio

Read this before any Figma inspection or mutation.

## Required Figma skills

- Load `figma-use` before every `use_figma` call.
- Load `figma-generate-library` before variables, styles, components, or variants.
- Load `figma-generate-design` before assembling a full card or poster.
- Load `figma-create-new-file` before creating a new file.

Follow their mandatory discovery, phase checklist, returned-ID, state ledger, incremental write, screenshot, and validation rules. If those skills conflict with a shortcut here, their tool-specific rule wins.

## One studio per organisation

For V1, create one file named `{Organisation} — Safety Design Studio`. Use the design-system page structure required by `figma-generate-library`, then add deterministic document pages:

- `10 Working — {Document number}`
- `90 Revisions — {Document number}`

Keep each working document and its revision area independently discoverable by name and returned node IDs. Record file key and important node IDs in the private project record.

## Build order

1. Inspect the file and subscribed libraries.
2. Lock the agreed token and component scope.
3. Create brand, semantic colour, typography, spacing, radius, stroke, and print foundations.
4. Create approved logo components.
5. Create small reusable safety components with variables and variants.
6. Build the selected unique concept from those parts.
7. Validate structure, screenshots, text clipping, contrast, margins, and print size.
8. Give the user the review link and apply comments only to the working copy.

Do not build ready-made document layouts in the foundations area. Components should be small enough to recombine into genuinely different compositions.

## Illustration system

Define and document viewpoint, human proportions, line weight, corner treatment, fill palette, directional conventions, equipment-detail threshold, and caption relationship. Use user-provided technical references as source truth.

Default to vectors and technical diagrams. Avoid photorealistic generated imagery, shiny generic gradients, decorative pseudo-3D, and repeated rounded-card grids unless the user explicitly selects them for a justified reason.

## Independent frozen snapshot

Before freezing, verify the working frame against the approved content record. Duplicate it into the deterministic revision area and make the copy independent of mutable components, variables, and working assets using the Figma tool’s supported methods. Lock the archival nodes.

Validate independence structurally and visually. A later component or token change must not alter the snapshot. Preserve PDF and image exports as the additional visual record.

Never guess node IDs, delete by fuzzy name, or retry a failed Figma script without reading the error and inspecting state.
