# Instructor guide: From propositional formulas to truth tables and relay-style views

**Suggested duration:** 40–50 minutes  
**Audience:** Introductory students learning propositional logic or Boolean algebra  
**Materials:** Logic Calculator, this guide, and paper for checking selected rows

## Learning objectives

By the end of the activity, learners should be able to:

1. identify propositional variables and the connectives in a compound expression;
2. use parentheses and the documented precedence rules to interpret an expression;
3. inspect a truth table and explain the role of intermediate sub-expression columns;
4. compare two logically equivalent expressions by checking corresponding rows; and
5. explain what the relay-style view represents and what it does not represent.

## Before the session

- Install and run the application using the repository README.
- Ask learners to recall that a proposition has one of two truth values: true or false.
- Explain that `v` is reserved for logical OR and cannot be used as a variable name.
- Keep examples to two or three variables at first. Exhaustive truth tables contain `2^n` rows.
- Tell learners that the circuit view is a teaching representation, not an electrical engineering simulator or a physical wiring plan.

## Activity 1 — A single connective (8 minutes)

Enter:

```text
P ^ Q
```

Ask learners to predict the output when both propositions are true, when exactly one is true, and when both are false. Generate the table and compare each prediction with the result.

**Check:** conjunction is true only when both inputs are true.

## Activity 2 — Parentheses and intermediate columns (12 minutes)

Enter:

```text
P ^ (Q v R)
```

Ask learners to identify the sub-expression inside the parentheses before looking at the table. They should explain why the value of `Q v R` must be determined before the conjunction with `P`.

Then compare with:

```text
(P ^ Q) v R
```

The two expressions are not generally equivalent. Ask learners to find at least one row where their final outputs differ and to explain the role of the grouping.

**Teaching point:** intermediate columns make the evaluation path visible. They do not replace the need to read the syntax correctly.

## Activity 3 — Negation and an equivalence check (10 minutes)

Compare:

```text
~(P ^ Q)
```

and

```text
~P v ~Q
```

Generate each table separately. Match rows by the assignments to `P` and `Q`, then compare the final output. Learners should identify that the outputs agree in every row, illustrating De Morgan's law.

**Check:** the output sequence for rows `P,Q = 1,1; 1,0; 0,1; 0,0` is `0,1,1,1` for both formulas.

## Activity 4 — Read the relay-style representation (5–8 minutes)

Generate a view for `P ^ (Q v R)`. Ask learners to relate the series/parallel structure to the AND/OR grouping in the expression. Emphasize that the drawing is a pedagogical analogy. It does not model voltage, current, component tolerances, physical relay timing, or hardware constraints.

## Independent practice (5–10 minutes)

Learners solve these without the tool first, then use the application to check their work:

1. `~(P v Q)`
2. `(P v Q) ^ R`
3. `P > (Q v R)`
4. `P < Q`

Ask each learner to explain one intermediate column rather than only reporting the final answer.

## Answer-checking notes

- `~(P v Q)` is true only when both `P` and `Q` are false.
- `(P v Q) ^ R` is true exactly when `R` is true and at least one of `P` or `Q` is true.
- `P > (Q v R)` is false only when `P` is true and both `Q` and `R` are false.
- `P < Q` (biconditional) is true when `P` and `Q` have the same truth value.

## Limitations to explain

The application evaluates propositional formulas; it is not a theorem prover, SAT solver, predicate-logic system, or physical circuit simulator. Variables are single characters, and the truth table is exhaustive. For larger formulas, the number of rows grows exponentially. The parser's exact operator symbols and precedence are listed in the README; encourage parentheses whenever a formula mixes operators.

## Reporting real use

This guide is a proposed reusable lesson, not evidence that a class has already used it. Before a journal submission, record the actual date, setting, number and role of participants if appropriate, which activities were completed, observed difficulties, and feedback actually received. Do not write that learning improved unless it was measured with a suitable design. Confirm any applicable institutional ethics or consent requirements before collecting data intended for publication.
