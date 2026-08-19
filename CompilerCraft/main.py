import argparse
from lexer import tokenize
from parser import parse
from interpreter import evaluate

def main():
    p=argparse.ArgumentParser(description="CompilerCraft lexer, parser and interpreter");p.add_argument("source",nargs="?",default="int a = 5 + 2; return a * 3;");a=p.parse_args()
    print("TOKENS:", tokenize(a.source)); print("AST:", parse(a.source)); print("RESULT:", evaluate(a.source))
if __name__ == "__main__": main()
