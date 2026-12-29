# Testing

There is no automated test suite. The check is the PC preview, which runs the real
`main.py` for as many frames as it is given.

## The check

From the repository root, with Python 3 on the PC:

```powershell
python preview/preview.py 700
```

It passes when the exit code is `0`. PowerShell shows it with:

```powershell
$LASTEXITCODE
```

700 frames is two whole cycles of scene and message and the start of a third.

## What it catches

- Any error raised by the script in that time.
- A pixel drawn off the display or at a position that is not a whole number.
- A colour with a part outside 0 to 255.
- A picture that is wrong, by printing frames and looking:
  `python preview/preview.py 700 60 185 330`.

Snow and tree lights are random, so each run differs. Run it a few times after changing
either of them.

## What it cannot catch

- Anything ordinary Python accepts but MicroPython does not.
- Colours, brightness and speed as they look on the LEDs.
- Memory use on the board.
- The brightness buttons, which the stand-in never presses.

Those need a real board.

See also [DEVELOPMENT.md](DEVELOPMENT.md) and [ARCHITECTURE.md](ARCHITECTURE.md).
