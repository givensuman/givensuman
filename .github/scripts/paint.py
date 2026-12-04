"""Spell GIVEN across the last 53 weeks of the contribution graph.

Writes the commits to ./my-history, using fake-git-history one day at a time.
"""

import datetime as dt
import os
import sys

from fake_git_history.cli import FakeGitHistory

LETTERS = {
    "G": [".###", "#...", "#.##", "#..#", ".###"],
    "I": ["###", ".#.", ".#.", ".#.", "###"],
    "V": ["#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "E": ["####", "#...", "###.", "#...", "####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#"],
}
PER_DAY = os.environ.get("PER_DAY", "40")


def pixel_dates(today):
    rows = [".".join(LETTERS[c][r] for c in "GIVEN") for r in range(5)]
    # The graph's columns start on Sunday, and the last one is the current week
    sunday = today - dt.timedelta(days=(today.weekday() + 1) % 7)
    first = sunday - dt.timedelta(weeks=52)
    left = (53 - len(rows[0])) // 2
    for x in range(len(rows[0])):
        for y, row in enumerate(rows):
            if row[x] == "#":
                yield first + dt.timedelta(weeks=left + x, days=y + 1)


def main():
    root = os.getcwd()
    for day in pixel_dates(dt.date.today()):
        history = FakeGitHistory()
        history.set_start_date(day.strftime("%d/%m/%Y"))
        history.set_end_date(day.strftime("%d/%m/%Y"))
        history.set_start_time("11:00:00")
        history.set_end_time("13:00:00")
        history.set_time_zone("+0000")
        history.set_commit_per_day(PER_DAY)
        history.run()
        os.chdir(root)


if __name__ == "__main__":
    sys.exit(main())
