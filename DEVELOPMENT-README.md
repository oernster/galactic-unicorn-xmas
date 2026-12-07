# Development

How to set up a PC to run, change and check the code in this repo.

## What you need

| Need | Why |
| --- | --- |
| A Pimoroni Galactic Unicorn | The 53 x 11 LED board the code drives (a Raspberry Pi Pico W on the back). |
| A USB data cable | Some micro-USB cables carry power only; Thonny cannot see the board through one. |
| Pimoroni's MicroPython firmware on the board | The code imports `galactic` and `picographics`; those modules exist only in Pimoroni's build, not in plain MicroPython. |
| [Thonny](https://thonny.org/) | The editor used to run code on the board and save files to it. |
| Python 3 on the PC (optional) | Only for the preview in `preview/`. |

No compiler, SDK or build step is needed: MicroPython runs `main.py` as it is.

## 1. Put Pimoroni's firmware on the board

Skip this if the board already runs Pimoroni's firmware (Thonny's Shell shows a
Pimoroni banner when it connects).

1. Download the Galactic Unicorn `.uf2` from the
   [pimoroni-pico releases](https://github.com/pimoroni/pimoroni-pico/releases).
   Pick the file for the Galactic Unicorn, not the plain Pico W one.
2. Hold the BOOTSEL button on the Pico W while plugging the board into the PC.
   A drive called `RPI-RP2` appears.
3. Drag the `.uf2` onto that drive. The board restarts by itself when the copy finishes.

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
2. Click the interpreter name in the bottom right corner of Thonny
   (it reads **Local Python 3 • Thonny's Python** at first). Choose
   **MicroPython (Raspberry Pi Pico)**.
3. If it is not offered there: **Tools > Options > Interpreter**; set the interpreter to
   **MicroPython (Raspberry Pi Pico)**; set the port to the board's COM port
   (or "Try to detect port automatically"); press OK.
4. The Shell restarts with a MicroPython banner. The bottom right corner now names
   MicroPython.

If the Shell shows MicroPython but `No module named 'galactic'` still appears, the
board has plain MicroPython on it: go back to step 1.

## 4. Run and install

- **Run once:** open `main.py` in Thonny; press Run (F5). Stop (Ctrl+F2) ends it.
- **Run on every power-up:** File > Save as > Raspberry Pi Pico; name it `main.py`.
  The board runs a file with that name when it starts.

## Preview on the PC

`preview/` runs `main.py` with ordinary Python on the PC, using stand-in versions of
Pimoroni's modules (`preview/stubs/`) that record pixels instead of lighting LEDs.
It prints chosen frames as text. Use it to check a change before putting it on
the board:

```
python preview/preview.py 500 60 185 330
```

That runs 500 frames (one whole scene and message cycle and back) and prints frames
60, 185 and 330. A clean run ends with `ran 500 frames without error`. The key to the
printed symbols is at the top of `preview/preview.py`.

The preview checks layout and logic only. Colours and brightness can only be judged
on the real LEDs. The stubs copy only the parts of Pimoroni's API that `main.py`
uses; a call `main.py` starts making needs adding to them too.

## Layout

| Path | What it is |
| --- | --- |
| `main.py` | The whole program; it is what goes on the board. |
| `preview/preview.py` | Runs `main.py` on the PC and prints frames. |
| `preview/stubs/` | PC stand-ins for `galactic` and `picographics`. Never copy these to the board. |
