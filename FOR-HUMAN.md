# For Human (`FH-1.0`)

**A category for source-available work that reserves its rights against conduct rather than identity, and only under published, reviewable procedure.**

中文别名：**为人（FH-1.0）**

This document defines a category. It is not a license. `MITNC-1.0` is its first known implementation; any license that satisfies F1–F5 below may carry the label.

## Why a new category

There are currently two boxes and a hole between them.

- **Open source** is defined by the [Open Source Definition](https://opensource.org/osd). Two of its clauses make any actor-based exclusion impossible: OSD §5 forbids discriminating against any person or group, and OSD §6 forbids restricting any field of endeavor. A license that excludes a named party is therefore not open source, and cannot be argued into being one.
- **Source-available** has no shared criteria at all. It says nothing except "not open source." Two source-available projects can be more different from each other than either is from MIT.

The gap between them is real and currently nameless: work whose terms exclude a party because of *what that party does with it*, under rules published in advance and open to challenge. That is not open source, and it is not arbitrary either. `FH-1.0` gives it a name, a test, and a badge.

## Definition

A work conforms to `FH-1.0` if all five conditions hold.

### F1 — Source complete

The complete corresponding source is published, in the form preferred for modification, with no registration, fee, or click-through required to obtain it.

### F2 — Grant to everyone else

Every party that is not excluded may use, copy, modify, merge, publish, distribute, sublicense, sell, and run the work for any purpose, including commercial purposes. No field-of-endeavor restriction may be attached to this grant: a bank, a hospital, a military research group, and a hobbyist all receive the same rights.

### F3 — Exclusion by conduct, not identity

Any exclusion must satisfy all four:

1. **Conduct-based.** It names acts, not peoples. Nationality, ethnicity, religion, political opinion, sex, and organizational identity are not eligible grounds.
2. **Verifiable.** The acts must be documented in public evidence that a third party can inspect.
3. **Causally connected.** The acts must relate to the work's own field. "Uses this code" is not a ground; "uses this code in the manner described in §2(b)" is.
4. **Stated in the text.** The exclusion must be written into the license as distributed. It may not be added later at the licensor's discretion, and a downstream recipient may not broaden it.

### F4 — Procedure

A conforming work provides all four:

1. **Notice.** A party alleged to fall within an exclusion must receive written notice identifying the ground.
2. **Cure.** A 90-day window to cure an unintentional breach, with rights reinstated on cure.
3. **Appeal.** A named review path — a named reviewer, a published review process, or an escrowed decision procedure — that does not require the excluded party to accept the licensor's factual claims as given.
4. **Review.** The exclusion list is re-examined at least annually, with additions and removals recorded publicly.

### F5 — Machine-readable reservation

Any reservation of text-and-data-mining rights is expressed in machine-readable form (an EU DSM Art. 4(3) opt-out, W3C TDMRep, or equivalent), so that automated systems can observe the reservation without interpreting prose.

## Conformance checklist

| # | Requirement | Pass condition |
|---|---|---|
| F1 | Source complete | Source obtainable with no gate |
| F2 | Grant to everyone else | Commercial use expressly permitted |
| F3.1 | Conduct-based | No identity categories anywhere in the exclusion |
| F3.2 | Verifiable | Public evidence cited |
| F3.3 | Causally connected | Grounds tied to the work's field |
| F3.4 | Stated in text | Exclusion lives in the license, not in a policy page |
| F4.1 | Notice | Written notice required |
| F4.2 | Cure | 90-day cure window |
| F4.3 | Appeal | Named review path |
| F4.4 | Review | Annual public re-examination |
| F5 | Machine-readable | TDM opt-out published in a standard form |

## What `For Human` is not

- **Not open source, and it does not claim to be.** OSD §5 and §6 make actor-based exclusion incompatible with the label. `FH-1.0` says this in its own text instead of blurring the line. Advertising an `FH-1.0` work as "open source" would be open-washing and is outside this definition.
- **Not an ethical-use license.** Hippocratic-style and JSON-style licenses regulate *what the software may be used for*, binding every user including the good ones. `FH-1.0` regulates *who may use it*, and only after procedure.
- **Not non-commercial.** F2 expressly grants commercial use.
- **Not a blacklist.** Secret, arbitrary, or retroactive exclusions fail F3.4 and F4.
- **Not self-enforcing.** A definition describes what conforming terms look like; it does not make them observable, and it does not stop anyone from ignoring them.

## How to signal adoption

Keep your license (`MITNC-1.0` or another conforming text). Add two things:

```markdown
[![For Human 1.0](https://img.shields.io/badge/For%20Human-1.0-blueviolet.svg)](https://github.com/the-shop/mitnc/blob/main/FOR-HUMAN.md)
```

```text
This work conforms to For Human 1.0 (FH-1.0). See FOR-HUMAN.md.
```

Do **not** put `FH-1.0` in an SPDX `license` field. It is a category label, not a license identifier. The SPDX identifier for the license itself remains whatever that license declares, for example `LicenseRef-MITNC-1.0`.

## Known weaknesses

These are stated because a definition that hides its own failure modes is worth less than one that admits them.

1. **Weak enforceability.** Copyright licenses bind those who accept them. They do not make ingestion observable, and a party willing to ignore the terms is not stopped by a definition.
2. **"Conduct" still needs judgment.** F3 removes identity as a ground, but deciding whether a described act occurred, and whether it belongs to the work's field, remains a human judgment. F4 exists to make that judgment contestable, not to make it automatic.
3. **Ecosystem cost.** Distributions, package registries, and corporate allowlists generally treat any actor-based restriction as non-free. Conforming work will be excluded from some channels that open source work reaches.
4. **Misuse risk.** Any exclusion mechanism can be turned into a tool for excluding competitors. F3.2, F3.3, and F4 are counterweights; they are not a guarantee.

## Versioning

`FH-1.0` is the initial definition. Proposed changes should be raised as issues against this repository, must state which of F1–F5 they alter, and must note whether existing adopters would fall out of conformance. A change that narrows the definition keeps conforming works conforming under the old version number; a change that widens it requires a new major version.

Nothing in this document is legal advice.
