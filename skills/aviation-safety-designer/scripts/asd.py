#!/usr/bin/env python3
"""Agent-facing command line for private Aviation Safety Designer records."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from records import (
    create_organisation,
    create_project,
    diff_records,
    publish_revision,
    store_brand_asset,
    write_release_readiness,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    organisation = commands.add_parser("init-organisation")
    organisation.add_argument("--workspace", type=Path, required=True)
    organisation.add_argument("--organisation-id", required=True)
    organisation.add_argument("--name", required=True)
    organisation.add_argument("--language", action="append", required=True)
    organisation.add_argument("--document-numbering", required=True)
    organisation.add_argument("--review-role", action="append", required=True)
    organisation.add_argument("--colour", action="append", required=True)
    organisation.add_argument("--font", action="append", required=True)
    organisation.add_argument("--visual-character", required=True)

    brand_asset = commands.add_parser("store-brand-asset")
    brand_asset.add_argument("--workspace", type=Path, required=True)
    brand_asset.add_argument("--source", type=Path, required=True)
    brand_asset.add_argument("--asset-id", required=True)
    brand_asset.add_argument(
        "--role",
        required=True,
        choices=(
            "original-logo",
            "brand-guide",
            "font-reference",
            "other-brand-reference",
        ),
    )
    brand_asset.add_argument("--rights-status", required=True)

    initialise = commands.add_parser("init-project")
    initialise.add_argument("--workspace", type=Path, required=True)
    initialise.add_argument("--project-id", required=True)
    initialise.add_argument("--organisation-id", required=True)
    initialise.add_argument(
        "--document-type",
        required=True,
        choices=(
            "passenger-safety-card",
            "operational-safety-card",
            "safety-poster",
        ),
    )
    initialise.add_argument("--document-number", required=True)
    initialise.add_argument("--title", required=True)

    validate = commands.add_parser("validate")
    validate.add_argument("--project", type=Path, required=True)

    publish = commands.add_parser("publish")
    publish.add_argument("--project", type=Path, required=True)
    publish.add_argument("--revision", type=int, required=True)
    publish.add_argument("--export", type=Path, action="append", required=True)
    publish.add_argument("--reason", required=True)
    publish.add_argument("--change", action="append", required=True)
    publish.add_argument("--affected", action="append", required=True)
    publish.add_argument("--frozen-node-id", action="append", required=True)

    compare = commands.add_parser("diff")
    compare.add_argument("--from", dest="before", type=Path, required=True)
    compare.add_argument("--to", dest="after", type=Path, required=True)
    return parser


def run(args: argparse.Namespace) -> dict:
    if args.command == "init-organisation":
        profile = create_organisation(
            args.workspace,
            organisation_id=args.organisation_id,
            name=args.name,
            languages=args.language,
            document_numbering=args.document_numbering,
            review_roles=args.review_role,
            colours=args.colour,
            fonts=args.font,
            visual_character=args.visual_character,
        )
        return {"created": profile["organisation_id"], "status": "private-profile"}

    if args.command == "store-brand-asset":
        asset = store_brand_asset(
            args.workspace,
            source=args.source,
            asset_id=args.asset_id,
            role=args.role,
            rights_status=args.rights_status,
        )
        return {
            "asset_id": asset["id"],
            "stored_path": asset["stored_path"],
            "sha256": asset["sha256"],
        }

    if args.command == "init-project":
        project = create_project(
            args.workspace,
            project_id=args.project_id,
            organisation_id=args.organisation_id,
            document_type=args.document_type,
            document_number=args.document_number,
            title=args.title,
        )
        return {"created": project["project_id"], "status": project["status"]}

    if args.command == "validate":
        result = write_release_readiness(args.project)
        if not result["ready"]:
            raise ValueError("; ".join(result["errors"]))
        return result

    if args.command == "publish":
        return publish_revision(
            args.project,
            args.revision,
            args.export,
            change_reason=args.reason,
            change_summary=args.change,
            affected_items=args.affected,
            frozen_node_ids=args.frozen_node_id,
        )

    before = json.loads(args.before.read_text())
    after = json.loads(args.after.read_text())
    return {"changes": diff_records(before, after)}


def main() -> int:
    try:
        result = run(build_parser().parse_args())
    except (FileExistsError, FileNotFoundError, ValueError) as error:
        print(f"Aviation Safety Designer stopped: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
