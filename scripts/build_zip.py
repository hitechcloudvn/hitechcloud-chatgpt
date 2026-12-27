#!/usr/bin/env python3
"""Build the ZIP that is uploaded at https://platform.openai.com/plugins.

The archive has plugin.json at its root (Agent Plugins format), plus mcp.json, skills/ and assets/.
Entries are sorted and time-stamped identically so the same sources always give the same bytes.

Usage: python -I scripts/build_zip.py [output dir]   ->   dist/hitechcloud-chatgpt-<version>.zip
"""

from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugin"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
SKIP_NAMES = {".DS_Store", "__pycache__"}
MAX_FILE = 5 * 1024 * 1024  # icons are limited to 5 MiB; nothing in the package should be larger


def main() -> int:
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "dist").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    version = json.loads((PLUGIN_DIR / "plugin.json").read_text(encoding="utf-8"))["version"]
    target = out_dir / f"hitechcloud-chatgpt-{version}.zip"
    files = sorted(
        p
        for p in PLUGIN_DIR.rglob("*")
        if p.is_file() and not (set(p.relative_to(PLUGIN_DIR).parts) & SKIP_NAMES) and p.suffix != ".pyc"
    )
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            if path.stat().st_size > MAX_FILE:
                raise SystemExit(f"{path} is larger than 5 MiB")
            info = zipfile.ZipInfo(path.relative_to(PLUGIN_DIR).as_posix(), date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if path.stat().st_mode & 0o111 else 0o644) << 16
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(target) as archive:
        names = archive.namelist()
    for required in ("plugin.json", "mcp.json"):
        if required not in names:
            raise SystemExit(f"{required} missing from the archive root")
    print(f"{target} ({len(names)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
