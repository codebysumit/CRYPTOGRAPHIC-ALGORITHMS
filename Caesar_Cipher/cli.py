"""Console input/output helpers."""

from banner import GREEN, MAGENTA, RED, RESET, YELLOW
from validators import parse_key, validate_message


def show_menu() -> None:
    print("\n[1] Encrypt a message")
    print("[2] Decrypt a message")
    print("[3] Exit")


def read_message() -> str:
    """Read and validate a single-line message without stripping its spaces."""
    message = input("Enter text : ")
    return validate_message(message)


def read_key() -> int:
    """Read a whole-number shift key."""
    return parse_key(input("Enter key  : "))



def show_result(result: str) -> None:
    print(f"\n{GREEN}Result{RESET}  : {MAGENTA}{result}{RESET}")



def show_error(message: str) -> None:
    print(f"{RED}Error{RESET}: {message}")


def show_goodbye() -> None:
    print(f"\n{YELLOW}CaesarCipher closed. Goodbye!{RESET}")
