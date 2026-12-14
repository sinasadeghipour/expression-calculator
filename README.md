# Python Expression Calculator

A command-line mathematical expression evaluator built in Python for a university **Data Structures** course. The program evaluates arithmetic expressions with proper operator precedence, supports single-letter variable assignments, and detects circular dependencies between variables using Depth-First Search (DFS).

## Features

- **Arithmetic Operations:** Supports `+`, `-`, `*`, `/`, exponentiation (`^`), factorial (`!`), and nested parentheses `()`.
- **Numeric Support:** Handles negative values, floating-point numbers, and built-in constants (`PI` and `EN`).
- **Variable Assignments:** Allows defining single-letter variables and referencing them inside subsequent expressions.
- **Validation & Error Handling:**
  - `Invalid Input` — detects unsupported characters.
  - `Invalid Format` — validates balanced parentheses and variable naming rules.
  - `Arithmetic Error` — catches division by zero, invalid factorials, and invalid negative fractional powers.
  - `Inconsistency` — flags conflicting numeric redefinitions of an existing variable.
  - `Circular Dependency` — uses DFS cycle detection to catch cyclic variable references (e.g., `a = b`, `b = a`).
  - `Not Defined Variable` — checks for references to unassigned variables.

## Project Structure & Design

The implementation is structured around modular classes rather than a single monolithic script:

- **Core Data Structures:** Custom `Stack` and `Queue` implementations, along with stack-based parenthesis validation and operator-precedence evaluation.
- **Parsing & Evaluation:** `NumberParser`, `ConstantReplacer`, `OperatorPrecedence`, `OperatorApplicator`, `ExpressionCalculator`, and `ExpressionEvaluator`.
- **Validation & Graph Analysis:** `ParenthesisValidator`, `InputValidator`, `DependencyChecker` (DFS cycle detection), and `MainProcessor`.
- **Documentation:** Includes a **UML class diagram** and **Big-O time complexity analysis** in the repository.

## Usage

Make sure Python 3 is installed (no external libraries required), then run:

```bash
python proj01.py

Enter the number of lines N, followed by N expressions or variable assignments.
Example

Input:
Plaintext

3
2 + 3 * (4 - 1)
a = 5
b = a * 2 + 3!

Output:
Plaintext

11
A=5
B=16
