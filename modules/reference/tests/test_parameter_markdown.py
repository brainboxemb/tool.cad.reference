import unittest

from cad_reference.parameter_markdown import parameter_clauses, parameter_reference, schema_status


class ParameterMarkdownTests(unittest.TestCase):
    def test_nested_alternatives_and_quoted_semicolons(self):
        value = ('position: [x,y,z] | sketch + points: [ids]; '
                 'depth? (default; to face); type?: simple|drilled; '
                 'options?: {name: "a;b", nested: [1,2]}; '
                 'cb_diameter?, cb_depth?, name?')
        clauses = parameter_clauses(value)
        self.assertEqual(len(clauses), 5)
        self.assertEqual("".join(clauses), value)
        self.assertIn("sketch + points", clauses[0])
        self.assertIn("default; to face", clauses[1])
        self.assertIn('"a;b"', clauses[3])
        self.assertIn("cb_diameter?, cb_depth?, name?", clauses[4])

    def test_escaped_quotes_curly_quotes_and_apostrophes(self):
        value = 'name: "a\\";b"; note: “x;y”; thread?: (maker\\\'s drill); depth?'
        clauses = parameter_clauses(value)
        self.assertEqual(len(clauses), 4)
        self.assertEqual("".join(clauses), value)

    def test_unbalanced_notation_fails_closed(self):
        for value in ("a; b: [1,2; c", "a; b: [1,2)", 'a; name: "unclosed; b'):
            self.assertEqual(parameter_clauses(value), [value])

    def test_stray_closing_punctuation_in_native_prose(self):
        value = "class?: tolerance (standard); a thread takes none; needs thread); depth?: length"
        clauses = parameter_clauses(value)
        self.assertEqual(len(clauses), 2)
        self.assertEqual("".join(clauses), value)
        self.assertIn("needs thread)", clauses[0])

    def test_projection_is_not_a_schema(self):
        body = "\n".join(parameter_reference("position: [x,y,z] | sketch; depth?"))
        self.assertIn("not a JSON Schema", body)
        self.assertIn(r"\| sketch", body)
        self.assertIn("| 2 | depth? |", body)
        self.assertIn("No native parameter text available", "\n".join(parameter_reference(None)))

    def test_schema_status(self):
        self.assertEqual(schema_status(None, "input"), "Not captured")
        self.assertEqual(schema_status({}, "input"), "Field absent")
        self.assertEqual(schema_status({"input": None}, "input"), "Native null")
        for value in ({}, False, True):
            self.assertEqual(schema_status({"input": value}, "input"), "Available")
