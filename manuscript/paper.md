---
title: "Logic Calculator: A Bilingual Web Tool for Teaching Propositional Logic"
authors:
  - name: "Mahyar Forouzandeh"
    affiliation: 1
affiliations:
  - name: "Shahid Soltani 4 High School"
    index: 1
date: 9 December 2026
bibliography: paper.bib
---

# Summary

Logic Calculator is a bilingual web application for exploring propositional logic through symbolic formulas, truth tables with intermediate sub-expression columns, and an automatically generated relay-style visualization. Its interface supports Persian and English, and its parser accepts single-character variables from Latin and Arabic Unicode blocks. Supported connectives include negation, conjunction, disjunction, implication, biconditional, exclusive OR, NAND, and NOR.

The application is intended for introductory learning. It makes the evaluation of a compound formula visible in more than one representation; the relay-style drawing is an explanatory analogy, not a physical circuit design or simulation.

# Statement of Need

Propositional logic is commonly introduced through symbolic expressions and truth tables. Beginners can find it difficult to trace nested expressions and understand the effects of precedence and parentheses. Existing resources already provide important overlapping functionality. EntCS offers truth tables, intermediate columns, equivalence checking, normal forms, and LaTeX output; Stanford CS103 provides a browser-based truth-table generator [@entcs; @stanford]. Digital-logic sites such as LogicGates.org and Logic Gate Simulator provide circuit-oriented workflows [@logicgates; @logicgatesimulator]. The present project therefore does not claim to invent truth-table generation, intermediate columns, or formula-to-circuit conversion.

Its intended contribution is a language-focused combination: Persian and English interface text, Persian-script variable entry, intermediate values calculated from the abstract syntax tree (AST), and a formula-derived relay-style view in one formula-first workflow. This may be useful where students discuss logic in Persian while encountering many computing resources in English. Whether the combination improves accessibility, usability, or learning remains to be evaluated; no learning gain is claimed.

Related educational systems include TrueBiters, a game for practicing propositional-logic truth tables; MiniBool, which supports gamified Boolean-algebra simplification; and EvoLogic, an intelligent tutoring system for propositional-logic exercises [@truebiters; @minibool; @evologic]. These works establish relevant prior art but focus on different instructional tasks. Logic Calculator is a formula-entry and representation tool, not a game or an intelligent tutor.

# Software Description and Project Story

The Python core parses formulas into an AST and evaluates each expression over all assignments of its variables. Intermediate columns are computed from the original AST nodes, preserving nested grouping. The browser interface presents the formula, truth table, and relay-style view. The software is not a theorem prover, SAT solver, predicate-logic system, or hardware-design tool.

The project began as a local calculator and evolved through successive development snapshots as the author encountered parser and interface limitations. The later decision to make it browser-based was intended to simplify access and distribution. The original snapshots are preserved separately and are not represented as a public version-control history. The current release is a separate refactored codebase with automated regression tests and an optional comparison against SymPy.

# Experience of Use

**Required before submission:** Replace this note with a factual account of recent use in an actual teaching or learning situation. State when and where the software was used, who used it, which task was completed, and what feedback or observations were actually recorded. The instructor guide is a proposed activity, not evidence that the activity has occurred. Do not claim improved learning unless it was measured appropriately.

# Author Contributions and AI-Assisted Development

Mahyar Forouzandeh conceived the project, defined its intended educational workflow and requirements, and directed its development from a local calculator toward a browser-based tool. AI tools assisted with code generation during earlier development and with refactoring, tests, documentation, literature searches, and manuscript drafting for this release. The author must review the complete code and manuscript, verify sources and claims, and take responsibility for the final submitted version. The exact AI tools and model versions used during the earliest implementation stages should be added to the repository disclosure if known.

# Availability

The software source code and software tests are prepared under the MIT License, with Mahyar Forouzandeh as the named copyright holder. The manuscript, instructor guide, and other educational text/graphics do not yet have a separate Creative Commons license. JOSE requires text and graphical material to be openly licensed, ideally under CC BY; that separate content-license decision must be completed before submission. The public repository URL, tagged release, and software archive DOI will be added after repository publication and archival. The application currently limits formulas to 12 distinct variables (up to 4,096 truth-table rows).

# Acknowledgements

The author thanks Hamid Panahipor for project supervision.

# References
