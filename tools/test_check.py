"""在离线环境运行 python3 -B tools/test_check.py，不访问真实硬件。"""
import unittest
from unittest.mock import patch
import check


class Measurement(unittest.TestCase):
    def setUp(self):
        self.a = dict(at=10, now=72_937_000, full=76_000_000, cell="BAT0",
                      unit="µWh", success=10, fail=0)
        self.b = dict(self.a, at=3239.14, now=72_467_000, success=11, hw=3209250000)

    def output(self, **changes):
        return " ".join(check.compare(self.a, dict(self.b, **changes)))

    def test_reference(self):
        for value in ("0.62 个百分点", "0.52 W", "99.4%"):
            self.assertIn(value, self.output())

    def test_unchanged_reading(self):
        report = self.output(now=self.a["now"])
        self.assertIn("计量精度", report)
        self.assertNotIn(" W", report)

    def test_percent_only(self):
        self.a.update(unit="%", now=80, full=100)
        report = self.output(unit="%", now=78, full=100)
        self.assertIn("2.00 个百分点", report)
        self.assertNotIn(" W", report)

    def test_bad_measurements(self):
        for change in (dict(now=80_000_000), dict(at=10), dict(cell="BAT1"),
                       dict(unit="%"), dict(now=-1)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.output(**change)

    def test_inconclusive_counters(self):
        for change in (dict(success=10), dict(success=12), dict(fail=1),
                       dict(hw=0), dict(hw=None), dict(hw=4000000000)):
            with self.subTest(change=change):
                self.assertIn("无法确认", self.output(**change))

    def test_manual_trigger(self):
        with patch.object(check.sys, "platform", "linux"), \
                patch.object(check, "snapshot", side_effect=[self.a, self.b]) as read, \
                patch("builtins.input", return_value="") as wait, patch("builtins.print"):
            check.measure()
        wait.assert_called_once()
        self.assertEqual(read.call_count, 2)


if __name__ == "__main__":
    unittest.main()
