#!/usr/bin/env python3
"""Validate NA templates, the repository license, version and localized READMEs."""

from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT_URL = "https://github.com/48ytw4q7zg-sudo/all_license_na"
UPSTREAM_URL = "https://github.com/the-shop/mitnc"
PROJECT_VERSION = "1.3.1"
README_FILES = [
    "README.en.md", "README.md", "README.hi.md", "README.es.md",
    "README.ar.md", "README.fr.md", "README.bn.md", "README.pt.md",
    "README.id.md", "README.ur.md",
]
SPDX_SOURCES = {
    "AGPL-3.0na.md": "AGPL-3.0-only", "Apache-2.0na.md": "Apache-2.0",
    "BSD-2-Clause-na.md": "BSD-2-Clause", "BSD-3-Clause-na.md": "BSD-3-Clause",
    "BSL-1.0na.md": "BSL-1.0", "CC0-1.0na.md": "CC0-1.0",
    "EPL-2.0na.md": "EPL-2.0", "GPL-2.0na.md": "GPL-2.0-only",
    "GPL-3.0na.md": "GPL-3.0-only", "LGPL-2.1na.md": "LGPL-2.1-only",
    "MITna.md": "MIT", "MPL-2.0na.md": "MPL-2.0",
    "Unlicense-na.md": "Unlicense", "MITna-cs.md": "MIT",
}
LICENSE_MARKERS = [
    "Author of this NA edition: Qxw", "NA-1.2 Addendum",
    "5. NOTICE AND FLOW-DOWN (EVERY HOP)", PROJECT_URL, UPSTREAM_URL,
    "prominent attribution to the all_license_na project", "Strict No Claude",
    "NO ANTHROPIC / NO CLAUDE", "1(viii)", "no independent-user exemption",
    "LLM RESEARCH NOTICE", "This project involves LLM research",
    "MIT + NO CLAUDE License (MITNC-1.0)", "https://spdx.org/licenses/",
]
errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_text(path: Path) -> str:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        fail(f"{path.relative_to(ROOT)}: UTF-8 BOM found")
    if b"\r\n" in data:
        fail(f"{path.relative_to(ROOT)}: CRLF found; use LF")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"{path.relative_to(ROOT)}: invalid UTF-8: {exc}")
        return ""


def fetch_spdx(spdx_id: str) -> str | None:
    url = (
        "https://raw.githubusercontent.com/spdx/license-list-data/main/text/"
        f"{spdx_id}.txt"
    )
    request = urllib.request.Request(url, headers={"User-Agent": "all_license_na-validator"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8").rstrip("\n")
    except Exception as exc:
        warnings.append(f"could not fetch {spdx_id} from SPDX ({exc}); verbatim check skipped")
        return None


def check_na_file(path: Path) -> None:
    text = read_text(path)
    flat = " ".join(text.split())
    for marker in LICENSE_MARKERS:
        if marker not in text and marker not in flat:
            fail(f"{path.name}: missing required marker {marker!r}")
    if "SPDX-License-Identifier: LicenseRef-" not in text:
        fail(f"{path.name}: missing custom LicenseRef identifier")
    if "NA-1.2" not in text:
        fail(f"{path.name}: missing NA-1.2 identifier")
    spdx_id = SPDX_SOURCES.get(path.name)
    if spdx_id:
        original = fetch_spdx(spdx_id)
        if original is not None and original not in text:
            fail(f"{path.name}: original SPDX text for {spdx_id} is not verbatim")
    else:
        warnings.append(f"{path.name}: no SPDX source mapping; verbatim check skipped")


def check_readme(path: Path) -> None:
    text = read_text(path)
    if PROJECT_VERSION not in text:
        fail(f"{path.name}: missing project version {PROJECT_VERSION}")
    if "GPL-3.0-only" not in text:
        fail(f"{path.name}: missing project GPL-3.0-only statement")
    if "LicenseRef-GPL-3.0NA-1.2" not in text:
        fail(f"{path.name}: missing separate GPL-3.0NA LicenseRef")
    first = text.splitlines()[0] if text.splitlines() else ""
    for name in README_FILES:
        if name not in first:
            fail(f"{path.name}: first-line language menu missing {name}")
    if path.name in ("README.md", "README.en.md"):
        for marker in (PROJECT_URL, UPSTREAM_URL, "Qxw"):
            if marker not in text:
                fail(f"{path.name}: missing attribution marker {marker!r}")
        if path.name == "README.md" and "不同作品/不同授权轨道" not in text:
            fail("README.md: missing separate GPL/NA licensing explanation")
        if path.name == "README.en.md" and "different works/grant tracks" not in text:
            fail("README.en.md: missing separate GPL/NA licensing explanation")


def main() -> int:
    version_path = ROOT / "VERSION"
    if not version_path.is_file():
        fail("VERSION: missing")
    elif read_text(version_path).strip() != PROJECT_VERSION:
        fail(f"VERSION: expected exactly {PROJECT_VERSION}")

    license_files = sorted(ROOT.glob("*na.md"))
    variant = ROOT / "MITna-cs.md"
    if variant.is_file():
        license_files = sorted(set(license_files) | {variant})
    if len(license_files) != 14:
        fail(f"expected 13 base NA templates plus MITna-cs.md; found {len(license_files)}")
    for path in license_files:
        check_na_file(path)

    cs_path = ROOT / "NA-CS-1.0-addendum.md"
    if not cs_path.is_file():
        fail("NA-CS-1.0-addendum.md: missing")
    else:
        cs_text = read_text(cs_path)
        for marker in ("CS-1.0 Addendum", "LicenseRef-NA-CS-1.0", "CLAUDE-TRIGGERED SOURCE-SHARING REQUIREMENT"):
            if marker not in cs_text:
                fail(f"NA-CS-1.0-addendum.md: missing {marker!r}")

    for name in README_FILES:
        path = ROOT / name
        if not path.is_file():
            fail(f"{name}: missing")
        else:
            check_readme(path)

    license_path = ROOT / "LICENSE"
    if not license_path.is_file():
        fail("LICENSE: missing")
    else:
        license_text = read_text(license_path)
        for marker in ("SPDX-License-Identifier: GPL-3.0-only", "GNU GENERAL PUBLIC LICENSE", "Version 3, 29 June 2007", "Copyright (c) 2026 Qxw"):
            if marker not in license_text:
                fail(f"LICENSE: missing {marker!r}")
        if "GNU AFFERO GENERAL PUBLIC LICENSE" in license_text or "Version 3, 19 November 2007" in license_text:
            fail("LICENSE: root project license still contains AGPL-3.0")
        official = fetch_spdx("GPL-3.0-only")
        if official is not None and official not in license_text:
            fail("LICENSE: GPL-3.0-only text is not reproduced verbatim")

    for name in ("UPSTREAM.md", "UPSTREAM.en.md"):
        if not (ROOT / name).is_file():
            fail(f"{name}: missing")
    for warning in warnings:
        print(f"WARN: {warning}")
    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(license_files)} NA templates, {len(README_FILES)} localized READMEs, VERSION and GPL-3.0-only LICENSE validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
