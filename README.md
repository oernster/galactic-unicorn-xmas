# galactic-unicorn-xmas
Silly Santa goodness in micropython for my galactic unicorn

A Christmas scene for the Pimoroni Galactic Unicorn (53 x 11 LEDs):

- Santa dancing between the trees: swaying side to side; jumping with arms up.
- Four Christmas trees with gold stars and twinkling coloured lights.
- A sleigh full of presents pulled by a reindeer and Rudolph, galloping across the sky.
- Falling snow over snowy ground.
- After each sleigh pass, MERRY CHRISTMAS! scrolls across in flashing red and green letters.

## Getting it running

Short version: Pimoroni's MicroPython firmware on the board; [Thonny](https://thonny.org/)
with its interpreter set to **MicroPython (Raspberry Pi Pico)**; open `main.py`; press Run.
Save it to the board as `main.py` to have it start on power-up.

The full setup (firmware, Thonny, choosing the interpreter, the PC preview) is in
[DEVELOPMENT-README.md](DEVELOPMENT-README.md).

The LUX + and LUX - buttons on the back set the brightness.

## Changing it

Everything tunable is a named setting near the top of `main.py`:

- **Speed:** `FRAME_MS` and the `*_FRAMES` settings (higher is slower).
- **Pictures:** the trees, Santa and the sleigh are text pictures, one character per
  LED; `.` is transparent and each letter's colour is in `COLOURS`.
- **Message:** `MESSAGE` may only use characters that have a picture in `FONT`
  (M E R Y C H I S T A ! and space). Add a 7-row picture to `FONT` for any other.

## Licence

GPL-3.0; see `LICENSE`.
