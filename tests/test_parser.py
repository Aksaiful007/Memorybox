import unittest

from compiler.lexer import Lexer

from compiler.parser import Parser


class ParserTests(unittest.TestCase):


    def test_parse_save_command(self):

        tokens = Lexer().tokenize(

            'SAVE "Title" "Description" '
            '2026-01-01 EDUCATION HAPPY'

        )


        command = Parser().parse(
            tokens
        )


        self.assertEqual(
            command.name,
            "SAVE"
        )


        self.assertEqual(
            command.arguments[0],
            "Title"
        )


        self.assertEqual(
            len(command.arguments),
            5
        )


    def test_parse_view_command(self):

        tokens = Lexer().tokenize(
            "VIEW M001"
        )


        command = Parser().parse(
            tokens
        )


        self.assertEqual(
            command.name,
            "VIEW"
        )


if __name__ == "__main__":

    unittest.main()