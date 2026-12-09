import itertools
import unittest

from logic_calculator.core import LogicEngine, LogicNode, calculate


class LogicEvaluationTests(unittest.TestCase):
    def evaluate(self, expression, **values):
        return LogicEngine(expression).ast.evaluate(values)

    def test_all_binary_operators(self):
        cases = {
            '^': [False, False, False, True],
            'v': [False, True, True, True],
            '>': [True, True, False, True],
            '<': [True, False, False, True],
            '@': [False, True, True, False],
            '|': [True, True, True, False],
            '#': [True, False, False, False],
        }
        assignments = [(False, False), (False, True), (True, False), (True, True)]
        for operator, expected in cases.items():
            with self.subTest(operator=operator):
                actual = [self.evaluate(f'P {operator} Q', P=p, Q=q) for p, q in assignments]
                self.assertEqual(actual, expected)

    def test_negation_and_double_negation(self):
        self.assertTrue(self.evaluate('~P', P=False))
        self.assertFalse(self.evaluate('~P', P=True))
        self.assertTrue(self.evaluate('~~P', P=True))

    def test_precedence_and_parentheses(self):
        # AND binds more tightly than OR.
        self.assertTrue(self.evaluate('P v Q ^ R', P=True, Q=False, R=False))
        self.assertFalse(self.evaluate('P v Q ^ R', P=False, Q=True, R=False))
        self.assertFalse(self.evaluate('P ^ (Q v R)', P=False, Q=True, R=True))

    def test_implication_is_right_associative(self):
        # P -> (Q -> R) differs from (P -> Q) -> R at P=Q=False,R=False.
        self.assertTrue(self.evaluate('P > Q > R', P=False, Q=False, R=False))
        self.assertFalse(self.evaluate('(P > Q) > R', P=False, Q=False, R=False))

    def test_biconditional(self):
        self.assertTrue(self.evaluate('P < Q', P=True, Q=True))
        self.assertTrue(self.evaluate('P < Q', P=False, Q=False))
        self.assertFalse(self.evaluate('P < Q', P=True, Q=False))

    def test_persian_variables(self):
        self.assertTrue(self.evaluate('ا ^ ب', **{'ا': True, 'ب': True}))
        self.assertEqual(LogicEngine('ا ^ ب').variables, ['ا', 'ب'])

    def test_variable_v_is_reserved(self):
        with self.assertRaises(ValueError):
            LogicEngine('v ^ P')

    def test_whitespace_is_ignored(self):
        a = LogicEngine('P^(Q v R)')
        b = LogicEngine(' P ^ ( Q   v R ) ')
        self.assertEqual(a.generate_table(), b.generate_table())

    def test_invalid_characters_are_rejected(self):
        for expression in ('P$^Q', 'P1^Q', 'P & Q', 'P -> Q'):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    LogicEngine(expression)

    def test_malformed_expressions_are_rejected(self):
        for expression in ('', '   ', '(P v Q', 'P v Q)', 'P ^', '^ P', '()', '~~'):
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    LogicEngine(expression)

    def test_input_limits(self):
        with self.assertRaises(ValueError):
            LogicEngine('P' * 201)
        thirteen = ' ^ '.join('ABCDEFGHIJKLM')
        with self.assertRaises(ValueError):
            LogicEngine(thirteen)

    def test_twelve_variables_generate_4096_rows(self):
        expression = ' ^ '.join('ABCDEFGHIJKL')
        variables, rows = LogicEngine(expression).generate_table()
        self.assertEqual(len(variables), 12)
        self.assertEqual(len(rows), 4096)


class SubexpressionTests(unittest.TestCase):
    def test_fully_parenthesized_text_preserves_nested_implication(self):
        engine = LogicEngine('P > (Q > R)')
        reconstructed = LogicEngine(engine.ast.to_expression())
        for p, q, r in itertools.product((False, True), repeat=3):
            context = {'P': p, 'Q': q, 'R': r}
            self.assertEqual(engine.ast.evaluate(context), reconstructed.ast.evaluate(context))

    def test_subexpressions_are_evaluated_from_the_ast(self):
        engine = LogicEngine('P > (Q > R)')
        result = engine.generate_result()
        self.assertIn('(Q > R)', result['sub_expressions'])
        for row in result['table_data']:
            context = row['context']
            expected = [node.evaluate(context) for node in engine.sub_expression_nodes]
            self.assertEqual(row['sub_results'], expected)

    def test_non_associative_nested_nand_is_preserved(self):
        engine = LogicEngine('P | (Q | R)')
        reparsed = LogicEngine(engine.ast.to_expression())
        for p, q, r in itertools.product((False, True), repeat=3):
            context = {'P': p, 'Q': q, 'R': r}
            self.assertEqual(engine.ast.evaluate(context), reparsed.ast.evaluate(context))

    def test_subexpression_labels_are_unique(self):
        engine = LogicEngine('(P ^ Q) v (P ^ Q)')
        self.assertEqual(len(engine.sub_expressions), len(set(engine.sub_expressions)))


class ResultSchemaTests(unittest.TestCase):
    def test_result_schema(self):
        result = calculate('P ^ Q')
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['variables'], ['P', 'Q'])
        self.assertEqual(len(result['table_data']), 4)
        self.assertEqual(result['table_data'][0]['context']['result'], True)
        self.assertEqual(result['circuit_data']['type'], 'binary')

    def test_single_variable_truth_table(self):
        rows = calculate('P')['table_data']
        self.assertEqual([x['context']['P'] for x in rows], [True, False])


if __name__ == '__main__':
    unittest.main()
