# 🎄 Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

## 📁 Structure

Each day has its own folder containing the solution and the puzzle input:

```
Advent of Code 2026/
├── Day1/
│   ├── input.txt
│   └── main.py
├── Day2/
│   ├── input.txt
│   └── main.py
├── LICENSE
└── README.md
```

## ▶️ How to run

Requires **Python 3** (tested with 3.10). No external dependencies — standard library only.

The scripts read their input using a relative path (`DayN/input.txt`), so run them **from the repository root**:

```bash
python Day1/main.py
python Day2/main.py
```

## ⭐ Progress

| Day | Puzzle | Approach | Status |
|:---:|--------|----------|:------:|
| 1 | Product of the 3 most frequent IDs | Count occurrences with a dictionary, sort by frequency (descending) and multiply with `math.prod` | ✅ |
| 2 | Product of the 3 least frequent IDs | Same counting as Day 1, sorted by frequency (ascending) | ✅ |

## 📄 License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.
