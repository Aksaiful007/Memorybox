import unittest

from compiler.lexer import Lexer

from compiler.parser import Parser

from compiler.semantic import (
    SemanticAnalyzer,
    SemanticError
)


class SemanticTests(unittest.TestCase):


    def setUp(self):

        self.lexer = Lexer()

        self.parser = Parser()

        self.analyzer = SemanticAnalyzer()


    def test_valid_save_command(self):

        tokens = self.lexer.tokenize(

            'SAVE "Title" "Description" '
            '2026-01-01 EDUCATION HAPPY'

        )


        command = self.parser.parse(
            tokens
        )


        result = self.analyzer.validate(
            command
        )


        self.assertEqual(
            result.name,
            "SAVE"
        )


    def test_invalid_category(self):

        tokens = self.lexer.tokenize(

            'SAVE "Title" "Description" '
            '2026-01-01 INVALID HAPPY'

        )


        command = self.parser.parse(
            tokens
        )


        with self.assertRaises(SemanticError):

            self.analyzer.validate(
                command
            )


    def test_invalid_date(self):

        tokens = self.lexer.tokenize(

            'SAVE "Title" "Description" '
            '2026-99-99 EDUCATION HAPPY'

        )


        command = self.parser.parse(
            tokens
        )


        with self.assertRaises(SemanticError):

            self.analyzer.validate(
                command
            )


    def test_invalid_memory_id(self):

        tokens = self.lexer.tokenize(
            "VIEW INVALID"
        )


        command = self.parser.parse(
            tokens
        )


        with self.assertRaises(SemanticError):

            self.analyzer.validate(
                command
            )


if __name__ == "__main__":

    unittest.main()