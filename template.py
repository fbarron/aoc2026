import sys
import time
from pathlib import Path

HERE = Path(__file__).parent


def parse(text: str):
    return text.splitlines()


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    # `python solution.py`        -> example + real input
    # `python solution.py ex`     -> example only
    files = ["example.txt"] if "ex" in sys.argv[1:] else ["example.txt", "input.txt"]
    for name in files:
        path = HERE / name
        if not path.exists() or not path.read_text().strip():
            print(f"[{name}] missing/empty - skipping")
            continue
        print(f"== {name} ==")
        text = path.read_text().rstrip("\n")
        for i, fn in enumerate((part1, part2), 1):
            t = time.perf_counter()
            ans = fn(parse(text))
            print(f"  part {i}: {ans}   ({(time.perf_counter() - t) * 1000:.1f} ms)")
