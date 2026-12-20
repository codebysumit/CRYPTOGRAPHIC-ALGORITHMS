# CaesarCipher

### Printable ASCII Encryption & Decryption Using Python

A modular, command-line Caesar Cipher application built with Python. It implements encryption and decryption across all **95 printable ASCII characters (32–126)** using a customizable numeric shift key.

The project demonstrates classical cryptography, modular arithmetic, input validation, modular software architecture, automated testing, and Windows executable packaging.

---

## Overview

The Caesar Cipher is one of the earliest known encryption techniques. It works by shifting characters through a predefined character set using a numerical key.

This implementation extends the traditional alphabet-only Caesar Cipher to support the complete printable ASCII range, including:

- Uppercase and lowercase letters
- Numbers
- Spaces
- Punctuation marks
- Special printable symbols

Unlike a conventional alphabet-only Caesar Cipher, this implementation shifts spaces and punctuation as well as letters.

## Features

- **Encryption:** Convert readable plaintext into ciphertext using a numeric shift key.
- **Decryption:** Recover the original plaintext using the corresponding key.
- **Printable ASCII Support:** Handles characters from ASCII 32 to ASCII 126.
- **Custom Shift Key:** Allows users to specify their own numeric encryption key.
- **Input Validation:** Validates text, keys, and menu selections.
- **Interactive CLI:** Provides a menu-driven console interface.
- **Modular Architecture:** Separates cryptographic logic, validation, interface, and application control.
- **Automated Testing:** Includes unit tests for encryption, decryption, key wrapping, and input validation.
- **Windows EXE Packaging:** Supports building a standalone Windows executable using PyInstaller.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| ASCII | Printable character representation |
| Modular Arithmetic | Encryption and decryption operations |
| Python unittest | Automated testing |
| PyInstaller | Windows executable packaging |
| Visual Studio Code | Development environment |
| Git & GitHub | Version control and project hosting |

---

## Project Structure

```text
CaesarCipher/
│
├── banner.py          # Application banner and terminal styling
├── cipher.py          # Core encryption and decryption algorithm
├── cli.py             # Command-line input and output
├── interactive.py     # Interactive application workflow
├── main.py            # Application entry point
├── validators.py      # Input validation functions
│
├── test_cipher.py     # Automated unit tests
│
├── build_exe.bat      # Windows executable build script
├── CaesarCipher.spec  # PyInstaller configuration
├── README.md          # Project documentation
├── LICENSE            # MIT License
└── .gitignore         # Git ignored files
```

---

## Getting Started

### Prerequisites

- Python 3 installed on your system.
- Git (optional, for cloning the repository).
- PyInstaller (required only when building the Windows executable).

### 1. Clone the Repository

```bash
git clone https://github.com/sayanchakraborty-spec/CaesarCipher-.git
```

### 2. Navigate to the Project Directory

```bash
cd CaesarCipher-
```

### 3. Run the Application

On Windows:

```powershell
py main.py
```

Alternatively:

```bash
python main.py
```

---

## How It Works

The application uses the 95 printable ASCII characters, ranging from decimal value 32 (space) to 126 (tilde).

Each character is transformed using a numerical shift key.

### Encryption Formula

```text
E(c) = chr(((ord(c) - 32 + k) mod 95) + 32)
```

### Decryption Formula

```text
D(c) = chr(((ord(c) - 32 - k) mod 95) + 32)
```

Where:

- `c` = Input character
- `ord(c)` = ASCII decimal value of the character
- `k` = User-provided shift key
- `95` = Total number of printable ASCII characters
- `chr()` = Converts the resulting decimal value back into a character

### Example

Suppose the plaintext is:

```text
I Love Caesar Cipher
```

And the encryption key is:

```text
24
```

The application shifts every character forward by 24 positions within the printable ASCII range.

To recover the original message, decrypt the resulting ciphertext using the same key.

The modulo operation ensures that characters wrap around when they reach the end of the printable ASCII range.

---

## Application Workflow

```text
        Start Application
               |
               v
         Display Banner
               |
               v
          Main Menu
               |
        +------+------+
        |      |      |
        v      v      v
     Encrypt Decrypt Exit
        |      |
        v      v
    Enter Text and Key
        |      |
        v      v
    Validate Input
        |      |
        v      v
    Apply Cipher Algorithm
        |      |
        v      v
    Display Result
        |
        v
     Return to Menu
```

---

## Running Automated Tests

The project includes unit tests to verify the correctness of encryption and decryption operations.

Run the test suite from the project root:

```powershell
py -m unittest -v test_cipher
```

The tests cover:

- Encryption and decryption round-trip.
- Key wrapping across the 95-character printable ASCII range.
- Rejection of non-printable and unsupported Unicode input.
- Shifting of spaces and punctuation.

A successful test run should report:

```text
Ran 4 tests

OK
```

---

## Building the Windows Executable

This project supports standalone Windows executable packaging through PyInstaller.

### 1. Install PyInstaller

```powershell
py -m pip install pyinstaller
```

### 2. Build the Executable

```powershell
py -m PyInstaller --onefile --console --clean --name CaesarCipher main.py
```

Alternatively, execute the included build script:

```powershell
.\build_exe.bat
```

### 3. Locate the Executable

After a successful build, the executable will be available at:

```text
dist/
└── CaesarCipher.exe
```

The generated executable can be transferred to another compatible Windows computer without requiring a separate Python installation.

Windows security prompts may still appear depending on the computer's security settings.

---

## Input Limitations

This implementation supports printable ASCII characters only.

| Input | Supported |
|---|---|
| Uppercase letters | Yes |
| Lowercase letters | Yes |
| Numbers | Yes |
| Spaces | Yes |
| Punctuation | Yes |
| Printable special symbols | Yes |
| Tabs and line breaks | No |
| Emoji | No |
| Non-ASCII Unicode characters | No |

Unsupported characters are rejected by the application's input validation.

---

## Security Disclaimer

**This project is intended for educational purposes only.**

The Caesar Cipher is a classical substitution cipher and is not considered secure by modern cryptographic standards.

Its small key space makes brute-force attacks straightforward. It should not be used to protect passwords, confidential documents, personal information, or other sensitive data.

---

## License

This project is licensed under the **MIT License**.

You are permitted to use, copy, modify, distribute, and sublicense the software, subject to the conditions of the license.

See the [LICENSE](LICENSE) file for complete details.

---

## Contributors

**Project Owner & Maintainer**

Sayan Chakraborty — [GitHub Profile](https://github.com/sayanchakraborty-spec)

Additional contributors will be credited according to their actual contributions and agreed project roles.

---

## Project Status

**Version:** 1.0.0

**Status:** Initial stable implementation

Future improvements may include additional classical encryption algorithms, enhanced user interfaces, and expanded testing.

---

*Built with Python | Classical Cryptography | Educational Software Project*