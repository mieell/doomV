import csv
import tempfile
import unittest
from pathlib import Path
from motion import exposure, audit


class MotionTest(unittest.TestCase):
    def test_clocks(self):
        self.assertEqual(exposure(15), (14, 15, False))
        self.assertEqual(exposure(15, fast=[(11, 16)])[0], 15)
        self.assertEqual(exposure(59, block=True)[0], 58)
        for stop in (2, 3, 4):
            for impact in (20, 21):
                times = [exposure(f, impact=impact, stop=stop, smear=2)
                         for f in range(impact-2, impact+stop+1)]
                self.assertEqual(sum(s for _, _, s in times), 2)
                self.assertEqual([p for p, _, _ in times[2:-1]], [impact]*stop)
                self.assertEqual(times[-1][0], impact+stop)

    def test_contacts(self):
        def markers(name, frame):
            target = (0, 0, 0) if name == "foot" else (frame, 0, 0)
            bad = (name, frame) in {("foot", 3), ("grip", 5)}
            return (target[0], .02 if bad else 0, 0), target

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"check.csv"
            with self.assertRaisesRegex(ValueError, "2 failed"):
                audit(path, [("foot", 0, 6), ("grip", 4, 7)], markers, .001)
            with path.open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 9)
            self.assertEqual([(r["contact"], r["frame"]) for r in rows if r["failed"]=="1"],
                             [("foot", "3"), ("grip", "5")])


if __name__ == "__main__":
    unittest.main()
