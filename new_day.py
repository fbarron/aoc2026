"""Create a folder for a day and (optionally) download your puzzle input.

Usage:
    python new_day.py         # today's day (in December)
    python new_day.py 5       # day 5

To auto-download inputs, put your adventofcode.com session cookie in a file
called `.session` next to this script (it is git-ignored). Get it from your
browser dev tools -> Application/Storage -> Cookies -> `session`.
"""
import shutil
import sys
import urllib.request
from datetime import date
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).parent


def fetch_input(day: int) -> str | None:
    session_file = ROOT / ".session"
    if not session_file.exists():
        return None
    if not session_file.read_text().strip():
        print(".session is empty - paste your cookie value into it and save")
        return None
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={session_file.read_text().strip()}",
            # The AoC creator asks automated tools to identify themselves.
            # Feel free to add your own contact info / repo URL here.
            "User-Agent": "personal aoc2026 input fetcher (python urllib)",
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.read().decode()
    except Exception as e:  # puzzle not unlocked yet, bad cookie, etc.
        print(f"Couldn't fetch input: {e}")
        return None


def main() -> None:
    day = int(sys.argv[1]) if len(sys.argv) > 1 else date.today().day
    folder = ROOT / f"day{day:02d}"
    folder.mkdir(exist_ok=True)

    sol = folder / "solution.py"
    if not sol.exists():
        shutil.copy(ROOT / "template.py", sol)
    (folder / "example.txt").touch()

    inp = folder / "input.txt"
    if not inp.exists() or not inp.read_text().strip():
        text = fetch_input(day)
        if text:
            inp.write_text(text)
            print("Downloaded input.txt")
        else:
            inp.touch()
            print("Paste your input into input.txt")

    print(f"Ready: {sol}")
    print(f"Paste the example into {folder / 'example.txt'}, then: python {sol.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
