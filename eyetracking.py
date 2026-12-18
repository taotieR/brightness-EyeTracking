"""New demo adapter for the event vocabulary of the original experiment.

No hardware connection is opened. A caller managing an active EyeLink
recording can supply tracker.sendMessage as the optional callback.
"""

# Event order can be tested independently of tracker hardware.
import time


class MarkerLog:
    def __init__(self, send=None):
        self.send = send
        self.events = []
        self.origin = time.perf_counter()

    def mark(self, trial, name):
        """Record host time in seconds. This is not a gaze sample."""
        elapsed = time.perf_counter() - self.origin
        self.events.append((trial, name, elapsed))
        if self.send is not None:
            self.send(f"{name} trial={trial}")

    def on_flip(self, window, trial, name):
        window.callOnFlip(self.mark, trial, name)
