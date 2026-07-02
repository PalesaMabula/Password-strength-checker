# Password Strength Checker

A command-line Python script that evaluates password strength based on length, character variety, and whether the password appears in a list of commonly used (and therefore easily guessed) passwords.

## How it works

1. **Common password check** — the password is compared against a wordlist (`10k-most-common(1).txt`). If it's found in that list, the script immediately flags it as weak and exits, regardless of length or complexity.
2. **Length scoring** — points are added as the password gets longer:
   | Length | Points |
   |---|---|
   | > 8 characters | +1 |
   | > 12 characters | +1 |
   | > 17 characters | +1 |
   | > 20 characters | +1 |
3. **Character variety scoring** — checks for uppercase letters, lowercase letters, digits, and punctuation/special characters. Points are added based on how many of the 4 types are present:
   | Types used | Points |
   |---|---|
   | ≥ 2 types | +1 |
   | ≥ 3 types | +1 |
   | 4 types | +1 |
4. **Final verdict** — the total score (max 7) maps to a strength rating:
   | Score | Rating |
   |---|---|
   | < 4 | 🔴 WEAK |
   | 4–6 | 🟠 MEDIUM |
   | 7 | 🟢 STRONG |

## Requirements

- Python 3
- A wordlist file named `10k-most-common(1).txt` in the same directory as the script, with one password per line.

 

## Usage

```bash
python password_checker.py
```

You'll be prompted to enter a password:

```
Enter password: ********
✔ Character types used: 3/4
🟠 Password strength: MEDIUM
```

If the password is found in the common password list:

```
Enter password: password123
❌ Password found in common password list
```

## File structure

```
password-strength-checker/
├── password_checker.py       # Main script
├── 10k-most-common(1).txt    # Wordlist of common passwords (required, not included)
└── README.md                 # This file
```

