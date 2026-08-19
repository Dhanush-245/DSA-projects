from dataclasses import dataclass
import re

TOKEN_RE = re.compile(r"(?P<SPACE>\s+)|(?P<NUMBER>\d+(?:\.\d+)?)|(?P<ID>[A-Za-z_]\w*)|(?P<OP>[+\-*/=;(){}])")
KEYWORDS = {"int", "float", "if", "else", "while", "return"}

@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    position: int

def tokenize(source: str):
    tokens = []
    pos = 0
    while pos < len(source):
        match = TOKEN_RE.match(source, pos)
        if not match:
            raise SyntaxError(f"Unexpected character {source[pos]!r} at {pos}")
        kind, value = match.lastgroup, match.group()
        if kind != "SPACE":
            if kind == "ID" and value in KEYWORDS: kind = value.upper()
            tokens.append(Token(kind, value, pos))
        pos = match.end()
    tokens.append(Token("EOF", "", pos))
    return tokens
