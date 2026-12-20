#!/usr/bin/env python3
"""Validate the NA license repository and contributor pull requests.

Runs offline checks on every *na.md file, README.md, README.en.md and LICENSE.
For the 13 known license files it also verifies that the original SPDX text is
still embedded verbatim (skipped with a warning when SPDX cannot be reached).
"""

from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

PROJECT_URL = "https://github.com/48ytw4q7zg-sudo/all_license_na"
UPSTREAM_URL = "https://github.com/the-shop/mitnc"
AUTHOR = "Qxw"
UPSTREAM_NAME = "the-shop/mitnc"

SPDX_SOURCES = {
    "AGPL-3.0na.md": "AGPL-3.0-only",
    "Apache-2.0na.md": "Apache-2.0",
    "BSD-2-Clause-na.md": "BSD-2-Clause",
    "BSD-3-Clause-na.md": "BSD-3-Clause",
    "BSL-1.0na.md": "BSL-1.0",
    "CC0-1.0na.md": "CC0-1.0",
    "EPL-2.0na.md": "EPL-2.0",
    "GPL-2.0na.md": "GPL-2.0-only",
    "GPL-3.0na.md": "GPL-3.0-only",
    "LGPL-2.1na.md": "LGPL-2.1-only",
    "MITna.md": "MIT",
    "MPL-2.0na.md": "MPL-2.0",
    "Unlicense-na.md": "Unlicense",
    "MITna-cs.md": "MIT",
}

LICENSE_MARKERS = [
    "Author of this NA edition: Qxw",
    "NA-1.2 Addendum",
    "5. NOTICE AND FLOW-DOWN (EVERY HOP)",
    PROJECT_URL,
    UPSTREAM_URL,
    UPSTREAM_NAME,
    "prominent attribution to the all_license_na project",
    "Strict No Claude",
    "NO ANTHROPIC / NO CLAUDE",
    "1(viii)",
    "no independent-user exemption",
    "LLM RESEARCH NOTICE",
    "This project involves LLM research",
    "MIT + NO CLAUDE License (MITNC-1.0)",
    "https://spdx.org/licenses/",
]

errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def read_text(path: Path) -> str:
    data = path.read_bytes()
    if data.startswith(b"\xef\xbb\xbf"):
        fail(f"{path.relative_to(ROOT)}: UTF-8 BOM found; write UTF-8 without BOM")
    if b"\r\n" in data:
        fail(f"{path.relative_to(ROOT)}: CRLF found; use LF line endings")
    return data.decode("utf-8")


def fetch_spdx(spdx_id: str) -> str | None:
    url = (
        "https://raw.githubusercontent.com/spdx/license-list-data/main/text/"
        f"{spdx_id}.txt"
    )
    request = urllib.request.Request(url, headers={"User-Agent": "all_license_na-validator"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8").rstrip("\n")
    except Exception as exc:  # noqa: BLE001 - CI should not fail on SPDX outage
        warnings.append(f"could not fetch {spdx_id} from SPDX ({exc}); verbatim check skipped")
        return None


def check_license_file(path: Path) -> None:
    rel = path.relative_to(ROOT)
    text = read_text(path)
    flat = " ".join(text.split())
    for marker in LICENSE_MARKERS:
        if marker not in text and marker not in flat:
            fail(f"{rel}: missing required text: {marker!r}")
    if "SPDX-License-Identifier: LicenseRef-" not in text:
        fail(f"{rel}: missing custom SPDX-License-Identifier (LicenseRef-...NA-1.2)")
    if "NA-1.2" not in text:
        fail(f"{rel}: missing NA-1.2 identifier")

    spdx_id = SPDX_SOURCES.get(path.name)
    if spdx_id is None:
        warnings.append(
            f"{rel}: not in SPDX_SOURCES; only structural checks ran. "
            "Add the new license ID to SPDX_SOURCES in .github/scripts/validate.py."
        )
        return
    original = fetch_spdx(spdx_id)
    if original is not None and original not in text:
        fail(f"{rel}: original SPDX text for {spdx_id} is not reproduced verbatim")


def check_readme(path: Path) -> None:
    rel = path.relative_to(ROOT)
    text = read_text(path)
    for marker in [PROJECT_URL, UPSTREAM_URL, AUTHOR, UPSTREAM_NAME]:
        if marker not in text:
            fail(f"{rel}: missing required attribution text: {marker!r}")
    if "agpl" not in text.lower():
        fail(f"{rel}: missing AGPL-3.0 project license statement")


def main() -> int:
    license_files = sorted(ROOT.glob("*na.md"))
    variant = ROOT / "MITna-cs.md"
    if variant.is_file():
        license_files = sorted(set(license_files) | {variant})
    if not license_files:
        fail("no *na.md license files found")

    for path in license_files:
        check_license_file(path)

    cs_addendum = ROOT / "NA-CS-1.0-addendum.md"
    if not cs_addendum.is_file():
        fail("NA-CS-1.0-addendum.md: missing")
    else:
        cs_text = read_text(cs_addendum)
        for marker in ("CS-1.0 Addendum", "LicenseRef-NA-CS-1.0", "CLAUDE-TRIGGERED SOURCE-SHARING REQUIREMENT"):
            if marker not in cs_text:
                fail(f"NA-CS-1.0-addendum.md: missing required text: {marker!r}")

    for name in ("README.md", "README.en.md"):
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
        if "GNU AFFERO GENERAL PUBLIC LICENSE" not in license_text:
            fail("LICENSE: AGPL-3.0 text missing")
        if "Copyright (c) 2026 Qxw" not in license_text:
            fail("LICENSE: author attribution 'Copyright (c) 2026 Qxw' missing")

    for warning in warnings:
        print(f"WARN: {warning}")
    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(license_files)} license files, READMEs and LICENSE validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
