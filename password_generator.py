#!/usr/bin/env python3
"""
Password Generator — Project #09 of Manzi's 100 GitHub Projects Roadmap
Generate strong, customizable passwords from the command line.
"""

import argparse
import secrets
import string
import sys


CHAR_SETS = {
    "upper": string.ascii_uppercase,
    "lower": string.ascii_lowercase,
    "digits": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{}|;:,.<>?",
}

# Characters that look alike and cause confusion
AMBIGUOUS = "0O1lI"


def build_alphabet(upper: bool, lower: bool, digits: bool, symbols: bool, no_ambiguous: bool) -> str:
    parts = []
    if upper:
        parts.append(CHAR_SETS["upper"])
    if lower:
        parts.append(CHAR_SETS["lower"])
    if digits:
        parts.append(CHAR_SETS["digits"])
    if symbols:
        parts.append(CHAR_SETS["symbols"])

    alphabet = "".join(parts)

    if not alphabet:
        print("[!] You must enable at least one character set.", file=sys.stderr)
        sys.exit(1)

    if no_ambiguous:
        alphabet = "".join(c for c in alphabet if c not in AMBIGUOUS)

    return alphabet


def generate(length: int, alphabet: str, required_sets: list[str]) -> str:
    """Generate one password, guaranteeing at least one char from each required set."""
    while True:
        pwd = [secrets.choice(alphabet) for _ in range(length)]

        # Ensure at least one character from each required set survives
        satisfied = all(any(c in CHAR_SETS[s] for c in pwd) for s in required_sets)
        if satisfied:
            return "".join(pwd)


def strength_label(length: int, sets_used: int) -> str:
    score = 0
    if length >= 12:
        score += 1
    if length >= 16:
        score += 1
    if sets_used >= 3:
        score += 1
    if sets_used == 4:
        score += 1
    labels = {0: "Weak", 1: "Fair", 2: "Good", 3: "Strong", 4: "Very Strong"}
    return labels[score]


def color(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate strong passwords with custom options.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python password_generator.py
  python password_generator.py -l 20 -n 5
  python password_generator.py -l 16 --no-symbols
  python password_generator.py -l 12 --no-ambiguous -n 3
  python password_generator.py --only-digits -l 6 -n 4
        """,
    )
    parser.add_argument("-l", "--length", type=int, default=16, help="Password length (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of passwords to generate (default: 1)")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    parser.add_argument("--no-ambiguous", action="store_true", help="Exclude ambiguous characters (0, O, 1, l, I)")
    parser.add_argument("--only-digits", action="store_true", help="Generate a PIN (digits only)")
    args = parser.parse_args()

    if args.length < 4:
        print("[!] Minimum length is 4.", file=sys.stderr)
        sys.exit(1)

    if args.count < 1:
        print("[!] Count must be at least 1.", file=sys.stderr)
        sys.exit(1)

    if args.only_digits:
        upper, lower, digits, symbols = False, False, True, False
    else:
        upper = not args.no_upper
        lower = not args.no_lower
        digits = not args.no_digits
        symbols = not args.no_symbols

    alphabet = build_alphabet(upper, lower, digits, symbols, args.no_ambiguous)

    required_sets = [k for k, enabled in [("upper", upper), ("lower", lower), ("digits", digits), ("symbols", symbols)] if enabled]
    sets_count = len(required_sets)

    strength = strength_label(args.length, sets_count)
    strength_colors = {"Weak": "31", "Fair": "33", "Good": "34", "Strong": "32", "Very Strong": "92"}

    print()
    print(color("  Password Generator", "1;97"))
    print(color("  ─────────────────────────────────────────", "90"))
    print(f"  Length   : {args.length}")
    print(f"  Sets     : {'upper ' if upper else ''}{'lower ' if lower else ''}{'digits ' if digits else ''}{'symbols' if symbols else ''}")
    print(f"  Strength : {color(strength, strength_colors.get(strength, '97'))}")
    print(color("  ─────────────────────────────────────────", "90"))

    for i in range(args.count):
        pwd = generate(args.length, alphabet, required_sets)
        prefix = f"  [{i + 1:02d}]  " if args.count > 1 else "  "
        print(f"{prefix}{color(pwd, '1;97')}")

    print(color("  ─────────────────────────────────────────", "90"))
    print(color("  Tip: Never reuse passwords across sites.", "90"))
    print()


if __name__ == "__main__":
    main()
