#!/usr/bin/env python3
"""Build the SHA-256 manifest and deterministic ZIP for CMPA demonstration 1.0.2."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

VERSION = "1.0.2"
HERE = Path(__file__).resolve().parent
MANIFEST_NAME = f"DIO-MF-CMPA-Demonstration-SHA256-v{VERSION}.json"
ARCHIVE_NAME = f"DIO-MF-CMPA-Demonstration-v{VERSION}.zip"
EXCLUDED = {MANIFEST_NAME, ARCHIVE_NAME}

def payload_files() -> list[Path]:
    return sorted(path for path in HERE.iterdir() if path.is_file() and path.name not in EXCLUDED)

def main() -> None:
    files = payload_files()
    manifest = {
        "package": "DIO-MF-CMPA-Demonstration",
        "version": VERSION,
        "hash_algorithm": "SHA-256",
        "repository_path": "demonstrations/cmpa-case-002/v1.0.2/",
        "files": [
            {"path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}
            for path in files
        ],
        "excluded_from_file_list": [MANIFEST_NAME, ARCHIVE_NAME],
        "zip_contents": [path.name for path in files] + [MANIFEST_NAME],
    }
    manifest_path = HERE / MANIFEST_NAME
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # Parse the manifest back before packaging; this catches malformed JSON immediately.
    parsed_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if parsed_manifest["version"] != VERSION or len(parsed_manifest["files"]) != len(files):
        raise RuntimeError("Manifest round-trip validation failed.")
    archive_path = HERE / ARCHIVE_NAME
    with ZipFile(archive_path, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files + [manifest_path]:
            info = ZipInfo(path.name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(archive_path, "r") as archive:
        bad_entry = archive.testzip()
        if bad_entry:
            raise RuntimeError(f"ZIP CRC check failed for {bad_entry}")
        expected = sorted([path.name for path in files] + [MANIFEST_NAME])
        if sorted(archive.namelist()) != expected:
            raise RuntimeError("ZIP entry inventory differs from the declared package inventory.")
    print(f"Built {MANIFEST_NAME} ({manifest_path.stat().st_size} bytes)")
    print(f"Built {ARCHIVE_NAME} ({archive_path.stat().st_size} bytes)")
    print(f"Hashed {len(files)} payload files; ZIP CRC and inventory checks passed.")

if __name__ == "__main__":
    main()
