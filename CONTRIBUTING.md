# Contributing

Contributions should improve the guided workflow without supplying generic aviation safety instructions or ready-made operational layouts.

## Safety boundaries

- Use only synthetic, clearly non-operational example material.
- Never commit real organisation logos, manuals, registrations, approvals, or generated operational documents.
- Preserve the rule that users supply and approve exact controlled text.
- Preserve immutable revision behaviour and the distinction between workflow publication and operational approval.
- Keep the normal user journey free of terminal, Git, JSON, and Figma-authoring tasks.

## Verification

Before proposing a change, run:

```bash
git diff --check
```

When the skill changes, also run the structural validator supplied by your
Agent Skills toolchain.

## Release package

Maintainers can build the clean public ZIP with:

```bash
python3 scripts/package_release.py --version 0.1.0
```

The builder includes only tracked files and stops if it sees private workspace or secret-like paths. Inspect the resulting archive in `dist/` before sharing it.
