"""
MemoryBox - Lexical Analyzer

Converts raw command text into tokens.
"""


from compiler.tokens import Token, TokenType


class LexerError(ValueError):
    pass


class Lexer:

    def tokenize(self, source: str) -> list[Token]:

        tokens = []

        i = 0

        while i < len(source):

            # Ignore whitespace

            if source[i].isspace():

                i += 1

                continue


            start = i


            # Process quoted strings

            if source[i] == '"':

                i += 1

                characters = []

                while i < len(source) and source[i] != '"':

                    if source[i] == "\\":

                        i += 1

                        if i >= len(source):

                            raise LexerError(
                                "Unfinished escape sequence."
                            )

                        escaped = source[i]

                        if escaped not in ('"', "\\"):

                            characters.append("\\")

                        characters.append(escaped)

                        i += 1

                    else:

                        characters.append(source[i])

                        i += 1


                if i >= len(source):

                    raise LexerError(
                        "Unclosed quotation mark."
                    )


                i += 1

                value = "".join(characters)


                if not value.strip():

                    raise LexerError(
                        "Empty quoted text is not allowed."
                    )


                tokens.append(
                    Token(
                        TokenType.STRING,
                        value,
                        start
                    )
                )


            # Process ordinary words

            else:

                while (
                    i < len(source)
                    and not source[i].isspace()
                ):

                    if source[i] == '"':

                        raise LexerError(
                            "Quotation marks must begin a token."
                        )

                    i += 1


                value = source[start:i]


                tokens.append(
                    Token(
                        TokenType.WORD,
                        value,
                        start
                    )
                )


        return tokens