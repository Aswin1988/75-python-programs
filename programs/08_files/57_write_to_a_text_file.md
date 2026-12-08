# 57. Write to a Text File

## Goal
Write to a Text File.

## How it works
TemporaryDirectory creates a disposable location; write_text writes text.

## Code
```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text("Hello Python", encoding="utf-8")
    print("Saved:", path.read_text(encoding="utf-8"))
```

## Run it
```bash
python programs/08_files/57_write_to_a_text_file.py
```

## Example output
The output below excludes input prompts.

```text
Saved: Hello Python
```

## Try it yourself
Write a second line.
