# CompilerCraft — Tiny Language Interpreter

A dependency-free compiler frontend covering lexical analysis, recursive-descent parsing, abstract syntax trees, symbol lookup, and expression evaluation.

## Supported syntax

- `int` and `float` declarations
- Numeric literals and identifiers
- `+`, `-`, `*`, and `/` expressions
- Parentheses, expression statements, and `return`

```bash
python main.py "int a = 5 + 2; return a * 3;"
python -m unittest -v test_compiler.py
```

## Pipeline

```text
Source → Lexer tokens → Recursive-descent parser → AST → Interpreter result
```

| File | Purpose |
|---|---|
| `lexer.py` | Regex tokenizer and token positions |
| `parser.py` | Grammar rules and AST nodes |
| `interpreter.py` | Environment and expression evaluation |
| `main.py` | Command-line demonstration |

This is an educational interpreter, not a sandbox for untrusted programs.

## Author

**Lingareddy Dhanush**
