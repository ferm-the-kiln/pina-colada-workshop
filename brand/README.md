# The look of the kit

The two pages the kit makes for you use one look: the spec page (before your first yes) and the proof
page (before your second yes). It is the look of The Kiln, the team that made this kit. You can see
both pages, finished, in `examples/`.

## What the look is

- **Ground:** a white page, black type, warm soft cards.
- **Type:** DM Sans, bold and tight, for the heads. Inter for the body text.
- **Boxes:** thick black outlines, round corners, soft clay colours (sand, sage, sun, rose).
- **One clay object a page:** a matte clay picture, small, with a slight tilt and a soft shadow.
- **The lockup:** "The Kiln, a 2X company", small, in the footer.

## How the pages use it

`line spec <build>` and `line proof <build>` read this folder when they write a page. They put the
fonts, the one clay picture and the lockup inside the page file itself. So a page:

- needs no network and no installed font: it looks the same on every laptop;
- is one file: you can send it to someone, and it still looks right.

Without this folder the pages still work: they use your system font and show no picture.

## Files

| Path | What it holds |
|---|---|
| `tokens.css` | The colours, fonts and corner sizes as `--kiln-*` variables |
| `fonts.css` | The `@font-face` rules for the files in `assets/fonts/` |
| `assets/fonts/` | DM Sans and Inter (WOFF2), with their licence texts |
| `assets/logos/` | The lockup (`lockup-*.png`) and the four petal mark (`mark-*.png`) |
| `assets/clay/` | Nine matte clay objects: broom, gears, hourglass, houses, laptop, mailbox, paper planes, stars, tools |

The spec page shows the tools; the proof page shows the stars.

## Licences

- **Fonts:** DM Sans and Inter are under the SIL Open Font License 1.1. The full texts are
  `assets/fonts/OFL-DMSans.txt` and `assets/fonts/OFL-Inter.txt`.
- **The name, the logos and the clay pictures** are brand assets of The Kiln. They come with the kit so
  the pages look right. They are not under the MIT licence of the code. See `NOTICE`.
