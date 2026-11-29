import getpass
import string


def check_password(password):
    """Check common password rules and return a strength rating and feedback."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "At least one uppercase letter": any(char.isupper() for char in password),
        "At least one lowercase letter": any(char.islower() for char in password),
        "At least one number": any(char.isdigit() for char in password),
        "At least one special character": any(char in string.punctuation for char in password),
    }

    score = sum(checks.values())

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = [rule for rule, passed in checks.items() if not passed]

    # A longer password is generally harder to guess, so encourage 12+ characters.
    if len(password) < 12:
        suggestions.append("Use 12 or more characters for better protection")

    return strength, checks, suggestions


def main():
    print("=" * 42)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 42)
    print("Enter a password to check its strength.")
    print("Your password will not be saved by this program.\n")

    password = getpass.getpass("Enter password: ")

    if not password:
        print("\nYou did not enter a password. Please try again.")
        return

    strength, checks, suggestions = check_password(password)

    print("\nPassword Check Results")
    print("-" * 42)
    for rule, passed in checks.items():
        status = "Passed" if passed else "Not met"
        print(f"{rule:<35} : {status}")

    print("\nPassword strength:", strength)

    if suggestions:
        print("\nSuggestions to improve your password:")
        for suggestion in suggestions:
            print("-", suggestion)
    else:
        print("Your password meets all the basic checks.")

    print("\nNote: This is a basic educational checker, not a guarantee that a password is secure.")


if __name__ == "__main__":
    main()
