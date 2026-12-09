# Publication status checklist

**Status checked:** 9 December 2026. This is a factual project-status record, not a claim of journal acceptance.

## Repository and software

- [x] Public GitHub repository created: https://github.com/mf4182547-sys/logic-calculator
- [x] Prepared source, tests, documentation, manuscript draft, and license uploaded to the repository (confirmed by the author's GitHub screenshots).
- [x] GitHub Actions workflow created and run successfully: Python test matrix on Python 3.10, 3.11, 3.12, and 3.13, plus browser/circuit tests.
- [x] Workflow action versions updated to Node 24-compatible releases; the author reports that the updated workflow is now passing.
- [x] MIT license selected for software source code and software tests.
- [x] `.gitignore` added.
- [ ] Inspect and remove any tracked `__pycache__/` directories or `*.pyc` files from the GitHub repository, if present. `.gitignore` does not remove files already committed.
- [ ] Create and verify a tagged GitHub release (the project metadata currently uses version `0.1.0`).
- [ ] Archive the tagged software release in Zenodo or another suitable repository and add its DOI to `CITATION.cff`.
- [ ] Check the public repository README, installation, deployment, accessibility, and mobile behavior independently.

## Authorship, licensing, and permissions

- [x] Author name recorded as Mahyar Forouzandeh.
- [x] School affiliation recorded as supplied: Shahid Soltani 4 High School.
- [x] Supervisor acknowledged as Hamid Panahipor; confirm spelling and permission before journal submission.
- [x] Personal email and date of birth are excluded from the public repository package.
- [ ] Confirm that the author has the legal authority to license all code under MIT; obtain appropriate parent/guardian review where required by applicable law.
- [ ] Decide separately whether the educational text and original graphics may be licensed under CC BY 4.0. MIT currently applies only to code and software tests; it does not license all documentation or manuscript content.
- [ ] Confirm that any third-party materials are used under compatible permissions/licenses.
- [ ] Complete an accurate generative-AI disclosure, including any earlier tools/models used if known. The author must review and approve the final code and manuscript.

## Educational and scholarly evidence

- [x] Instructor guide prepared as a proposed lesson.
- [x] Educational-use evidence plan prepared.
- [x] Preliminary comparison with related tools and scholarly work prepared.
- [ ] Obtain an independent installation/use review from a teacher or technically competent colleague.
- [ ] Record a genuine educational use case, including date, setting, task, observations, and feedback. Do not present the proposed instructor guide as a completed classroom activity.
- [ ] If collecting data from students, minors, or a school setting for publication, obtain the required institutional/school approvals, guardian consent, and participant assent before data collection.
- [ ] Revise the manuscript for the chosen journal and follow its current author instructions.

## Journal status

- JOSE: the official site currently states that it is not accepting submissions while the board deliberates on eligibility changes. Do not submit there until the site reopens submissions.
- Teaching Mathematics and Computer Science (TMCS): a promising alternative to investigate. It is double-blind peer reviewed, Diamond Open Access, and lists no author charges. A suitable submission would need a stronger educational contribution than a short software description.
- JOSS: not currently eligible. Its current rules require more than six months of active public development, research-use evidence, and sustained open-development practices. A single upload or private snapshots do not meet those conditions.
- No journal submission has been made. No journal acceptance or article DOI is claimed.

**Current publication status:** Public GitHub repository and successful CI are established. The software has not yet been archived with a DOI, independent educational use has not yet been documented, and no journal submission has been made.
