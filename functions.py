"""Selected routines from my master's project (Zurui Zhang).

Original logic preserved. Imports, spacing and comments have been
trimmed for this standalone extract. Call obj2pix with an axis-aligned
rectangle in 'height' or 'norm' units. Returned edges use a top-left
pixel origin. The historical implementation truncates to integers.
"""

import random


def agLocation():
    x = random.uniform(-0.04, 0.04)
    y = random.uniform(-0.04, 0.04)

    location = [x, y]
    return location


def obj2pix(obj, win):
    scrW, scrH = win.size
    w, h = obj.size
    u, v = obj.pos
    if obj.units == 'height':
        x = int((u - w/2.0) * scrH + scrW/2.0)
        y = int((v + h/2.0) * scrH * -1 + scrH/2.0)
        x1 = int((u + w/2.0) * scrH + scrW/2.0)
        y1 = int((v - h/2.0) * scrH * -1 + scrH/2.0)
        w = int(w * scrH)
        h = int(h * scrH)
    elif  obj.units == 'norm':
        x = int((u - w/2.0) * (scrW/2.0) + scrW/2.0)
        y = int((v + h/2.0) * (scrH/2.0) * -1 + scrH/2.0)
        x1 = int((u + w/2.0) * (scrW/2.0) + scrW/2.0)
        y1 = int((v - h/2.0) * (scrH/2.0) * -1 + scrH/2.0)
        w = int(w * scrW/2.0)
        h = int(h * scrH/2.0)
    return x, y, x1, y1


def withinBox(fixation, AOI):
    # AOI is a tuple of left, top, right and bottom edges in pixels.
    bufferZone = 0

    isInBox = (
        fixation[0] >= (AOI[0] - bufferZone)
        and fixation[0] <= (AOI[2] + bufferZone)
        and fixation[1] >= (AOI[1] - bufferZone)
        and fixation[1] <= (AOI[3] + bufferZone)
    )
    if isInBox:
        print("HIT!")
    return isInBox
