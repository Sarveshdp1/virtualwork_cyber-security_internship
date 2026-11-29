# Password Strength Checker

A beginner-friendly Python project that checks a password against a few common security rules and gives suggestions for improvement.

## Features

- Checks whether the password has at least 8 characters.
- Checks for uppercase and lowercase letters.
- Checks for numbers and special characters.
- Classifies the result as Weak, Medium, or Strong.
- Gives suggestions for rules that are missing.
- Uses hidden password input so the password is not displayed while typing.

## Requirements

- Python 3
- No external libraries are required.

## How to run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the VS Code terminal (`Terminal` > `New Terminal`).
4. Run:

   ```bash
   python password_checker.py
   ```

   On some systems, use `python3 password_checker.py` instead.

5. Type your password and press Enter. The characters will not appear while typing because the program uses hidden input.

## How the rating works

The program checks five basic rules. Each rule that is met adds one point:

- 0–2 points: Weak
- 3–4 points: Medium
- 5 points: Strong

It also recommends using at least 12 characters. This is a simple learning project; it does not check password reuse, known breached passwords, or estimate real-world cracking time.

## Project purpose

This project demonstrates Python functions, conditional statements, loops, string methods, and basic input/output.
