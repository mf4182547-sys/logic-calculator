# Research and publication readiness

**Assessment date:** 9 December 2026  
**Assessment type:** Preliminary technical, scholarly-prior-art, and venue-screening assessment; not an editorial decision or a guarantee of acceptance.

## Technical state of the prepared release

The latest user-submitted files (`logic_app.py` and `index.html`) were the baseline. Earlier numbered snapshots and the RAR archive were preserved; they were not edited or repaired. The prepared release is a separate working copy.

The refactoring addresses issues found in the baseline:

- Intermediate truth-table columns are calculated directly from their original AST nodes instead of serializing and reparsing sub-expression text. This prevents changes in grouping or associativity from corrupting an intermediate column.
- AST serialization adds explicit parentheses around binary operations to preserve grouping.
- Implication is explicitly right-associative and this rule is documented and tested.
- The circuit normalizer expands all eight supported connectives into an AND/OR/NOT representation before rendering.
- Table cells are created as DOM text nodes rather than by concatenating generated HTML strings.
- The Python application has been separated into a reusable core and WSGI endpoint, with request content-type and size checks.

## Verification performed in this environment

- `python -m pytest -q`: 27 tests passed (including 19 subtests).
- `python -m unittest discover -s tests -v`: 27 tests passed.
- `node tests/test_circuit.cjs`: 144 expression/input-state combinations passed.
- `python research/validate_against_sympy.py`: 132 truth assignments across 25 formulas agreed with SymPy 1.14.0.
- A wheel was built with `pip wheel --no-build-isolation --no-deps`, installed into a separate target directory, and smoke-tested by importing the installed package and generating a four-row table.

These are regression, differential, and packaging checks, not exhaustive formal verification. Browser accessibility, screen-reader use, responsive/mobile layout, load under concurrent requests, real-host deployment, and independent user acceptance still require separate testing. The SymPy comparison is a cross-check against another implementation, not a proof.

## Preliminary scholarly and product comparison

The updated `COMPETITOR_AND_NOVELTY_REVIEW.md` compares public features for EntCS, Stanford CS103, LogicGates.org, Logic Gate Simulator, and Gately. Existing tools already offer truth tables, intermediate columns, expression-to-circuit workflows, and/or interactive gate simulation. The project is therefore **not** presented as a new logic algorithm or the first formula-to-circuit tool.

The more defensible contribution is an integrated Persian/English workflow with Persian-script variables, AST-derived intermediate values, and a formula-derived relay-style explanatory view. The claim that this combination helps Persian-speaking learners is a hypothesis/design rationale until actual use and evaluation are documented. The web feature review is preliminary and is not an exhaustive systematic review.

Relevant scholarly prior art includes TrueBiters (2019), MiniBool (2020), and EvoLogic (2023). These publications demonstrate that software for teaching propositional logic and Boolean algebra already has a research history. They also show that claims about learning effectiveness require real evaluation, not only software implementation.

## First candidate: Journal of Open Source Education (JOSE)

JOSE is the strongest provisional fit because it publishes peer-reviewed open-source educational materials and educational software. Its current guidance says software should contribute to open-source software that supports teaching and learning or improves an educational process, should be feature-complete, and should be fully open. The submission guidance specifically asks software authors to describe functionality, usage, and **recent experience of use in teaching and learning situations**. It also asks for a concise paper of around 1,000 words, title/author metadata, a statement of need, and a `paper.bib` file.

JOSE's review criteria require a publicly visible plain-text `LICENSE` file containing an OSI-approved software license. Documentation, dependencies, examples, and automated tests are reviewed in the repository. The author has selected MIT for software source code, and the copyright-holder attribution is now `Mahyar Forouzandeh`. The MIT notice is explicitly scoped to software source code and software tests. Any text/graphic components also need an appropriate open license (JOSE recommends CC-BY); this is a separate decision and has not yet been made.

**Fit assessment: plausible, but not confirmed.** A bilingual logic calculator can be framed as educational software, but the contribution must be tied to a real educational process. The repository now includes an instructor guide and an evidence plan to make adoption clearer. Before submission, the author must document a genuine recent teaching/learning use case. A controlled learning-outcomes study is not asserted or required by this draft; do not report improved learning unless it has been measured appropriately.

Official sources:
- JOSE scope: https://jose.theoj.org/about
- JOSE submission instructions: https://openjournals.readthedocs.io/en/jose/submitting.html
- JOSE review criteria: https://openjournals.readthedocs.io/en/jose/review_criteria.html

## Not ready for JOSS at present

JOSS currently requires more than six months of active public development and evidence of research use. Private development snapshots or a one-time bulk upload do not satisfy the public-history condition. The tool is primarily an educational application and no external research adoption is documented. Reconsider JOSS only if research use and a sustained, honest public-development record emerge.

Official guidance: https://joss.readthedocs.io/en/latest/submitting.html

## Required before any submission

1. The author must review and understand the refactored code and confirm the description of their personal contribution.
2. The MIT code license now names Mahyar Forouzandeh. Before public release, confirm the author's authority to license the code; if the author is below the age of majority in the applicable jurisdiction, obtain parent/legal-guardian review. Separately approve and apply a suitable open license to documentation/graphics (JOSE recommends CC-BY). Do not publish until the rights holder and any third-party asset licenses are confirmed.
3. The draft now includes the author name, the school name supplied by the author (Shahid Soltani 4 High School), corresponding email, and supervisor acknowledgement. Confirm the supervisor's preferred spelling/permission. Add ORCID if one exists.
4. Publish the repository with honest commit history and an issue tracker. Do not backdate or fabricate commits or claim that private snapshots constitute public Git history.
5. Conduct an independent installation/use review and document actual educational use. Confirm any relevant ethics/consent requirements before collecting data intended for publication.
6. Complete a reproducible hands-on comparison using identical formulas and a checklist; mark untested features as unknown.
7. Deposit a tagged release in Zenodo or another suitable repository to obtain a software DOI. This DOI identifies the software archive; it is not evidence that a journal article has been peer reviewed.
8. Revisit the journal's live author instructions, fees, license and AI policies immediately before submission; submit to only one journal at a time.

## AI use and academic integrity

AI tools were used in this preparation for code refactoring, tests, documentation, web research, and manuscript drafting. The author must review, understand, edit, and take responsibility for all code and prose. Do not attempt to evade AI detectors or conceal assistance. Follow the selected journal's current disclosure policy and keep an accurate record of the tools and tasks used.

## Acceptance probability

No journal can guarantee acceptance. The practical objective is to reduce avoidable rejection risk through scope fit, reproducible tests, an honest comparison, real educational-use evidence, complete licensing and metadata, and exact compliance with the live submission guidelines.
