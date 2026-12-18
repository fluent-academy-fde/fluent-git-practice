"""問い合わせの一覧を表示する。"""
import csv
import sys
from pathlib import Path

HEADING = "問い合わせ一覧"
DATA = Path(__file__).parent / "data" / "inquiries.csv"


def load(path=DATA):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def title(rows):
    return f"{HEADING}（{len(rows)}件）"


def render(rows):
    lines = [title(rows)]
    for row in rows:
        lines.append(f"{row['received']}  {row['channel']:<5}  {row['subject']}")

    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(render(load()))
