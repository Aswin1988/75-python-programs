"""Write to a Text File."""

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text("Hello Python", encoding="utf-8")
    print("Saved:", path.read_text(encoding="utf-8"))
