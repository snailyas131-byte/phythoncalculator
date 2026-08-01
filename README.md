# Python Calculator

A polished desktop calculator built with Python and Tkinter. It offers a clean graphical interface, safe expression evaluation, and support for common mathematical operations.

![Calculator Preview](images/calculator-preview.svg)

## Why this project

This project is a practical example of a desktop GUI application that combines Python, Tkinter, and safe expression parsing. It is simple to run, easy to understand, and suitable for learning or showcasing basic software development skills.

## Features

- Basic arithmetic: addition, subtraction, multiplication, division, modulus, and exponentiation
- Parentheses support for grouped calculations
- Clear and backspace controls for editing expressions
- Safe evaluation of input using Python's AST parser
- Built-in support for constants and functions such as:
  - pi, e, tau
  - sqrt, sin, cos, tan
  - log, log10
  - factorial

## Project Structure

```text
phythoncalcuator/
├── calculator.py        # Main application logic and GUI
├── README.md            # Project documentation
├── requirements.txt     # Dependency notes
├── LICENSE              # MIT license
├── CONTRIBUTING.md      # Contribution guide
├── .github/
│   └── workflows/
│       └── python-app.yml
├── images/
│   └── calculator-preview.svg
└── tests/
    └── test_calculator.py
```

## How It Works

The calculator uses Tkinter for its graphical interface. When the user enters an expression, it is parsed safely and evaluated using a restricted evaluator that only allows supported operations, constants, and functions.

## Supported Functions

- Arithmetic: `+`, `-`, `*`, `/`, `%`, `^`
- Grouping: `(` and `)`
- Math functions: `sqrt()`, `sin()`, `cos()`, `tan()`, `log()`, `log10()`, `factorial()`
- Constants: `pi`, `e`, `tau`

## Requirements

- Python 3.8 or newer
- Tkinter (included with most Python installations)

## Run the app

```bash
python calculator.py
```

## Example Inputs

- `2 + 3 * 4`
- `(10 + 5) * 2`
- `sqrt(16)`
- `sin(pi/2)`

## Testing

Run the test suite with:

```bash
python -m unittest discover -s tests -v
```

## License

This project is licensed under the MIT License.
