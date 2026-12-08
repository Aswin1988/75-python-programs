# 59. Count Lines in a File

## Goal
Count Lines in a File.

## How it works
splitlines separates text into individual lines.

## Code
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.txt"
    path.write_text("one\ntwo\nthree\n", encoding="utf-8")
    print(len(path.read_text(encoding="utf-8").splitlines()))
```

## Run it
```bash
python programs/08_files/59_count_lines_in_a_file.py
```

## Example output
The output below excludes input prompts.

```text
3
```

## Try it yourself
Try an empty file.
