# My solutions for [Advent of Code](https://adventofcode.com)

> [Advent of Code](https://adventofcode.com/about) is an Advent calendar of small programming puzzles created by [Eric Wastl](https://was.tl/).

My solutions are written in Python, one folder per year.
In some cases, when I got stuck, I based my solutions on hints I found online, starting with the solutions megathread on Reddit.

Each year's README lists its puzzles and solutions:
[2015](2015/README.md) ·
[2018](2018/README.md) ·
[2019](2019/README.md) ·
[2020](2020/README.md) ·
[2021](2021/README.md) ·
[2022](2022/README.md) ·
[2023](2023/README.md) ·
[2024](2024/README.md) ·
[2025](2025/README.md) ·
[2026](2026/README.md)

## Layout

- `YYYY/aocYYYY_dayNN.py`: the solution for one day.
  Alternative solutions have a suffix (`_v2`, `_v3`, …).
  Each file prints `Day NN Part 1:` / `Day NN Part 2:` followed by the answers, and most include pytest tests based on the puzzle examples.
- `YYYY/data`: a symlink into the private data repository (see below).
- `templates/template.py`: the starting point for a new day.
- `scripts/`: helper scripts, including `aoc-stats-grabber`, which plots the global completion statistics of each year.

## Puzzle inputs

Puzzle inputs are not included, as [requested by the author of Advent of Code](https://adventofcode.com/about#faq_copying).
I keep them in a separate private repository, `advent-of-code-data-all-years`, expected next to this one and linked through the `advent-of-code-data-all-years` symlink at the root.

## Running

The project uses [uv](https://docs.astral.sh/uv/) and Python 3.14:

```sh
uv sync                              # create the environment
cd 2026
uv run python aoc2026_day01.py       # run one day
uv run pytest                        # run the tests of that year
```

Solutions read their input from `data/` relative to the current folder, so run them from inside the year folder.

[pre-commit](https://pre-commit.com/) hooks format and check the committed files with `ruff` and `ty`.
Enable them once with `uv run pre-commit install`.

## History

Each year started as a separate repository, then, in 2026, I decided to merge all my yearly solutions into this single repo, with their history preserved.
Over time, I have also progressively improved the code, e.g., by adding type checks and tests.
I have also changed the tooling over the years, experimenting with various setups:

| Years     | Tooling                                                             |
| :-------- | :------------------------------------------------------------------ |
| 2018–2019 | Plain scripts; `unittest` for the 2019 Intcode computer             |
| 2020      | `pytest`                                                            |
| 2021      | `pytest`, formatting with `black` and `isort`                       |
| 2022      | `pre-commit` with `black`, `isort`, `flake8`, `pylint` and `pytest` |
| 2023–2024 | `pytest`                                                            |
| 2025      | `uv`, `ruff`, `ty` and `pre-commit`                                 |
| 2026      | Shared `uv` project, `ruff` and `ty` for all years |

When I combined the years, I also somehow aligned the code (e.g. same output format, entry points under `if __name__ == "__main__":`, formatting with `ruff`, and fixes for code that no longer ran on recent Python versions).
Each year still runs independently of the others.

## License

[Unlicense](UNLICENSE): public domain.
