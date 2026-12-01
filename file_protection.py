from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

def generate_key(key_path):
    key = Fernet.generate_key()
    Path(key_path).write_bytes(key)
    print(f"Encryption key saved to: {key_path}")
    print("Keep this key safe. You need it to restore the file.")

def protect_file(input_path, output_path, key_path):
    try:
        key = Path(key_path).read_bytes()
        cipher = Fernet(key)
        original_data = Path(input_path).read_bytes()
        protected_data = cipher.encrypt(original_data)
        Path(output_path).write_bytes(protected_data)
        print(f"File protected successfully: {output_path}")
    except FileNotFoundError as error:
        print(f"File not found: {error.filename}")
    except OSError as error:
        print(f"File error: {error}")
    except ValueError:
        print("The key file is invalid.")

def restore_file(input_path, output_path, key_path):
    try:
        key = Path(key_path).read_bytes()
        cipher = Fernet(key)
        protected_data = Path(input_path).read_bytes()
        original_data = cipher.decrypt(protected_data)
        Path(output_path).write_bytes(original_data)
        print(f"File restored successfully: {output_path}")
    except FileNotFoundError as error:
        print(f"File not found: {error.filename}")
    except InvalidToken:
        print("Restoration failed. The key is incorrect or the file was changed.")
    except OSError as error:
        print(f"File error: {error}")
    except ValueError:
        print("The key file is invalid.")

def main():
    print("=" * 45)
    print("          FILE PROTECTION UTILITY")
    print("=" * 45)
    print("1. Generate encryption key")
    print("2. Protect (encrypt) a file")
    print("3. Restore (decrypt) a file")

    choice = input("\nChoose an option (1-3): ").strip()

    if choice == "1":
        key_path = input("Enter name for key file (example: secret.key): ").strip()
        if key_path:
            if Path(key_path).exists():
                print("That key file already exists. Choose another name.")
            else:
                try:
                    generate_key(key_path)
                except OSError as error:
                    print(f"Could not save key: {error}")
        else:
            print("Please enter a key file name.")

    elif choice == "2":
        input_path = input("Enter file to protect: ").strip()
        output_path = input("Enter output file name: ").strip()
        key_path = input("Enter key file name: ").strip()
        if input_path and output_path and key_path:
            if Path(input_path).resolve() == Path(output_path).resolve():
                print("Use a different output name to keep the original file safe.")
            else:
                protect_file(input_path, output_path, key_path)
        else:
            print("All file names are required.")

    elif choice == "3":
        input_path = input("Enter protected file: ").strip()
        output_path = input("Enter restored file name: ").strip()
        key_path = input("Enter key file name: ").strip()
        if input_path and output_path and key_path:
            if Path(input_path).resolve() == Path(output_path).resolve():
                print("Use a different output name for the restored file.")
            else:
                restore_file(input_path, output_path, key_path)
        else:
            print("All file names are required.")

    else:
        print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
