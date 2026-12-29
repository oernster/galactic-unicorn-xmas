# Decisions and trade-offs

The deliberate choices this scene rests on: what was chosen, what it costs and why.

**One file.** The whole program is a single script, so installing it is one save in
Thonny. The cost is a longer file, with the pictures and the font sitting beside the code.

**The scene and the message take turns.** The display is only 11 LEDs high, so words over
the trees would be unreadable. The cost is that Santa leaves while the message goes by.

**Only the letters the message needs.** The font holds no others, which keeps the file
short. A different message may need a letter drawn first.

**Pictures as text.** Santa, the trees and the sleigh are drawn in characters, one for each
LED, so they can be changed in any editor. They are slower to draw than a stored image.

**A fixed rest after each frame.** The script always sleeps for the same time, whatever the
drawing took. It is simple, though the pace depends a little on how much is on show.

**Drawn pictures, not a film.** The pictures in the README and on the site come from the
script's own frames, so they can be redrawn after any change. They show the layout and the
movement faithfully; the glow is an approximation of real LEDs.
