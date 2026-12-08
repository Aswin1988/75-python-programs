"""Read and Summarize CSV Data."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "scores.csv"
    path.write_text("name,score\nSam,85\nMira,95\n", encoding="utf-8")
    with path.open(encoding="utf-8", newline="") as file:
        scores = [int(row["score"]) for row in csv.DictReader(file)]
    print("Average:", sum(scores) / len(scores))
