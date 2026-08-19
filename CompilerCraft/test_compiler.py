import unittest
from lexer import tokenize
from parser import parse
from interpreter import evaluate
class CompilerTests(unittest.TestCase):
    def test_pipeline(self):
        self.assertEqual(tokenize("int a = 5;")[-1].kind, "EOF")
        self.assertEqual(evaluate("int a = 5 + 2; return a * 3;"), 21)
        self.assertEqual(parse("return 4;").kind, "Program")
if __name__ == "__main__": unittest.main()
