# Competitor and novelty review

**Review date:** 9 December 2026  
**Scope:** Preliminary public-feature review and selected scholarly prior art. This is not a systematic review, an exhaustive market search, or an independent usability benchmark. Website feature descriptions are publisher/developer claims unless otherwise stated.

## Product-level comparison

| Tool | Main workflow | Truth table | Intermediate/sub-expression values | Circuit representation or simulation | Language / variable support | Important distinction |
|---|---|---:|---:|---:|---|---|
| **Logic Calculator (this project)** | Enter a propositional formula; inspect outputs | Yes | Yes; values are evaluated from AST nodes | Formula-derived relay-style view; illustrative, not physical hardware simulation | Persian and English UI; single-character Latin and Arabic-block variables; up to 12 variables | Language accessibility and a bundled formula → intermediate table → relay-style view workflow |
| **EntCS Truth Table Generator** | Enter a formula and inspect logical analysis | Yes | Yes; one column per sub-expression | A separate logic-gate simulator is linked elsewhere on the site; do not treat it as the same integrated view | Broad operator spellings; up to 8 variables | Richer logic-analysis features: tautology/satisfiability, equivalence, canonical and minimal DNF/CNF, and LaTeX export |
| **Stanford CS103 Truth Table Generator** | Enter a propositional formula in several common notations | Yes | Not established by the public description reviewed | Not established by the truth-table tool page reviewed | Several operator spellings and constants `T` / `F` | A course-linked reference tool for generating truth tables |
| **LogicGates.org** | Build or generate digital-logic diagrams and truth tables | Yes | Not established for the same propositional sub-expression workflow | Gate diagrams, interactive signal changes, and circuit construction from expressions/truth tables | Boolean/circuit expressions; up to 8 variables in the documented generator | Stronger digital-circuit workflow, including multi-output circuits; its circuit-expression tool does not handle implication as a propositional connective |
| **Logic Gate Simulator** | Enter a Boolean expression or build a CMOS circuit | Yes | Not established | Expression-to-CMOS diagram, circuit builder, quizzes, and learning guides | Public description specifies single-letter A–Z variables | More directly oriented to digital electronics and CMOS circuit topology |
| **Gately** | Drag and drop gates on a visual canvas | A truth-table example is shown; the main task is circuit construction | No formula-derived intermediate-column workflow established | Live gate simulation, local project storage, and export/share | Gate-based visual editor | Circuit-first editor, rather than a propositional-formula-first truth-table tool |

Sources: EntCS, https://entcs.org/tools/truth-table-generator (updated 5 November 2026; accessed 9 December 2026); Stanford CS103, https://web.stanford.edu/class/cs103/tools/truth-table-tool/index.html; LogicGates.org, https://logicgates.org/ and https://logicgates.org/logic-circuit-generator; Logic Gate Simulator, https://logicgatesimulator.com/; Gately, https://gately.dev/.

## What the comparison supports

1. **Truth-table generation is established functionality.** It is present in EntCS, Stanford CS103, and several other browser tools. It is not a novelty claim for this project.
2. **Intermediate columns are not new.** EntCS explicitly exposes a column for every sub-expression. The project should describe its own implementation accurately, not claim to invent this representation.
3. **Formula-to-circuit conversion is also established.** LogicGates.org and Logic Gate Simulator publish expression-to-diagram workflows; Gately provides interactive gate construction and simulation. The project must not claim to be the first application connecting formulas and circuits.
4. **The defensible product-level distinction is narrower.** The current release combines a Persian/English interface, single-character Persian-script variables, AST-derived intermediate truth values, and an automatically generated relay-style explanatory view in one formula-first workflow. The usefulness of that combination for Persian-speaking learners is a design rationale, not yet an empirically demonstrated learning benefit.
5. **The 12-variable limit is a practical implementation choice, not a novelty claim.** Exhaustive truth tables grow as `2^n`; a larger limit is not automatically a better educational experience.

The preliminary web search did not identify a directly comparable Persian-first tool, but this limited search cannot establish that none exists. Do not write “the first Persian logic calculator” without a reproducible, systematic search of relevant repositories, scholarly databases, and web tools.

## Scholarly prior art

Prior research confirms that digital resources for teaching propositional logic and Boolean algebra are an established area:

- **TrueBiters** is a digital educational game for practicing propositional-logic truth tables. The authors describe iterative development and evaluation, and discuss the importance of embedding such tools in a course rather than merely making them available. DOI: https://doi.org/10.1186/s40561-019-0105-2.
- **MiniBool** is web-based gamified software for learning Boolean-algebra simplification in a blended-learning setting. The study reports a formal comparison between an experimental group using MiniBool and a control group. DOI: https://doi.org/10.1002/cae.22335.
- **EvoLogic** is an intelligent tutoring system for teaching propositional-logic exercises using model tracing and automated solution generation. DOI: https://doi.org/10.1007/s40593-021-00287-7.

These systems have different pedagogical goals and should not be portrayed as direct feature-for-feature substitutes. They are relevant prior art showing that educational software in this domain already exists and that published claims of learning effectiveness are supported by evaluation designs, not by the existence of a tool alone.

## Recommended scholarly framing

Describe the contribution as **an open-source, bilingual educational tool with Persian-script variable support and a combined symbolic, tabular, and relay-style view**. Do not claim a new logic algorithm, superior accuracy, improved learning outcomes, or novelty over all existing tools. The software tests support implementation-level confidence; they do not prove educational effectiveness.

## Additional evidence required

- A reproducible hands-on comparison using the same formula set and a published feature checklist for the tools above.
- Independent installation and review by at least one instructor or learner in the intended language context.
- A documented, genuine teaching/learning use case, including what task was attempted and what feedback was actually received.
- If the paper claims learning gains or comparative usability, a properly designed study with predefined outcomes, suitable comparison, sample justification, and any required ethics approval.
- A systematic search strategy before making broad novelty claims. Record databases, exact queries, search date, inclusion criteria, and exclusions.

No product accuracy or usability ranking is made here. Public pages were reviewed for stated functionality only; they were not all tested hands-on under identical conditions.
