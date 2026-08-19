from dataclasses import dataclass, field
from lexer import Token, tokenize

@dataclass
class Node:
    kind: str
    value: object = None
    children: list = field(default_factory=list)

class Parser:
    def __init__(self, source): self.tokens = tokenize(source); self.i = 0
    def peek(self): return self.tokens[self.i]
    def take(self, kind=None):
        t = self.peek()
        if kind and t.kind != kind: raise SyntaxError(f"Expected {kind}, got {t.kind} at {t.position}")
        self.i += 1; return t
    def parse(self):
        statements = []
        while self.peek().kind != "EOF": statements.append(self.statement())
        return Node("Program", children=statements)
    def statement(self):
        if self.peek().kind in {"INT", "FLOAT"}:
            typ = self.take().value; name = self.take("ID").value; self.take("OP")
            value = self.expression(); self.take("OP")
            return Node("Declaration", name, [Node("Type", typ), value])
        if self.peek().kind == "RETURN":
            self.take(); value = self.expression(); self.take("OP"); return Node("Return", children=[value])
        value = self.expression(); self.take("OP"); return Node("ExpressionStatement", children=[value])
    def expression(self):
        left = self.term()
        while self.peek().value in {"+", "-"}:
            op = self.take().value; left = Node("Binary", op, [left, self.term()])
        return left
    def term(self):
        left = self.factor()
        while self.peek().value in {"*", "/"}:
            op = self.take().value; left = Node("Binary", op, [left, self.factor()])
        return left
    def factor(self):
        t = self.peek()
        if t.kind == "NUMBER": self.take(); return Node("Number", float(t.value) if "." in t.value else int(t.value))
        if t.kind == "ID": self.take(); return Node("Identifier", t.value)
        if t.value == "(": self.take(); value = self.expression(); self.take("OP"); return value
        raise SyntaxError(f"Expected expression at {t.position}")

def parse(source): return Parser(source).parse()
