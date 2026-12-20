# License Scope, Compatibility and Legal Boundaries

This document summarizes repository-level licensing distinctions. It is not legal advice and does not replace the complete license text.

## 1. NA templates are custom source-available terms

Each current NA-1.3 template reproduces an original license text and adds a custom NA-1.3 addendum. The resulting combined text is a custom source-available license, not the unmodified original license and not an OSI-approved open-source license.

Do not identify the complete NA template only by the original identifier. Use the custom LicenseRef identifier printed in the selected file and make the complete license available with the project.

The original license texts remain attributable to their respective rights holders. The author of this NA edition does not acquire ownership of third-party original license text merely by reproducing it.

## 2. Current NA-1.3 policy summary

The current 13 base templates use NA-1.3. The addendum defines, among other matters:

- the covered Work and Protected Material;
- Anthropic Group and other Excluded Party definitions;
- specified direct or indirect beneficial-ownership and control relationships, including the stated threshold above 1%;
- targeted funding, commissioning, agency and intermediary activity as defined in the text;
- a work-specific restriction on knowingly submitting the Work or Protected Material to Claude / Anthropic products;
- notices, provenance and flow-down obligations.

The Work-specific distinction matters: a person who knowingly submits the covered Work to a Claude / Anthropic product is restricted with respect to that Work. Unrelated use of Claude does not, by itself, create a permanent identity-based exclusion. There is no independent-user exception for processing the covered Work. “Knowingly” includes actual knowledge or deliberate continuation after clear and specific notice; genuinely undisclosed third-party routing that the person neither knew nor reasonably could have known about, and did not direct or authorize, is treated separately in Section 2.5 of the license.

The 1% threshold for beneficial ownership, equity or economic interests is distinct from the actual-control test. The license also defines governance rights and targeted activities. Ordinary partner, vendor or customer status alone does not automatically trigger exclusion. Merely hosting or publishing the Work in a public repository, package registry or website does not, by itself, amount to knowing pass-through or imply a license to an Excluded Party.

The public license makes no grant to an Excluded Party, whether royalty-free or commercial. A repository owner, maintainer, uploader, contributor, employer or account holder is not automatically the Rights Holder for every item in the repository. A self-attestation, user request or payment does not itself authorize access or processing by an Excluded Party. Any separate permission must come from the actual Rights Holder or a representative with documented authority, under a specific written agreement that identifies the Work, rights and authorized party.

This summary is not a substitute for the definitions, conditions, exceptions, remedies and severability language in the selected license file.

## 3. Repository GPL-3.0-only and the GPL-3.0NA template are separate

There are two different licensing tracks:

- **Repository itself:** the root LICENSE applies standard GNU GPL-3.0-only to repository material owned or controlled by the relevant rights holders.
- **Optional template:** GPL-3.0na.md reproduces GPL-3.0 text with a NA-1.3 addendum and uses the custom identifier LicenseRef-GPL-3.0NA-1.3. It is a separate custom source-available license option for work whose rights holder chooses and is authorized to use it.

Do not state that the root GPL-3.0-only and GPL-3.0NA are cumulative terms that can be stacked without conflict on the same copy. GPLv3 contains conditions governing additional terms and further restrictions, including in Sections 7 and 10. The custom LicenseRef should not be presented as the standard GPL-3.0 identifier.

The availability of both files in this repository does not mean that every recipient must comply with both licensing tracks for the same work.

## 4. Legacy CS-1.0 materials

MITna-cs.md and NA-CS-1.0-addendum.md are legacy NA-1.2 + CS-1.0 materials. They are separate from the current 13 NA-1.3 base templates.

Do not append NA-CS-1.0-addendum.md to a current NA-1.3 template. The legacy material retains an older LLM RESEARCH NOTICE. An adopter must verify that any factual statement in a notice is true before using the legacy text.

CS-1.0 is a separately opted-in source-sharing obligation. It is triggered only when a licensee knowingly uses Claude or another Anthropic Product or Service to produce a result that incorporates or adapts protected parts of the Work. Before production use, internal deployment or distribution of that result, the licensee must publish the resulting Covered Change and its Preferred Form for Modification under the same CS-1.0 variant, with the required notices and attribution, free of charge and in a form that permits further modification. Temporary drafts may remain private while publication is prepared, but internal company use is not an exception. If the required material cannot lawfully be published, the licensee must not use Claude for that processing. The obligation does not extend to general advice, independently authored material, unrelated repository content or results that do not incorporate or adapt protected parts of the Work. Publication does not authorize Anthropic or override the underlying NA-1.2 exclusions. See the complete [MITna-cs.md](MITna-cs.md) and [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) texts.

The current 13 NA-1.3 base templates use an LLM PROCESSING NOTICE:

~~~text
This license restricts the use of Anthropic/Claude systems to access or process the covered material.
~~~

This notice describes the restriction in the license; it is not a claim that the adopting project conducts LLM research.

## 5. Rights-holder and third-party material

Use a template only for material whose relevant rights you own or are authorized to license. A repository maintainer, uploader, employer or account holder is not automatically the rights holder for every file in a repository.

Do not remove third-party notices or attempt to relicense dependencies without authority. Where a project contains components under different licenses, document the boundaries and keep each component's required notices.

Some rights, such as rights already irrevocably waived or dedicated to the public domain, may not be available for new restrictions. Obtain advice for the particular work and jurisdiction.

## 6. Enforceability and compatibility risks

Custom restrictions involving named entities, beneficial ownership, indirect control, processing conduct and flow-down may raise questions of contract formation, notice, proportionality, competition, privacy, copyright scope, and cross-jurisdiction enforceability.

A statement that a template is stricter does not establish that every provision will be enforceable in every jurisdiction. Legal analysis depends on facts, governing law, the rights held by the licensor, how the work was distributed and how the recipient accepted the terms.

Have qualified counsel familiar with the relevant jurisdictions review important, commercial or high-risk deployments.

## 7. A license is not technical enforcement

The license text does not technically stop a person from reading a public repository, downloading files, scraping a website or submitting material to a model. Repository permissions, authentication, network restrictions, logging and evidence preservation are separate engineering controls.

See [ADOPTION.md](ADOPTION.md) for optional technical practices and their limitations.

## 8. Project references

- Repository license: [LICENSE](LICENSE) — standard GPL-3.0-only.
- GPL-3.0NA template: [GPL-3.0na.md](GPL-3.0na.md) — custom LicenseRef-GPL-3.0NA-1.3.
- Current template set: see the [license matrix](README.md#3-license-matrix).
- Legacy CS materials: [MITna-cs.md](MITna-cs.md) and [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md).

**Author:** Qxw. This document is informational and is not legal advice.
