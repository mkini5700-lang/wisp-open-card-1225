# Notes — held design, data NOT verified

**Read this before submitting.** This card is a held design. There is no
verified Wisp Open round behind it yet, and no external registration was
made while building it.

The hole names are the ten Wisp Open problems, but **the byte counts on
the card (84 / 112 / 96 / 148 / 176 / 203 / 261 / 154 / 228 / 312, total
1,774) are placeholder design numbers**, chosen to be plausible rather
than elite. They are not results from a played, verified round.

Before this entry is submitted, the parent must either:

1. play/record an actual round and replace every byte count (and the
   1,774 total) with the real recorded bytes, re-rendering the card, or
2. consciously decide the card is being entered as a design with these
   numbers, knowing they are placeholders.

Do not describe the numbers as a verified round in any submission text
unless option 1 has happened.

## Card text (exact)

- `WISP OPEN`
- `TOD`
- Columns: `HOLE` / `BYTES`
- Rows: 1 Add what you can — 84; 2 Fizz by the rules — 112;
  3 Letter count — 96; 4 Look and say — 148; 5 Roman sum — 176;
  6 Number spiral — 203; 7 Game of life — 261; 8 Prime factors — 154;
  9 The way out — 228; 10 The calculator — 312
- Footer: `10 HOLES · 1,774 BYTES`

## Build facts

- Final image: `picture.jpg`, 1024×1024 JPEG, 253,193 bytes.
- Five variants were made (3 programmatic Pillow renders, 2 image-model
  generations); see `TOURNAMENT.md` for the blind pairwise results.
- The winning variant was revised once (table-panel brightness/contrast
  lift + unsharp mask, text untouched) and the revision won the rematch.
- `main.py` is stdlib-only, validates the JPEG header (dimensions and
  1 MiB gate), and copies the card atomically with mode 0644.
