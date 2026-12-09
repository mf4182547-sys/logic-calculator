"""Parser and evaluator for propositional-logic expressions.

Supported operators (from highest to lowest precedence):
    ~       negation (right-associative unary operator)
    |, #   NAND, NOR (same precedence; left-associative)
    ^       conjunction (AND)
    v       disjunction (OR)
    @       exclusive OR (XOR)
    >       implication (right-associative)
    <       biconditional (left-associative)

Variables are single Latin or Arabic-block alphabetic characters. The lowercase
letter ``v`` is reserved for disjunction. Parentheses can override precedence.
"""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Dict, Iterable, Iterator, List, Mapping, Optional, Sequence, Tuple

MAX_EXPRESSION_LENGTH = 200
MAX_VARIABLES = 12
_TOKEN_RE = re.compile(r"~|\^|v|>|<|@|\||#|\(|\)|[a-zA-Z\u0600-\u06FF]")
_BINARY_OPERATORS = {"^", "v", ">", "<", "@", "|", "#"}


@dataclass(frozen=True)
class LogicNode:
    """Immutable abstract-syntax-tree node."""

    value: str
    left: Optional["LogicNode"] = None
    right: Optional["LogicNode"] = None

    @property
    def is_variable(self) -> bool:
        return self.value not in _BINARY_OPERATORS and self.value != "~"

    def evaluate(self, context: Mapping[str, bool]) -> bool:
        """Evaluate this node for a complete variable assignment."""
        if self.value == "~":
            assert self.left is not None
            return not self.left.evaluate(context)
        if self.value == "^":
            assert self.left is not None and self.right is not None
            return self.left.evaluate(context) and self.right.evaluate(context)
        if self.value == "v":
            assert self.left is not None and self.right is not None
            return self.left.evaluate(context) or self.right.evaluate(context)
        if self.value == ">":
            assert self.left is not None and self.right is not None
            return (not self.left.evaluate(context)) or self.right.evaluate(context)
        if self.value == "<":
            assert self.left is not None and self.right is not None
            return self.left.evaluate(context) == self.right.evaluate(context)
        if self.value == "@":
            assert self.left is not None and self.right is not None
            return self.left.evaluate(context) != self.right.evaluate(context)
        if self.value == "|":
            assert self.left is not None and self.right is not None
            return not (self.left.evaluate(context) and self.right.evaluate(context))
        if self.value == "#":
            assert self.left is not None and self.right is not None
            return not (self.left.evaluate(context) or self.right.evaluate(context))
        try:
            return bool(context[self.value])
        except KeyError as exc:
            raise KeyError(f"Missing truth assignment for variable {self.value!r}") from exc

    def to_expression(self) -> str:
        """Return a fully parenthesized expression that preserves the AST."""
        if self.value == "~":
            assert self.left is not None
            child = self.left.to_expression()
            if self.left.is_variable or self.left.value == "~":
                return "~" + child
            return "~(" + child + ")"
        if self.value in _BINARY_OPERATORS:
            assert self.left is not None and self.right is not None
            return f"({self.left.to_expression()} {self.value} {self.right.to_expression()})"
        return self.value

    def to_dict(self) -> dict:
        if self.value == "~":
            assert self.left is not None
            return {"type": "not", "child": self.left.to_dict()}
        if self.value in _BINARY_OPERATORS:
            assert self.left is not None and self.right is not None
            return {
                "type": "binary", "op": self.value,
                "left": self.left.to_dict(), "right": self.right.to_dict(),
            }
        return {"type": "variable", "name": self.value}

    def walk_postorder(self) -> Iterator["LogicNode"]:
        if self.left is not None:
            yield from self.left.walk_postorder()
        if self.right is not None:
            yield from self.right.walk_postorder()
        if self.value == "~" or self.value in _BINARY_OPERATORS:
            yield self


class LogicParser:
    """Recursive-descent parser with explicit operator precedence."""

    def __init__(self, tokens: Sequence[str]):
        self.tokens = list(tokens)
        self.pos = 0

    def peek(self) -> Optional[str]:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self) -> Optional[str]:
        token = self.peek()
        if token is not None:
            self.pos += 1
        return token

    def parse(self) -> LogicNode:
        if not self.tokens:
            raise ValueError("The expression is empty.")
        node = self.parse_biconditional()
        if self.peek() is not None:
            raise ValueError(f"Unexpected token: {self.peek()!r}.")
        return node

    def parse_biconditional(self) -> LogicNode:
        node = self.parse_conditional()
        while self.peek() == "<":
            self.consume()
            right = self.parse_conditional()
            node = LogicNode("<", node, right)
        return node

    def parse_conditional(self) -> LogicNode:
        # Implication is conventionally right-associative: A > B > C means
        # A > (B > C), unless parentheses say otherwise.
        node = self.parse_xor()
        if self.peek() == ">":
            self.consume()
            return LogicNode(">", node, self.parse_conditional())
        return node

    def parse_xor(self) -> LogicNode:
        node = self.parse_or()
        while self.peek() == "@":
            self.consume()
            node = LogicNode("@", node, self.parse_or())
        return node

    def parse_or(self) -> LogicNode:
        node = self.parse_and()
        while self.peek() == "v":
            self.consume()
            node = LogicNode("v", node, self.parse_and())
        return node

    def parse_and(self) -> LogicNode:
        node = self.parse_nand_nor()
        while self.peek() == "^":
            self.consume()
            node = LogicNode("^", node, self.parse_nand_nor())
        return node

    def parse_nand_nor(self) -> LogicNode:
        node = self.parse_not()
        while self.peek() in ("|", "#"):
            op = self.consume()
            node = LogicNode(op, node, self.parse_not())  # type: ignore[arg-type]
        return node

    def parse_not(self) -> LogicNode:
        if self.peek() == "~":
            self.consume()
            return LogicNode("~", self.parse_not())
        return self.parse_atom()

    def parse_atom(self) -> LogicNode:
        token = self.consume()
        if token == "(":
            node = self.parse_biconditional()
            if self.peek() != ")":
                raise ValueError("A closing parenthesis is missing.")
            self.consume()
            return node
        if token and token.isalpha() and token != "v":
            return LogicNode(token)
        raise ValueError(f"Invalid token or operator placement: {token!r}.")


class LogicEngine:
    """Parse an expression and produce its truth table and sub-expression data."""

    def __init__(self, expression: str):
        if not isinstance(expression, str):
            raise ValueError("Expression must be a string.")
        expression = expression.strip()
        if not expression:
            raise ValueError("The expression is empty.")
        if len(expression) > MAX_EXPRESSION_LENGTH:
            raise ValueError(f"Expression exceeds {MAX_EXPRESSION_LENGTH} characters.")

        self.expression = re.sub(r"\s+", "", expression)
        tokens = _TOKEN_RE.findall(self.expression)
        if "".join(tokens) != self.expression:
            raise ValueError("The expression contains an unsupported character.")

        self.tokens = tokens
        self.ast = LogicParser(tokens).parse()
        self.variables = sorted({t for t in tokens if t.isalpha() and t != "v"})
        if not self.variables:
            raise ValueError("At least one propositional variable is required.")
        if len(self.variables) > MAX_VARIABLES:
            raise ValueError(f"At most {MAX_VARIABLES} distinct variables are supported.")

        # Keep AST nodes rather than reparsing display strings. This prevents
        # precedence/associativity changes from corrupting intermediate columns.
        seen = set()
        self.sub_expression_nodes: List[LogicNode] = []
        for node in self.ast.walk_postorder():
            label = node.to_expression()
            if label not in seen:
                seen.add(label)
                self.sub_expression_nodes.append(node)
        self.sub_expressions = [n.to_expression() for n in self.sub_expression_nodes]

    def generate_table(self) -> Tuple[List[str], List[dict]]:
        """Return assignments in descending binary order (all True first)."""
        n = len(self.variables)
        rows: List[dict] = []
        for number in range((1 << n) - 1, -1, -1):
            bits = format(number, f"0{n}b")
            context = {var: (bits[index] == "1") for index, var in enumerate(self.variables)}
            context["result"] = self.ast.evaluate(context)
            rows.append(context)
        return self.variables, rows

    def generate_result(self) -> dict:
        variables, table = self.generate_table()
        formatted_rows = []
        for context in table:
            formatted_rows.append({
                "context": context,
                "sub_results": [node.evaluate(context) for node in self.sub_expression_nodes],
            })
        return {
            "status": "success",
            "variables": variables,
            "sub_expressions": self.sub_expressions,
            "table_data": formatted_rows,
            "circuit_data": self.ast.to_dict(),
        }


def calculate(expression: str) -> dict:
    """Convenience API for evaluating one expression."""
    return LogicEngine(expression).generate_result()
