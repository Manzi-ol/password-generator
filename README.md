# Python Password Generator

Project #09 of Manzi's 100 GitHub Projects Roadmap.

A command-line password generator with full customization options, strength rating, and color output.

## Features

- Cryptographically secure (`secrets` module — not `random`)
- Custom length and count
- Toggle uppercase, lowercase, digits, symbols
- Exclude ambiguous characters (`0`, `O`, `1`, `l`, `I`)
- PIN mode (`--only-digits`)
- Password strength rating (Weak → Very Strong)
- Colored terminal output

## Requirements

Python 3.10+ — no third-party packages needed.

## Usage

```bash
# Default: 16-char password with all character sets
python password_generator.py

# 20 characters, generate 5 at once
python password_generator.py -l 20 -n 5

# No symbols
python password_generator.py -l 16 --no-symbols

# 6-digit PIN, generate 4
python password_generator.py --only-digits -l 6 -n 4

# Exclude confusable characters
python password_generator.py -l 12 --no-ambiguous
```

## Options

| Flag | Description |
|------|-------------|
| `-l`, `--length` | Password length (default: 16) |
| `-n`, `--count` | How many to generate (default: 1) |
| `--no-upper` | Exclude uppercase letters |
| `--no-lower` | Exclude lowercase letters |
| `--no-digits` | Exclude digits |
| `--no-symbols` | Exclude symbols |
| `--no-ambiguous` | Exclude `0 O 1 l I` |
| `--only-digits` | Digits only (PIN mode) |

## Part of

[Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol/umudugudu-v4) — Phase 1: Foundations
