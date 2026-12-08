"""Count Lines in a File."""

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "sample.txt"
    path.write_text("one\ntwo\nthree\n", encoding="utf-8")
    print(len(path.read_text(encoding="utf-8").splitlines()))
