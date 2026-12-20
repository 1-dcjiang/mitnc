**Language:** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**A maintained collection of 13 custom NA-1.3 license templates for projects that want to define a NO ANTHROPIC / work-specific NO CLAUDE boundary without being forced into a single MIT-style licensing route.**

[![Repository license: GPL-3.0-only](https://img.shields.io/badge/Repository%20license-GPL--3.0--only-blue.svg)](LICENSE)
[![Template: MITNA-1.3](https://img.shields.io/badge/Example%20template-MITNA--1.3-red.svg)](MITna.md)
[![Version](https://img.shields.io/badge/version-1.3.1-informational.svg)](VERSION)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

**Project version:** 1.3.1 · **Current base-template edition:** NA-1.3 · **Legacy opt-in variant:** NA-1.2 + CS-1.0 · **Author:** Qxw · [Changelog](CHANGELOG.md)

**Repository:** https://github.com/48ytw4q7zg-sudo/all_license_na · **Upstream:** https://github.com/the-shop/mitnc

> This repository contains license texts and adoption documentation, not a runtime tool or technical access-control system. The NA templates are custom source-available terms; they are not standard OSI-approved open-source licenses. Read the complete selected license and the [legal boundaries](LEGAL.md) before adopting it.

---

## 1. What this project is

all_license_na adapts the upstream [the-shop/mitnc](https://github.com/the-shop/mitnc) idea into a broader set of license templates. Each current base template preserves the corresponding original license text and adds a common NA-1.3 addendum.

The 13 current templates cover MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0 and Unlicense.

The central policy distinction is **work-specific**: a person who knowingly submits the covered Work or Protected Material to a Claude / Anthropic product is excluded with respect to that Work. Unrelated use of Claude does not, by itself, create a permanent identity-based exclusion. The exact scope, definitions, exceptions and flow-down obligations are in each license file, not in this summary.

### Quick path

1. Compare the policy and trade-offs in Section 2 below.
2. Select a base license in the [license matrix](#3-license-matrix).
3. Follow the [installation guide](INSTALLATION.md), replace any relevant copyright placeholders, and keep the complete license text.
4. Declare the custom LicenseRef identifier and the full license name in your project documentation and package metadata.

---

## 2. Why choose all_license_na instead of upstream MITNC or another fork?

The goal is not to claim that every derivative is inferior or that one policy fits every project. The practical difference is the combination of **multiple base-license choices, a work-specific NA-1.3 policy, and a common adoption and validation workflow**.

| Dimension | Upstream the-shop/mitnc | Representative community derivatives | all_license_na |
|---|---|---|---|
| Base-license choice | MIT-style MITNC-1.0 is the central route | Usually focused on a particular policy or documentation change; independent projects may offer broader profile sets | 13 base-license families, each with a corresponding NA-1.3 template |
| Excluded entities | Defines Anthropic and specified affiliates, representatives and Anthropic-operated systems | Some branches propose broader entity, use or result-delivery exclusions | Defines Anthropic Group, ownership/control relationships and specified targeted activities in the NA-1.3 text |
| Claude processing | MITNC-1.0 focuses on excluding Anthropic and its systems; its text preserves independent users' own-tool use for their own non-Anthropic purposes | For example, CipherLaw's MITNC-1.1 branch develops more detailed exclusion and result-delivery language | Knowing submission of the covered Work to a Claude / Anthropic product is restricted for that Work; unrelated Claude use does not create a permanent identity ban |
| Extra source-sharing terms | Not the central MITNC-1.0 condition | Some proposals explore stricter opt-in obligations | A separately named legacy CS-1.0 variant is retained; it is not silently added to the 13 current NA-1.3 templates |
| Adoption materials | Includes installation, package-metadata and badge guidance | Individual forks add focused features such as optional access records, badges or adoption metrics | Shared installation guidance, package examples, provenance conventions, validation script and GitHub Actions |
| Maintenance and traceability | Maintained by the upstream project | Varies by fork | A versioned template set, contribution workflow, CI checks and a separate upstream review record |

**Representative branches reviewed:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) and [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude). These are examples, not an assertion that every upstream fork has been audited. See [UPSTREAM.en.md](UPSTREAM.en.md) for the documented review scope and findings.

### When to choose which project

- **Choose upstream MITNC** when a single MIT-style license is sufficient and its policy boundaries match your requirements.
- **Choose all_license_na** when you want to retain a different base-license family, need the current NA-1.3 work-specific processing restriction, or want a shared set of installation, metadata and validation materials.
- **Choose a tool-level access-control solution as well** when your requirement is to prevent a local program or agent from reading files. A license is not a technical barrier and cannot block downloads, scraping or model processing by itself.

The independent project [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) offers 22 license profiles and compatibility analysis; [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) offers adoption FAQs, metadata examples and automation. They are useful alternatives with different scope and design choices. This project does not claim to be the largest catalog.

---

## 3. License matrix

The 13 current base templates use NA-1.3. The custom identifiers below begin with LicenseRef because these are custom license texts, not standard SPDX license identifiers.

| File | Original license | Original SPDX ID | Custom identifier |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### Separate legacy material

[MITna-cs.md](MITna-cs.md) and [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) are legacy NA-1.2 + CS-1.0 materials. They are not part of the 13 current NA-1.3 base templates. Do not append the legacy addendum to a current NA-1.3 template.

---

## 4. Install and adopt

Start with the [installation and migration guide](INSTALLATION.md). It covers:

- choosing and downloading one license file;
- preserving the original license text and the complete NA addendum;
- replacing copyright placeholders;
- safe installation without silently overwriting an existing LICENSE;
- npm, Rust, Python and Maven package metadata;
- badges and reproducible source references.

For a quick test, a raw file can be downloaded from the current main branch. The main branch is mutable, not a pinned release. The v1.3.0 tag is historical and points to the earlier NA-1.2 generation; do not use it as a fixed reference for the current NA-1.3 templates. For reproducible adoption, review the exact commit and pin its full commit SHA.

---

## 5. Validation, maintenance and contribution

This repository includes a validation script and a GitHub Actions workflow to check license markers, original-text integrity and required attribution. Contributions should follow [CONTRIBUTING.md](CONTRIBUTING.md).

- Fork the repository and work on your own branch.
- Preserve the original license text verbatim and keep the required provenance and custom LicenseRef identifier.
- Register any new template in the README and validation mapping.
- Run the validation script before opening a pull request.
- The repository's main branch is the maintained baseline; direct changes are reviewed by the author.

The repository and the custom GPL-3.0NA template are **two separate licensing tracks**: standard GPL-3.0-only governs repository material, while GPL-3.0NA is a separately selected custom LicenseRef option for other work. They are not cumulative terms for the same copy. See [LEGAL.md](LEGAL.md).

---

## 6. Documentation and research

| Document | What it covers |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | Installation, migration, placeholders, metadata, badges and version pinning |
| [ADOPTION.md](ADOPTION.md) | TDM opt-out notices, self-hosted controls, optional verification records and watermarking limits |
| [LEGAL.md](LEGAL.md) | Source-available status, GPL-3.0 / GPL-3.0NA separation, NA-1.3 scope and legacy CS-1.0 boundaries |
| [UPSTREAM.en.md](UPSTREAM.en.md) | Upstream issues and PRs, representative fork comparisons, strengths and remaining gaps |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution rules, provenance and validation |
| [CHANGELOG.md](CHANGELOG.md) | Project version history |

---

## 7. Important boundaries

- NA-1.3 is a custom source-available license text, not an OSI-approved open-source license. Do not label a NA template only as MIT, GPL, Apache or another original SPDX license.
- Use a template only for work whose rights you own or are authorized to license. Do not remove third-party dependency notices.
- The root LICENSE is standard GPL-3.0-only. GPL-3.0NA is a separate custom LicenseRef template. Do not describe them as a conflict-free cumulative dual license for the same work.
- The current 13 templates are NA-1.3. The legacy CS-1.0 materials are based on NA-1.2 and must remain separate.
- License terms do not technically prevent access, crawling, downloading or training. Use repository permissions, authentication and deployment access controls when technical restriction is required.
- Enforceability, proportionality and compatibility may vary by jurisdiction. This project is not legal advice; have qualified counsel review important uses.

**Author:** Qxw. Copyright in original license texts remains with their respective rights holders.
