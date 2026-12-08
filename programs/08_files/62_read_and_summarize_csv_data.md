# 62. Read and Summarize CSV Data

## Goal
Read and Summarize CSV Data.

## How it works
DictReader reads named columns; int converts numeric text.

## Code
```python
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "scores.csv"
    path.write_text("name,score\nSam,85\nMira,95\n", encoding="utf-8")
    with path.open(encoding="utf-8", newline="") as file:
        scores = [int(row["score"]) for row in csv.DictReader(file)]
    print("Average:", sum(scores) / len(scores))
```

## Run it
```bash
python programs/08_files/62_read_and_summarize_csv_data.py
```

## Example output
The output below excludes input prompts.

```text
Average: 90.0
```

## Try it yourself
Add another score.
