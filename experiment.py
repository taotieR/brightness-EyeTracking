"""Two-interval brightness task. Run without arguments for a text demo."""

# The preview and visual task share the same seeded schedule.
import argparse
import random
from types import SimpleNamespace

from eyetracking import MarkerLog
from functions import agLocation, obj2pix, withinBox


def trials(seed):
    """Balance which interval is brighter and jitter the second location."""
    random.seed(seed)  # agLocation uses the standard random module
    levels = [-0.25, 0.25] * 3
    random.shuffle(levels)
    for number, level in enumerate(levels, 1):
        yield number, level, tuple(agLocation())


def rectangle(position):
    return SimpleNamespace(units="height", size=(0.20, 0.20), pos=position)


def preview(seed):
    """Inspect geometry and event order using a simulated screen and gaze."""
    screen = SimpleNamespace(size=(1600, 900))
    log = MarkerLog()
    for trial, level, position in trials(seed):
        bounds = obj2pix(rectangle(position), screen)
        left, top, right, bottom = bounds
        point = ((left + right) / 2, (top + bottom) / 2)
        for name in ("reference_starts", "reference_ends",
                     "comparison_starts", "comparison_ends"):
            log.mark(trial, name)
        print(f"Trial {trial} | level {level:+.2f} | bounds {bounds}")
        if not withinBox(point, bounds):
            raise ValueError("The synthetic centre fell outside the box")
    print(f"{len(log.events)} simulated events. No participant data collected.")


def present(win, log, trial, name, shape, frames):
    log.on_flip(win, trial, name + "_starts")
    for _ in range(frames):
        shape.draw()
        win.flip()
    log.on_flip(win, trial, name + "_ends")
    win.flip()  # first blank frame


def play(seed):
    from psychopy import event, visual

    win = visual.Window(size=(960, 640), fullscr=False, units="height",
                        color=(-0.6,) * 3, allowGUI=True)
    try:
        log = MarkerLog()
        prompt = visual.TextStim(win, height=0.034, wrapWidth=1.2)
        patch = visual.Rect(win, width=0.20, height=0.20, lineColor=None)
        prompt.text = ("Which square is brighter?\n\n"
                       "1 = first     2 = second\n\n"
                       "Space to start     Esc to leave at a prompt")
        prompt.draw()
        win.flip()
        if event.waitKeys(keyList=["space", "escape"])[0] == "escape":
            return
        for trial, level, position in trials(seed):
            for _ in range(24):
                win.flip()
            patch.pos = (0, 0)
            patch.fillColor = (0.0,) * 3
            present(win, log, trial, "reference", patch, 30)
            for _ in range(11):
                win.flip()
            patch.pos = position
            patch.fillColor = (level,) * 3
            bounds = obj2pix(patch, win)
            present(win, log, trial, "comparison", patch, 30)
            prompt.text = f"{trial} / 6     Brighter square?     1 or 2"
            prompt.draw()
            win.flip()
            key = event.waitKeys(keyList=["1", "2", "escape"])[0]
            if key == "escape":
                return
            correct = key == ("2" if level > 0 else "1")
            print(f"Trial {trial}: correct={correct}, bounds={bounds}")
            for _, name, seconds in log.events[-4:]:
                print(f"  {seconds:.4f} s  {name}")
        prompt.text = "Complete. Press Space to close."
        prompt.draw()
        win.flip()
        event.waitKeys(keyList=["space", "escape"])
    finally:
        win.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--play", action="store_true", help="Open PsychoPy")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    (play if args.play else preview)(args.seed)
