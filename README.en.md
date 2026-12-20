# all_license_na

> Turns the upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) **NC (NO CLAUDE)** idea into **NA (NO ANTHROPIC / Not Anthropic)** and applies it to 13 common open-source licenses: **the original license text is kept verbatim, and a uniform NA-1.1 addendum (with the 1% control rule and the Unsupported Entities Policy) is appended.**

**English** · [简体中文](README.md)

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](LICENSE)
[![License: MITNA-1.1](https://img.shields.io/badge/License-MITNA--1.1-red.svg)](MITna.md)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)
[![Version](https://img.shields.io/badge/version-1.1.2-informational.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/releases/tag/v1.1.2)

**Author: Qxw** · **Version 1.1 (revision 2, tag `v1.1.2`)** · **Upstream fork**: this repository is a GitHub fork of [the-shop/mitnc](https://github.com/the-shop/mitnc) and appears in the [upstream forks list](https://github.com/the-shop/mitnc/forks).

---

## Acknowledgements and upstream

- **Upstream project**: [the-shop/mitnc](https://github.com/the-shop/mitnc), MIT + NO CLAUDE License (`MITNC-1.0`, `SPDX-License-Identifier: LicenseRef-MITNC-1.0`, Copyright (c) 2026 The Shop). The core idea, the naming tradition and the first exclusion mechanism come from upstream; NA-1.1 is a derivative work built on `MITNC-1.0` and its community feedback.
- **Original license texts**: reproduced verbatim from the [SPDX License List](https://spdx.org/licenses/) via [spdx/license-list-data](https://github.com/spdx/license-list-data), with no edits.
- **Original license stewards**: Apache Software Foundation (Apache-2.0), Free Software Foundation (GPL / AGPL / LGPL), Mozilla Foundation (MPL-2.0), Eclipse Foundation (EPL-2.0), Boost (BSL-1.0), Creative Commons (CC0-1.0), the Unlicense authors, plus SPDX and OSI communities. Copyright in the original texts remains with their respective authors.
- **Upstream community**: thanks to everyone in the upstream [issues](https://github.com/the-shop/mitnc/issues) and [pull requests](https://github.com/the-shop/mitnc/pulls). `#1`, `#2`, `#3`, `#8`, `#11`, `#12`, `#13`, `#14`, `#15`, `#16`, `#22`, `#30`, `#32` and PRs `#4`, `#5`, `#7`, `#9`, `#23`, `#26`, `#29`, `#31` shaped NA-1.1.
- **Forks and branches**:
  - [welcome-to-the-sunny-side/mitnc](https://github.com/welcome-to-the-sunny-side/mitnc) (`only-claude`)
  - [try-works/mitnc](https://github.com/try-works/mitnc) (`add-optional-tracking`)
  - [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection)
  - [Priestru/mitnc](https://github.com/Priestru/mitnc) (`extend-exclusion-to-anthropic-model-users`)
  - [nagisanzenin/mitnc](https://github.com/nagisanzenin/mitnc) (`docs/adoption-metrics`)
  - [delip/mitnc](https://github.com/delip/mitnc) (`add_declauded_badge`)
  - [CipherLaw/mitnc](https://github.com/CipherLaw/mitnc) (`expand-anthropic-exclusion`)
  - all remaining [the-shop/mitnc/forks](https://github.com/the-shop/mitnc/forks) (about 112 forks as of 2026-12-20; default branches and side branches were reviewed)
- **Adjacent prior art**: [Learnmore-smart/mitna](https://github.com/Learnmore-smart/mitna), [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses), [GHOST-AKU/no-anthropic-addendum](https://github.com/GHOST-AKU/no-anthropic-addendum), [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license), [hxxalpha/MN-AL](https://github.com/hxxalpha/MN-AL), [sakura-madoromi/noants](https://github.com/sakura-madoromi/noants), [PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0), [delip/declauded](https://github.com/delip/declauded), [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse), [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark).
- This project is not affiliated with, and is not endorsed by, any of the projects above, any license steward, or any community badge project.

## Upstream philosophy: why NC / NA exists

On 2026-12-18 Anthropic published [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), announcing that starting with its next Opus model it would block public users from conducting LLM pretraining research (pretraining data, tokenizers, architectures, optimizers and scaling, at all model sizes) and cap released models' AI R&D capabilities, while keeping its own internal research models uncapped.

Upstream's answer: public builders should not donate code, research, benchmarks and prose to a lab that restricts public AI R&D while leaving its own internal research unrestricted. So `MITNC-1.0` adds to MIT:

1. **Exclude Anthropic, PBC** — no rights for Anthropic, its affiliates, personnel/contractors/agents acting for it, or its crawlers, training/evaluation/distillation pipelines and internal research models.
2. **Reserve TDM rights** — an express machine-readable and contractual opt-out from text and data mining, including Article 4(3) of the EU DSM Directive and equivalent laws.
3. **Flow-down** — the exclusion travels with copies and derivative works; any purported license to an excluded party is void.
4. **Everyone else unaffected** — all other parties keep the original license's grant.

This project keeps those four points and upgrades "NO CLAUDE" to **NO ANTHROPIC (NA)**: the banned party is **the company and its chain of control**, not the Claude product.

## What NA means: Not Anthropic, not "Not Claude"

| Dimension | NC (NO CLAUDE, previous) | NA (NO ANTHROPIC, this project) |
|---|---|---|
| Full name | MITNC (NOT CLAUDE) | **MITNA (not anthropic)** — `NA = Not Anthropic` |
| Who is banned | Anthropic + anyone processing the work via Claude/Anthropic models | **Anthropic and entities on its chain of control**; independent developers are not excluded for using Claude products |
| Trigger | Use-based: using Claude makes you an Excluded Party | Entity-based: the company, entities >1% owned or controlled by it, and intermediaries acting for it |
| Product users | Excluded | **Not excluded**; independent users may keep using Claude as a tool, but may not act for Anthropic, and Anthropic gains no license |
| Control threshold | >50% voting interests or management control | **>1% direct or indirect ownership/interest** plus any control test (board, veto, agreement, proxy) |
| Named entities | None | Explicitly includes **Fable, Opus, Sonnet, Mythos** and other related entities, listed or unlisted |

### The 1% control rule and the Unsupported Entities Policy

NA-1.1 writes the supplied **"Updating restrictions on use by unsupported entities"** policy into section 3 of every `*na.md` and turns it into enforceable terms:

- **The company, not the product**: `"NA" stands for "Not Anthropic", not "Not Claude".` Independent developers do not become Excluded Parties for that use merely because they use Claude, Claude Code or another Anthropic product.
- **1% control rule**: any entity more than **1% owned, directly or indirectly**, by Anthropic and its affiliated group (including but not limited to **Fable, Opus, Sonnet, Mythos** and other listed or unlisted related entities) is an Excluded Party, wherever it is incorporated, registered, headquartered or operating.
- **Anti-circumvention**: shell subsidiaries, third-party intermediaries, ownership layered across jurisdictions, SPVs, trusts, joint ventures, proxies and nominees are all counted. Even below 1%, board appointment, veto rights, management or technical direction, or contractual control is enough.
- **Anti-laundering**: synthetic rewrites, summaries, AST transformations, distilled weights, third-party datasets, clean-room intermediaries and delivery of results only may not be used to bypass the exclusion.
- **Structural rationale**: entities controlled by Anthropic may be compelled by governance to redirect model outputs, integrate proprietary guardrails, transfer derived artifacts, or align downstream development with Anthropic's commercial and strategic priorities — regardless of local engineers' or management's intentions. They may repurpose the codebase, weights, tooling and documentation to build derivative products, embed competitive capabilities or fold components into closed systems, and may use distillation, fine-tuning, architecture replication and dataset leakage to accelerate proprietary development.
- **Enforcement**: ongoing risk review, ownership verification, usage telemetry checks and anti-circumvention workflows to detect disguised ultimate beneficial owners or controlling parties; licensees must keep records and certify ownership/control on reasonable request (section 4).
- **Privacy boundary**: the license itself **embeds no telemetry and requires no network callback or verification URL**; any verification a copyright holder performs must be lawful, proportionate and privacy-compliant. An optional verification-record template is below.
- **Change of control**: if a licensee is acquired by, merged with, enters a joint venture with, or otherwise comes under direct or indirect control of an Unsupported Enterprise, its rights terminate automatically and immediately.
- **The full policy text** lives in section 3 of every `*na.md`; it does not depend on this README.

> **Why the company and not the product?** A blanket ban on anyone using Claude would misclassify large numbers of independent developers, researchers and small teams, and would turn the terms into product-level blocking. NA targets the actual beneficiary and its chain of control: Anthropic, entities >1% owned or controlled by it, and intermediaries and agents acting for it. Independent users may still write code with Claude, but Anthropic gains no right to retain, train on, evaluate or distill the work; anyone funded, commissioned, controlled by or acting as an intermediary for Anthropic falls inside the exclusion.

## What this project improves over upstream, and why it is better

| Area | Upstream `the-shop/mitnc` (MITNC-1.0) | This project `all_license_na` (NA-1.1) | Advantage |
|---|---|---|---|
| License coverage | MIT only | **13 licenses** (Apache-2.0 / GPL-3.0 / MIT / BSD-2 / BSD-3 / BSL-1.0 / CC0 / EPL-2.0 / AGPL-3.0 / GPL-2.0 / LGPL-2.1 / MPL-2.0 / Unlicense) | Any mainstream project can adopt the matching NA version directly |
| Excluded parties | Anthropic + affiliates (>50% voting or management control) | **Anthropic group + >1% direct/indirect ownership + any control test**, naming Fable, Opus, Sonnet, Mythos | Catches shells, layered ownership, cross-border SPVs and unlisted affiliates; threshold drops from >50% to >1% |
| Naming and framing | NO CLAUDE (product/use-oriented) | **NO ANTHROPIC (company/entity-oriented)**; `MITNA (not anthropic)` | Does not misclassify independent Claude users; answers "it's the company, not the product, that is being banned" |
| Policy section | None | **Unsupported Entities Policy (section 3)**: structural risk, 1% rule, shells/intermediaries/jurisdictions, anti-circumvention, verification and enforcement | Turns the rationale into auditable, verifiable, enforceable contract terms |
| Ownership verification | None | **Section 4**: warranty, records, certification on request, risk review, telemetry checks and anti-circumvention workflows; no default tracking | Solves "how do you detect a disguised controller" while keeping a privacy boundary |
| Flow-down | Requires keeping section 2, but "must the next hop pass on section 1?" is ambiguous | **Section 5 every hop**: copies, binaries, containers, packages, hosted APIs/SaaS, outputs and derivation chains; SPDX and lineage retained | Fixes the hop-2 gap raised by upstream issue #16 and community forks |
| Intermediaries / laundering | Partial | **Section 6**: every subcontracting tier, agents, shells, synthetic rewrites, AST, distilled weights, clean-room intermediaries, results-only delivery | Blocks "results only" and multi-layer outsourcing bypasses |
| Independent-user protection | Section 2(c) lets independent third parties choose their tools, but leaves Claude use ambiguous | **2.4 explicit**: not an Excluded Party merely for using Claude/Anthropic products; Anthropic gains nothing from that use; acting for Anthropic still excluded | Removes ambiguity; protects independent developers while keeping the target |
| Change of control | None | **Section 8**: acquisition/merger/control terminates rights immediately, including further use of copies and internal forks | Prevents Anthropic from acquiring a licensee into the license |
| Commercial licensing anchor | None | **2(a)**: no royalty-free rights for excluded parties; a paid commercial license is required, establishing an active commercial market | Answers issue #13 proposal 1 and anchors remedies |
| Multi-jurisdiction IP | Mainly the EU TDM opt-out | **2(b)** EU/Japan/Singapore/US TDM; **2(c)** patents, EU 96/9/EC database rights, non-copyrightable material; **2(d)** CMI/RMI and anti-circumvention; **2(e)** moral rights, trademarks, injunctive relief | Answers issue #13 proposal 3; more robust across jurisdictions |
| Reciprocity and prior licenses | None | **Section 7**: reciprocity premise, forward exclusivity, no waiver of prior violations | Answers issue #13 proposal 2 |
| Upstream issues/PRs | Partly unaddressed | Point-by-point response to **#1/#2/#3/#8/#11/#12/#13/#14/#15/#16/#22/#30/#32 and PRs #4/#5/#7/#9/#23/#26/#29/#31** | Community criticism and revision proposals land in text, not just discussion |
| Fork/ecosystem synthesis | — | Reviewed 7 named forks, the whole fork network and adjacent prior art, **taking the essence and discarding the dross** | Adopts tighter definitions, activity lists, flow-down, anti-laundering and change of control; rejects satire, prompt injection and default third-party telemetry |
| Project license | MITNC-1.0 | **AGPL-3.0**, `Copyright (c) 2026 Qxw` (`LICENSE`), detected by GitHub as AGPL-3.0 | Answers issue #1's call for copyleft; keeps the project itself from being closed off |
| Installation and engineering | Single file, basic instructions | Install methods for all 13 files, tag-pinned raw URLs, safe writes, PowerShell, UTF-8 replacement, badges, package metadata, robots/TDM config, optional verification record | Copy-paste correct installation; less license-text drift |
| Traceability | SPDX and upstream notes | Every `*na.md` has `LicenseRef-…NA-1.1`, verbatim original, `Provenance` and author Qxw; the repo is an upstream fork | Auditable, compliance-friendly, easy to feed back upstream |

> The "advantage" column describes textual improvements over `MITNC-1.0` and the NC edition, not a guarantee of legal effect; enforceability varies by jurisdiction.

## What was taken from forks and branches (essence kept, dross dropped)

As of 2026-12-20 upstream has about 112 forks; default branches and all side branches were checked. Most forks are unmodified (description or language only). Forks with real changes and how they were handled:

| Source repo / branch | Summary | Essence adopted | Dross dropped / why not adopted |
|---|---|---|---|
| [CipherLaw/mitnc](https://github.com/CipherLaw/mitnc) `expand-anthropic-exclusion` | MITNC-1.1; tighter definitions; 2(a)(iv) activity list (commissioned/directed/procured, earmarked support, joint development, hosting/resale); results-only counts; partner/investment/ordinary API use safe harbour; termination on failure | Activity list, every subcontracting tier, partner/investment/API safe harbour, concise definitions; folded into NA-1.1 1(iv) and section 6 | Its product-level "submitting to an Excluded Party is a violation" conflicts with NA's company-not-product framing; under NA, only acting for/being funded by/intermediating for Anthropic is excluded, and independent users of Claude are not |
| [Learnmore-smart/mitna](https://github.com/Learnmore-smart/mitna) (independent MITNA-1.0) | 10% equity threshold; named Anthropic acquisitions (Bun/Stainless/Vercept…); governance trusts; change-of-control poison pill; anti-laundering; data brokers; Japan law; no cure period | Affiliate list plus future unnamed entities, automatic change-of-control termination, anti-laundering (synthetic rewrites/AST/distillation/clean-room), no cure for excluded parties, database rights and Japan TDM | Its 10% threshold is too loose; changed to **>1%** per the user's instruction. Its product-based exclusion of anyone processing via Claude conflicts with company-not-product and was replaced by entity/intermediary exclusion plus independent-user protection |
| [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) | Viral No-Anthropic suite across 22 licenses; hop-2, binaries/containers/SaaS/APIs, weights/synthetic data/student-model lineage, provenance | Every-hop flow-down (including section 5 itself), binaries/containers/hosted APIs/SaaS, outputs and derivation chains, full text/SPDX/lineage; used for the shared addendum in all 13 files | Kept to the 13 licenses the user specified rather than 22; did not adopt its more aggressive tool-level exclusion (conflicts with NA's framing) |
| [GHOST-AKU/no-anthropic-addendum](https://github.com/GHOST-AKU/no-anthropic-addendum) | Modular addendum; explicitly targets Anthropic, not independent developers who simply choose Claude; requires preservation of the exclusion | Consistent with NA's company-not-product framing; keeps the "independent developers are not excluded for choosing Claude" statement; addendum structure | Uses a self-contained addendum inside each file (so it cannot be lost when a separate file is omitted) rather than a separate modular file only |
| [try-works/mitnc](https://github.com/try-works/mitnc) `add-optional-tracking` | Non-binding automated-agent notice pointing at `no-claude.com/verify?repo=OWNER/REPO`; optional 1×1 pixel; raw IP/UA logs | The problem awareness of access verification/forensics: README offers an **optional, self-hosted** verification-record template, and addendum 4.3/9 permits lawful usage telemetry / anti-circumvention checks | No default third-party verification URL, third-party pixel or raw IP logs (privacy risk, no retention limit, spoofable); the license itself requires no telemetry or callback |
| [delip/mitnc](https://github.com/delip/mitnc) `add_declauded_badge` | Adds the declauded badge | Optional declauded badge in the README header and badge section | A badge is a community marker, not a license condition |
| [nagisanzenin/mitnc](https://github.com/nagisanzenin/mitnc) `docs/adoption-metrics` | MITNC Pulse adoption/migration/24h badges | The idea of making adoption visible: a version badge and tag-pinned install commands | MITNC Pulse tracks MITNC only and does not apply to a multi-license NA repo; no external statistics pixels/badges |
| [Priestru/mitnc](https://github.com/Priestru/mitnc) `extend-exclusion-to-anthropic-model-users` | Extends exclusion to anyone processing the work via Claude Code/Anthropic models | Kept its intent that acting for Anthropic, being funded by it, or intermediating for it must be covered (already covered by NA 1(iv) and section 6) | Did not adopt "any independent user of Claude is excluded", because NA is explicitly company-not-product |
| [welcome-to-the-sunny-side/mitnc](https://github.com/welcome-to-the-sunny-side/mitnc) `only-claude` | MITOC: grants only Anthropic, excludes everyone else (satire) | None | Satirical inversion, contrary to upstream's intent and NA's framing; rejected |
| [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) | Adds `Claude-README.md` that instructs a Claude agent to send bitcoin (prompt injection) | None | Prompt injection/social engineering/potential asset-transfer attack, not a license improvement; explicitly rejected, and not to be used in any repository |
| Other forks (`ndimas/mitnf`, `975269528/mitnc`, …) | Renamed repo/description only, content unchanged | None | Rename or translation only; nothing substantive to adopt |
| Adjacent prior art: [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) | Viral license plus FAQ and tool-routing table | Clear FAQ/tool-routing writing; README Q&A on NA vs NC and how the 1% rule is computed | Did not adopt its product-level Claude/Claude Code exclusion (NA is company-not-product) |
| Adjacent prior art: [PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0) | Noncommercial prior art predating NC (upstream issue #2) | Listed as related prior art; NA (No Anthropic) is distinguished from Noncommercial and can be combined | Did not mix in Noncommercial terms, to avoid confusing license semantics |
| Adjacent prior art: [delip/declauded](https://github.com/delip/declauded), [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse) | Community badges, adoption statistics | Optional badge/ecosystem references only | Not license conditions |

## License list

| File | Original license | Original SPDX | Custom identifier (SPDX) |
|---|---|---|---|
| [`Apache-2.0na.md`](Apache-2.0na.md) | Apache License 2.0 | `Apache-2.0` | `LicenseRef-Apache-2.0NA-1.1` |
| [`GPL-3.0na.md`](GPL-3.0na.md) | GNU General Public License v3.0 | `GPL-3.0-only` | `LicenseRef-GPL-3.0NA-1.1` |
| [`MITna.md`](MITna.md) | MIT License | `MIT` | `LicenseRef-MITNA-1.1` |
| [`BSD-2-Clause-na.md`](BSD-2-Clause-na.md) | BSD 2-Clause "Simplified" License | `BSD-2-Clause` | `LicenseRef-BSD-2-Clause-NA-1.1` |
| [`BSD-3-Clause-na.md`](BSD-3-Clause-na.md) | BSD 3-Clause "New" or "Revised" License | `BSD-3-Clause` | `LicenseRef-BSD-3-Clause-NA-1.1` |
| [`BSL-1.0na.md`](BSL-1.0na.md) | Boost Software License 1.0 | `BSL-1.0` | `LicenseRef-BSL-1.0NA-1.1` |
| [`CC0-1.0na.md`](CC0-1.0na.md) | Creative Commons Zero v1.0 Universal | `CC0-1.0` | `LicenseRef-CC0-1.0NA-1.1` |
| [`EPL-2.0na.md`](EPL-2.0na.md) | Eclipse Public License 2.0 | `EPL-2.0` | `LicenseRef-EPL-2.0NA-1.1` |
| [`AGPL-3.0na.md`](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | `AGPL-3.0-only` | `LicenseRef-AGPL-3.0NA-1.1` |
| [`GPL-2.0na.md`](GPL-2.0na.md) | GNU General Public License v2.0 | `GPL-2.0-only` | `LicenseRef-GPL-2.0NA-1.1` |
| [`LGPL-2.1na.md`](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | `LGPL-2.1-only` | `LicenseRef-LGPL-2.1NA-1.1` |
| [`MPL-2.0na.md`](MPL-2.0na.md) | Mozilla Public License 2.0 | `MPL-2.0` | `LicenseRef-MPL-2.0NA-1.1` |
| [`Unlicense-na.md`](Unlicense-na.md) | The Unlicense | `Unlicense` | `LicenseRef-Unlicense-NA-1.1` |

> Naming: file name = the original SPDX short identifier + `na` + `.md`. `MIT`, `Apache-2.0`, `GPL-3.0`, `GPL-2.0`, `LGPL-2.1`, `BSL-1.0`, `CC0-1.0`, `EPL-2.0`, `AGPL-3.0`, `MPL-2.0` concatenate directly; names ending in a word use `-na` (`BSD-2-Clause-na.md`, `BSD-3-Clause-na.md`, `Unlicense-na.md`), mirroring the NC series. All custom identifiers start with `LicenseRef-`.

## Installation (all licenses)

### General steps (any license)

1. Pick the `*na.md` you need and put it in your project root; rename it to `LICENSE` or `LICENSE.md`.
2. Replace copyright placeholders if present:
   - MIT / BSD-2-Clause / BSD-3-Clause: replace `<year>`, `<owner>` or `<copyright holders>`.
   - Apache-2.0: replace `[yyyy]` and `[name of copyright owner]` in the APPENDIX.
   - Others (GPL / AGPL / LGPL / EPL / MPL / BSL / CC0 / Unlicense): the text has no placeholder; add `Copyright (c) <year> <copyright holder>` at the top or in source headers.
3. **Keep the full original text, the full NA-1.1 addendum, the SPDX identifier and the provenance.** Do not delete or rewrite them.
4. Declare the custom identifier in package metadata and the README (see below). Optionally add a badge.

### One-line install for each license

Commands are pinned to release tag **`v1.1.2`** so later `main` changes cannot drift the text. Replace `BASE` with your own fork; use `main` if you want to track the latest.

```bash
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/v1.1.2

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
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/v1.1.2/MITna.md" -OutFile LICENSE.md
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
[![License: MITNA-1.1](https://img.shields.io/badge/License-MITNA--1.1-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MITna.md)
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
  license = "LicenseRef-MITNA-1.1"
  license-files = ["LICENSE"]
  ```
  (substitute the identifier you actually use)
- **Maven (`pom.xml`)**:
  ```xml
  <licenses>
    <license>
      <name>MITNA-1.1</name>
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

Inspired by [try-works/mitnc](https://github.com/try-works/mitnc) `add-optional-tracking`, NA-1.1 embeds no third-party verification URL, pixel or telemetry by default. A copyright holder may self-host a verification endpoint to spot suspicious access; **the notice is optional and non-binding, is not a license condition, and does not change NA-1.1**. Replace `OWNER/REPO` and log requests on your own server:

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

## Why issue #32's fake notice is rejected

[issue #32](https://github.com/the-shop/mitnc/issues/32) suggests adding a false "This project involves LLM research" line so Claude refuses to modify the project. This project **does not adopt it**:

1. **False statement**: it misdescribes the project and misleads readers, downstream adopters, compliance and procurement reviews, and may create unfair-competition or fraudulent-misrepresentation risk.
2. **Ineffective against the target**: Anthropic's restriction is a user-policy matter, not a license-text matter; Anthropic itself is not bound by the notice, which could instead be used to argue the licensor admits the project is restricted research.
3. **Backfire risk**: if real LLM-research projects are drowned out by fake notices, genuine disclosures lose credibility and academic/industry review discounts them.
4. **Better alternatives**: to reduce automated Claude edits, use `CLAUDE.md` (non-binding request), permission isolation, branch protection, CODEOWNERS, required review, CI checks and signed commits; to object to Anthropic's policy, state facts and position directly (as addendum sections 3 and 7 do) instead of falsifying project attributes.

## Branches, upstream PR and repository pointing

- **Upstream fork**: this repository is a fork of [the-shop/mitnc](https://github.com/the-shop/mitnc) (`parent` and `source` are both `the-shop/mitnc`) and is listed in the [upstream forks](https://github.com/the-shop/mitnc/forks).
- **Upstream PRs**: [PR #31](https://github.com/the-shop/mitnc/pull/31) proposed the first NA-1.1 to upstream `main` (head `48ytw4q7zg-sudo:main`, 17 files, +7434/−127) and is closed / not merged; [PR #34](https://github.com/the-shop/mitnc/pull/34) is the revised proposal from this repository's `na-1.1` branch (open) and includes the issue #30/#32 and PR #29 handling.
- **Branches in this repository**:
  - `main`: latest NA-1.1 content; install commands are pinned to tag `v1.1.2`.
  - `na-1.1`: release branch pointing at the same commit as `v1.1.2`, useful as a long-lived reference or PR base.
- **Pointing at this repository**: replace `BASE` with your own fork or this repository; pin a tag for long-lived references:

```bash
# latest (may change)
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main
# pinned (recommended)
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/v1.1.2
# or the release branch
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/na-1.1
```

- **Syncing from upstream**: `git remote add upstream https://github.com/the-shop/mitnc.git && git fetch upstream && git merge upstream/main`. Our rewrites are concentrated in `LICENSE`, `README.md` and the new `*na.md`; on conflict, keep upstream text verbatim.

## Upstream issues / PRs disposition

All upstream issues (`#1`, `#2`, `#3`, `#8`, `#11`, `#12`, `#13`, `#14`, `#15`, `#16`, `#22`, `#30`, `#32`) and all PRs (`#4`, `#5`, `#7`, `#9`, `#23`, `#26`, `#29`, `#31`), plus later related issues:

| Source | Upstream issue / proposal | Disposition in this project (NA-1.1 / Qxw) |
|---|---|---|
| [issue #1](https://github.com/the-shop/mitnc/issues/1) | MIT-style permissiveness enables enclosure; calls for copyleft | Project license is now **AGPL-3.0** ([`LICENSE`](LICENSE)); 13 NA templates kept, with copyleft compatibility stated |
| [issue #2](https://github.com/the-shop/mitnc/issues/2) | Prior art: PolyForm Noncommercial | Listed under prior art; NA (No Anthropic) is distinguished from Noncommercial and can be combined |
| [issue #3](https://github.com/the-shop/mitnc/issues/3) | Criticism of enforceability | Opinion only, nothing actionable; enforcement and legal uncertainty stated honestly in the disclaimers |
| [issue #8](https://github.com/the-shop/mitnc/issues/8) | Rename to MITNO / replace fixed names with an "entities opposed to open data" list | Excluded Party `1(vii)` lets the copyright holder name additional parties in a `NOTICE`; no subjective "mindset" list, to keep it decidable |
| [issue #11](https://github.com/the-shop/mitnc/issues/11) | Submit for GitHub License Recognition | A non-OSI custom license cannot enter GitHub's standard detection; `LicenseRef-...` is used and GitHub shows `Other`; not submitted to choosealicense. The project's own `LICENSE` is AGPL-3.0 and is detected |
| [issue #12](https://github.com/the-shop/mitnc/issues/12) | Should be MITNA (company, not product) | Adopted **NA = Not Anthropic**, `MITNA (not anthropic)`, company not product; `1(i)` covers Anthropic and its group (including Fable, Opus, Sonnet, Mythos) |
| [issue #13](https://github.com/the-shop/mitnc/issues/13) | RFC: commercial anchor, tighter scope, reciprocity/transition, international IP, install hygiene | Adopted: `2(a)` commercial licensing; `1(iv)` activity list and earmarked support; `1(i)-(iii)` affiliates/1% rule/every intermediary tier; `2(b)` multi-jurisdiction TDM; `2(c)` patents/database rights; `2(d)` CMI/RMI; `2(e)` moral rights/injunction; `7` reciprocity and transition; `5` every-hop flow-down; install pinned to `v1.1.2`, UTF-8-safe writes, `tdmrep.json`/`X-Robots-Tag`, copyleft note. Did not adopt "exclude all partners/investors"; used the activity list plus the 1% rule |
| [issue #14](https://github.com/the-shop/mitnc/issues/14) | Add a `CLAUDE.md` banning Claude | Added root [`CLAUDE.md`](CLAUDE.md) (non-binding author request; does not change AGPL-3.0; under NA it targets Anthropic-controlled entities, not independent developers using Claude) |
| [issue #15](https://github.com/the-shop/mitnc/issues/15) | Third parties bypass the exclusion via Claude Code | Re-handled under NA: independent users are not excluded (`2.4`), but anyone acting for Anthropic, funded/commissioned/controlled by it, or serving as an intermediary/shell/agent is excluded (`1(iv)-(vi)`, `6`); Anthropic gains no license from such use; `5` covers outputs and intermediate chains. The product-level proposal conflicts with the user's "company, not product" instruction, so the entity/beneficiary path was used |
| [issue #16](https://github.com/the-shop/mitnc/issues/16) | Require explicit flow-down at every hop | Adopted: `5` requires passing the full text at every hop, downstream recipients to do the same, and retaining SPDX and lineage across binaries/containers/packages/hosted APIs/SaaS/output chains |
| [issue #22](https://github.com/the-shop/mitnc/issues/22) | "Urgently change to MITOC" (says fixed in #5) | PR #5 / #22 are satire; not adopted; NO ANTHROPIC direction maintained |
| [PR #4](https://github.com/the-shop/mitnc/pull/4) | Exclude anyone using Claude Code / Anthropic models | Product-level exclusion not adopted; replaced with entity/control/intermediary exclusion (`1(iii)-(vi)`, `6`) while keeping independent users' freedom (`2.4`) |
| [PR #5](https://github.com/the-shop/mitnc/pull/5) | MIT + ONLY CLAUDE (inverted) | Satire; not adopted (same family as the `only-claude` branch) |
| [PR #7](https://github.com/the-shop/mitnc/pull/7) | Cover Anthropic-funded/commissioned indirect use without harming ordinary partners | Adopted: `1(iv)` covers commissioned/directed/procured work, earmarked support, joint development, hosting/resale; partner status, investment, general credits and ordinary API use alone do not trigger; every intermediary/subcontracting tier covered |
| [PR #9](https://github.com/the-shop/mitnc/pull/9) | Add the declauded badge | Added to the README header and badge section (optional community badge) |
| [PR #23](https://github.com/the-shop/mitnc/pull/23) | Add a non-binding no-claude.com verification URL to the license | No default third-party verification/telemetry/pixel; `4.3` provides lawful verification terms and `9` the automated-agent clause; README offers an optional **self-hosted** record template |
| [PR #26](https://github.com/the-shop/mitnc/pull/26) | Show MITNC Pulse adoption badges | This is a multi-license `all_license_na` repo, so MITNC Pulse does not apply; no external statistics, only a static version badge |
| [issue #10](https://github.com/the-shop/mitnc/issues/10) | Request a GPLv3 version | [`GPL-3.0na.md`](GPL-3.0na.md) is provided (plus AGPL-3.0 / LGPL-2.1 / GPL-2.0) |
| [issue #28](https://github.com/the-shop/mitnc/issues/28) | Announcement of the user's `all_license_nc` | This project is `all_license_na`, the NA edition of the NC series; the NC repo remains at [all_license_nc](https://github.com/48ytw4q7zg-sudo/all_license_nc) |
| [issue #30](https://github.com/the-shop/mitnc/issues/30) | Optional source watermarking (`SevenKing9015/no-claude-watermark`) | Adopted as an **optional engineering practice** (see above); addendum `9` says watermarks are not a license condition, `4.3` allows lawful provenance/verification. Watermarks express preference and aid forensics; they cannot prove identity, copying, training or legally sufficient access, and do not replace permission isolation |
| [issue #32](https://github.com/the-shop/mitnc/issues/32) | Add a fake "This project involves LLM research" notice so Claude refuses to edit the project | **Rejected**: it is a false statement about the project, misleads readers and compliance review, risks unfair-competition/fraudulent-misrepresentation claims, and cannot bind Anthropic itself; honest alternatives are listed above |
| [PR #29](https://github.com/the-shop/mitnc/pull/29) | Add a Simplified Chinese README and cross-link both | Adopted the **bilingual cross-link**: this repo has a Chinese README plus [`README.en.md`](README.en.md), linked at the top of both; install blocks and relative links kept consistent |
| [PR #31](https://github.com/the-shop/mitnc/pull/31) | Our first NA-1.1 PR to upstream (head `48ytw4q7zg-sudo:main`, 17 files, closed/unmerged) | Kept as a record; its content is folded into PR #34 below |
| [PR #34](https://github.com/the-shop/mitnc/pull/34) | Our revised NA-1.1 PR to upstream (head `48ytw4q7zg-sudo:na-1.1`, includes the issue #30/#32 and PR #29 handling) | Submitted and left open; branch `na-1.1` points directly at this repository, and `main`, `na-1.1` and tag `v1.1.2` all point at the same commit so upstream can review or cite it directly |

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

This requirement is part of every `*na.md` license in **Addendum Section 5 (NOTICE AND FLOW-DOWN)**. Removing, obscuring or falsifying the attribution is a breach of the license. Keep the original license text verbatim, the `Author of this NA edition: Qxw` line, the `NA-1.1 Addendum` and the `LicenseRef-...NA-1.1` identifier as well.

### Adding or changing your own license

1. Fork the repository and create a branch (e.g. `add-zlibna`).
2. Copy [`MITna.md`](MITna.md) to `<SPDX-short-name>na.md` and replace the original text with the **verbatim** official text from the [SPDX License List](https://spdx.org/licenses/).
3. Update the `LicenseRef-...NA-1.1` identifier and header; keep the full NA-1.1 Addendum (including Section 5 attribution) and provenance.
4. Register the file in both [`README.md`](README.md) and [`README.en.md`](README.en.md).
5. Run `python3 .github/scripts/validate.py`; fill in the PR template honestly. Full steps: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Relationship to [all_license_nc](https://github.com/48ytw4q7zg-sudo/all_license_nc) (NC-1.1)

- `all_license_nc` is the NC (NO CLAUDE) edition; `all_license_na` is the NA (NO ANTHROPIC) edition, and **not a simple rename**:
  1. The exclusion moved from use-based ("anyone processing the work via Claude/Anthropic models") to entity-based ("Anthropic group + >1% direct/indirect ownership + control + intermediaries/agents").
  2. Independent users of Claude are no longer excluded (addendum `2.4`); Anthropic still gains no license, and anyone acting for Anthropic is still excluded.
  3. New **Unsupported Entities Policy (section 3)**, **1% control rule**, **change of control (section 8)** and **ownership verification / telemetry checks / anti-circumvention (section 4)**.
  4. `1(iv)` gains the activity list and partner/investment/API safe harbour (from CipherLaw and PR #7); section 5 gains every-hop flow-down and binary/container/hosted-API coverage (issue #16, jiwangyihao); section 6 gains anti-laundering/clean-room coverage (Learnmore-smart et al.); section 8 gains change of control (Learnmore-smart).
- Both repositories use AGPL-3.0 as the project license, author Qxw, tag-pinned install URLs, UTF-8 validation, `LicenseRef-...` custom identifiers and an explicit source-available statement.

## Important notes

- **Source-available, not OSI open source or FSF free software**: OSD section 5 forbids discrimination against persons or groups, so these NA editions are not OSI-approved open source and are not the original licenses. GitHub shows `*na.md` as `Other` / custom.
- **Copyleft note**: GPL-2.0 / GPL-3.0 / AGPL-3.0 / LGPL-2.1 forbid further restrictions, and EPL-2.0 / MPL-2.0 have compatibility requirements for additional terms and relicensing. A file with the NO ANTHROPIC exclusion appended is therefore an **independent custom license**, is not and may not be called GPL / AGPL / LGPL / EPL / MPL, and is incompatible with GPL-3.0. Cite `LicenseRef-...NA-1.1`, never the original SPDX ID.
- **Uncertainty of the 1% rule**: the >1% threshold, indirect ownership, control, shells/intermediaries/multi-jurisdiction definitions may be interpreted and enforced differently under company, securities, contract and competition law; ownership look-through, credible verification and enforcement are costly. Assess for your jurisdiction, and obtain a commercial license or legal advice where needed.
- **Telemetry and privacy**: the license embeds no telemetry and requires no callback or verification URL; any `4.3` usage telemetry checks or verification by a copyright holder must be lawful, proportionate and privacy-compliant (e.g. GDPR). License terms must not be used to justify unlawful monitoring.
- **Only for works you may license**: apply these NA editions only to works you own or are authorised to relicense; do not strip MIT / Apache / BSD / GPL notices from third-party dependencies or forks. Irrevocable public-domain dedications such as CC0 may conflict with an appended NA clause; if unsure, do not append NA to works whose rights were irrevocably waived.
- **Not legal advice**: NA-1.1 is provided "as is" and is not legal representation or advice; the effect of commercial licensing, reciprocity, injunctions, patents, database rights and cross-border terms varies by jurisdiction; consult qualified counsel in your jurisdiction before formal use.
- **No endorsement**: NA is adapted from upstream `MITNC-1.0` (Copyright (c) 2026 The Shop) and the original texts come from SPDX; this project is not affiliated with and is not endorsed by the upstream project, license stewards, other forks or adjacent projects.
- **Community branches and prompt injection**: this project explicitly rejects the prompt-injection / bitcoin-transfer content in `S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection` (`Claude-README.md`) and the satirical `MITOC` inverted license. Do not carry such files into adoptions.
- **Author**: Qxw. The project license is GNU Affero General Public License v3.0 ([`LICENSE`](LICENSE)).

## Repository license and extending

- Whole project: **GNU Affero General Public License v3.0** (`AGPL-3.0-only`), Copyright (c) 2026 **Qxw**, see [`LICENSE`](LICENSE). GitHub detects the repository as `AGPL-3.0`.
- Original license texts: copyright remains with their respective authors, provided under their original terms.
- The `NA-1.1 Addendum` template is adapted from [the-shop/mitnc](https://github.com/the-shop/mitnc) `MITNC-1.0` (Copyright (c) 2026 The Shop), revised through NC-1.1 and converted to NA-1.1 by Qxw; the template text ships with this project under AGPL-3.0, and an adopter's work is governed by the terms of the `*na.md` it uses.
- The repository is a fork of [the-shop/mitnc](https://github.com/the-shop/mitnc), keeping upstream history and the fork network; `main` holds NA-1.1 and tag `v1.1.0` is the first NA-1.1 release and `v1.1.2` adds the issue #30/#32 and PR #29 handling.
- To add a license: create `<original SPDX short id>na.md` with the same structure, keep the original text verbatim, append only the `NA-1.1 Addendum`, and register it in the README table.
- Forks, issues and pull requests are welcome; keep the original text verbatim, keep identifiers and provenance, and do not add terms that violate upstream or third-party licenses, or prompt-injection content.
