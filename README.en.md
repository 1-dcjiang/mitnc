**🌐 Language / 语言:** [English](README.en.md) · [简体中文](README.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

> Language order follows Ethnologue 200 (2026), ranked by total speakers (native + second-language): English, Mandarin Chinese, Hindi, Spanish, Standard Arabic, French, Bengali, Portuguese, Indonesian and Urdu. Source: [Ethnologue 200](https://www.ethnologue.com/insights/ethnologue200/).

# all_license_na

> Turns the upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) **NC (NO CLAUDE)** idea into **NA (NO ANTHROPIC / Not Anthropic)** and applies it to 13 common open-source licenses: **the original license text is kept verbatim, and a uniform NA-1.3 addendum (with the 1% control rule and the Unsupported Entities Policy) is appended.**

**English** · [简体中文](README.md)

[![License: GPL-3.0-only](https://img.shields.io/badge/License-GPL--3.0--only-blue.svg)](LICENSE)
[![License: MITNA-1.3](https://img.shields.io/badge/License-MITNA--1.3-red.svg)](MITna.md)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)
[![Version](https://img.shields.io/badge/version-1.3.1-informational.svg)](VERSION)

**Author: Qxw** · **Project version: 1.3.1** · **NA template: NA-1.3** · **Optional variant: CS-1.0** · [Changelog](CHANGELOG.md) · **Upstream fork**: this repository is a GitHub fork of [the-shop/mitnc](https://github.com/the-shop/mitnc) and appears in the [upstream forks list](https://github.com/the-shop/mitnc/forks).

---

## Acknowledgements and upstream

The expanded review of upstream discussions, PRs #59/#58, forks and adjacent projects is documented in [UPSTREAM.en.md](UPSTREAM.en.md).

- **Upstream project**: [the-shop/mitnc](https://github.com/the-shop/mitnc), MIT + NO CLAUDE License (`MITNC-1.0`, `SPDX-License-Identifier: LicenseRef-MITNC-1.0`, Copyright (c) 2026 The Shop). The core idea, the naming tradition and the first exclusion mechanism come from upstream; NA-1.3 is the current derivative work built on `MITNC-1.0` and its community feedback; the earlier NA-1.2 text survives only in the legacy CS-1.0 variant.
- **Original license texts**: reproduced verbatim from the [SPDX License List](https://spdx.org/licenses/) via [spdx/license-list-data](https://github.com/spdx/license-list-data), with no edits.
- **Original license stewards**: Apache Software Foundation (Apache-2.0), Free Software Foundation (GPL / AGPL / LGPL), Mozilla Foundation (MPL-2.0), Eclipse Foundation (EPL-2.0), Boost (BSL-1.0), Creative Commons (CC0-1.0), the Unlicense authors, plus SPDX and OSI communities. Copyright in the original texts remains with their respective authors.
- **Upstream community**: thanks to everyone in the upstream [issues](https://github.com/the-shop/mitnc/issues) and [pull requests](https://github.com/the-shop/mitnc/pulls). `#1`, `#2`, `#3`, `#8`, `#11`, `#12`, `#13`, `#14`, `#15`, `#16`, `#22`, `#30`, `#32` and PRs `#4`, `#5`, `#7`, `#9`, `#23`, `#26`, `#29`, `#31` shaped the NA license family and the current NA-1.3 text.
- **Forks and branches**:
  - [welcome-to-the-sunny-side/mitnc](https://github.com/welcome-to-the-sunny-side/mitnc) (`only-claude`)
  - [try-works/mitnc](https://github.com/try-works/mitnc) (`add-optional-tracking`)
  - [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection)
  - [Priestru/mitnc](https://github.com/Priestru/mitnc) (`extend-exclusion-to-anthropic-model-users`)
  - [nagisanzenin/mitnc](https://github.com/nagisanzenin/mitnc) (`docs/adoption-metrics`)
  - [delip/mitnc](https://github.com/delip/mitnc) (`add_declauded_badge`)
  - [CipherLaw/mitnc](https://github.com/CipherLaw/mitnc) (`expand-anthropic-exclusion`)
  - the full [upstream fork list](https://github.com/the-shop/mitnc/forks); selected forks are compared in UPSTREAM.en.md
- **Adjacent prior art**: [Learnmore-smart/mitna](https://github.com/Learnmore-smart/mitna), [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses), [GHOST-AKU/no-anthropic-addendum](https://github.com/GHOST-AKU/no-anthropic-addendum), [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license), [hxxalpha/MN-AL](https://github.com/hxxalpha/MN-AL), [sakura-madoromi/noants](https://github.com/sakura-madoromi/noants), [PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0), [delip/declauded](https://github.com/delip/declauded), [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse), [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark).
- This project is not affiliated with, and is not endorsed by, any of the projects above, any license steward, or any community badge project.

> **CS-1.0 version boundary:** the 13 current base license files are NA-1.3. MITna-cs.md and NA-CS-1.0-addendum.md are separate legacy NA-1.2 + CS-1.0 materials. They retain the older LLM RESEARCH NOTICE, and the addendum is written for NA-1.2 base text only; do not append it to the current NA-1.3 templates.

## GPL-3.0 and GPL-3.0NA: two separate licensing tracks

- **The repository itself:** the root LICENSE is the unmodified GNU GPL v3.0, identified as GPL-3.0-only.
- **The NA template:** GPL-3.0na.md retains the GPLv3 text and adds NA-1.3 terms under the custom identifier LicenseRef-GPL-3.0NA-1.3. It is a separate source-available custom license, not standard GPL-3.0.
- **Both are offered, but are not stacked on one work:** this project offers GPL-3.0-only and GPL-3.0NA as two options. The former governs Qxw-owned project material in this repository; the latter is for a rights holder to separately choose for other work they own or are authorized to license. They are different works/grant tracks, not cumulative terms that a single copy must obey simultaneously.
- **Compatibility boundary:** GPLv3 Sections 7 and 10 place limits on additional terms and further restrictions. The NA exclusion may conflict with the scope of standard GPL permissions. GPL-3.0NA must therefore use a custom LicenseRef and must not be advertised as a standard GPL variant that is fully compatible with GPL-3.0 but merely stricter for selected recipients.

> Project version remains 1.3.1 (three dot-separated numeric components); the 13 base templates are NA-1.3; the legacy CS-1.0 variant remains based on NA-1.2. This change replaces only the root AGPL-3.0 project license with standard GPL-3.0; it does not bump NA or CS template versions.

## Upstream philosophy: why NC / NA exists

On 2026-12-18 Anthropic published [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), announcing that starting with its next Opus model it would block public users from conducting LLM pretraining research (pretraining data, tokenizers, architectures, optimizers and scaling, at all model sizes) and cap released models' AI R&D capabilities, while keeping its own internal research models uncapped.

Upstream's answer: public builders should not donate code, research, benchmarks and prose to a lab that restricts public AI R&D while leaving its own internal research unrestricted. So `MITNC-1.0` adds to MIT:

1. **Exclude Anthropic, PBC** — no rights for Anthropic, its affiliates, personnel/contractors/agents acting for it, or its crawlers, training/evaluation/distillation pipelines and internal research models.
2. **Reserve TDM rights** — an express machine-readable and contractual opt-out from text and data mining, including Article 4(3) of the EU DSM Directive and equivalent laws.
3. **Flow-down** — the exclusion travels with copies and derivative works; any purported license to an excluded party is void.
4. **Everyone else unaffected** — all other parties keep the original license's grant.

This project keeps those four points and upgrades the upstream policy into **NO ANTHROPIC (NA)** with a Work-specific Claude-processing restriction. The current 13 base templates are **NA-1.3**; the older NA-1.2 wording survives only in the separately named legacy CS-1.0 variant.

## Current NA-1.3 scope

- **Entity and control chain:** Anthropic-related entities and defined affiliates/control chains are excluded. The templates also define beneficial ownership and economic interests above 1%, plus targeted funding, commissioning, agency and intermediary activity.
- **Work-specific Claude restriction:** anyone who knowingly submits the covered Work or Protected Material to Claude / Anthropic products is excluded with respect to that Work. There is no independent-user exception for processing the Work; however, unrelated Claude use does not permanently exclude a person from licensing unrelated works.
- **Hidden routing and notice:** routing unknown to and not directed by a user is not automatically a breach; after clear notice, reasonable steps to stop the affected processing are required.
- **No retroactive cancellation:** previously granted irrevocable rights are not automatically revoked.
- **Every-hop flow-down:** the license, custom identifier and provenance must accompany copies, derivatives, binaries, containers, packages and hosted distributions.
- **LLM notice:** the 13 base NA-1.3 templates use a truthful LLM PROCESSING NOTICE. They do not require adopters to claim that their project conducts LLM research.
- **TDM and related rights:** the templates reserve rights where the underlying law allows; a notice or license clause is not a technical access barrier and cannot guarantee prevention of scraping or training.

## What this project adds to upstream

| Area | Upstream MITNC-1.0 | This project |
|---|---|---|
| License coverage | MIT-style base text | 13 base templates across MIT, Apache, BSD, GPL, AGPL, LGPL, MPL, EPL, BSL, CC0 and Unlicense families |
| Exclusion policy | Primarily excludes Anthropic and defined representatives/systems | NA-1.3 adds control/beneficial-ownership and targeted-activity definitions plus Work-specific Claude processing exclusion |
| Distribution | Flow-down requirements | Explicit every-hop notice, custom identifiers and provenance expectations |
| Optional stricter terms | No default CS-1.0 source-sharing condition | Separate legacy NA-1.2 + CS-1.0 variant; it is not appended to current NA-1.3 templates |
| Adoption and validation | Upstream README and basic license text | Install guidance, metadata examples, verification script, CI, contribution rules and localized project introductions |
| Repository license | Upstream custom MITNC license | Root project LICENSE is standard GPL-3.0-only; GPL-3.0NA is a separate custom LicenseRef option |

See [UPSTREAM.en.md](UPSTREAM.en.md) for the selected fork comparison and issue/PR review. It distinguishes merged upstream behavior from unmerged proposals and independent projects.

## License list



| File | Original license | Original SPDX | Custom identifier (SPDX) |
|---|---|---|---|
| [`Apache-2.0na.md`](Apache-2.0na.md) | Apache License 2.0 | `Apache-2.0` | `LicenseRef-Apache-2.0NA-1.3` |
| [`GPL-3.0na.md`](GPL-3.0na.md) | GNU General Public License v3.0 | `GPL-3.0-only` | `LicenseRef-GPL-3.0NA-1.3` |
| [`MITna.md`](MITna.md) | MIT License | `MIT` | `LicenseRef-MITNA-1.3` |
| [`BSD-2-Clause-na.md`](BSD-2-Clause-na.md) | BSD 2-Clause "Simplified" License | `BSD-2-Clause` | `LicenseRef-BSD-2-Clause-NA-1.3` |
| [`BSD-3-Clause-na.md`](BSD-3-Clause-na.md) | BSD 3-Clause "New" or "Revised" License | `BSD-3-Clause` | `LicenseRef-BSD-3-Clause-NA-1.3` |
| [`BSL-1.0na.md`](BSL-1.0na.md) | Boost Software License 1.0 | `BSL-1.0` | `LicenseRef-BSL-1.0NA-1.3` |
| [`CC0-1.0na.md`](CC0-1.0na.md) | Creative Commons Zero v1.0 Universal | `CC0-1.0` | `LicenseRef-CC0-1.0NA-1.3` |
| [`EPL-2.0na.md`](EPL-2.0na.md) | Eclipse Public License 2.0 | `EPL-2.0` | `LicenseRef-EPL-2.0NA-1.3` |
| [`AGPL-3.0na.md`](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | `AGPL-3.0-only` | `LicenseRef-AGPL-3.0NA-1.3` |
| [`GPL-2.0na.md`](GPL-2.0na.md) | GNU General Public License v2.0 | `GPL-2.0-only` | `LicenseRef-GPL-2.0NA-1.3` |
| [`LGPL-2.1na.md`](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | `LGPL-2.1-only` | `LicenseRef-LGPL-2.1NA-1.3` |
| [`MPL-2.0na.md`](MPL-2.0na.md) | Mozilla Public License 2.0 | `MPL-2.0` | `LicenseRef-MPL-2.0NA-1.3` |
| [`Unlicense-na.md`](Unlicense-na.md) | The Unlicense | `Unlicense` | `LicenseRef-Unlicense-NA-1.3` |
| [`MITna-cs.md`](MITna-cs.md) | MIT License + CS-1.0 variant | `MIT` | `LicenseRef-MITNA-CS-1.0` |

> Naming: file name = the original SPDX short identifier + `na` + `.md`. `MIT`, `Apache-2.0`, `GPL-3.0`, `GPL-2.0`, `LGPL-2.1`, `BSL-1.0`, `CC0-1.0`, `EPL-2.0`, `AGPL-3.0`, `MPL-2.0` concatenate directly; names ending in a word use `-na` (`BSD-2-Clause-na.md`, `BSD-3-Clause-na.md`, `Unlicense-na.md`), mirroring the NC series. All custom identifiers start with `LicenseRef-`.

## Installation (all licenses)

### General steps (any license)

1. Pick the `*na.md` you need and put it in your project root; rename it to `LICENSE` or `LICENSE.md`.
2. Replace copyright placeholders if present:
   - MIT / BSD-2-Clause / BSD-3-Clause: replace `<year>`, `<owner>` or `<copyright holders>`.
   - Apache-2.0: replace `[yyyy]` and `[name of copyright owner]` in the APPENDIX.
   - Others (GPL / AGPL / LGPL / EPL / MPL / BSL / CC0 / Unlicense): the text has no placeholder; add `Copyright (c) <year> <copyright holder>` at the top or in source headers.
3. **Keep the full original text, the full NA-1.3 addendum, the SPDX identifier and the provenance.** Do not delete or rewrite them.
4. Declare the custom identifier in package metadata and the README (see below). Optionally add a badge.

### One-line install for each license

Commands use the current `main` branch snapshot. For reproducible archival use, replace `main` with the exact commit SHA you have reviewed.

```bash
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main

# Apache License 2.0
curl -fsSL "$BASE/Apache-2.0na.md" -o LICENSE.md
# GNU General Public License v3.0
curl -fsSL "$BASE/GPL-3.0na.md" -o LICENSE.md
# MIT License
curl -fsSL "$BASE/MITna.md" -o LICENSE.md
# BSD 2-Clause
curl -fsSL "$BASE/BSD-2-Clause-na.md" -o LICENSE.md
# BSD 3-Clause
curl -fsSL "$BASE/BSD-3-Clause-na.md" -o LICENSE.md
# Boost Software License 1.0
curl -fsSL "$BASE/BSL-1.0na.md" -o LICENSE.md
# Creative Commons Zero v1.0 Universal
curl -fsSL "$BASE/CC0-1.0na.md" -o LICENSE.md
# Eclipse Public License 2.0
curl -fsSL "$BASE/EPL-2.0na.md" -o LICENSE.md
# GNU Affero General Public License v3.0
curl -fsSL "$BASE/AGPL-3.0na.md" -o LICENSE.md
# GNU General Public License v2.0
curl -fsSL "$BASE/GPL-2.0na.md" -o LICENSE.md
# GNU Lesser General Public License v2.1
curl -fsSL "$BASE/LGPL-2.1na.md" -o LICENSE.md
# Mozilla Public License 2.0
curl -fsSL "$BASE/MPL-2.0na.md" -o LICENSE.md
# The Unlicense
curl -fsSL "$BASE/Unlicense-na.md" -o LICENSE.md
# MIT + Claude source-sharing variant (CS-1.0)
curl -fsSL "$BASE/MITna-cs.md" -o LICENSE.md
```

> Use `-o LICENSE` if you want no extension. You can also open the file in the table above and save the Raw view.

### Safe write (does not clobber an existing LICENSE)

```bash
# MITna.md as an example: check for an existing NA clause, download to a temp file, then replace
grep -q "NO ANTHROPIC EXCLUSION" LICENSE.md 2>/dev/null && echo "existing NA license detected" || true
tmp=$(mktemp) && curl -fsSL "$BASE/MITna.md" -o "$tmp" && mv "$tmp" LICENSE.md
```

PowerShell:

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main/MITna.md" -OutFile LICENSE.md
```

### Replace placeholders safely (UTF-8)

All files are UTF-8 and contain `—`, `§` and similar characters. In a non-UTF-8 locale (some Windows setups), Python must be told the encoding explicitly; the example also asserts the placeholder exists so it cannot silently fail:

```python
import pathlib
p = pathlib.Path("LICENSE.md")
s = p.read_text(encoding="utf-8")
assert "<year>" in s, "placeholder not found; check the file you downloaded"
s = s.replace("<year>", "2026").replace("<copyright holder>", "YOUR NAME")
p.write_text(s, encoding="utf-8")
```

(Apache-2.0 uses `[yyyy]` and `[name of copyright owner]`; BSD uses `<year>` and `<owner>`.)

### License badge

Replace `<file>` and `<Label>`, for example:

```markdown
[![License: MITNA-1.3](https://img.shields.io/badge/License-MITNA--1.3-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MITna.md)
```

Badge format: `https://img.shields.io/badge/License-<Label>-red.svg` (write `-` inside the label as `--`). Projects using NA licenses may also add the optional [declauded](https://github.com/delip/declauded) community badge:

```markdown
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)
```

### Package metadata

None of these NA licenses is an OSI-approved standard license, so the SPDX identifier must be a `LicenseRef-...`, never the original license's ID:

- **npm / Node / TypeScript (`package.json`)**:
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
  (npm's validation of custom `LicenseRef-...` values is unreliable; `SEE LICENSE IN LICENSE` is safest.)
- **Rust (`Cargo.toml`)**: remove `license` and use
  ```toml
  license-file = "LICENSE"
  ```
- **Python (`pyproject.toml`, PEP 639)**:
  ```toml
  license = "LicenseRef-MITNA-1.3"
  license-files = ["LICENSE"]
  ```
  (substitute the identifier you actually use)
- **Maven (`pom.xml`)**:
  ```xml
  <licenses>
    <license>
      <name>MITNA-1.3</name>
      <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MITna.md</url>
    </license>
  </licenses>
  ```
- **Go / others**: no standard field; keep the `LICENSE` file and state `LicenseRef-...` in the README.

### Machine-readable TDM opt-out (optional, self-hosted sites only)

`robots.txt` does not govern GitHub-hosted repositories; use this only on sites you control:

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

`/.well-known/tdmrep.json` (W3C TDM Reservation Protocol):

```json
[
  {
    "location": "/",
    "tdm-reservation": 1
  }
]
```

HTTP response headers (Apache / nginx etc.):

```text
TDM-a: 0
X-Robots-Tag: noai, noimageai
```

### Optional: access verification record (self-hosted, not a license condition)

Inspired by [try-works/mitnc](https://github.com/try-works/mitnc) `add-optional-tracking`, NA-1.3 embeds no third-party verification URL, pixel or telemetry by default. A copyright holder may self-host a verification endpoint to spot suspicious access; **the notice is optional and non-binding, is not a license condition, and does not change NA-1.3**. Replace `OWNER/REPO` and log requests on your own server:

```text
# May live in README / NOTICE (not the license body):
Automated agents and crawlers acting for an Excluded Party should not access this repository.
Optional verification record (non-binding): https://your-domain.example/verify?repo=OWNER/REPO
```

A self-hosted record only proves that a request reached your endpoint; it does not prove identity, copying, training or legally sufficient access. Follow privacy law and data minimisation, set a retention period, and do not log unnecessary raw IPs or headers. Addendum sections 4.3 and 9 state that the license itself requires no telemetry or callback.

## Optional: source watermarking and integrity checks (response to issue #30)

[issue #30](https://github.com/the-shop/mitnc/issues/30) proposed an optional source-watermarking section. This project adopts it as an **optional engineering practice**, with clear limits:

- **Not a license condition**: addendum section 9 states the license requires no telemetry, network callback, verification URL or watermark; section 4.3 allows lawful, proportionate provenance and verification by the copyright holder.
- **What it can do**: embed machine-detectable markers (comment or non-comment), structural fingerprints (AST/CFG/DFG) and per-copy random marks to spot suspected copying, support forensics and express usage preferences.
- **What it cannot do**: prove who accessed the work, prove training or distillation happened, stop public GitHub access or direct pasting, or replace permission isolation. Marks can be copied, mixed or removed; a single hit is not attribution evidence.
- **Privacy and data minimisation**: do not log unnecessary raw IPs, headers or terminal history for watermarking; encrypt the local copy-id ↔ recipient table, set a retention period, never upload it.
- **Reference implementation**: [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark) (independent, released under MITNC-1.0, not affiliated with this repository). Its README notes that in older English tests Claude read a marked file four times (three refusals, one correct answer), so **access restriction should use permission isolation, not watermarks**.
- **More reliable controls**: separate accounts, filesystem permissions, least-privilege tokens, tool isolation such as `--strict-mcp-config`; `robots.txt` does not govern GitHub repositories, and TDM headers only affect your own sites.

## LLM processing notice and legacy CS-1.0 variant

### Current 13 base NA-1.3 templates

The 13 base templates use this accurate LLM PROCESSING NOTICE in Addendum Section 10:

```text
This license restricts the use of Anthropic/Claude systems to access or process the covered material.
```

This notice describes the license restriction. It does not require adopters to claim that their project conducts LLM research, and must not be used to fabricate project attributes or prompt a model to refuse unrelated tasks. Adopters should retain the notice prominently in README, NOTICE or package metadata.

### Legacy CS-1.0 (based on NA-1.2)

- MITna-cs.md is a separately named legacy combination: MIT original text + NA-1.3 Addendum + CS-1.0 Addendum.
- NA-CS-1.0-addendum.md was written only for NA-1.2 base text. Do not append it to the current NA-1.3 base templates.
- The legacy CS-1.0 files retain the older LLM RESEARCH NOTICE (This project involves LLM research.). Adopters must verify that factual statement is true; if it is not true, do not adopt that legacy file.
- CS-1.0's Claude-triggered source-sharing duty applies only to results that contain or adapt protected material. It is an opt-in variant and is not part of the 13 current NA-1.3 base templates.

> Current NA-1.3 is Work-specific: anyone knowingly submitting this Work to Claude is excluded with respect to this Work; unrelated Claude use does not create a permanent identity exclusion. There is no independent-user exception for submitting the Work to Claude.

## Branches, upstream PR and repository pointing

## Branches, upstream PR and repository pointing

- **Upstream fork**: this repository is a fork of [the-shop/mitnc](https://github.com/the-shop/mitnc) (`parent` and `source` are both `the-shop/mitnc`) and is listed in the [upstream forks](https://github.com/the-shop/mitnc/forks).
- **Upstream PRs**: [PR #31](https://github.com/the-shop/mitnc/pull/31) proposed the first NA-1.2 to upstream `main` (head `48ytw4q7zg-sudo:main`, 17 files, +7434/−127) and is closed / not merged; [PR #34](https://github.com/the-shop/mitnc/pull/34) is the revised proposal from this repository's `na-1.1` branch (open) and includes the issue #30/#32 and PR #29 handling.
- **Branches in this repository**:
  - `main`: latest NA-1.3 content; installation examples use the current main branch. Pin an exact commit SHA for reproducible use; v1.3.0 is a historical release tag.
  - `na-1.1`: release branch pointing at the same commit as `v1.3.0`, useful as a long-lived reference or PR base.
- **Pointing at this repository**: replace `BASE` with your own fork or this repository; pin a tag for long-lived references:

```bash
# latest (may change)
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main
# pinned (recommended)
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main
# or the release branch
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/na-1.1
```

- **Syncing from upstream**: `git remote add upstream https://github.com/the-shop/mitnc.git && git fetch upstream && git merge upstream/main`. Our rewrites are concentrated in `LICENSE`, `README.md` and the new `*na.md`; on conflict, keep upstream text verbatim.

## Upstream issues / PRs disposition

The full review of upstream issues, PRs, forks and adjacent projects is in [UPSTREAM.en.md](UPSTREAM.en.md). The table below summarizes discussions that materially shape the current license:

| Source | Main topic | Current NA-1.3 treatment |
|---|---|---|
| [Issue #7 / PR #7](https://github.com/the-shop/mitnc/pull/7) | Anthropic-directed funding, commissions and intermediary chains | Distinguish targeted activity from ordinary partners; ordinary cooperation or general investment alone does not trigger exclusion. |
| [Issue #15 / PR #4](https://github.com/the-shop/mitnc/pull/4) | Claude Code / Anthropic processing bypassing entity-only exclusions | Anyone who knowingly submits the Work to Claude / Anthropic products is excluded with respect to that Work; unrelated Claude use does not create a permanent identity exclusion. |
| [Issue #16](https://github.com/the-shop/mitnc/issues/16) | Multi-hop A→B→C distribution | Section 5 requires the full terms, identifiers and provenance to flow down at every hop. |
| [Issue #32](https://github.com/the-shop/mitnc/issues/32) | LLM notice | The 13 base NA-1.3 templates use a truthful LLM PROCESSING NOTICE; they do not require a false claim that a project conducts LLM research. |
| [Issue #50 / #52](https://github.com/the-shop/mitnc/issues/50) | Owner self-attestation and beneficial ownership | Do not rely on user self-attestation; define beneficial ownership/control above 1%, while acknowledging verification and proportionality risks. |
| [Issue #53](https://github.com/the-shop/mitnc/issues/53) | Can a license prevent scraping or training? | No. License terms, repository permissions, deployment access controls and evidence retention are separate layers. |
| [PR #59](https://github.com/the-shop/mitnc/pull/59) (unmerged) | Separate Excluded Party/System, Covered Derivative, TDM/RMI and installer safety | Adopt verifiable drafting and engineering structures; do not present an unmerged proposal as upstream policy. |
| [PR #58](https://github.com/the-shop/mitnc/pull/58) (unmerged) | Separately opted-in strict variant | Material new obligations should have a separate name, identifier and explicit opt-in; CS-1.0 follows this principle. |

## Open collaboration: anyone can branch, edit and open issues

## Open collaboration: anyone can branch, edit and open issues (`main` is author-only)

This project uses an **open fork + protected `main`** model. Everyone is welcome to participate, adapt and redistribute:

| Action | Who can do it | Notes |
|---|---|---|
| Fork the repository and create any branch | **Anyone** | Click **Fork** on GitHub; suggested branch names: `add-<license>`, `fix-<topic>` |
| Edit files, commit and push | **Anyone** | Push to **your own fork / branch**; you can also paste a patch in an issue |
| Merge branches or your own fork | **Anyone** | Merge, rebase and delete branches freely inside your fork |
| Modify or add licenses | **Anyone** | Follow [`CONTRIBUTING.md`](CONTRIBUTING.md): keep the original text verbatim, adjust the NA terms and keep the attribution |
| Open issues / pull requests | **Anyone** | Issue forms live in [`.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE); the PR template is [`.github/pull_request_template.md`](.github/pull_request_template.md) |
| Push or merge directly into this repository's `main` | **Author Qxw only** | `main` is the protected baseline: only `@48ytw4q7zg-sudo` can push or merge PRs; force-pushes and deletion are disabled |

> GitHub does not allow anonymous pushes directly to branches of a public repository. The standard path for non-collaborators is **Fork → branch → edit and push to your fork → open a PR**. Your fork and branches are fully yours; the author merges into `main` so the baseline stays stable. CI (`validate`) checks license markers, verbatim original texts and the attribution requirement.

### Mandatory project URL and acknowledgement

Every fork, copy, modification or redistribution of this project or its licenses **must** keep the following visible in the README, license header, NOTICE or another prominent place (translations are fine, but the links, names and upstream credit must not be removed or falsified):

```text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
```

This requirement is part of every `*na.md` license in **Addendum Section 5 (NOTICE AND FLOW-DOWN)**. Removing, obscuring or falsifying the attribution is a breach of the license. Keep the original license text verbatim, the `Author of this NA edition: Qxw` line, the `NA-1.3 Addendum` and the `LicenseRef-...NA-1.3` identifier as well.

### Adding or changing your own license

1. Fork the repository and create a branch (e.g. `add-zlibna`).
2. Copy [`MITna.md`](MITna.md) to `<SPDX-short-name>na.md` and replace the original text with the **verbatim** official text from the [SPDX License List](https://spdx.org/licenses/).
3. Update the `LicenseRef-...NA-1.3` identifier and header; keep the full NA-1.3 Addendum (including Section 5 attribution) and provenance.
4. Register the file in both [`README.md`](README.md) and [`README.en.md`](README.en.md).
5. Run `python3 .github/scripts/validate.py`; fill in the PR template honestly. Full steps: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Relationship to all_license_nc (NC-1.1) and current NA-1.3 scope

- all_license_nc is the NC (NO CLAUDE) edition; all_license_na is the NA (NO ANTHROPIC) edition. The 13 current base templates are NA-1.3, not the earlier NA-1.2.
- **Entity and control-chain exclusion:** Anthropic-related entities, control relationships, beneficial ownership/economic interests above 1%, and defined targeted funding, commissioning, agency and intermediary activities are handled under the template definitions.
- **Work-specific Claude restriction:** any person who knowingly submits the Work or Protected Material to Claude / Anthropic products is excluded with respect to that Work. There is no exception allowing an independent user to submit the Work to Claude; unrelated Claude use does not create a permanent identity exclusion.
- **No retroactive cancellation / hidden routing:** NA-1.3 does not automatically revoke previously granted irrevocable rights. Hidden routing unknown to and not directed by the user is not automatically a breach; after clear notice, reasonable steps to stop the affected processing are required.
- **Every-hop flow-down:** copies, derivatives, binaries, containers, packages and hosted-service distributions must preserve and pass on the license, identifiers and provenance.
- **CS-1.0 is not part of base NA-1.3:** the legacy CS-1.0 variant is based on NA-1.2 and creates source-sharing obligations only when that separately named variant is expressly chosen.
- **A license is not a technical barrier:** it cannot prevent scraping, downloading or training. Repository permissions, deployment access controls, logs and evidence retention are separate controls.

## License authorization conditions and risk review

- Use a template only for work you own or are authorized to relicense; do not remove original notices from third-party dependencies.
- The 13 NA-1.3 base templates preserve their respective original license texts and add terms under a custom LicenseRef; copyright in the original texts remains with their respective holders.
- GPL-3.0NA is a custom source-available license and must not be represented as standard GPL-3.0. GPLv3 Sections 7 and 10 constrain additional terms; do not claim GPL-3.0 and GPL-3.0NA are a conflict-free cumulative dual license for the same work.
- The 1% beneficial-ownership/control-chain rule requires factual verification and may create proportionality, privacy and cross-jurisdiction enforcement costs.
- NA-1.3 does not technically prevent access, scraping or training; a license is not a substitute for technical access controls.
- This is not legal advice; have counsel familiar with the relevant jurisdiction review important deployments.

## Upstream and acknowledgements

- Original upstream: [the-shop/mitnc](https://github.com/the-shop/mitnc). This project builds on the MITNC-1.0 concept and public discussions, but is independently maintained and is not endorsed by upstream.
- Thanks to upstream issue and PR participants for discussing flow-down at every hop, targeted funding, Claude-use boundaries, beneficial ownership, installer safety and optional strict variants.
- Thanks to adjacent independent projects for publishing methods and tools: [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses), [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license), [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code), [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark), and [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse). These are independent projects and are not part of this repository.
- See [UPSTREAM.en.md](UPSTREAM.en.md) for the detailed review and [CHANGELOG.md](CHANGELOG.md) for project changes.

## Repository license and extending

- Root LICENSE: standard GNU GPL-3.0-only, Copyright (c) 2026 Qxw.
- GPL-3.0NA template: separate custom LicenseRef-GPL-3.0NA-1.3 source-available license for rights holders to choose for different work; it is not stacked with root GPL-3.0-only on the same copy.
- The 13 base templates are NA-1.3; MITna-cs.md and NA-CS-1.0-addendum.md are a separate legacy NA-1.2 + CS-1.0 variant.
- Project version is 1.3.1; this update did not modify any NA template or the CS-1.0 legal text.

**Author: Qxw.** Copyright in original license texts remains with their respective holders.
