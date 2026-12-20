"""Terminal banner and display colors for CaesarCipher."""

CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
RESET = "\033[0m"

ART = r"""
   _____ ____  ____  _____    ____ ___ ____  _   _ _____ ____
  / ____/ __ \/ __ \/ ___/   / ___/ __/ __ \| | | | ____|  _ \
 | |   | |  | |  | \___ \  | |  | | | |  | | |_| |  _| | |_) |
 | |___| |__| |__| |___) | | |__| | | |__| |  _  | |___|  _ <
  \____\____/\____/_____/   \____\___\____/|_| |_|_____|_| \_\
"""

TAGLINE = "Encrypt and Decrypt with Printable ASCII (32 to 126)"


def show_banner() -> None:
    """Display the application title and a short description."""
    print(CYAN + ART + RESET)
    print(YELLOW + TAGLINE.center(70) + RESET)
    print(GREEN + "=" * 70 + RESET)
