# Architecture

One MicroPython script, `main.py`, with a few PC tools beside it that run the same script.

## Rules it keeps

- **`main.py` stands alone.** It imports only MicroPython's own modules and Pimoroni's
  `galactic` and `picographics`, so installing it is copying one file.
- **Settings at the top.** Speeds, colours, pictures and text are named settings above the
  code.
- **Every pen is made once, at the start.** No frame creates one.
- **Nothing is drawn off the display.** Sprites and text skip any pixel outside 53 x 11, so
  the sleigh and the message can slide on and off. The preview's stand-in display fails on
  a pixel that is off it.
- **The tools never copy the script.** The preview and the pictures come from running
  `main.py` itself.

## One frame

`main()` is a single loop. Each pass reads the brightness buttons, clears the display and
draws back to front, so later things cover earlier ones:

1. Falling snow, then the ground.
2. Either the scene (sleigh, trees and their lights, Santa) or the scrolling message.

It then puts the frame on the LEDs and sleeps for `FRAME_MS`. The scene gives way to the
message once the sleigh has left the display; the message gives way to the scene once it
has scrolled off.

## The parts

- `draw_sprite()`: draws a text picture, one character for each LED.
- `DANCE`: Santa's poses in order, each with how far he shifts.
- `new_lights()`: picks which tree needles are lit and in what colour.
- `build_message()`: turns the message into lit pixels from `FONT`, once, at the start.

## The PC tools

`preview/runner.py` puts `preview/stubs/` ahead of everything else on the import path,
replaces MicroPython's sleep with one that does not wait and runs `main.py` until it has the
number of frames asked for. `preview.py` prints those frames; `render.py` draws them as LEDs.

See also [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md), [DEVELOPMENT.md](DEVELOPMENT.md)
and [TESTING.md](TESTING.md).
