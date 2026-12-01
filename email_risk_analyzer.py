import re

def analyze_email(email_text):
    text = email_text.lower()
    warnings = []
    score = 0

    # Look for language that pressures the reader to act quickly.
    urgent_phrases = [
        "urgent", "immediately", "act now", "within 24 hours",
        "account will be blocked", "final warning", "limited time"
    ]

    for phrase in urgent_phrases:
        if phrase in text:
            warnings.append(f"Urgent or pressure-based language: '{phrase}'")
            score += 2

    # Find web links and flag them for the user to verify.
    links = re.findall(r"https?://\S+|www\.\S+", email_text, flags=re.IGNORECASE)
    if links:
        warnings.append("Email contains link(s). Check the sender and destination before opening.")
        score += 2

    # Look for requests for sensitive information.
    sensitive_phrases = [
        "password", "otp", "one-time password", "bank details",
        "credit card", "debit card", "cvv", "pin", "social security"
    ]

    for phrase in sensitive_phrases:
        if phrase in text:
            warnings.append(f"Possible request for sensitive information: '{phrase}'")
            score += 3

    # Check for common impersonation or prize-related claims.
    suspicious_phrases = [
        "verify your account", "claim your prize", "you have won",
        "click here to avoid", "unusual activity", "confirm your identity"
    ]

    for phrase in suspicious_phrases:
        if phrase in text:
            warnings.append(f"Potentially suspicious wording: '{phrase}'")
            score += 2

    if score >= 6:
        risk = "HIGH RISK"
    elif score >= 3:
        risk = "MEDIUM RISK"
    else:
        risk = "LOW RISK"

    return risk, warnings, links


def main():
    print("=" * 45)
    print("             EMAIL RISK ANALYZER")
    print("=" * 45)
    print("Paste the email content below.")
    print("When finished, enter a blank line and press Enter.\n")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    email_text = "\n".join(lines)

    if not email_text.strip():
        print("\nNo email content was entered.")
        return

    risk, warnings, links = analyze_email(email_text)

    print("\n" + "-" * 45)
    print("             ANALYSIS REPORT")
    print("-" * 45)
    print(f"Risk level: {risk}")

    if warnings:
        print("\nWarnings:")
        for number, warning in enumerate(warnings, start=1):
            print(f"{number}. {warning}")
    else:
        print("\nNo common suspicious patterns were detected.")

    if links:
        print("\nLinks found:")
        for link in links:
            print(f"- {link}")

    print("\nSafety tip: Do not open unexpected links or share passwords, OTPs, PINs, or banking details.")
    print("This is a basic pattern checker, not a guarantee that an email is safe.")


if __name__ == "__main__":
    main()
