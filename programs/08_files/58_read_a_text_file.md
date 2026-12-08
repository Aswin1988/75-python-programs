# 58. Read a Text File

## Goal
Read a Text File.

## How it works
read_text loads the contents of a text file.

## Code
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.txt"
    path.write_text("Practice daily", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))
```

## Run it
```bash
python programs/08_files/58_read_a_text_file.py
```

## Example output
The output below excludes input prompts.

```text
Practice daily
```

## Try it yourself
Read multiple lines.
