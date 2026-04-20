"""
generator.py — Secure password generator with strength checker.

Usage:
    python generator.py --length 16 --count 5
    python generator.py --length 20 --no-symbols
    python generator.py --check "MyPassword123!"
"""

import argparse
import math
import random
import re
import secrets
import string


LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?"


def generate_password(
    length: int = 16,
    use_upper: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    charset = LOWERCASE
    required = [secrets.choice(LOWERCASE)]

    if use_upper:
        charset += UPPERCASE
        required.append(secrets.choice(UPPERCASE))
    if use_digits:
        charset += DIGITS
        required.append(secrets.choice(DIGITS))
    if use_symbols:
        charset += SYMBOLS
        required.append(secrets.choice(SYMBOLS))

    remaining = [secrets.choice(charset) for _ in range(length - len(required))]
    pool = required + remaining
    # Shuffle with cryptographic randomness
    random.SystemRandom().shuffle(pool)
    return "".join(pool)


def check_strength(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if len(password) >= 16:
        score += 1

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers")

    if re.search(r"[!@#$%^&*()\-_=+\[\]{}|;:,.<>?]", password):
        score += 1
    else:
        feedback.append("Add special characters")

    # Estimate entropy
    charset_size = (
        (26 if re.search(r"[a-z]", password) else 0)
        + (26 if re.search(r"[A-Z]", password) else 0)
        + (10 if re.search(r"\d", password) else 0)
        + (20 if re.search(r"[!@#$%^&*]", password) else 0)
    )
    entropy = len(password) * math.log2(charset_size) if charset_size else 0

    labels = {6: "Very Strong", 5: "Strong", 4: "Good", 3: "Fair", 2: "Weak", 1: "Very Weak"}
    strength = labels.get(score, "Very Weak")

    return {
        "strength": strength,
        "score": f"{score}/6",
        "entropy_bits": round(entropy, 1),
        "feedback": feedback,
    }


def main():
    parser = argparse.ArgumentParser(description="Secure Password Generator")
    parser.add_argument("--length", type=int, default=16, help="Password length")
    parser.add_argument("--count", type=int, default=1, help="Number of passwords to generate")
    parser.add_argument("--no-upper", dest="upper", action="store_false")
    parser.add_argument("--no-digits", dest="digits", action="store_false")
    parser.add_argument("--no-symbols", dest="symbols", action="store_false")
    parser.add_argument("--check", metavar="PASSWORD", help="Check strength of an existing password")

    args = parser.parse_args()

    if args.check:
        result = check_strength(args.check)
        print(f"\n  Password : {args.check}")
        print(f"  Strength : {result['strength']}  ({result['score']})")
        print(f"  Entropy  : {result['entropy_bits']} bits")
        if result["feedback"]:
            print("  Tips     :")
            for tip in result["feedback"]:
                print(f"    • {tip}")
        print()
        return

    print(f"\n  Generated {args.count} password(s) — length {args.length}:\n")
    for i in range(args.count):
        pwd = generate_password(args.length, args.upper, args.digits, args.symbols)
        strength = check_strength(pwd)["strength"]
        print(f"  {i+1:>2}. {pwd}   [{strength}]")
    print()


if __name__ == "__main__":
    main()
