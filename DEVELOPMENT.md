# Development

How to set up a PC to run, change and check the code in this repo.

## What you need

| Need | Why |
| --- | --- |
| A Pimoroni Galactic Unicorn | The 53 x 11 LED board the code drives, with a Raspberry Pi Pico W or Pico 2 W on the back. |
| A USB data cable | Some micro-USB cables carry power only; Thonny cannot see the board through one. |
| Pimoroni's Galactic Unicorn firmware on the board | The code imports `galactic` and `picographics`, which plain MicroPython does not have. |
| [Thonny](https://thonny.org/) | The editor used to run code on the board and save files to it. |
| Python 3 on the PC (optional) | Only for the preview in `preview/`. |
| [Pillow](https://pypi.org/project/pillow/) on the PC (optional) | Only for redrawing the pictures. |

No compiler, SDK or build step is needed: MicroPython runs `main.py` as it is.

## 1. Put Pimoroni's firmware on the board

Skip this if `import galactic` already works in Thonny's Shell with the board connected.

1. Download the firmware from the
   [pimoroni/unicorn releases](https://github.com/pimoroni/unicorn/releases/latest).
   Pick the file with `galactic` in its name that matches the board on the back:
   `pico_w_galactic` for a Pico W, `pico2_w_galactic` for a Pico 2 W.
2. Take the plain build. The one ending `-with-filesystem` adds Pimoroni's examples and
   **erases every file already on the board**.
3. Hold down the BOOTSEL button on the Pico while plugging the board into the PC.
   A drive appears, called `RPI-RP2` (Pico W) or `RP2350` (Pico 2 W).
4. Drag the `.uf2` onto that drive. The board restarts by itself when the copy finishes.

## 2. Install Thonny

Download it from [thonny.org](https://thonny.org/) and install it.

## 3. Point Thonny at the board (MicroPython, not Local Python)

Thonny starts out running code on the PC with its own desktop Python. That Python
has no `galactic` module; running `main.py` there fails with:

```
ModuleNotFoundError: No module named 'galactic'
```

To run on the board instead:

1. Plug the board in.
2. Click the interpreter name in the bottom right corner of Thonny. Choose
   **MicroPython (Raspberry Pi Pico)**.
3. If it is not offered there: **Tools > Options > Interpreter**; set the interpreter to
   **MicroPython (Raspberry Pi Pico)**; set the port to the board's COM port
   (or let Thonny detect it); press OK.
4. The Shell restarts with a MicroPython banner. The bottom right corner now names
   MicroPython.

If the Shell shows MicroPython but `galactic` still cannot be found, the board has plain
MicroPython on it: go back to step 1.

## 4. Run and install

- **Run once:** open `main.py` in Thonny; press Run (F5). Stop (Ctrl+F2) ends it.
- **Run on every power-up:** File > Save as > Raspberry Pi Pico; name it `main.py`.
  The board runs a file with that name when it starts. This replaces any `main.py`
  already on the board, so save a copy of that one first if you want it back.

## Preview on the PC

`preview/` runs `main.py` with ordinary Python on the PC, using stand-in versions of
Pimoroni's modules (`preview/stubs/`) that record pixels instead of lighting LEDs.
It prints chosen frames as text. Use it to check a change before putting it on
the board:

```powershell
python preview/preview.py 700 60 185 330
```

That runs 700 frames (two whole cycles and the start of a third) and prints three of
them. A clean run ends with `ran 700 frames without error`. The key to the printed
symbols is at the top of `preview/preview.py`.

The preview checks layout and logic only. Colours, brightness and speed can only be
judged on the real LEDs. The stand-ins copy only the parts of Pimoroni's API that
`main.py` uses; a call `main.py` starts making needs adding to them too.

## Redrawing the pictures

`docs/preview.gif`, `docs/preview.png` and `docs/icon.png` are drawn from `main.py`'s own
frames. After changing how the scene looks, draw them again:

```powershell
python -m pip install pillow
```

```powershell
python preview/render.py
```

`preview/scene.py` says which frames are drawn.

## The site and the version

The site is `docs/`, published by GitHub Pages from `main`. `VERSION` is the one place the
version is written. After changing it, stamp it into the site:

```powershell
python stamp_version.py
```

A release is a tag of that version with `main.py` attached; the site's download button
fetches the `main.py` of the latest release.

## Layout

| Path | What it is |
| --- | --- |
| `main.py` | The whole program; the only file that goes on the board. |
| `preview/preview.py` | Runs `main.py` on the PC and prints frames. |
| `preview/render.py`, `preview/scene.py` | Draw the pictures; which frames they draw. |
| `preview/runner.py` | Runs `main.py` for both of those. |
| `preview/stubs/` | PC stand-ins for `galactic` and `picographics`. Never copy these to the board. |
| `docs/` | The site. |
| `VERSION`, `stamp_version.py` | The version; the script that puts it in the site. |

See also [ARCHITECTURE.md](ARCHITECTURE.md) and [TESTING.md](TESTING.md).
