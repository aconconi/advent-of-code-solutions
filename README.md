# My solutions for [Advent of Code](https://adventofcode.com)

> [Advent of Code](https://adventofcode.com/about) is an Advent calendar of small programming puzzles created by [Eric Wastl](https://was.tl/).

My solutions are written in Python, one folder per year.
Over the years, I have progressively improved the code, e.g. to include type checks and tests.

| Year                   | Days solved |
| ---------------------: | ----------: |
| [2015](2015/README.md) |           3 |
| [2018](2018/README.md) |          15 |
| [2019](2019/README.md) |          25 |
| [2020](2020/README.md) |          25 |
| [2021](2021/README.md) |          19 |
| [2022](2022/README.md) |          25 |
| [2023](2023/README.md) |          20 |
| [2024](2024/README.md) |          25 |
| [2025](2025/README.md) |          12 |
| [2026](2026/README.md) |           - |

## Layout

- `YYYY/aocYYYY_dayNN.py`: the solution for one day.
  Alternative solutions have a suffix (`_v2`, `_v3`, …).
  Each file prints `Day NN Part 1:` / `Day NN Part 2:` followed by the answers, and most include pytest tests based on the puzzle examples.
- `YYYY/data`: a symlink into the private data repository (see below).
- `templates/template.py`: the starting point for a new day.
- `scripts/`: helper scripts, including `aoc-stats-grabber`, which plots the global completion statistics of each year.

## Puzzle inputs

Puzzle inputs are not included, as [requested by the author of Advent of Code](https://adventofcode.com/about#faq_copying).
They live in a separate private repository, `advent-of-code-data-all-years`, expected next to this one and linked through the `advent-of-code-data-all-years` symlink at the root.

## Running

The project uses [uv](https://docs.astral.sh/uv/) and Python 3.14:

```sh
uv sync                              # create the environment
cd 2024
uv run python aoc2024_day01.py       # run one day
uv run pytest                        # run the tests of that year
```

Solutions read their input from `data/` relative to the current folder, so run them from inside the year folder.

[pre-commit](https://pre-commit.com/) hooks format and check the committed files with `ruff` and `ty`.
Enable them once with `uv run pre-commit install`.

## History

Each year started as a separate repository; they were merged here in 2026 with their history.
The tooling changed over the years:

| Years     | Tooling                                                             |
| :-------- | :------------------------------------------------------------------ |
| 2018–2019 | Plain scripts; `unittest` for the 2019 Intcode computer             |
| 2020      | `pytest`                                                            |
| 2021      | `pytest`, formatting with `black` and `isort`                       |
| 2022      | `pre-commit` with `black`, `isort`, `flake8`, `pylint` and `pytest` |
| 2023–2024 | `pytest`                                                            |
| 2025      | `uv`, `ruff`, `ty` and `pre-commit`                                 |
| 2026      | This repository: shared `uv` project, `ruff` and `ty` for all years |

When the years were merged, the code was also aligned (same output format, entry points under `if __name__ == "__main__":`, formatting with `ruff`, and fixes for code that no longer ran on recent Python versions).

## License

[Unlicense](UNLICENSE): public domain.
