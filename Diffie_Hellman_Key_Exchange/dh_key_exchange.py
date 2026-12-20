#!/usr/bin/env python3
"""
Diffie-Hellman key exchange tool (college demo).

Install:
    pip install pycryptodome

Steps:
    1. One side makes the common parameters (P and G) and shares the file.
    2. Each side makes its own private and public key.
    3. Each side shares only the public key file.
    4. Each side computes the shared secret using the other side's public key.

Examples:
    python dh_key_exchange.py params --bits 2048
    python dh_key_exchange.py keygen --private-out alice_private.json --public-out alice_public.json
    python dh_key_exchange.py keygen --private-out bob_private.json --public-out bob_public.json
    python dh_key_exchange.py secret --private alice_private.json --peer-public bob_public.json --out alice_secret.json
    python dh_key_exchange.py secret --private bob_private.json --peer-public alice_public.json --out bob_secret.json
"""

import argparse
import json
import os
import sys

from Crypto.Util import number

DEFAULT_BITS = 2048
DEFAULT_PARAMS = "common_parameters.json"
DEFAULT_PRIVATE = "private_key.json"
DEFAULT_PUBLIC = "public_key.json"
DEFAULT_SECRET = "shared_secret.json"


# ---------- File helpers ----------

def write_json(path, data, secret=False, force=False):
    """Save data as JSON. Secret files get owner-only permission (0o600)."""
    if os.path.exists(path) and not force:
        raise FileExistsError(f"{path} already exists. Use --force to overwrite it.")
    mode = 0o600 if secret else 0o644
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, mode)
    with os.fdopen(fd, "w") as f:
        json.dump(data, f, indent=4)
    if secret:
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass  # Some systems (like Windows) do not support this


def read_json(path, key):
    """Read one big integer from a JSON file."""
    with open(path, "r") as f:
        data = json.load(f)
    return int(data[key])


# ---------- Core functions ----------

def generate_parameters(bit_size, file_path=DEFAULT_PARAMS, force=False):
    P = number.getPrime(bit_size)
    G = number.getRandomRange(2, P - 1)  # G must be smaller than P
    write_json(file_path, {"P": P, "G": G}, force=force)
    return P, G


def load_parameters(file_path=DEFAULT_PARAMS):
    return read_json(file_path, "P"), read_json(file_path, "G")


def generate_private_key(P, file_path=DEFAULT_PRIVATE, force=False):
    private_key = number.getRandomRange(2, P - 1)  # 2 <= key <= P - 2
    write_json(file_path, {"private_key": private_key}, secret=True, force=force)
    return private_key


def load_private_key(file_path=DEFAULT_PRIVATE):
    return read_json(file_path, "private_key")


def generate_public_key(private_key, P, G, file_path=DEFAULT_PUBLIC, force=False):
    public_key = pow(G, private_key, P)
    write_json(file_path, {"public_key": public_key}, force=force)
    return public_key


def load_public_key(file_path=DEFAULT_PUBLIC):
    return read_json(file_path, "public_key")


def compute_shared_secret(private_key, other_public_key, P,
                          file_path=DEFAULT_SECRET, force=False):
    # Safety check: a bad public key can leak or weaken the secret
    if not 2 <= other_public_key <= P - 2:
        raise ValueError("The other public key is not valid for these parameters.")
    shared_secret = pow(other_public_key, private_key, P)
    write_json(file_path, {"shared_secret": shared_secret}, secret=True, force=force)
    return shared_secret


# ---------- Command handlers ----------

def cmd_params(args):
    print(f"Generating a {args.bits}-bit prime. This can take a few seconds...")
    P, G = generate_parameters(args.bits, args.out, args.force)
    print(f"Saved common parameters to {args.out} (P is {P.bit_length()} bits).")


def cmd_keygen(args):
    P, G = load_parameters(args.params)
    private_key = generate_private_key(P, args.private_out, args.force)
    generate_public_key(private_key, P, G, args.public_out, args.force)
    print(f"Saved private key to {args.private_out} (keep this secret).")
    print(f"Saved public key to {args.public_out} (safe to share).")


def cmd_secret(args):
    P, _ = load_parameters(args.params)
    private_key = load_private_key(args.private)
    peer_public = load_public_key(args.peer_public)
    compute_shared_secret(private_key, peer_public, P, args.out, args.force)
    print(f"Saved shared secret to {args.out} (keep this secret).")


# ---------- CLI ----------

def build_parser():
    parser = argparse.ArgumentParser(
        description="Diffie-Hellman key exchange tool.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # params
    p = sub.add_parser("params", help="Generate common parameters (P and G)")
    p.add_argument("--bits", type=int, default=DEFAULT_BITS,
                   help=f"Size of P in bits (default: {DEFAULT_BITS})")
    p.add_argument("--out", default=DEFAULT_PARAMS, help="Output file")
    p.add_argument("--force", action="store_true", help="Overwrite existing file")
    p.set_defaults(func=cmd_params)

    # keygen
    k = sub.add_parser("keygen", help="Generate a private and public key pair")
    k.add_argument("--params", default=DEFAULT_PARAMS, help="Common parameters file")
    k.add_argument("--private-out", default=DEFAULT_PRIVATE, help="Private key file")
    k.add_argument("--public-out", default=DEFAULT_PUBLIC, help="Public key file")
    k.add_argument("--force", action="store_true", help="Overwrite existing files")
    k.set_defaults(func=cmd_keygen)

    # secret
    s = sub.add_parser("secret", help="Compute the shared secret")
    s.add_argument("--params", default=DEFAULT_PARAMS, help="Common parameters file")
    s.add_argument("--private", default=DEFAULT_PRIVATE, help="Your private key file")
    s.add_argument("--peer-public", required=True, help="Other side's public key file")
    s.add_argument("--out", default=DEFAULT_SECRET, help="Output file")
    s.add_argument("--force", action="store_true", help="Overwrite existing file")
    s.set_defaults(func=cmd_secret)

    return parser


def main():
    args = build_parser().parse_args()
    try:
        args.func(args)
    except (FileNotFoundError, FileExistsError) as e:
        sys.exit(f"Error: {e}")
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        sys.exit(f"Error: bad file content or value ({e})")


if __name__ == "__main__":
    main()