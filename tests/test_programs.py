import contextlib
import io
import json
from pathlib import Path
import re
import runpy
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "tests/cases.json").read_text(encoding="utf-8"))

class ProgramTests(unittest.TestCase):
    def test_lessons_match_programs_and_samples(self):
        programs = {ROOT / case["path"] for case in CASES}
        self.assertEqual(
            {path.with_suffix(".md") for path in programs},
            set((ROOT / "programs").rglob("*.md")),
        )
        for case in CASES:
            path = ROOT / case["path"]
            with self.subTest(program=path.name):
                lesson = path.with_suffix(".md").read_text(encoding="utf-8")
                snippet, = re.findall(r"```python\n(.*?)\n```", lesson, re.DOTALL)
                source = path.read_text(encoding="utf-8").split("\n", 1)[1]
                self.assertEqual(snippet, source.strip())
                self.assertIn(f"```bash\npython {case['path']}\n```", lesson)

                inputs = re.search(r"^Enter these values in order: (.+)\.$", lesson, re.MULTILINE)
                self.assertEqual(re.findall(r"`([^`]+)`", inputs[1]) if inputs else [], case["inputs"])
                samples = re.findall(r"```text\n(.*?)\n```", lesson, re.DOTALL)
                if path.name.startswith("47_"):
                    self.assertIn("20 random letters and digits", lesson)
                    self.assertEqual(samples, [])
                    continue
                sample, = samples
                if case["mode"] == "regex":
                    self.assertIsNotNone(re.fullmatch(case["expected"], sample))
                elif path.name.startswith("19_"):
                    lines = case["expected"].splitlines()
                    self.assertEqual(sample.splitlines(), [*lines[:2], "...", lines[-1]])
                else:
                    self.assertEqual(sample, case["expected"])

    def test_edge_cases(self):
        examples = [
            (2, [""], "Hello, !"),
            (3, ["-4", "4"], "0"),
            (11, ["0"], "Even"),
            (11, ["-3"], "Odd"),
            (12, ["0"], "Zero"),
            (12, ["1"], "Positive"),
            (14, ["1900"], "Not a leap year"),
            (14, ["2024"], "Leap year"),
            (15, ["-1"], "Invalid score"),
            (15, ["101"], "Invalid score"),
            (15, ["69"], "Needs practice"),
            (15, ["70"], "C"),
            (15, ["80"], "B"),
            (15, ["90"], "A"),
            (15, ["100"], "A"),
            (16, ["17"], "Below example age threshold"),
            (18, ["9"], "Not divisible by both"),
            (18, ["0"], "Divisible by both"),
            (24, ["-5"], "Not prime"),
            (24, ["1"], "Not prime"),
            (24, ["2"], "Prime"),
            (24, ["49"], "Not prime"),
            (60, ["-42"], "-84"),
            (64, [" SCISSORS "], "Tie"),
            (64, ["paper"], "Computer wins"),
            (64, ["lizard"], "Invalid choice"),
            (65, ["oops", "0", "11", "10", " Q "],
             "Enter a whole number\nEnter a number from 1 to 10\n"
             "Enter a number from 1 to 10\nToo high"),
            (69, ["list", "add   ", "add Read a book", "add Write", "list", "quit"],
             "Unknown command\n1. Read a book\n2. Write"),
            (70, ["find Sam", "add Sam", "add Sam 555-0101", "add Sam 555-0102",
                  "find Sam", "quit"], "Not found\nUnknown command\n555-0102"),
            (71, ["balance", "withdraw 1", "deposit 0", "deposit -2", "deposit abc",
                  "transfer 5", "deposit 3", "withdraw 3", "balance", "quit"],
             "Balance: 0\nInsufficient balance\nUse a positive whole amount\n"
             "Use a positive whole amount\nUse a positive whole amount\n"
             "Unknown command\nBalance: 0"),
            (73, ["5", " BLUE "], "Score: 1/2"),
            (75, ["3", "1", "bad", "2", "-3", "q"],
             "Unknown choice\nInvalid number\nDouble: -6"),
        ]
        for number, inputs, expected in examples:
            case = CASES[number - 1]
            with self.subTest(program=case["path"], inputs=inputs):
                make_test(dict(case, inputs=inputs, expected=expected, mode="exact"))(self)

    def test_function_boundaries(self):
        with contextlib.redirect_stdout(io.StringIO()):
            factorial = runpy.run_path(str(ROOT / CASES[45]["path"]))["factorial"]
            score_quiz = runpy.run_path(str(ROOT / CASES[49]["path"]))["score_quiz"]
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        with self.assertRaises(ValueError):
            factorial(-1)
        self.assertEqual(score_quiz([], []), 0)
        with self.assertRaises(ValueError):
            score_quiz(["A"], [])

    def test_manifest(self):
        files = {p.relative_to(ROOT).as_posix() for p in (ROOT / "programs").rglob("*.py")}
        self.assertEqual(len(CASES), 75)
        self.assertEqual(files, {case["path"] for case in CASES})


def make_test(case):
    def test(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=case["inputs"]) as mocked_input:
            with contextlib.redirect_stdout(output):
                runpy.run_path(str(ROOT / case["path"]), run_name="__main__")
        self.assertEqual(mocked_input.call_count, len(case["inputs"]))
        actual = output.getvalue().strip()
        if case["mode"] == "regex":
            self.assertIsNotNone(re.fullmatch(case["expected"], actual))
        else:
            self.assertEqual(actual, case["expected"])
    return test


for index, case in enumerate(CASES, 1):
    setattr(ProgramTests, f"test_{index:02d}", make_test(case))
