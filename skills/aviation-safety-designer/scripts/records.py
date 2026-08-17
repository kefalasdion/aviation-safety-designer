"""Deterministic records and publication gates for Aviation Safety Designer."""

from __future__ import annotations

import hashlib
import json
import mimetypes
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA_DIR = Path(__file__).resolve().parents[1] / "schemas"
UNRESOLVED_MARKER = re.compile(
    r"\[(?:MISSING|UNRESOLVED|REQUIRES\s+CONFIRMATION)\]", re.IGNORECASE
)
SAFE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")


class ReadinessError(ValueError):
    """Raised when a controlled project is not ready to be frozen."""


def load_schema(name: str) -> dict[str, Any]:
    """Load a bundled schema by its filename stem."""

    path = SCHEMA_DIR / f"{name}.schema.json"
    return json.loads(path.read_text())


def validate_record(value: Any, schema: dict[str, Any]) -> None:
    """Validate the JSON Schema subset used by bundled record contracts."""

    _validate(value, schema, "$")


def _validate(value: Any, schema: dict[str, Any], path: str) -> None:
    expected_type = schema.get("type")
    if expected_type is not None and not _matches_type(value, expected_type):
        raise ValueError(f"{path}: expected {expected_type}")

    if "enum" in schema and value not in schema["enum"]:
        raise ValueError(f"{path}: {value!r} is not an allowed value")

    if isinstance(value, dict):
        required = schema.get("required", [])
        for key in required:
            if key not in value:
                raise ValueError(f"{path}.{key}: required field is missing")

        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            extras = sorted(set(value) - set(properties))
            if extras:
                raise ValueError(f"{path}: unexpected fields: {', '.join(extras)}")

        for key, child in value.items():
            if key in properties:
                _validate(child, properties[key], f"{path}.{key}")

    if isinstance(value, list):
        minimum = schema.get("minItems")
        if minimum is not None and len(value) < minimum:
            raise ValueError(f"{path}: requires at least {minimum} item(s)")
        item_schema = schema.get("items")
        if item_schema:
            for index, child in enumerate(value):
                _validate(child, item_schema, f"{path}[{index}]")


def _matches_type(value: Any, expected: str | list[str]) -> bool:
    options = [expected] if isinstance(expected, str) else expected
    return any(_matches_single_type(value, option) for option in options)


def _matches_single_type(value: Any, expected: str) -> bool:
    if expected == "null":
        return value is None
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "string":
        return isinstance(value, str)
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    raise ValueError(f"Unsupported schema type: {expected}")


def validate_release_readiness(project: dict[str, Any]) -> None:
    """Fail closed when controlled content is incomplete or unapproved."""

    validate_record(project, load_schema("document-project"))

    if project["unresolved_items"]:
        raise ReadinessError("unresolved items prevent publication")

    controlled_ids = [item["id"] for item in project["controlled_text"]]
    if len(controlled_ids) != len(set(controlled_ids)):
        raise ReadinessError("duplicate controlled-text IDs prevent publication")

    source_id_list = [item["id"] for item in project["source_references"]]
    if len(source_id_list) != len(set(source_id_list)):
        raise ReadinessError("duplicate source-reference IDs prevent publication")
    source_ids = set(source_id_list)
    for source in project["source_references"]:
        if not source["title"].strip() or not source["location"].strip():
            raise ReadinessError(
                f"source reference {source['id']} requires a title and location"
            )

    for field in ("applicability", "format"):
        value = project["scope"][field].strip()
        if not value or UNRESOLVED_MARKER.search(value):
            raise ReadinessError(f"scope {field} is unresolved")

    controlled_languages: set[str] = set()
    for item in project["controlled_text"]:
        label = item["id"]
        text = item["text"].strip()
        source_reference = item["source_reference"].strip()
        if not text:
            raise ReadinessError(f"controlled text {label} is empty")
        if UNRESOLVED_MARKER.search(text):
            raise ReadinessError(
                f"controlled text {label} contains an unresolved marker"
            )
        if not source_reference:
            raise ReadinessError(
                f"controlled text {label} is missing a source reference"
            )
        if source_reference not in source_ids:
            raise ReadinessError(
                f"controlled text {label} cites an unknown source reference"
            )
        if item["approval_status"] != "approved":
            raise ReadinessError(f"controlled text {label} is not approved")
        controlled_languages.add(item["language"])

    for language in project["scope"]["languages"]:
        if language not in controlled_languages:
            raise ReadinessError(
                f"scope language {language} has no approved controlled text"
            )

    asset_ids = [item["id"] for item in project["assets"]]
    if len(asset_ids) != len(set(asset_ids)):
        raise ReadinessError("duplicate asset IDs prevent publication")
    for asset in project["assets"]:
        label = asset["id"]
        source_reference = asset["source_reference"].strip()
        meaning = asset["meaning"].strip()
        if not source_reference or source_reference not in source_ids:
            raise ReadinessError(f"asset {label} cites an unknown source reference")
        if not meaning or UNRESOLVED_MARKER.search(meaning):
            raise ReadinessError(f"asset {label} has unresolved meaning")
        if asset["approval_status"] != "approved":
            raise ReadinessError(f"asset {label} is not approved")

    operational_approval = project["operational_approval"]
    if operational_approval["status"] == "approved":
        reviewer = operational_approval["confirmed_by"]
        confirmed_at = operational_approval["confirmed_at"]
        if not reviewer or not reviewer.strip():
            raise ReadinessError(
                "operational approval requires a named authorised reviewer"
            )
        if not confirmed_at or not confirmed_at.strip():
            raise ReadinessError(
                "operational approval requires the confirmation date and time"
            )


def release_readiness_result(
    project: dict[str, Any], *, checked_at: str | None = None
) -> dict[str, Any]:
    """Return a versioned, machine-readable record of a readiness check."""

    errors: list[str] = []
    try:
        validate_release_readiness(project)
    except ValueError as error:
        errors.append(str(error))

    result = {
        "schema_version": 1,
        "project_id": project.get("project_id", "unknown-project"),
        "ready": not errors,
        "errors": errors,
        "checked_at": checked_at or _utc_now(),
    }
    validate_record(result, load_schema("release-readiness"))
    return result


def write_release_readiness(
    project_dir: Path | str, *, checked_at: str | None = None
) -> dict[str, Any]:
    """Check a project and persist the result beside its private record."""

    project_dir = Path(project_dir)
    project = json.loads((project_dir / "project.json").read_text())
    result = release_readiness_result(project, checked_at=checked_at)
    _atomic_write_json(project_dir / "release-readiness.json", result)
    return result


def create_organisation(
    workspace: Path | str,
    *,
    organisation_id: str,
    name: str,
    languages: list[str],
    document_numbering: str,
    review_roles: list[str],
    colours: list[str],
    fonts: list[str],
    visual_character: str,
) -> dict[str, Any]:
    """Create a versioned private organisation and brand profile."""

    if not SAFE_ID.fullmatch(organisation_id):
        raise ValueError(
            "organisation_id must use lowercase letters, numbers, and hyphens"
        )
    required_text = {
        "name": name,
        "document_numbering": document_numbering,
        "visual_character": visual_character,
    }
    for label, value in required_text.items():
        if not value.strip():
            raise ValueError(f"{label} cannot be empty")
    required_lists = {
        "languages": languages,
        "review_roles": review_roles,
        "colours": colours,
        "fonts": fonts,
    }
    for label, values in required_lists.items():
        if not values or any(not value.strip() for value in values):
            raise ValueError(f"{label} requires at least one complete value")

    profile = {
        "schema_version": 1,
        "organisation_id": organisation_id,
        "name": name,
        "languages": list(languages),
        "brand_assets": [],
        "brand_preferences": {
            "colours": list(colours),
            "fonts": list(fonts),
            "visual_character": visual_character,
            "figma_file_key": None,
        },
        "document_numbering": document_numbering,
        "review_roles": list(review_roles),
    }
    validate_record(profile, load_schema("organisation-profile"))

    workspace = Path(workspace)
    profile_path = workspace / "organisation.json"
    if profile_path.exists():
        raise FileExistsError(f"organisation profile already exists: {profile_path}")
    (workspace / "brand" / "originals").mkdir(parents=True, exist_ok=True)
    (workspace / "brand" / "approved").mkdir(parents=True, exist_ok=True)
    _atomic_write_json(profile_path, profile)
    return profile


def store_brand_asset(
    workspace: Path | str,
    *,
    source: Path | str,
    asset_id: str,
    role: str,
    rights_status: str,
    supplied_at: str | None = None,
) -> dict[str, Any]:
    """Preserve an original brand file and record its traceable inventory entry."""

    if not SAFE_ID.fullmatch(asset_id):
        raise ValueError("asset_id must use lowercase letters, numbers, and hyphens")
    if not rights_status.strip():
        raise ValueError("rights_status cannot be empty")

    source = Path(source)
    if not source.is_file():
        raise FileNotFoundError(source)
    workspace = Path(workspace)
    profile_path = workspace / "organisation.json"
    profile = json.loads(profile_path.read_text())
    validate_record(profile, load_schema("organisation-profile"))
    if any(item["id"] == asset_id for item in profile["brand_assets"]):
        raise FileExistsError(f"brand asset ID already exists: {asset_id}")

    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", source.name).strip(".-")
    if not safe_name:
        raise ValueError("source filename cannot be stored safely")
    destination = workspace / "brand" / "originals" / f"{asset_id}--{safe_name}"
    if destination.exists():
        raise FileExistsError(f"stored brand asset already exists: {destination}")

    asset = {
        "id": asset_id,
        "role": role,
        "original_filename": source.name,
        "media_type": mimetypes.guess_type(source.name)[0]
        or "application/octet-stream",
        "sha256": _sha256(source),
        "stored_path": destination.relative_to(workspace).as_posix(),
        "supplied_at": supplied_at or _utc_now(),
        "rights_status": rights_status,
        "approval_status": "original-preserved",
        "figma_component_node_ids": [],
    }
    updated_profile = json.loads(json.dumps(profile))
    updated_profile["brand_assets"].append(asset)
    validate_record(updated_profile, load_schema("organisation-profile"))

    temporary = destination.with_name(f".{destination.name}.tmp")
    try:
        shutil.copy2(source, temporary)
        temporary.replace(destination)
        _atomic_write_json(profile_path, updated_profile)
    except Exception:
        temporary.unlink(missing_ok=True)
        destination.unlink(missing_ok=True)
        raise
    return asset


def create_project(
    workspace: Path | str,
    *,
    project_id: str,
    organisation_id: str,
    document_type: str,
    document_number: str,
    title: str,
) -> dict[str, Any]:
    """Create a schema-valid draft that remains blocked pending user content."""

    if not SAFE_ID.fullmatch(project_id):
        raise ValueError("project_id must use lowercase letters, numbers, and hyphens")
    if not SAFE_ID.fullmatch(organisation_id):
        raise ValueError(
            "organisation_id must use lowercase letters, numbers, and hyphens"
        )

    project = {
        "schema_version": 1,
        "project_id": project_id,
        "organisation_id": organisation_id,
        "document_type": document_type,
        "document_number": document_number,
        "title": title,
        "status": "draft",
        "controlled_text": [
            {
                "id": "content-required",
                "language": "und",
                "text": "[REQUIRES CONFIRMATION]",
                "source_reference": "",
                "approval_status": "pending",
            }
        ],
        "source_references": [],
        "scope": {
            "registrations": [],
            "languages": ["und"],
            "applicability": "[REQUIRES CONFIRMATION]",
            "format": "[REQUIRES CONFIRMATION]",
        },
        "assets": [],
        "unresolved_items": [
            "User must supply exact controlled text, sources, language, and format."
        ],
        "figma": {"file_key": None, "working_node_ids": []},
        "operational_approval": {
            "status": "not-approved",
            "confirmed_by": None,
            "confirmed_at": None,
        },
    }
    validate_record(project, load_schema("document-project"))

    project_dir = Path(workspace) / "projects" / project_id
    project_dir.mkdir(parents=True, exist_ok=False)
    for name in ("assets", "sources", "working", "revisions"):
        (project_dir / name).mkdir()
    _atomic_write_json(project_dir / "project.json", project)
    return project


def publish_revision(
    project_dir: Path | str,
    revision: int,
    exports: list[Path | str],
    *,
    change_reason: str,
    change_summary: list[str],
    affected_items: list[str],
    frozen_node_ids: list[str],
    published_at: str | None = None,
) -> dict[str, Any]:
    """Freeze one immutable revision after all controlled-content gates pass."""

    if revision < 1:
        raise ValueError("revision must be a positive integer")
    project_dir = Path(project_dir)
    project = json.loads((project_dir / "project.json").read_text())
    validate_release_readiness(project)

    if not change_reason.strip():
        raise ReadinessError("a change reason is required")
    if not change_summary or any(not item.strip() for item in change_summary):
        raise ReadinessError("at least one complete change-summary item is required")
    if not affected_items or any(not item.strip() for item in affected_items):
        raise ReadinessError("at least one affected item is required")
    if not project["figma"]["file_key"]:
        raise ReadinessError("a Figma file key is required before publication")
    if not frozen_node_ids or any(not item.strip() for item in frozen_node_ids):
        raise ReadinessError("at least one frozen Figma node ID is required")

    export_paths = [Path(item) for item in exports]
    if not export_paths:
        raise ReadinessError("at least one export is required")
    for export in export_paths:
        if not export.is_file():
            raise FileNotFoundError(export)

    approved = project["operational_approval"]["status"] == "approved"
    workflow_status = "operationally-approved" if approved else "review-copy"
    if not approved:
        unlabelled = [path.name for path in export_paths if "REVIEW" not in path.name.upper()]
        if unlabelled:
            raise ReadinessError(
                "review-copy exports must include REVIEW in the filename"
            )

    revisions_dir = project_dir / "revisions"
    revisions_dir.mkdir(exist_ok=True)
    final_dir = revisions_dir / f"rev-{revision:03d}"
    if final_dir.exists():
        raise FileExistsError(f"revision already exists: {final_dir}")
    existing_revisions = sorted(
        int(match.group(1))
        for path in revisions_dir.iterdir()
        if path.is_dir() and (match := re.fullmatch(r"rev-(\d+)", path.name))
    )
    expected_revision = existing_revisions[-1] + 1 if existing_revisions else 1
    if revision != expected_revision:
        raise ReadinessError(
            f"revisions must be sequential; next revision is {expected_revision}"
        )

    snapshot = json.loads(json.dumps(project))
    snapshot["status"] = workflow_status
    manifest = {
        "schema_version": 1,
        "project_id": project["project_id"],
        "revision": revision,
        "workflow_status": workflow_status,
        "published_at": published_at or _utc_now(),
        "change_reason": change_reason,
        "change_summary": list(change_summary),
        "affected_items": list(affected_items),
        "source_reference_ids": sorted(
            {item["source_reference"] for item in project["controlled_text"]}
        ),
        "figma_snapshot": {
            "file_key": project["figma"]["file_key"],
            "frozen_node_ids": list(frozen_node_ids),
        },
        "project_snapshot": snapshot,
        "exports": [
            {"filename": path.name, "sha256": _sha256(path)}
            for path in export_paths
        ],
    }
    validate_record(manifest, load_schema("revision-manifest"))

    temporary_dir = Path(
        tempfile.mkdtemp(prefix=f".rev-{revision:03d}-", dir=revisions_dir)
    )
    try:
        export_dir = temporary_dir / "exports"
        export_dir.mkdir()
        _atomic_write_json(temporary_dir / "project.json", snapshot)
        for export in export_paths:
            shutil.copy2(export, export_dir / export.name)
        _atomic_write_json(temporary_dir / "manifest.json", manifest)
        temporary_dir.rename(final_dir)
    except Exception:
        shutil.rmtree(temporary_dir, ignore_errors=True)
        raise

    return manifest


def diff_records(before: Any, after: Any, path: str = "") -> list[dict[str, Any]]:
    """Return deterministic leaf changes between two JSON-compatible values."""

    if isinstance(before, dict) and isinstance(after, dict):
        changes: list[dict[str, Any]] = []
        for key in sorted(set(before) | set(after)):
            child_path = f"{path}.{key}" if path else key
            if key not in before:
                changes.append(
                    {"path": child_path, "before": None, "after": after[key]}
                )
            elif key not in after:
                changes.append(
                    {"path": child_path, "before": before[key], "after": None}
                )
            else:
                changes.extend(diff_records(before[key], after[key], child_path))
        return changes

    if isinstance(before, list) and isinstance(after, list):
        changes = []
        for index in range(max(len(before), len(after))):
            child_path = f"{path}[{index}]"
            if index >= len(before):
                changes.append(
                    {"path": child_path, "before": None, "after": after[index]}
                )
            elif index >= len(after):
                changes.append(
                    {"path": child_path, "before": before[index], "after": None}
                )
            else:
                changes.extend(diff_records(before[index], after[index], child_path))
        return changes

    if before != after:
        return [{"path": path, "before": before, "after": after}]
    return []


def _atomic_write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(path)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace(
        "+00:00", "Z"
    )
