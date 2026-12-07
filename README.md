# Password Generator

> Generate cryptographically secure passwords and check the strength of existing ones — **entropy-based scoring**.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)

---

## Features

- Uses Python's `secrets` module — cryptographically random (not `random`)
- Guarantees at least one character from each selected character class
- Final shuffle with `SystemRandom` — no predictable patterns
- **Strength checker** — scores passwords on 6 criteria + calculates entropy in bits
- Generate multiple passwords at once with `--count`
- Toggle uppercase, digits, and symbols on/off

---

## Install & Run

```bash
git clone https://github.com/Manzi-ol/password-generator
cd password-generator
# No pip install needed — standard library only

python generator.py --length 16 --count 5
python generator.py --length 24 --no-symbols
python generator.py --check "MyPassword123!"
```

---

## Example Output

```
  Generated 5 password(s) — length 16:

   1. kR#9mPvLqX@2nWsB   [Very Strong]
   2. Tj$7xNcAeK!4pYqM   [Very Strong]
   3. bQ&3hLwFuZ@8rVdN   [Very Strong]
```

```
  Password : MyPassword123!
  Strength : Good  (4/6)
  Entropy  : 65.5 bits
  Tips     :
    • Use at least 16 characters
```

---

## Strength Scoring

| Score | Label |
|-------|-------|
| 6/6 | Very Strong |
| 5/6 | Strong |
| 4/6 | Good |
| 3/6 | Fair |
| ≤2/6 | Weak |

---

## Zero Dependencies

Standard library only — `secrets`, `string`, `re`, `math`.

---

*Part of [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol) · Project #09*

## Install

```bash
pip install manzi-password-generator
password-generator --help
```

Prebuilt wheels and sdists are attached to every GitHub Release. `publish.yml` ships the package to PyPI via Trusted Publishing (no API token).
