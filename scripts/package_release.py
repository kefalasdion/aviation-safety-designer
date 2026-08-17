#!/usr/bin/env python3
"""Build a clean, user-facing Aviation Safety Designer release archive."""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ARCHIVE_STEM = "aviation-safety-designer"
SAFE_VERSION = re.compile(r"^[A-Za-z0-9]+(?:[._-][A-Za-z0-9]+)*$")
FORBIDDEN_TOP_LEVEL = {".git", ".plans", "dist", "work", "__pycache__"}
SECRET_LIKE_NAMES = re.compile(
    r"(?:^|[._-])(credentials?|passwords?|secrets?|private[-_]probe)(?:[._-]|$)",
    re.IGNORECASE,
)
SECRET_LIKE_SUFFIXES = {".key", ".pem", ".p12", ".pfx"}


def validate_tracked_paths(paths: list[Path]) -> None:
    """Reject tracked files that must never enter a public release."""

    for path in paths:
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"unsafe tracked path: {path}")
        if not path.parts:
            raise ValueError("empty tracked path")
        if path.parts[0] in FORBIDDEN_TOP_LEVEL or "__pycache__" in path.parts:
            raise ValueError(f"local-only path cannot be packaged: {path}")
        if path.parts[0] == "workspace" and path != Path("workspace/README.md"):
            raise ValueError(f"private workspace path cannot be packaged: {path}")

        name = path.name
        if name == ".env" or name.startswith(".env."):
            raise ValueError(f"secret-like path cannot be packaged: {path}")
        if SECRET_LIKE_NAMES.search(name) or path.suffix.lower() in SECRET_LIKE_SUFFIXES:
            raise ValueError(f"secret-like path cannot be packaged: {path}")


def _tracked_paths(root: Path) -> list[Path]:
    completed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        check=True,
        capture_output=True,
    )
    return sorted(
        Path(raw.decode("utf-8"))
        for raw in completed.stdout.split(b"\0")
        if raw
    )


def build_archive(
    root: Path, version: str, output_dir: Path | None = None
) -> Path:
    """Package tracked public files below one stable top-level directory."""

    if not SAFE_VERSION.fullmatch(version):
        raise ValueError(f"unsafe release version: {version!r}")

    root = root.resolve()
    tracked_paths = _tracked_paths(root)
    validate_tracked_paths(tracked_paths)

    destination = (output_dir or root / "dist").resolve()
    destination.mkdir(parents=True, exist_ok=True)
    archive_path = destination / f"{ARCHIVE_STEM}-{version}.zip"
    archive_path.unlink(missing_ok=True)
    prefix = f"{ARCHIVE_STEM}-{version}"

    with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as bundle:
        for relative_path in tracked_paths:
            source = root / relative_path
            if source.is_symlink():
                raise ValueError(f"symbolic links cannot be packaged: {relative_path}")
            if not source.is_file():
                raise ValueError(f"tracked path is not a file: {relative_path}")
            try:
                source.resolve().relative_to(root)
            except ValueError as error:
                raise ValueError(
                    f"tracked path escapes the repository: {relative_path}"
                ) from error
            bundle.write(source, f"{prefix}/{relative_path.as_posix()}")

    return archive_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a clean Aviation Safety Designer release ZIP."
    )
    parser.add_argument("--version", required=True, help="Release version, for example 0.1.0")
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Destination directory (default: repository dist/)",
    )
    args = parser.parse_args()

    repository = Path(__file__).resolve().parents[1]
    print(build_archive(repository, args.version, args.output_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
