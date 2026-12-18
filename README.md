# brightness-EyeTracking
A Python-based experimental demonstration of visual perception using PsychoPy, featuring stimulus randomisation, coordinate transformation, and eye-tracking event marking.

**Zurui Zhang** | Experimental psychology & Python

When a stimulus moves slightly between trials, its screen coordinates change too.
How can we tell whether a gaze point still falls inside it? This small demo
connects three parts of an eye-tracking task: placing a stimulus, calculating its
pixel boundaries and marking when it appears and disappears.

## Try it

From the repository directory, run these commands with Python 3.9 or later.

```bash
python experiment.py
python -m unittest -v
```

The default preview uses the standard library. It prints six trial summaries
and 24 simulated events. Each synthetic gaze point sits at the centre of the
second square, so the original helper prints `HIT!` on every trial.
Try `python experiment.py --seed 7` to change the sequence.

For the visual task, use a Python environment with PsychoPy installed.

```bash
python experiment.py --play
```

Press **Space** to start. Compare two grey squares, then press **1** if the
first looked brighter or **2** if the second did. **Esc** exits at a prompt.
The terminal shows correctness, comparison bounds and host event times.
The demo writes no response files and needs no tracker or stimulus downloads.

## One trial

| Stage | What appears | Duration |
| --- | --- | --- |
| Lead-in | Blank background | 24 frames |
| Reference | Centred grey square | 30 frames |
| Gap | Blank background | 12 frames |
| Comparison | Lighter or darker square with a small position shift | 30 frames |
| Response | Which square was brighter? | Until keypress |

At 60 Hz, 30 frames correspond to 500 ms if no frames are dropped. The demo
uses relative RGB levels. It does not measure luminance or validate hardware
timing.

## A coordinate check

On a 1600 x 900 screen, a centred square with side length 0.20 in PsychoPy
height units spans 180 pixels. Its top-left corner is (710, 360) and its
bottom-right corner is (890, 540). Positive PsychoPy y points up, while tracker
pixel y increases downwards. The helper truncates edges to integers and
includes points on the boundary.

## Code and authorship

| File | What to look for |
| --- | --- |
| [functions.py](functions.py) | My original placement, pixel conversion and point-in-box functions, lightly edited for presentation. |
| [experiment.py](experiment.py) | A new six-trial demonstration using generated squares. |
| [eyetracking.py](eyetracking.py) | A new flip callback and event logger with an optional message sink. |
| [test_experiment.py](test_experiment.py) | Geometry, trial balance, reproducibility and event ordering checks. |

I wrote the selected functions during my master's research. The original study
used PsychoPy Builder, and I adapted SR Research examples for EyeLink setup,
calibration and recording. This repository excludes the original Builder
export, vendor code, research stimuli, condition tables and participant data.

I used AI assistance to prepare the standalone demonstration, tests and
documentation. The demo reuses the original event names. It schedules markers
on display flips, whereas the original task checked component status.
The point-in-box check illustrates the helper with synthetic input. It was
not used to gate stimulus presentation in the original trial loop.

## Scope

The preview checks event order only. In visual mode, timestamps come from the
host clock. The optional callback accepts a message string and assumes the
caller manages the recording session. Neither mode connects to an EyeLink
device or collects gaze samples. Validate timing and calibration separately
before adapting this demonstration for research.
