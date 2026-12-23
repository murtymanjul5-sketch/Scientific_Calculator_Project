Scientific Calculator
A dark-themed desktop calculator written in Python using Tkinter. It goes beyond basic arithmetic and handles trigonometry, logarithms, square roots, powers and factorials. It shows an error message instead of crashing on bad input.

Features
Trig functions (sin, cos, tan) with a DEG / RAD toggle
log, ln, √, ^, !, π and e
Brackets, backspace and clear
Keyboard support: Enter calculates and Esc clears
Colour-coded keypad for digits, operators, functions and actions
Clean results, rounded to 12 decimal places so you see 0 instead of 1.2e-16
Friendly Error message for things like dividing by zero, √ of a negative number or a non-integer factorial
How it works
The maths functions are kept separate from the interface code. When you press =, the expression is cleaned up. Symbols such as ×, ÷ and π are converted to Python's equivalents, and 5! becomes factorial(5). It is then evaluated with eval(), restricted to a short list of approved functions with built-ins turned off.

Run it
python calculator.py

Requires Python 3.8+. Tkinter comes with most Python installs.

Known limitations
Factorial only works on plain numbers, so (2+3)! isn't supported yet.
There's no implicit multiplication, so 2π has to be typed as 2×π.
