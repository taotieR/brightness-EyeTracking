"""Checks for the portable demo. No PsychoPy import or tracker needed."""

# FakeWindow dispatches callbacks on the next simulated flip.
import unittest
from types import SimpleNamespace

from experiment import rectangle, trials, present
from eyetracking import MarkerLog
from functions import obj2pix, withinBox


class FakeWindow:
    size = (1600, 900)

    def __init__(self):
        self.pending = []
        self.frame = 0

    def callOnFlip(self, function, *args):
        self.pending.append((function, args))

    def flip(self):
        self.frame += 1
        for function, args in self.pending:
            function(*args)
        self.pending.clear()


class DemoTests(unittest.TestCase):
    def test_balanced_reproducible_schedule(self):
        plan = list(trials(42))
        self.assertEqual(plan, list(trials(42)))
        self.assertEqual(sorted(v for _, v, _ in plan), [-0.25] * 3 + [0.25] * 3)
        for _, _, pos in plan:
            self.assertTrue(all(abs(v) <= 0.04 for v in pos))

    def test_height_coordinates(self):
        self.assertEqual(obj2pix(rectangle((0, 0)), FakeWindow()),
                         (710, 360, 890, 540))
        self.assertEqual(obj2pix(rectangle((0.1, 0.1)), FakeWindow()),
                         (800, 270, 980, 450))

    def test_norm_coordinates(self):
        obj = SimpleNamespace(units="norm", size=(0.5, 0.5), pos=(0, 0))
        self.assertEqual(obj2pix(obj, FakeWindow()), (600, 337, 1000, 562))

    def test_inclusive_edges(self):
        box = (10, 20, 30, 40)
        self.assertTrue(withinBox((30, 40), box))
        self.assertFalse(withinBox((9, 20), box))

    def test_markers_follow_flips(self):
        win = FakeWindow()
        messages = []
        log = MarkerLog(lambda msg: messages.append((win.frame, msg)))
        shape = SimpleNamespace(draw=lambda: None)
        present(win, log, 1, "reference", shape, 30)
        self.assertEqual(messages, [(1, "reference_starts trial=1"),
                                    (31, "reference_ends trial=1")])


if __name__ == "__main__":
    unittest.main()
