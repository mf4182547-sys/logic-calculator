# Research and publication readiness

**Assessment date:** 9 December 2026  
**Assessment type:** Preliminary technical, prior-art, and journal-fit review. This is not an editorial decision or a guarantee of acceptance.

## Technical state

The latest user-submitted files (`logic_app.py` and `index.html`) were the baseline. Earlier numbered snapshots and the RAR archive were preserved; they were not edited or repaired. The prepared release is a separate refactored codebase.

The refactoring addresses issues found in the baseline:

- Intermediate truth-table columns are computed from original AST nodes, avoiding serialization/reparsing that could change grouping.
- AST serialization preserves binary grouping with explicit parentheses.
- Implication is explicitly right-associative and this rule is documented and tested.
- All eight supported connectives are normalized to an AND/OR/NOT representation before circuit rendering.
- Table cells are created as DOM text nodes rather than by concatenating generated HTML strings.
- The Python application is separated into a reusable core and WSGI endpoint, with request content-type and size checks.

## Verification evidence

Checks performed on the prepared source package:

- `python -m pytest -q`: 27 tests passed (including 19 subtests).
- `python -m unittest discover -s tests -v`: 27 tests passed.
- `node tests/test_circuit.cjs`: 144 expression/input-state combinations passed.
- `python research/validate_against_sympy.py`: 132 truth assignments across 25 formulas agreed with SymPy 1.14.0.
- A wheel was built, installed into a separate target directory, and smoke-tested.
- The author supplied a GitHub Actions screenshot showing successful completion of the Python 3.10–3.13 matrix and browser-logic tests. The author later reported that the Node 24-compatible workflow update also completed successfully.

These are regression, differential, and packaging checks, not exhaustive formal verification. Browser accessibility, screen-reader use, responsive/mobile layout, concurrent-request load, real-host deployment, and independent user acceptance still require separate testing. The SymPy comparison is a cross-check against another implementation, not a proof.

## Defensible contribution and limitations

Existing tools already offer truth tables, intermediate columns, expression-to-circuit workflows, and/or interactive gate simulation. The project is therefore not presented as a new logic algorithm or the first formula-to-circuit tool.

The more defensible contribution is an integrated Persian/English workflow with Persian-script variables, AST-derived intermediate values, and a formula-derived relay-style explanatory view. Whether this combination improves accessibility, usability, or learning remains a hypothesis until actual use and evaluation are documented. The feature review is preliminary, not a systematic review.

Relevant prior work includes TrueBiters (2019), MiniBool (2020), and EvoLogic (2023). These publications establish that software for teaching propositional logic and Boolean algebra already has a research history. Claims about learning effectiveness must be supported by actual evidence.

## Journal screening as of 9 December 2026

### Journal of Open Source Education (JOSE): good conceptual fit, but currently closed to submissions

JOSE publishes peer-reviewed open-source educational software and computational learning modules. Its scope is conceptually relevant to this bilingual logic calculator. However, the official JOSE home page currently states that it is **not accepting submissions while the board deliberates on eligibility changes**. Do not submit until the official site announces that submissions have reopened.

JOSE also requires software submissions to make a clear contribution to teaching/learning, be feature-complete, and be fully open. Code requires an OSI-approved license; educational text and graphics require an open content license, ideally CC BY. The current MIT approval covers code and software tests only. A genuine recent educational use account is also needed for the planned submission; a proposed lesson plan is not evidence that the lesson occurred.

Official sources:
- https://jose.theoj.org/
- https://jose.theoj.org/about
- https://openjournals.readthedocs.io/en/jose/submitting.html

### Teaching Mathematics and Computer Science (TMCS): promising alternative to investigate

TMCS is published by the University of Debrecen and states that it is a double-blind peer-reviewed Diamond Open Access journal with no submission or publication charges. Its scope includes mathematics and computer-science education, teaching innovations, classroom practices, and studies at all educational levels. Its published work includes a paper describing the development and educational use of an interactive mathematics website, which suggests that a carefully framed software-supported teaching contribution may be relevant.

Its author guidelines recommend no more than 6,000 words in the main text, a title no longer than 20 words, an abstract no longer than 200 words, and ideally no more than 15 typeset pages. The manuscript must be anonymized for double-blind review. This is a **candidate for editor-scope screening, not a confirmed fit**. The current 700–800-word software note is not a suitable TMCS manuscript. The paper would need to develop a clear educational question, theoretical basis, instructional design, documented use or expert review, limitations, and a contribution to mathematics/computer-science education. Do not claim learning gains without an appropriate study.

Official sources:
- https://ojs.lib.unideb.hu/tmcs/aimsandscope
- https://ojs.lib.unideb.hu/tmcs/authorguidelines
- https://ojs.lib.unideb.hu/tmcs/

### Informatics in Education (INFEDU): possible if a stronger computing-education study is developed

INFEDU is a peer-reviewed English-language journal in informatics education and related computing-in-education research. Its official author instructions describe Diamond Open Access with no APC, double-blind review, and a two-step process requiring an anonymized manuscript and a separate title page. The current instructions require a 150–250-word abstract and 4–6 keywords. Ethics/consent statements are required when human participants, minors, school settings, or identifiable personal data are involved.

This venue is less suitable for a short software description alone. It becomes a more plausible candidate only if the work develops into a rigorous computing-education study or an educationally grounded design/development paper that meets its scope and methodological expectations.

Official sources:
- https://www.infedu.vu.lt/journal/INFEDU/information/instructions-for-authors

### Journal of Open Source Software (JOSS): not eligible yet

JOSS publishes research software rather than software merely advertised as useful. Its current pre-review criteria require more than six months of active public development, demonstrated research use, and sustained open-development practices. A public repository created in December 2026 cannot meet the six-month history condition until after June 2027, and time alone will not satisfy the research-impact requirement. Private development snapshots do not substitute for public history.

Official source:
- https://joss.readthedocs.io/en/latest/submitting.html

### SoftwareX: not the first choice at this stage

SoftwareX is a peer-reviewed journal for software with demonstrated impact on research practice. Its fit is weaker while the current tool's main use is educational and no research adoption is documented. It also charges an APC; public listings show a substantial fee and possible waivers, so the exact current amount and eligibility must be verified before considering it.

Official sources:
- https://www.sciencedirect.com/journal/softwarex
- https://doaj.org/toc/2352-7110

## Required work before submission

1. The author must understand and personally review the refactored code and confirm the description of their own contribution.
2. Confirm legal authority to license the code and obtain appropriate parent/guardian review if required by applicable law. The author is 16; do not assume age rules for GitHub are the same as rules for licensing contracts or journal declarations.
3. Decide separately whether documentation, manuscript text, and original graphics may be licensed under CC BY 4.0. Do not apply a license to third-party material without permission.
4. Confirm the supervisor's preferred English spelling and permission to acknowledge him; review co-authorship if his contribution meets the selected journal's authorship criteria.
5. Inspect the live GitHub repository for tracked `__pycache__/` directories or `*.pyc` files. `.gitignore` prevents future additions but does not automatically remove files already committed.
6. Obtain an independent installation/use review from a teacher or technically competent colleague.
7. Document genuine educational use. If collecting data from students, minors, or a school setting for publication, obtain required school/institutional approvals, guardian consent, and participant assent before data collection.
8. Complete a reproducible hands-on comparison with competing tools using identical formulas and a checklist; mark untested features as unknown.
9. Create a tagged software release and archive it in Zenodo or another suitable repository. A software DOI identifies the archived software; it is not evidence that a journal article has been peer reviewed.
10. Recheck the selected journal's live scope, author guidelines, fee schedule, license, and AI policies immediately before submission. Submit to one journal at a time.

## AI use and academic integrity

AI tools assisted with code refactoring, tests, documentation, literature searches, and manuscript drafting. Earlier code-generation assistance was also disclosed in the draft; the exact earlier tools/models should be added if known. The author must review, understand, edit, and take responsibility for all code and prose. Do not attempt to evade AI detectors or conceal assistance. The final statement must accurately describe all relevant tools and tasks and follow the selected journal's current policy.

## Acceptance probability

No journal can guarantee acceptance. The objective is to reduce avoidable rejection risk through scope fit, reproducible tests, an honest comparison, real educational-use evidence, complete licensing and metadata, and exact compliance with the live submission guidelines.
