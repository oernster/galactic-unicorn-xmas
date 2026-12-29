# galactic-unicorn-xmas

Silly Santa goodness in MicroPython for the Pimoroni Galactic Unicorn (53 x 11 LEDs).

![The scene on 53 by 11 glowing LEDs: Santa dancing between four twinkling Christmas trees, a sleigh overhead and a scrolling MERRY CHRISTMAS!](docs/preview.gif)

The picture is drawn from the script's own frames, not filmed from a board. More at
[ernster.dev/galactic-unicorn-xmas](https://ernster.dev/galactic-unicorn-xmas/).

> **Commercial licences available.** galactic-unicorn-xmas is free and open source under the GPL-3.0. If those terms do not suit what you are building, such as a closed-source product, a commercial licence can be bought from me separately. It covers my own code; Pimoroni's firmware and MicroPython keep their own licences. See [commercial licensing](https://ernster.dev/commercial-licensing.html).

## What it shows

- Santa dancing between the trees: swaying side to side; jumping with arms up.
- Four Christmas trees with gold stars and twinkling coloured lights.
- A sleigh full of presents pulled by a reindeer and Rudolph, galloping across the sky.
- Falling snow over snowy ground.
- After each sleigh pass, MERRY CHRISTMAS! scrolls across in flashing red and green letters.

## Who it is for

Anyone with a Galactic Unicorn and a shelf that needs cheering up in December. It is a
decoration and nothing more: no clock, no sound and no Wi-Fi.

## Getting it running

Short version: Pimoroni's Galactic Unicorn firmware on the board; [Thonny](https://thonny.org/)
with its interpreter set to **MicroPython (Raspberry Pi Pico)**; open `main.py`; press Run.
Save it to the board as `main.py` to have it start on power-up.

The full setup (firmware, Thonny, choosing the interpreter, the PC preview) is in
[DEVELOPMENT.md](DEVELOPMENT.md).

The LUX + and LUX - buttons on the back set the brightness.

## Changing it

Everything tunable is a named setting near the top of `main.py`:

- **Speed:** `FRAME_MS` and the `*_FRAMES` settings (higher is slower).
- **Pictures:** the trees, Santa and the sleigh are text pictures, one character per
  LED; `.` is transparent and each letter's colour is in `COLOURS`.
- **Message:** `MESSAGE` may only use characters that have a picture in `FONT`
  (M E R Y C H I S T A ! and space). Add a 7-row picture to `FONT` for any other.

## Documents

- [DEVELOPMENT.md](DEVELOPMENT.md): setting up, running, installing and previewing.
- [ARCHITECTURE.md](ARCHITECTURE.md): how the script is put together.
- [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md): the choices behind it.
- [TESTING.md](TESTING.md): how it is checked.

## Other scenes for the same board

- **Birthday:** a cake with candles to blow out and presents full of balloons.
  [Repo](https://github.com/oernster/galactic-unicorn-birthday) |
  [site](https://ernster.dev/galactic-unicorn-birthday/)
- **Easter:** a bunny hiding painted eggs, then chicks hatching from them.
  [Repo](https://github.com/oernster/galactic-unicorn-easter) |
  [site](https://ernster.dev/galactic-unicorn-easter/)
- **Halloween:** a witch, hovering ghosts and laughing jack-o'-lanterns.
  [Repo](https://github.com/oernster/galactic-unicorn-halloween) |
  [site](https://ernster.dev/galactic-unicorn-halloween/)
- **New Year:** a countdown, a popping champagne cork and fireworks.
  [Repo](https://github.com/oernster/galactic-unicorn-new-year) |
  [site](https://ernster.dev/galactic-unicorn-new-year/)
- **Valentine's Day:** Cupid, a beating heart and two lovebirds.
  [Repo](https://github.com/oernster/galactic-unicorn-valentine) |
  [site](https://ernster.dev/galactic-unicorn-valentine/)

## Supporting the project

This scene is free and stays free: no paid tier, no licence key and no feature held back
behind a donation. If it brightened your shelf, a donation supports my work on this and
[my other projects](https://ernster.dev).

<a href="https://www.paypal.com/ncp/payment/M7XJUDDW6MMA8"><img src="docs/donate.png" alt="Donate through PayPal" width="120"></a>

## Licence

GPL-3.0; see [LICENSE](LICENSE). Commercial licences are described at
[ernster.dev/commercial-licensing.html](https://ernster.dev/commercial-licensing.html).
