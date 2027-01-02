"""Unit tests for the pure functions in validate.py."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from validate import Directives, board_matrix_cases, evaluate, matrix_gaps, parse_directives  # noqa: E402


class ParseDirectivesTest(unittest.TestCase):
    def test_parse_valid_with_asserts(self) -> None:
        text = (
            "# expect: valid\n"
            "# assert-present: platform: pcf8563\n"
            "esphome:\n  name: t\n"
            "# assert-present: rtttl\n"
            "# assert-absent: ssd1306_i2c\n"
        )
        d = parse_directives(text)
        self.assertEqual(d.expect, "valid")
        self.assertEqual(d.present, ["platform: pcf8563", "rtttl"])
        self.assertEqual(d.absent, ["ssd1306_i2c"])
        self.assertEqual(d.errors, [])

    def test_parse_invalid_with_errors(self) -> None:
        d = parse_directives("# expect: invalid\n# expect-error: redefined\n")
        self.assertEqual(d.expect, "invalid")
        self.assertEqual(d.errors, ["redefined"])

    def test_parse_missing_expect_raises(self) -> None:
        with self.assertRaises(ValueError):
            parse_directives("# assert-present: x\n")

    def test_parse_bad_expect_raises(self) -> None:
        with self.assertRaises(ValueError):
            parse_directives("# expect: maybe\n")


class EvaluateTest(unittest.TestCase):
    def test_evaluate_valid_ok(self) -> None:
        d = Directives("valid", [], ["pcf8563"], ["ssd1306"])
        self.assertEqual(evaluate(d, 0, "time:\n  - platform: pcf8563\n"), [])

    def test_evaluate_valid_but_failed(self) -> None:
        msgs = evaluate(Directives("valid", [], [], []), 1, "Failed config")
        self.assertEqual(len(msgs), 1)
        self.assertIn("expected valid", msgs[0])

    def test_evaluate_present_missing(self) -> None:
        msgs = evaluate(Directives("valid", [], ["rtttl"], []), 0, "nothing")
        self.assertEqual(len(msgs), 1)
        self.assertIn("rtttl", msgs[0])

    def test_evaluate_absent_found(self) -> None:
        msgs = evaluate(Directives("valid", [], [], ["ssd1306"]), 0, "ssd1306_i2c")
        self.assertEqual(len(msgs), 1)
        self.assertIn("ssd1306", msgs[0])

    def test_evaluate_invalid_ok(self) -> None:
        d = Directives("invalid", ["redefined"], [], [])
        self.assertEqual(evaluate(d, 1, "ID xiao_i2c redefined!"), [])

    def test_evaluate_invalid_but_passed(self) -> None:
        msgs = evaluate(Directives("invalid", ["x"], [], []), 0, "x")
        self.assertEqual(len(msgs), 1)
        self.assertIn("expected invalid", msgs[0])

    def test_evaluate_invalid_wrong_error(self) -> None:
        msgs = evaluate(Directives("invalid", ["redefined"], [], []), 1, "other error")
        self.assertEqual(len(msgs), 1)
        self.assertIn("redefined", msgs[0])


class BoardMatrixTest(unittest.TestCase):
    def test_every_board_addon_pair(self) -> None:
        cases = board_matrix_cases(["boards/a.yaml", "boards/b.yaml"], ["addons/x.yaml"], {})
        self.assertEqual([c.name for c in cases], ["a+x", "b+x"])
        self.assertTrue(all(c.expect == "valid" for c in cases))
        self.assertIn("../boards/a.yaml", cases[0].text)
        self.assertIn("../addons/x.yaml", cases[0].text)

    def test_rules_add_includes_and_restrict_boards(self) -> None:
        rules = {"addons/x.yaml": {"needs": ["buses/i2c.yaml"], "only": ["boards/b.yaml"], "wifi": False}}
        a, b = board_matrix_cases(["boards/a.yaml", "boards/b.yaml"], ["addons/x.yaml"], rules)
        self.assertEqual(a.expect, "invalid")
        self.assertEqual(b.expect, "valid")
        self.assertIn("../buses/i2c.yaml", b.text)
        self.assertNotIn("wifi:", b.text)

    def test_board_errors_override_supported_board(self) -> None:
        rules = {
            "addons/x.yaml": {
                "only": ["boards/a.yaml", "boards/b.yaml"],
                "error": "unknown pin",
                "board_errors": {"boards/b.yaml": "multiple places"},
            }
        }
        a, b, c = board_matrix_cases(["boards/a.yaml", "boards/b.yaml", "boards/c.yaml"], ["addons/x.yaml"], rules)
        self.assertEqual((a.expect, a.error), ("valid", ""))
        self.assertEqual((b.expect, b.error), ("invalid", "multiple places"))
        self.assertEqual((c.expect, c.error), ("invalid", "unknown pin"))

    def test_wifi_by_default(self) -> None:
        (c,) = board_matrix_cases(["boards/a.yaml"], ["addons/x.yaml"], {})
        self.assertIn("wifi:", c.text)


class MatrixGapsTest(unittest.TestCase):
    def test_matrix_gaps(self) -> None:
        readme = "| C3 | v1 | `boards/a.yaml` | ⚪ |\n"
        self.assertEqual(
            matrix_gaps(readme, ["boards/a.yaml", "addons/b.yaml"]), ["addons/b.yaml"]
        )


if __name__ == "__main__":
    unittest.main()
