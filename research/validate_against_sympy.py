"""Optional differential validation against SymPy's Boolean logic implementation.

Run from the repository root with:
    python -m pip install sympy
    python research/validate_against_sympy.py

SymPy is used only for this validation script and is not a runtime dependency.
"""

from itertools import product
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from logic_calculator.core import LogicEngine

try:
    from sympy import And, Equivalent, Implies, Not, Or, Symbol, Xor
except ImportError as exc:
    raise SystemExit("Install SymPy to run this optional check: python -m pip install sympy") from exc


def as_sympy(node, symbols):
    if node.value == "~":
        return Not(as_sympy(node.left, symbols))
    if node.value == "^":
        return And(as_sympy(node.left, symbols), as_sympy(node.right, symbols))
    if node.value == "v":
        return Or(as_sympy(node.left, symbols), as_sympy(node.right, symbols))
    if node.value == ">":
        return Implies(as_sympy(node.left, symbols), as_sympy(node.right, symbols))
    if node.value == "<":
        return Equivalent(as_sympy(node.left, symbols), as_sympy(node.right, symbols))
    if node.value == "@":
        return Xor(as_sympy(node.left, symbols), as_sympy(node.right, symbols))
    if node.value == "|":
        return Not(And(as_sympy(node.left, symbols), as_sympy(node.right, symbols)))
    if node.value == "#":
        return Not(Or(as_sympy(node.left, symbols), as_sympy(node.right, symbols)))
    return symbols[node.value]


expressions = [
    "P ^ Q", "P v Q", "P > Q", "P < Q", "P @ Q", "P | Q", "P # Q",
    "~P", "~~P", "~(P ^ Q)", "~(P v Q)", "~(P > Q)", "~(P < Q)",
    "~(P @ Q)", "~(P | Q)", "~(P # Q)",
    "P > Q > R", "(P > Q) > R", "P | (Q | R)", "(P | Q) | R",
    "P # (Q # R)", "(P # Q) # R", "(P ^ Q) v (~R @ P)",
    "~((P v Q) ^ (R > P))", "(P < Q) @ (Q # R)",
]

checked = 0
for source in expressions:
    engine = LogicEngine(source)
    symbols = {name: Symbol(name) for name in engine.variables}
    sympy_expression = as_sympy(engine.ast, symbols)
    _, rows = engine.generate_table()
    for row in rows:
        assignment = {symbols[name]: bool(row[name]) for name in engine.variables}
        expected = bool(sympy_expression.subs(assignment))
        actual = bool(row["result"])
        if actual != expected:
            raise AssertionError(
                f"Mismatch for {source!r} with {assignment}: engine={actual}, SymPy={expected}"
            )
        checked += 1

print(f"SymPy differential validation: {checked} truth assignments across {len(expressions)} expressions passed.")
