
"""
Affine Cipher Application
-------------------------
Interactive encryption and decryption using the Affine Cipher.
"""

from affine_cipher import (
    encrypt_text,
    decrypt_text,
    validate_keys
)


def display_banner():
    """Display the application title."""

    print("\n" + "=" * 55)
    print("                 AFFINE CIPHER")
    print("       Encryption and Decryption Application")
    print("=" * 55)
    print(" Alphabet: A-Z | 26 Characters")
    print(" Supports uppercase, lowercase and punctuation")
    print("=" * 55)


def display_menu():
    """Display the main menu."""

    print("\n[1] Encrypt a message")
    print("[2] Decrypt a message")
    print("[3] Exit")


def get_integer(prompt):
    """Read and validate an integer from the user."""

    while True:
        value = input(prompt).strip()

        try:
            return int(value)
        except ValueError:
            print("Error: Please enter a valid integer.")


def get_keys():
    """Get and validate both Affine Cipher keys."""

    while True:
        a = get_integer("Enter multiplicative key (a): ")
        b = get_integer("Enter additive key (b): ")

        try:
            a, b, a_inverse = validate_keys(a, b)

            print(f"\nNormalized key a : {a}")
            print(f"Normalized key b : {b}")
            print(f"Modular inverse  : {a_inverse}")

            return a, b

        except (ValueError, TypeError) as error:
            print(f"\nInvalid key: {error}")
            print("Please enter the keys again.\n")


def process_message(operation):
    """Collect input and perform encryption or decryption."""

    text = input("\nEnter your message: ")

    a, b = get_keys()

    try:
        if operation == "encrypt":
            result = encrypt_text(text, a, b)
            heading = "ENCRYPTED MESSAGE"

        else:
            result = decrypt_text(text, a, b)
            heading = "DECRYPTED MESSAGE"

        print("\n" + "-" * 55)
        print(heading)
        print("-" * 55)
        print(result)
        print("-" * 55)

    except (ValueError, TypeError) as error:
        print(f"\nOperation failed: {error}")


def main():
    """Application entry point."""

    display_banner()

    while True:
        display_menu()

        choice = input("\nAffine> ").strip()

        if choice == "1":
            process_message("encrypt")

        elif choice == "2":
            process_message("decrypt")

        elif choice == "3":
            print("\nAffine Cipher closed. Goodbye!")
            break

        else:
            print("\nInvalid selection. Choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
