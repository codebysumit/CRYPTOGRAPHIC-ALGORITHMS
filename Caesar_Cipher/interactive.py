"""Main interactive menu loop."""

from banner import show_banner
from cipher import decrypt_text, encrypt_text
from cli import read_key, read_message, show_error, show_goodbye, show_menu, show_result
from validators import validate_choice


def run() -> None:
    """Run the CaesarCipher menu until the user chooses Exit."""
    show_banner()

    while True:
        show_menu()

        try:
            choice = validate_choice(input("\ncaesar> "))

            if choice == "1":
                message = read_message()
                key = read_key()
                result = encrypt_text(message, key)
                show_result(result)

            elif choice == "2":
                message = read_message()
                key = read_key()
                result = decrypt_text(message, key)
                show_result(result)

            else:  # choice == "3"
                show_goodbye()
                break

        except ValueError as error:
            show_error(str(error))
        except (EOFError, KeyboardInterrupt):
            print()  # Move to a clean line after Ctrl+C / closed input.
            show_goodbye()
            break
