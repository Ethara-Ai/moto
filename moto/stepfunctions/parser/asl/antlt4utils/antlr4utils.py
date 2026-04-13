import ast
from typing import Optional

from antlr4 import ParserRuleContext
from antlr4.tree.Tree import ParseTree, TerminalNodeImpl


def is_production(
    pt: ParseTree, rule_index: Optional[int] = None
) -> Optional[ParserRuleContext]:
    pass


def is_terminal(
    pt: ParseTree, token_type: Optional[int] = None
) -> Optional[TerminalNodeImpl]:
    pass


def from_string_literal(parser_rule_context: ParserRuleContext) -> Optional[str]:
    pass
