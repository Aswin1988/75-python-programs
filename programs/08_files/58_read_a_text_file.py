"""Read a Text File."""

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.txt"
    path.write_text("Practice daily", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))
