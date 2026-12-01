import time
import getpass

# Demo login details. Change these before testing your own version.
USERNAME = "admin"
PASSWORD = "Secure@123"

MAX_ATTEMPTS = 3
LOCKOUT_SECONDS = 30


def login():
    failed_attempts = 0

    print("=" * 45)
    print("          LOGIN ATTEMPT CONTROL")
    print("=" * 45)
    print(f"You have {MAX_ATTEMPTS} attempts to log in.\n")

    while True:
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        if username == USERNAME and password == PASSWORD:
            print("\nLogin successful. Welcome!")
            break

        failed_attempts += 1
        remaining = MAX_ATTEMPTS - failed_attempts

        print("\nIncorrect username or password.")

        if remaining > 0:
            print(f"Attempts remaining: {remaining}\n")
        else:
            print(f"Too many failed attempts. Login locked for {LOCKOUT_SECONDS} seconds.")
            for seconds_left in range(LOCKOUT_SECONDS, 0, -1):
                print(f"Try again in {seconds_left} seconds...", end="\r")
                time.sleep(1)

            print("\nLockout finished. You can try logging in again.\n")
            failed_attempts = 0


if __name__ == "__main__":
    login()
