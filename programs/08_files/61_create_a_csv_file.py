"""Create a CSV File."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "scores.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows([["name", "score"], ["Sam", 85]])
    print(path.read_text(encoding="utf-8").strip())
