# Policy Decisions and Open Compatibility Risks

**Review date:** 2026-12-21  
**Scope:** all_license_na NA-1.3 / NA-STRICT-1.0 policy design  
**Status:** maintainer policy record; not legal advice and not an operative license.

This record turns the two newest repository discussions into explicit, auditable decisions. It does not claim that an issue comment establishes law or community consensus.

## Decision 1 — Exclusion should be recorded by basis, scope and review status

**Trigger:** repository Issue #10, which compares an entity-based exclusion with a tool-use-based exclusion and proposes a three-track register.

**Decision:** retain the current NA-1.3 and NA-STRICT-1.0 operative wording for this release. Do not silently replace the Work-specific processing rule with an entity-only rule. The strict edition remains a separately selected, more restrictive option.

The concern is valid: without telemetry or reliable access to a provider's internal routing, the project cannot independently prove every instance of knowing processing. A license clause is not a detection system. Accordingly:

- The project must distinguish **externally documented facts**, **rights-holder/maintainer policy declarations**, and **unverified allegations or hypotheses**. These labels are not interchangeable.
- The current Anthropic-specific exclusion is a **rights-holder policy choice**, not a finding by a court, regulator, sanctions authority or independent certifier.
- Effective date and review state must be explicit. For the current policy, no automatic sunset is represented; the next review is **TBD**, and this does not mean a fabricated expiry date or an automatic extension of an existing grant.
- A later policy reversal by a company does not automatically rewrite an already issued license. A future revision may change terms only prospectively and only for rights the adopting Rights Holder can license. Existing irrevocable grants remain subject to their own terms and applicable law.
- A licensee's use of Claude on this Work is not equivalent to Anthropic itself being the user. NA-1.3 deliberately treats knowing submission of this Work as a Work-specific restriction even for an independent user; NA-STRICT-1.0 additionally prohibits Anthropic product/service use in the Licensed Project lifecycle. This broad choice is explicit, not hidden, and is not presented as upstream consensus.

### Ownership and the 1% threshold

NA-1.3 retains its defined greater-than-1% beneficial ownership/economic-interest tests and its separate actual-control and project-specific agency tests. The threshold is not proof of control, and control can exist without crossing the percentage threshold. A genuinely passive custodian or fund administrator is not automatically a beneficial owner merely because it holds assets for a pooled vehicle; however, the current text does not create a blanket exemption for every beneficial owner who describes themselves as passive. A person who actually beneficially owns more than the defined threshold remains within the text unless an express exception applies.

This is a deliberate bright-line policy choice with real costs: tracing indirect interests can be difficult, intrusive and disproportionate in some contexts. It should not be described as objectively verified, easy to enforce or legally necessary. The strict edition uses its own separately stated ownership definition and does not import NA-1.3's 1% floor.

## Decision 2 — CC0 and Unlicense combinations require a prominent compatibility warning

**Trigger:** repository Issue #11, identifying the tension between additional restrictions and public-domain dedication / copyright waiver language in CC0 and The Unlicense.

**Decision:** preserve the official CC0-1.0 and Unlicense source sections verbatim, as required by this project's source-integrity rule. Do not delete or rewrite the public-domain dedication, waiver, fallback license or disclaimer language to make the additional restrictions appear stronger.

The four combined files remain reference templates, but they are **high-risk compatibility options and are not recommended when the adopter's objective is a reliably enforceable Anthropic exclusion**:

- `CC0-1.0_NA.md`
- `CC0-1.0_NA_STRICT.md`
- `Unlicense_NA.md`
- `Unlicense_NA_STRICT.md`

A rights holder may already have dedicated material to the public domain, waived rights, or granted irrevocable permissions. A later addendum cannot be assumed to restore rights that no longer exist or narrow permissions already granted. The actual effect depends on the rights held, timing, assent, jurisdiction and the precise instrument. The repository therefore does not claim that these four combinations override CC0/Unlicense or guarantee an exclusion.

The warnings are deliberately outside the reproduced official text. The official source sections remain byte-identical. If an adopter needs enforceable restrictions, choose a suitable license for rights they still own and obtain qualified legal review; do not remove the official CC0/Unlicense dedication from the source section and still label it as the unchanged original.

## Adoption guidance

1. Identify the actual rights holders and the exact files/versions covered.
2. Check prior public-domain dedications, waivers, third-party contributions and irrevocable grants before applying any NA template.
3. Select one complete template only; do not stack NA-1.3 and NA-STRICT-1.0.
4. Treat CC0/Unlicense combinations as high-risk reference options, not the recommended path for exclusion enforcement.
5. Keep legal terms, machine-readable notices and technical access controls separate. None proves that a crawler or model has or has not processed a work.

## Discussion sources

- [Repository Issue #10 — entity-based vs tool-based exclusion](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/10)
- [Repository Issue #11 — CC0 / Unlicense public-domain conflict](https://github.com/48ytw4q7zg-sudo/all_license_na/issues/11)
- [Upstream the-shop/mitnc](https://github.com/the-shop/mitnc)

**Maintainer:** all_license_na. This document records project policy, not legal advice.
