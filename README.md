# Email Risk Analyzer

A beginner-friendly Python program that checks pasted email content for common warning signs that may appear in phishing or scam messages.

## Features
- Detects urgent or pressure-based wording.
- Finds links included in the email.
- Flags possible requests for sensitive information, such as passwords, OTPs, PINs, and card details.
- Checks for common suspicious phrases.
- Gives a simple Low, Medium, or High risk result with warnings.

## Requirements
- Python 3
- No external packages are required.

## How to run
1. Open this folder in Visual Studio Code.
2. Open the terminal.
3. Run:

   ```bash
   python email_risk_analyzer.py
   ```

4. Paste the email content into the terminal.
5. Press Enter on a blank line to start the analysis.

## How it works
The program uses Python string checks and regular expressions to look for selected suspicious words and web links. It adds points for detected patterns and uses the total score to assign a risk level.

## Important note
This is an educational demonstration using simple rules. It does not verify sender identity, inspect link destinations, or guarantee that an email is safe. A legitimate email can contain flagged words or links, and a sophisticated phishing email may avoid these patterns. Do not paste real passwords, OTPs, or private information into the program. Only analyze content you are authorized to use.
