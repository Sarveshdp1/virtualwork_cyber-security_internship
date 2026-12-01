# Login Attempt Control System

A simple Python login demonstration that temporarily locks login attempts after repeated incorrect credentials.

## Features
- Checks a username and password.
- Allows up to three failed attempts.
- Temporarily locks login for 30 seconds after three failures.
- Displays the number of attempts remaining.
- Allows another login attempt after the lockout period.

## Requirements
- Python 3
- No external packages required.

## How to run
Open this folder in VS Code and run:

```bash
python login_attempt_control.py
```

## Demo login
- Username: `admin`
- Password: `Secure@123`

Change the demo credentials in the Python file before testing your own version.

## How it works
The program counts incorrect login attempts. When the maximum number is reached, it pauses for the configured lockout period using Python's `time` module. After the pause, the counter resets.

## Important
This is an educational, in-memory demonstration. The credentials are stored directly in the source code, and the lockout resets if the program is restarted. Do not use this design as-is for a real login service. Real systems should store password hashes securely, manage lockouts server-side, and use additional protections against automated attacks.
