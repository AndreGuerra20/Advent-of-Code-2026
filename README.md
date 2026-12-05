# 🎄 Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

## 📁 Structure

Each day has its own folder containing the solution and the puzzle input:

```
Advent of Code 2026/
├── Day1/
│   ├── input.txt
│   ├── part1.py
│   └── part2.py
├── Day2/
│   ├── input.txt
│   ├── part1.py
│   ├── part1_alt.py
│   └── part2.py
├── LICENSE
└── README.md
```

## How to run

Requires **Python 3** (tested with 3.10). No external dependencies — standard library only.

The scripts read their input using a relative path (`DayN/input.txt`), so run them **from the repository root**:

```bash
python Day1/part1.py
python Day1/part2.py
python Day2/part1.py
python Day2/part2.py
```

## Progress

| Day | Puzzle | Approach | Status |
|:---:|--------|----------|:------:|
| 1 | Product of the 3 most frequent IDs | Count occurrences with a dictionary, sort by frequency (descending/ascending) and multiply with `math.prod` or a for loop | ✅ |
| 2 | Distance travelled by a robot over repeating colour waypoints | **Part 1:** walk a repeated `roygbv` string (`part1.py`), or track only the current colour and add the distance to the next target with modular arithmetic (`part1_alt.py`). **Part 2:** the greedy "always move furthest" rule is the same as sorting the program by colour in `rvbgyo` order, so sort once and reuse the part 1 walk | ✅ |

## AI Usage

The puzzle solutions are my own work. I used an AI assistant (Claude) to:

- write and update this README;
- add explanatory comments to the code, such as the explanation of why sorting the program solves Day 2 part 2;

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.
