
# Affine Cipher

### Classical Substitution Cipher | Python Implementation

A standalone Python implementation of the Affine Cipher algorithm using modular arithmetic.

This application provides encryption and decryption of English alphabetic characters (A–Z), with support for uppercase, lowercase, spaces, numbers, punctuation, and other non-alphabetic characters.

## Features

- Encryption using two numerical keys (a and b).
- Decryption using the modular multiplicative inverse.
- Uppercase and lowercase preservation.
- Spaces, digits, punctuation and symbols remain unchanged.
- Automatic key normalization using modulo 26.
- Validation of mathematically invalid keys.
- Interactive command-line interface.
- Automated unit testing.
- Standalone Windows executable generation.

## Project Structure

```text
Affine_Cipher/
│
├── affine_cipher.py
├── main.py
├── README.md
├── build_exe.bat
│
├── tests/
│   └── test_affine_cipher.py
│
└── __init__.py
```

## Requirements

- Python 3.9 or later.
- PyInstaller (only required for EXE generation).

No third-party dependency is required for the core algorithm.

## Run the Application

Open a terminal inside the Affine_Cipher directory.

```powershell
py main.py
```

## Algorithm

The Affine Cipher uses modular arithmetic to transform alphabetic characters.

Each English letter is represented by a number:

```text
A = 0, B = 1, C = 2, ..., Z = 25
```

### Encryption Formula

E(x) = (a × x + b) mod 26

### Decryption Formula

D(y) = a⁻¹ × (y - b) mod 26

Where:

- x = Numerical position of the plaintext character.
- y = Numerical position of the ciphertext character.
- a = Multiplicative key.
- b = Additive key.
- a⁻¹ = Modular multiplicative inverse of a modulo 26.

### Key Requirements

The multiplicative key must satisfy:

```text
gcd(a, 26) = 1
```

This condition ensures that a valid modular multiplicative inverse exists.

Valid multiplicative keys:

```text
1, 3, 5, 7, 9, 11,
15, 17, 19, 21, 23, 25
```

The additive key can be any integer and is normalized modulo 26.

### Example

Plaintext:

```text
AFFINE CIPHER
```

Keys:

```text
a = 5
b = 8
```

Encrypted output:

```text
IHHWVC SWFRCP
```

Decryption with the same keys recovers:

```text
AFFINE CIPHER
```

### Modular Inverse Example

For a = 5:

```text
5 × 21 = 105

105 mod 26 = 1
```

Therefore:

```text
a⁻¹ = 21
```

## Running Automated Tests

From the Affine_Cipher directory:

```powershell
py -m unittest discover -s tests -v
```

The test suite covers:

- Known encryption and decryption results.
- Encryption/decryption round-trip.
- Uppercase and lowercase handling.
- Non-alphabetic character preservation.
- Empty messages.
- Negative and large keys.
- Modular inverse calculation.
- Invalid multiplicative keys.
- Invalid input types.

## Build Windows Executable

The application can be packaged as a standalone Windows executable using PyInstaller.

Run:

```powershell
py -m pip install pyinstaller
```

Then execute:

```powershell
py -m PyInstaller --onefile --console --clean --name AffineCipher main.py
```

Alternatively, double-click:

```text
build_exe.bat
```

The executable will be generated inside:

```text
dist/
└── AffineCipher.exe
```

## Input Limitations

This implementation transforms English alphabetic characters A–Z.

Other characters, including spaces, numbers, punctuation and symbols, are preserved unchanged.

Non-English alphabetic characters are not transformed.

## Security Disclaimer

This project is intended for educational purposes.

The Affine Cipher is a classical substitution cipher and is not secure against modern cryptanalysis. It should not be used to protect passwords, confidential information or sensitive communications.

## License

This module is part of the CRYPTOGRAPHIC-ALGORITHMS project and is covered by the repository's MIT License.

See the root LICENSE file for details.

## Project

**Category:** Classical Cryptography  
**Algorithm:** Affine Cipher  
**Language:** Python  
**Interface:** Command Line  
**Status:** Initial implementation
