# Aviation Safety Designer

A guided ChatGPT and Figma workflow for creating unique aviation safety cards and posters while keeping the organisation in control of every word, source, revision, and approval.

This repository is not a library of finished layouts. It teaches the agent to build a design language for each organisation, then create a distinct composition for each subject.

## What it supports

- Passenger safety cards
- Operational safety cards, such as apron-driving or dangerous-goods awareness cards
- Safety posters
- Organisation-specific brand systems in Figma
- Unnumbered drafts and immutable published revisions
- Review copies that remain separate from operational approval

## Manual version

Version 1 is designed for people who do not use Git or write code. Download the release ZIP and follow [START-HERE.md](START-HERE.md).

The user talks to ChatGPT. The agent asks for the exact text, approved references, brand assets, aircraft or operational context, languages, format, and review roles. It then operates Figma and presents a link for review and comments.

## Non-negotiable boundary

The agent does not invent, approve, or certify aviation safety instructions. It can propose design directions and show optional wording suggestions beside the user’s original text, but the organisation remains responsible for controlled content and operational approval.

Read [Privacy and safety](docs/PRIVACY-AND-SAFETY.md) before using real organisational material.

## Project status

This is the public manual release. Plugin packaging and submission are separate
future work.

## Maintainers

Build the clean release ZIP with:

```bash
python3 scripts/package_release.py --version 0.1.0
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the complete verification contract.

## Licence

Source-available for personal and noncommercial use, and for internal use by
individuals and organisations, including businesses. The software licence does
not restrict the safety cards, posters, images, or records you create with the
tool, subject to any third-party rights in material you supply.

Embedding or integrating the tool into a commercial software product or service
offered to others requires a separate written commercial licence. See
[LICENSE](LICENSE) for the complete PolyForm Noncommercial 1.0.0 and PolyForm
Internal Use 1.0.0 terms.
