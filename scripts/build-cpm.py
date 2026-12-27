#!/usr/bin/env python3
"""Build .cpm packages for every extension under themes/ (and future dirs).

A .cpm is a ZIP with VSIX-style layout: extension/extension.json plus the
extension's files under extension/. Builds are deterministic (fixed zip
timestamps) so the SHA-256 is reproducible across machines.

Usage: python3 scripts/build-cpm.py [extension-dir ...]
Outputs: dist/<id>-<version>.cpm (git-ignored; upload as a GitHub Release asset)
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)
ID_RE = re.compile(r"^[a-zA-Z0-9._-]+$")
CAPABILITIES = {
    "workspace:read", "workspace:write", "commands", "editor:read",
    "editor:edit", "editor:decorations", "terminal:exec", "network",
}
HEX_COLOR = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)


def fail(message: str) -> "SystemExit":
    print(f"ERROR: {message}", file=sys.stderr)
    return SystemExit(1)


def validate_manifest(ext_dir: Path, manifest: dict) -> None:
    ext_id = str(manifest.get("id", "")).strip()
    if not ID_RE.match(ext_id) or ".." in ext_id:
        raise fail(f"{ext_dir}: invalid extension id {ext_id!r}")
    if not str(manifest.get("name", "")).strip():
        raise fail(f"{ext_dir}: manifest name is required")
    version = str(manifest.get("version", "")).strip()
    if not SEMVER.match(version):
        raise fail(f"{ext_dir}: version {version!r} is not valid SemVer")
    for cap in manifest.get("capabilities") or []:
        if cap not in CAPABILITIES:
            raise fail(f"{ext_dir}: unknown capability {cap!r}")
    for theme in (manifest.get("contributes") or {}).get("themes") or []:
        for key in ("id", "label", "path"):
            if not str(theme.get(key, "")).strip():
                raise fail(f"{ext_dir}: theme contribution requires id/label/path")
        rel = str(theme["path"]).replace("\\", "/")
        parts = rel.split("/")
        if rel.startswith("/") or ".." in parts or any(p in ("", ".") for p in parts):
            raise fail(f"{ext_dir}: unsafe theme path {theme['path']!r}")
        theme_file = ext_dir / theme["path"]
        if not theme_file.is_file():
            raise fail(f"{ext_dir}: theme file does not exist: {theme['path']}")
        data = json.loads(theme_file.read_text(encoding="utf-8"))
        colors = data.get("colors") or {}
        for key, value in colors.items():
            if not HEX_COLOR.match(str(value).strip()):
                raise fail(f"{theme_file}: color {key}={value!r} is not a hex color")
        for rule in data.get("tokenColors") or []:
            fg = ((rule.get("settings") or {}).get("foreground") or "").strip()
            if fg and not HEX_COLOR.match(fg):
                raise fail(f"{theme_file}: token foreground {fg!r} is not a hex color")


def build(ext_dir: Path, out_dir: Path) -> Path:
    manifest_path = ext_dir / "extension.json"
    if not manifest_path.is_file():
        raise fail(f"{ext_dir}: missing extension.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    validate_manifest(ext_dir, manifest)

    out_dir.mkdir(parents=True, exist_ok=True)
    archive_path = out_dir / f"{manifest['id']}-{manifest['version']}.cpm"
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(p for p in ext_dir.rglob("*") if p.is_file()):
            arcname = "extension/" + path.relative_to(ext_dir).as_posix()
            info = zipfile.ZipInfo(arcname, date_time=ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, path.read_bytes())
    return archive_path


def discover_extensions() -> list[Path]:
    found = []
    for parent in ("themes", "languages", "extensions"):
        base = ROOT / parent
        if base.is_dir():
            found += sorted(p for p in base.iterdir() if p.is_dir() and (p / "extension.json").is_file())
    return found


def main(argv: list[str]) -> int:
    dirs = [Path(a) for a in argv[1:]] or discover_extensions()
    if not dirs:
        print("ERROR: no extension directories found", file=sys.stderr)
        return 1
    out_dir = ROOT / "dist"
    for ext_dir in dirs:
        archive = build(ext_dir, out_dir)
        data = archive.read_bytes()
        print(f"{archive.name}  sha256={hashlib.sha256(data).hexdigest()}  size={len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
