import unittest

from compiler.lexer import (
    Lexer,
    LexerError
)

from compiler.tokens import TokenType


class LexerTests(unittest.TestCase):


    def test_quoted_text(self):

        tokens = Lexer().tokenize(
            'SAVE "My First Memory" "Some details"'
        )


        self.assertEqual(
            tokens[1].type,
            TokenType.STRING
        )


        self.assertEqual(
            tokens[1].value,
            "My First Memory"
        )


    def test_unclosed_quote(self):

        with self.assertRaises(LexerError):

            Lexer().tokenize(
                'SAVE "unfinished'
            )


    def test_empty_input(self):

        tokens = Lexer().tokenize("")


        self.assertEqual(
            len(tokens),
            0
        )


if __name__ == "__main__":

    unittest.main()