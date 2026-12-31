"""Exercise documented float precision through the public rendering API."""
import unittest

from py_markdown_table import markdown_table


class ZeroRoundingTest(unittest.TestCase):
    def test_rounding_precision_and_render_modes(self):
        data = [{"value": 1.2349}, {"value": -2.6}, {"value": 2.5},
                {"value": 7}, {"value": "1.2349"}]
        for mode in ({}, {"compact": True}, {"multiline": {"value": 12}},
                     {"emoji_spacing": "mono"}):
            for precision in (0, 2, None):
                with self.subTest(mode=mode, precision=precision):
                    out = markdown_table(data).set_params(
                        float_rounding=precision, quote=False, row_sep="markdown", **mode
                    ).get_markdown()
                    cells = [line.strip("|").strip() for line in out.splitlines()]
                    expected = (
                        [str(round(row["value"], precision))
                         if precision is not None and isinstance(row["value"], float)
                         else str(row["value"]) for row in data]
                    )
                    self.assertEqual(cells[:1] + cells[2:], ["value", *expected])
                    self.assertEqual(data[0]["value"], 1.2349)
