"""
MemoryBox - Syntax Parser
"""


from compiler.tokens import TokenType

from models.command import ParsedCommand


class ParserError(ValueError):
    pass


class Parser:

    def parse(self, tokens):

        if not tokens:

            raise ParserError(
                "Please enter a command."
            )


        if tokens[0].type != TokenType.WORD:

            raise ParserError(
                "The command name must not be quoted."
            )


        command_name = tokens[0].value.upper()


        arguments = tuple(
            token.value
            for token in tokens[1:]
        )


        return ParsedCommand(
            name=command_name,
            arguments=arguments
        )