# Balanced Lotto Ticket Generator (6/49 + Superzahl)

Generate **statistically balanced** lottery tickets for German-style **6 aus 49** plus **Superzahl (0–9)**.

⚠️ **Important:** This project does **not** improve your odds. Every combination has the same probability of winning.
“Balanced” here means the tickets follow common structural heuristics (even/odd, low/high, typical sums) to avoid extreme-looking patterns.

## What “balanced” means (heuristics)

Each generated ticket aims for:
- **3 low numbers (1–24)** and **3 high numbers (25–49)**
- **3 even** and **3 odd**
- Random **Superzahl 0–9**
- Numbers are sorted ascending

## Quick start

### Requirements
- Python **3.8+**
- No external dependencies

### Run
```bash
python balanced_lottery_generator.py
```
You will be prompted for how many tickets to generate (default: 2).

## Example output
```text
Balanced Lottery Ticket Generator (6/49 + Superzahl)
--------------------------------------------------
How many tickets do you want to generate? (default 2):
Ticket 1: [7, 14, 22, 31, 38, 45] | Superzahl: 6
Ticket 2: [5, 18, 23, 34, 41, 48] | Superzahl: 2
```

## How it works (short explanation)

The script repeatedly samples:
- 3 numbers from **1–24**
- 3 numbers from **25–49**
until the combined set has exactly **3 even** numbers (therefore also 3 odd).

## Notes on randomness

Python’s `random` module is used and is suitable for simple simulation and ticket generation.
If you need stronger randomness (e.g., cryptographic), replace it with Python’s `secrets` module.

## Project structure

```
balanced-lotto-tickets/
├─ balanced_lottery_generator.py
├─ README.md
├─ LICENSE
└─ .gitignore
```

## License

MIT — see [LICENSE](LICENSE).

---

### Suggested GitHub repo description
**“Generate statistically balanced 6/49 + Superzahl lottery tickets (3 low/3 high, 3 even/3 odd). No dependencies.”**

### Suggested topics
`python` `lottery` `simulation` `random` `statistics` `cli`
