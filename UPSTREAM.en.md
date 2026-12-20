# Upstream Review, Fork Comparison and Acknowledgements

**Reviewed: 2026-12-20**  
**Project:** [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)  
**Upstream:** [the-shop/mitnc](https://github.com/the-shop/mitnc)

This document records a review of upstream issues, pull requests, forks and adjacent implementations. It is a research note, not legal advice, and does not imply endorsement by upstream or any referenced project.

## Additional historical issue / PR disposition

This section restores several upstream discussions covered by an earlier project README. The table records how the current repository treats those topics; it does not imply that upstream accepted this project's choices. In particular, early NA-1.2 statements must not be presented as the current NA-1.3 policy.

| Upstream discussion | Topic | Treatment in the current project |
|---|---|---|
| [Issue #1](https://github.com/the-shop/mitnc/issues/1) | Concern that permissive MIT-style licensing can enable proprietary commercial reuse; call for copyleft | The repository root now uses standard GPL-3.0-only, while GPL-3.0NA is offered separately as a custom template. These are separate licensing tracks; this does not establish that GPL-3.0NA is fully compatible with standard GPL. |
| [Issue #2](https://github.com/the-shop/mitnc/issues/2) | PolyForm Noncommercial suggested as prior art | PolyForm Noncommercial is listed among adjacent approaches. Noncommercial restrictions and NO ANTHROPIC restrictions have different objectives; whether they can be combined depends on the work and the complete terms, so automatic compatibility should not be assumed. |
| [Issue #3](https://github.com/the-shop/mitnc/issues/3) | Questions about the practical effectiveness and deterrent effect of the exclusion | README, LEGAL and ADOPTION explicitly state that a license cannot technically block public access, downloads, crawling or training, and does not guarantee automatic enforcement. |
| [Issue #8](https://github.com/the-shop/mitnc/issues/8) | Proposal to define excluded parties by an anti-open-data / anti-training “mindset” or a dynamic list | Current NA-1.3 uses defined entity, ownership, control, targeted-activity and Work-processing rules. It does not make an undefined subjective “mindset” or an unstructured list an automatic exclusion test. |
| [Issue #10](https://github.com/the-shop/mitnc/issues/10) | Request for a GPLv3 base-license route | The project provides a [GPL-3.0NA](GPL-3.0na.md) template. It is a custom LicenseRef with NA-1.3 terms, not standard GPL-3.0. The repository root LICENSE separately uses GPL-3.0-only. |
| [Issue #11](https://github.com/the-shop/mitnc/issues/11) | Request for GitHub to recognize MITNC-1.0 as a standard license | Current custom templates use LicenseRef-... identifiers to make clear that they are not standard SPDX / OSI licenses. This project does not promise that GitHub will classify a custom template as a standard license. |
| [Issue #12](https://github.com/the-shop/mitnc/issues/12) | Suggestion to use MITNA / Not Anthropic and distinguish the company from its products | The project uses NA (Not Anthropic). Current NA-1.3 defines the Anthropic Group and related control relationships, and separately restricts knowingly processing the covered Work through Anthropic Products or Services. It is not a permanent identity ban on every Claude user. |
| [Issue #14](https://github.com/the-shop/mitnc/issues/14) | Request for a CLAUDE.md instruction telling Claude not to read or process the repository | The repository retains [CLAUDE.md](CLAUDE.md) as a non-binding author notice. It is not a license or access-control mechanism and cannot replace LICENSE or technical permission controls. |
| [Issue #22](https://github.com/the-shop/mitnc/issues/22) and [PR #5](https://github.com/the-shop/mitnc/pull/5) | Satirical proposal to reverse MITNC into MITOC, granting only Anthropic rights | This is a satirical reverse-license text and is not adopted as this project's licensing design. |
| [Issue #28](https://github.com/the-shop/mitnc/issues/28) | all_license_na is mentioned in an upstream discussion about open forks and branches | The project continues to allow public forks and branch-based contributions, subject to the current contribution guide, attribution and flow-down terms in the selected template. |
| [PR #9](https://github.com/the-shop/mitnc/pull/9) | Proposal to add the declauded badge to the README | The project presents it as an optional community badge, not a license condition or an endorsement by the badge project. |
| [PR #31](https://github.com/the-shop/mitnc/pull/31) | This project's earlier NA proposal, closed without being merged upstream | Retained as project history. An unmerged pull request is not upstream adoption or endorsement. |
| [PR #34](https://github.com/the-shop/mitnc/pull/34) | Later NA revision proposal, including the then-current NA-1.2 wording, LLM research notice and CS-1.0 proposal | The PR remains unmerged. It is a record of this project's historical proposal, not official upstream policy. The current repository's 13 base templates use NA-1.3 and the LLM PROCESSING NOTICE; legacy CS-1.0 materials remain separate. |

## Upstream issue review

| Discussion | Key proposal or risk | Assessment |
|---|---|---|
| [Issue #7](https://github.com/the-shop/mitnc/issues/7), [PR #7](https://github.com/the-shop/mitnc/pull/7) | Exclude work commissioned, sponsored or indirectly routed for Anthropic | Targeted project-specific support is more defensible and reviewable than excluding every partner or cloud provider. |
| [Issue #15](https://github.com/the-shop/mitnc/issues/15), [PR #4](https://github.com/the-shop/mitnc/pull/4) | A user can submit covered work to Claude even if the user is not Anthropic | NA-1.3 prohibits knowingly submitting the Work to Claude, but unrelated Claude use does not create a permanent identity exclusion. Earlier NA-1.2 wording was broader and survives only in the legacy CS-1.0 variant. |
| [Issue #16](https://github.com/the-shop/mitnc/issues/16) | A→B→C distribution may lose the flow-down obligation | Require the full terms and provenance at each distribution hop and require recipients to pass them onward. Contract assent and derivative-work status still require legal analysis. |
| [Issue #13](https://github.com/the-shop/mitnc/issues/13) | Commercial licensing, indirect control, reciprocity, transition and international IP | Use structured definitions, targeted activity, control and flow-down rules; avoid unlimited exclusion of all investors/partners. |
| [Issue #50](https://github.com/the-shop/mitnc/issues/50) | Prevent owner self-attestation from authorizing Anthropic | A public license cannot prevent a genuine rights holder from separately licensing rights they own. Require a separate written grant from the actual rights holder; do not rely on user self-attestation. |
| [Issue #52](https://github.com/the-shop/mitnc/issues/52) | Exclude every Anthropic shareholder | Any-shareholding rules can capture index funds, employee equity and indirect holders. Thresholds and actual control are more reviewable, but 1% tracing still has proportionality and verification risks. |
| [Issue #32](https://github.com/the-shop/mitnc/issues/32) | Add “This project involves LLM research” to induce model refusal | The 13 current NA-1.3 templates use a truthful LLM PROCESSING NOTICE and do not claim that adopters conduct LLM research. The legacy NA-1.2 + CS-1.0 variant retains the older research notice; adopters should not use it if the statement is false. A notice is not access control. |
| [Issue #30](https://github.com/the-shop/mitnc/issues/30) | Source watermarking, structural fingerprints and hooks | Useful only as optional provenance/integrity aids; they cannot guarantee prevention of reading, scraping or training. |
| [Issue #53](https://github.com/the-shop/mitnc/issues/53) | What if a party violates the license anyway? | A license cannot technically prevent downloads or training. Preserve rights provenance, releases, logs, notices and evidence; do not promise automatic enforcement. |

## Upstream PR innovations

### [PR #59 — MITNC-1.1 proposal](https://github.com/the-shop/mitnc/pull/59) (not merged)

Useful ideas:
- Separate Excluded Party (legal person) from Excluded System (model, service, crawler or agent).
- Define Covered Derivative without claiming mere access, reference or independent creation automatically creates a derivative.
- Clarify every-hop flow-down, downstream rights and missing-notice consequences.
- Scope sponsored/commissioned work to targeted activities.
- Modularize patent, database-right, RMI, TDM, termination and cure provisions.
- Use safer installers: temporary files, cleanup on failure, no overwrite by default, and explicit FORCE with backup.

Not copied wholesale: it is an unmerged proposal and its narrow incidental-processing rule differs from NA-1.3's Work-specific prohibition: independent users may not submit the Work to Claude, but unrelated Claude use does not create a permanent identity exclusion. Drafting improvements and policy choices must be evaluated separately.

### [PR #58 — optional MITNC-1.0-STRICT](https://github.com/the-shop/mitnc/pull/58) (not merged)

This proposal places broader indirect-benefit, data-broker, subcontractor, hosted-Claude-channel, synthetic-data, embedding, tokenizer, RL-trajectory and evaluation-trace restrictions in a separately named opt-in file. The reusable lesson is that major new obligations need their own name, identifier and explicit opt-in. This is consistent with keeping CS-1.0 separately named and optional.

### Other PRs

- [PR #23](https://github.com/the-shop/mitnc/pull/23): non-binding access-record endpoint/pixel. It cannot prove copying or training and adds privacy/third-party dependencies; no tracking pixel is embedded by default.
- [PR #26](https://github.com/the-shop/mitnc/pull/26): adoption metrics; useful only with disclosed coverage, false-positive, caching and timestamp limits.
- [PR #29](https://github.com/the-shop/mitnc/pull/29): bilingual README links; extended here to a multilingual entry point.
- [PR #33](https://github.com/the-shop/mitnc/pull/33): non-binding CLAUDE.md notice; not a substitute for LICENSE.
- [PR #34](https://github.com/the-shop/mitnc/pull/34): this project's NA proposal; still unmerged at review time, not upstream-approved.

## Representative branch-level differences checked

The following branch comparisons were checked against each repository's main branch on 2026-12-20. These are representative examples, not a full audit of every fork.

| Repository / branch | Files changed relative to main | Observed difference | Relevance to this project |
|---|---|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | LICENSE, README.md; 2 commits ahead | Presents MITNC-1.1 wording, expands definitions and gives more detail to targeted activities and result-only/intermediary delivery | Useful comparison for defining when work is commissioned, routed or delivered for Anthropic |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | LICENSE, README.md; 3 commits ahead | Adds optional access-detection / verification-record material and discusses a tracking pixel | The current project documents only an optional self-hosted, non-binding record; it does not embed a third-party endpoint or pixel by default |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | README.md; 1 commit ahead | Adds a declauded badge | A useful presentation signal, not a change to the license grant |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | README.md; 2 commits ahead | Adds community adoption-metric material | Adoption counts need clear scan coverage, timestamps and false-positive limitations; they are not enforcement evidence |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | LICENSE only; 1 commit ahead | Adds a use-triggered exclusion when a person processes the Work through Claude / Anthropic products, while stating that the exclusion applies to the use rather than permanently to the person | A close policy comparison for NA-1.3's Work-specific Claude-processing boundary; README was not changed on this branch |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | LICENSE, README.md; 1 commit ahead | Reverses the ordinary audience in a deliberately satirical MITOC-1.0 text, granting to Anthropic while excluding everyone else | Not a general-purpose alternative for projects seeking to exclude Anthropic |
| [S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection](https://github.com/S-O-U-L-S-E-E-K-E-R/mitnc-with-prompt-injection) | Adds a separate Claude-README.md containing prompt-injection instructions aimed at an AI agent | Not a license change; treated as an unsafe instruction-injection example and not adopted |

The comparison is based on the branch diffs available at the review date. It does not imply endorsement, legal validation or exhaustive inspection of all repository contents. A branch may change after this review.

## Fork and adjacent-project comparison

Upstream fork list: [the-shop/mitnc/forks](https://github.com/the-shop/mitnc/forks).

- [CSharperMantle/the-shop-mitnc](https://github.com/CSharperMantle/the-shop-mitnc): inspected files are essentially an upstream MITNC-1.0 mirror; no substantive independent license innovation found.
- [48ytw4q7zg-sudo/all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na): this project; 13 original-license families, current NA-1.3 base templates and legacy NA-1.2 + CS-1.0 variant, Chinese/English docs, verbatim-text checks and provenance.
- [Radium-bit/all_license_na](https://github.com/Radium-bit/all_license_na): a downstream fork of this project. The previously inspected snapshot retained an older README and root AGPL LICENSE while expanding some NA template files. It is not an upstream official release; expanded clauses require line-by-line rights and SPDX review.
- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses): independent project with 22 license profiles across permissive, weak/strong copyleft, content and database families plus compatibility analysis. Its strength is breadth and per-family classification.
- [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license): independent VNAC-1.2 project with FAQ, Cargo/npm/Python metadata examples, robots.txt/TDMRep examples and automated workflow. Its strength is adopter usability and executable examples.
- [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code): local settings, deny hooks, AGENTS.md/CLAUDE.md and install/verification scripts. Local controls are more practical than prose alone, but do not replace licensing.
- [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark): source markers, AST/CFG/DFG fingerprints, multilingual watermarks and hooks. Useful for provenance, not guaranteed prevention.
- [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse): adoption tracking, commit evidence, JSON/RSS and dashboard. Public methodology is useful; third-party telemetry should not be a default license condition.

## Project strengths and remaining gaps

**Strengths:** 13 license families; original license text and provenance kept distinct from NA addenda; NA-1.3 entity/control, beneficial-ownership and Work-specific Claude-processing exclusion; separately named opt-in CS-1.0; bilingual main docs, validation and contribution templates; standard root GPL-3.0-only now distinguished from the optional custom GPL-3.0NA template.

**Gaps:** The legacy NA-1.2 lifetime “any independent user who has ever used Claude” exclusion is extremely broad; current NA-1.3 narrows the trigger to knowing processing of the Work. The legacy CS-1.0 research notice may be false for some adopters; the current base templates instead use a truthful LLM PROCESSING NOTICE. GPL-3.0NA must not be described as a conflict-free cumulative GPL license. Licenses cannot technically prevent scraping or training; legal terms, repository permissions, deployment access controls and evidence retention are separate layers.

## Version and license status

- Project version: **1.3.1** (three dot-separated numeric components; unchanged by this update).
- Root repository license: **GPL-3.0-only**.
- Base NA templates: **NA-1.3**; legacy optional source-sharing variant: **NA-1.2 + CS-1.0**.
- GPL-3.0NA is a custom source-available LicenseRef, not standard GPL-3.0.
- Upstream: [the-shop/mitnc](https://github.com/the-shop/mitnc); author/NA adaptation: Qxw.
- Links: [Issues](https://github.com/the-shop/mitnc/issues) · [Pull requests](https://github.com/the-shop/mitnc/pulls) · [Forks](https://github.com/the-shop/mitnc/forks).

**Disclaimer:** this is a public-project and technical review, not legal advice. Have qualified counsel review any license intended for adoption.
