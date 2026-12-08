# 61. Create a CSV File

## Goal
Create a CSV File.

## How it works
csv.writer writes rows with proper CSV escaping.

## Code
```python
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "scores.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows([["name", "score"], ["Sam", 85]])
    print(path.read_text(encoding="utf-8").strip())
```

## Run it
```bash
python programs/08_files/61_create_a_csv_file.py
```

## Example output
The output below excludes input prompts.

```text
name,score
Sam,85
```

## Try it yourself
Add another row.
