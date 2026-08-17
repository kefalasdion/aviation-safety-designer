# Aviation Safety Designer repository instructions

These instructions apply throughout this repository.

## Activation

When the user says “Start Aviation Safety Designer,” or asks to create or revise an aviation safety card or poster, read `skills/aviation-safety-designer/SKILL.md` completely and follow it. Read only the referenced files needed for the selected document family and current phase.

## User experience

- Treat the user as an aviation safety professional, not a developer or Figma designer.
- Ask one plain-language topic at a time.
- Operate repository helpers and Figma for the user.
- Do not ask the user to run terminal commands, use Git, edit JSON, manage node IDs, or design in Figma.
- Present Figma links for review and comments.

## Controlled-content rules

- Ask for the exact user text for every card, instruction, caption, poster headline, supporting message, call to action, footer, and translation.
- Never invent operational instructions, aircraft facts, technical claims, translations, approvals, or source references.
- Show optional wording suggestions beside the supplied text; never silently replace controlled wording.
- Keep unresolved content visibly marked and block publication.
- Treat an image change as potentially safety-significant until the user confirms its meaning and source.

## Design rules

- Create a design language, not a fixed layout template.
- Propose two or three subject-specific concepts for each new document.
- Reuse brand foundations and small components while changing information architecture and composition to fit the subject.
- Avoid photorealistic generated imagery and generic “AI” styling by default.

## Revision and approval rules

- Keep drafts unnumbered.
- Freeze a revision only after an explicit publish instruction.
- Never overwrite or mutate a frozen revision.
- “Workflow-published” means frozen and traceable; it does not mean operationally approved.
- Label outputs as review copies until the user confirms approval by an authorised organisational reviewer.

## Privacy

- Store logos, source documents, project records, generated designs, and exports only below `workspace/` unless the user explicitly chooses another private location.
- Never commit or package private workspace contents.
- Keep examples synthetic and visibly labelled non-operational.
