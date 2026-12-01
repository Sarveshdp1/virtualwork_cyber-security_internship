# File Protection Utility

A simple Python project that protects a file using encryption and restores it when the correct key is provided.

## Features
- Generates a secure encryption key.
- Encrypts a selected file into a protected format.
- Decrypts the protected file using the original key.
- Keeps the original file unchanged.
- Reports missing files or an incorrect key.

## Requirements
- Python 3
- The `cryptography` package

Install the required package:

```bash
python -m pip install -r requirements.txt
```

## How to run

```bash
python file_protection.py
```

Choose one of the options shown:
1. Generate an encryption key.
2. Protect a file.
3. Restore a protected file.

For example, create a key named `secret.key`, protect `notes.txt` as `notes.protected`, and restore it as `notes_restored.txt`.

## Important
Keep the key file safe and private. Anyone with the key can restore files encrypted with it. If the key is lost, the protected file generally cannot be recovered. Do not upload your real key files or confidential data to GitHub. This project uses Fernet authenticated encryption from the Python `cryptography` package.
