"""Simple rule-based password-strength feedback for local learning use."""
from getpass import getpass
from typing import NamedTuple


SPECIAL_CHARACTERS = set("~!@#$%^&*()_-+={}[]|\\;'<>,.?/")


class PasswordAssessment(NamedTuple):
    score: int
    strength: str
    feedback: list[str]


def assess_password(password: str) -> PasswordAssessment:
    """Assess basic password composition rules.

    This is a teaching aid, not a password-cracking or entropy estimator.
    """
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    checks = [
        (len(password) >= 12, "Use at least 12 characters."),
        (any(char.islower() for char in password), "Add a lowercase letter."),
        (any(char.isupper() for char in password), "Add an uppercase letter."),
        (any(char.isdigit() for char in password), "Add a number."),
        (any(char in SPECIAL_CHARACTERS for char in password), "Add a special character."),
    ]
    score = sum(passed for passed, _ in checks)
    feedback = [message for passed, message in checks if not passed]

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return PasswordAssessment(score, strength, feedback)


def main() -> None:
    password = getpass("Enter a password (input hidden): ")
    result = assess_password(password)

    for item in result.feedback:
        print(f"- {item}")
    print(f"Password strength: {result.strength} ({result.score}/5 checks passed)")
    print("Note: This simple checklist does not detect breached or commonly used passwords.")


if __name__ == "__main__":
    main()
