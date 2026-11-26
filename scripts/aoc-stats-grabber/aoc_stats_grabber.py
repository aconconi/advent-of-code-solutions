"""
Plot Advent of Code completion stats: for each selected year, the number of
users who completed both parts of each day, as a fraction of day 1.

Usage:
    python aoc_stats_grabber.py                # all years, 2015 to current
    python aoc_stats_grabber.py 2020 2023-2025 # selected years and ranges
"""

import argparse
import datetime
import json
import re
from pathlib import Path

import matplotlib.pyplot as plt
import requests
import truststore

# Use the OS certificate store, so HTTPS also works behind TLS-inspecting
# corporate proxies whose root certificate is trusted by the system.
truststore.inject_into_ssl()

FIRST_YEAR = 2015
CURRENT_YEAR = datetime.date.today().year
URL_TEMPLATE = "https://adventofcode.com/{}/stats"
USER_AGENT = "aoc-stats-grabber (github.com/aconconi/aoc-stats-grabber)"
CACHE_DIR = Path(__file__).parent / "cache"
STATS_EXPR = re.compile(
    r'<a href="/\d+/day/(\d+)">\s*\d+\s*'
    r'<span class="stats-both">\s*(\d+)\s*</span>\s*'
    r'<span class="stats-firstonly">\s*(\d+)\s*</span>'
)


def parse_years(args: list[str]) -> list[int]:
    if not args:
        return list(range(FIRST_YEAR, CURRENT_YEAR + 1))
    years = set()
    for arg in args:
        first, _, last = arg.partition("-")
        try:
            first, last = int(first), int(last or first)
        except ValueError:
            raise SystemExit(f"Invalid year or range: {arg!r}")
        if not FIRST_YEAR <= first <= last <= CURRENT_YEAR:
            raise SystemExit(
                f"Years must be between {FIRST_YEAR} and {CURRENT_YEAR}: {arg!r}"
            )
        years.update(range(first, last + 1))
    return sorted(years)


def fetch_stats(year: int) -> dict[int, tuple[int, int]]:
    """Return {day: (both_parts, first_part_only)} for the given year."""
    url = URL_TEMPLATE.format(year)
    res = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
    if res.status_code != 200:
        raise RuntimeError(f"Bad response {res.status_code} from {url}.")
    return {
        int(day): (int(both), int(first_only))
        for day, both, first_only in STATS_EXPR.findall(res.text)
    }


def get_stats(year: int) -> dict[int, tuple[int, int]]:
    """Fetch stats, caching past years (their stats are essentially final)."""
    cache_file = CACHE_DIR / f"{year}.json"
    if year < CURRENT_YEAR and cache_file.exists():
        cached = json.loads(cache_file.read_text())
        return {int(day): tuple(counts) for day, counts in cached.items()}
    stats = fetch_stats(year)
    if year < CURRENT_YEAR and stats:
        CACHE_DIR.mkdir(exist_ok=True)
        cache_file.write_text(json.dumps(stats))
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "years",
        nargs="*",
        help="years (e.g. 2020) or ranges (e.g. 2020-2023); default: all",
    )
    years = parse_years(parser.parse_args().years)

    stats = {}
    for year in years:
        year_stats = get_stats(year)
        if year_stats:
            stats[year] = year_stats
        else:
            print(f"No stats for {year} yet, skipping.")
    if not stats:
        raise SystemExit("Nothing to plot.")

    colors = plt.cm.viridis([i / max(len(stats) - 1, 1) for i in range(len(stats))])
    for (year, year_stats), color in zip(stats.items(), colors):
        days = sorted(year_stats)
        day1_total = year_stats[days[0]][0]
        fractions = [year_stats[day][0] / day1_total for day in days]
        plt.plot(days, fractions, marker="o", markersize=3, label=year, color=color)

    max_day = max(max(year_stats) for year_stats in stats.values())
    plt.xlim(1, max_day)
    plt.ylim(0, 1)
    plt.xticks(range(1, max_day + 1))
    plt.legend()
    plt.title("Advent of Code: users completing both parts, by day")
    plt.ylabel("Fraction of day 1 completions")
    plt.xlabel("Day")
    plt.show()


if __name__ == "__main__":
    main()
