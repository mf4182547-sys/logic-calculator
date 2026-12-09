# Logic Calculator

**A bilingual (Persian/English) propositional-logic web application for truth-table generation and relay-style circuit visualization.**

Logic Calculator accepts a propositional formula, parses it into an abstract syntax tree (AST), evaluates the formula over every assignment of its variables, and displays columns for the formula's intermediate sub-expressions. It also converts supported formulas into an equivalent AND/OR/NOT representation for an interactive relay-style circuit view.

The project is intended as an educational and exploratory tool. It is not a theorem prover, SAT solver, formal-verification system, or electronic circuit design suite.

## Features

- Persian and English user interface.
- Truth tables for eight logical operators: NOT, AND, OR, implication, biconditional, XOR, NAND, and NOR.
- Intermediate columns evaluated directly from AST nodes.
- Parenthesis-aware recursive-descent parsing.
- Interactive relay-style visualization derived from an equivalent AND/OR/NOT expression.
- JSON endpoint for programmatic evaluation.
- Automated Python and JavaScript tests.

## Requirements and limits

- Python 3.10 or later.
- Variables are single alphabetic characters from the Latin or Arabic Unicode blocks.
- Lowercase `v` is reserved for logical OR; use another letter as a variable.
- Maximum expression length: 200 characters.
- Maximum number of distinct variables: 12 (up to 4,096 truth-table rows).
- Constants such as `True` and `False`, multi-character identifiers, quantifiers, and predicates are not currently supported.

## Operator syntax and precedence

| Operator | Meaning | Precedence |
|---|---|---:|
| `~` | NOT | 1 (highest) |
| `|` | NAND | 2 |
| `#` | NOR | 2 |
| `^` | AND | 3 |
| `v` | OR | 4 |
| `@` | XOR | 5 |
| `>` | implication | 6 |
| `<` | biconditional | 7 (lowest) |

The binary operators are left-associative except implication (`>`), which is right-associative. Parentheses are recommended whenever a formula could be ambiguous. For example, `P > Q > R` is interpreted as `P > (Q > R)`.

## Teaching and publication materials

- [Instructor guide](docs/INSTRUCTOR_GUIDE.md): a reusable 40–50 minute activity for teaching formulas, truth tables, and the relay-style view.
- [Educational-use evidence plan](docs/EDUCATIONAL_USE_EVIDENCE_PLAN.md): what must be documented before an education-journal submission.
- [Competitor and novelty review](docs/COMPETITOR_AND_NOVELTY_REVIEW.md): a preliminary feature comparison and scholarly prior-art overview.
- [Publication readiness](docs/RESEARCH_AND_PUBLICATION_READINESS.md): current submission requirements and remaining work.
- [AI-use disclosure template](docs/AI_USE_DISCLOSURE_TEMPLATE.md): a transparency statement to adapt to the selected journal's rules and the complete project history.
- [Content license status](docs/CONTENT_LICENSE_STATUS.md): separate license decision still required for JOSE.

## Run locally

From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m logic_calculator.web
```

Open <http://127.0.0.1:8000> in a browser.

## Run tests

```bash
python -m unittest discover -s tests -v
node tests/test_circuit.cjs
```

Optional independent differential check (requires SymPy):

```bash
python -m pip install sympy
python research/validate_against_sympy.py
```

The Python tests cover operator semantics, precedence, associativity, parsing errors, input limits, AST-preserving sub-expression evaluation, result structure, and HTTP behavior. The JavaScript test extracts the actual circuit-rendering functions from `index.html` and compares the circuit output against an independent evaluator across 144 expression/input combinations. A repository consistency test ensures the root interface and packaged interface remain identical. The optional SymPy check compares the engine with SymPy over a separate set of expressions and assignments; SymPy is not a runtime dependency.

## API

`POST /api/evaluate`

Request:

```json
{"expression": "~(P ^ Q) v R"}
```

A successful response contains:

- `variables`: sorted variable names;
- `sub_expressions`: labels for unique intermediate AST nodes;
- `table_data`: one row per assignment, including variable values, sub-expression values, and the final result;
- `circuit_data`: the AST used by the browser's circuit renderer.

`GET /api/health` returns `{"status":"ok"}`.

## Deploy a hosted instance

GitHub stores the source code; it does not run this Python backend as a public web service. A WSGI host is required. With Gunicorn installed, the production entry point is:

```bash
gunicorn logic_calculator.web:application --bind 0.0.0.0:$PORT --workers 2
```

A `render.yaml` deployment configuration is included as one example. Review the host's current pricing, sleep behavior, and data-processing terms before deploying. Do not expose a debug server directly to the public internet.

## Scope and limitations

The circuit display is a pedagogical relay-style visualization of the Boolean function. It is not a transistor-level or standards-compliant schematic, and it should not be used to design physical hardware. The application currently enumerates all assignments, so the number of rows grows exponentially with the number of variables. The current limit of 12 variables is intentional.

## Development and research status

This repository is a clean, refactored release derived from the author's latest submitted application files. Earlier private snapshots are not modified or represented as a public Git history. Their folder numbers alone do not establish timestamps or independently verify authorship.

The current tests establish selected functional properties; they do not prove the absence of all defects. No controlled classroom study, independent user study, or external research adoption is claimed at this stage. See `docs/RESEARCH_AND_PUBLICATION_READINESS.md` before preparing a journal submission.

## License and attribution

The software source code and software tests are released under the MIT License. Copyright holder: Mahyar Forouzandeh (2026). See the scope notice at the top of `LICENSE`. The manuscript, instructor guide, and other educational text/graphics are not covered by the MIT grant and do not yet have a separate Creative Commons license. A separate content-license decision is required before a JOSE submission.

## Project supervision

Project supervisor: Hamid Panahipor. This is an acknowledgement of supervision, not a co-author listing. Confirm the supervisor's preferred English spelling and permission to be named before submission. If his contribution meets the journal's authorship criteria, the author list should be reviewed with him.

## Public repository

GitHub repository: https://github.com/mf4182547-sys/logic-calculator

The corresponding-author email is intentionally not included in this public repository. Provide it through the journal submission system or another private channel.

## Author and citation metadata

The publication name and school affiliation are recorded in `manuscript/paper.md`; software citation metadata is in `CITATION.cff`. The school affiliation is recorded as supplied by the author: Shahid Soltani 4 High School.

## AI-assisted development disclosure

AI tools were used during this preparation to assist with refactoring, test scaffolding, documentation, and manuscript drafting. The human author must review and validate the final code, test results, claims, references, and manuscript before release or submission. AI tools are not authors and are not accountable for the publication.
