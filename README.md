
# Mini-Lang Compiler

A complete compiler for the Mini-Lang programming language, built for the Theory of Computation course.

## Quick Start

bash
# Compile a program
python scripts/compile.py tests/basic1.src output.tac

# Run the compiled code
python scripts/run.py output.tac


## What's Included

- **Lexer**: Tokenizes source code
- **Parser**: Builds Abstract Syntax Tree (AST)
- **Semantic Analyzer**: Type checking and validation
- **Code Generator**: Produces Three-Address Code (TAC)
- **TAC Runner**: Executes the generated code

## Language Features

- Variables: `int x; bool flag;`
- Arithmetic: `+ - * /`
- Comparisons: `< <= > >= == !=`
- Logic: `&& || !`
- Control: `if/else`, `while`
- I/O: `print(expr);`

## Project Structure


mini-compiler/
├── src/           # Compiler source code
├── tests/         # Test programs
├── scripts/       # Build and run scripts
└── docs/          # Documentation


## Running Tests

bash
python scripts/run_tests.py

## Requirements

- Python 3.9+
- No external dependencies

## License

Academic Project - UDLAP 2025