import io
import json
import os
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from fisa_an.cli import main
from fisa_an.core import run

ROOT = Path(__file__).resolve().parents[1]


class Tests(unittest.TestCase):
    def test_sums(self):
        months = [{"id": "a", "share": 0.25}, {"id": "b", "share": 0.75}]
        result = run({"kwp": 2, "specific_yield": 1000}, {"months": months})
        self.assertEqual(result["annual_kwh"], 2000)
        self.assertEqual(sum(m["kwh"] for m in result["months"]), 2000)

    def test_bad_input(self):
        samples = [
            "{",
            "[]",
            "null",
            "{}",
            '{"kwp": 5}',
            '{"specific_yield": 1300}',
            '{"kwp": null, "specific_yield": 1300}',
            '{"kwp": "x", "specific_yield": 1300}',
        ]
        for raw in samples:
            err = io.StringIO()
            out = io.StringIO()
            with patch("sys.stdin", io.StringIO(raw)):
                with redirect_stdout(out), redirect_stderr(err):
                    code = main([])
            self.assertEqual(code, 2, raw)
            self.assertEqual(out.getvalue(), "", raw)
            body = json.loads(err.getvalue())
            self.assertIn("error", body)
            self.assertTrue(body["error"])
            self.assertNotIn("Traceback", err.getvalue())

        err = io.StringIO()
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["/tmp/fisa-an-no-such-input.json"])
        self.assertEqual(code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("error", json.loads(err.getvalue()))
        self.assertNotIn("Traceback", err.getvalue())

    def test_sample_matches_example(self):
        err = io.StringIO()
        out = io.StringIO()
        old = os.getcwd()
        os.chdir(ROOT)
        try:
            with redirect_stdout(out), redirect_stderr(err):
                code = main([str(ROOT / "examples" / "sample.json")])
        finally:
            os.chdir(old)
        self.assertEqual(code, 0, err.getvalue())
        self.assertEqual(err.getvalue(), "")
        expected = json.loads((ROOT / "examples" / "sample.out.json").read_text(encoding="utf-8"))
        self.assertEqual(json.loads(out.getvalue()), expected)


if __name__ == "__main__":
    unittest.main()
