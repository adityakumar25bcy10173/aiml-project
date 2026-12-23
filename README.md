# Password Strength Checker

A small Python command-line project that gives feedback on password composition. It checks length and character variety, then reports a simple Weak/Medium/Strong category.

## Features
- Hidden password entry with Python's `getpass` module.
- Five transparent composition checks.
- Actionable feedback for unmet checks.
- Reusable `assess_password()` function for testing or importing.
- Unit tests using Python's built-in `unittest` framework.
- No third-party dependencies.

## Requirements
- Python 3.9+

## Run

```bash
git clone https://github.com/adityakumar25bcy10173/aiml-project.git
cd aiml-project
python pswdchecker.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Scoring Rules

| Check | Requirement |
|---|---|
| Length | At least 12 characters |
| Lowercase | At least one lowercase letter |
| Uppercase | At least one uppercase letter |
| Number | At least one digit |
| Special character | At least one supported special character |

- **Weak:** 0–2 checks passed
- **Medium:** 3–4 checks passed
- **Strong:** all 5 checks passed

## Security & Limitations

This is an educational composition checklist, not a complete password-security assessment. It does not check breached-password databases, common-password lists, keyboard patterns, or actual guessing resistance. A "Strong" result is not a guarantee that a password is secure. Use a reputable password manager and unique passwords for every account.

The program does not save or print the password. It is intended to run in a local terminal; some IDE consoles may not support hidden input.

## Author

Aditya Kumar · [GitHub](https://github.com/adityakumar25bcy10173)
