# Blind pairwise tournament — Wisp Open golf card

Five variants, judged pairwise without favouritism on: glance
readability, hierarchy, composition, originality, and absence of
misspelled or cut-off text. All five carried the same card data
(TOD, the ten holes, bytes totalling 1,774).

## Variants

- **A — Midnight editorial** (Pillow render): dark green, cream table
  panel, numbered green discs, total chip, thin wisp arc to a red flag.
- **B — Cream clubhouse** (Pillow render): letterpress scorecard, red
  10/10 stamp, dotted leaders, green total bar.
- **C — Terminal tiles** (Pillow render): dark mono grid, 2×5 tiles,
  bytes huge in green, `$ wisp-open --card` header.
- **D — AI midnight fairway** (image model): night fairway, glowing
  wisp trail sweeping to the flag, gold-ruled table, huge serif TOD.
- **E — AI cream clubhouse** (image model): vintage card, engraved
  flag-and-wisp illustration, large green serif rows, dotted leaders.

Text check: A, C, D and E spelled every hole name and number exactly.
B had two defects — the `10 / 10` stamp text overflowed its circle and
the total bar ran past the card border.

## Matches (round robin, 10)

| Match | Winner | Why |
|---|---|---|
| A vs B | A | B's stamp overflow and border breach; A is clean |
| A vs C | A | Single-column scan + golf feel beats tile grid |
| A vs D | D | D's wisp trail and fairway are far more beautiful |
| A vs E | E | E reads larger and looks like a real club card |
| B vs C | C | C has no defects; B has two |
| B vs D | D | Beauty and correctness both to D |
| B vs E | E | Same genre, E executed without flaws |
| C vs D | D | C's bytes are bigger, D wins on looks + theme |
| C vs E | E | E is warmer and reads just as fast |
| D vs E | D | Closest match: E is easiest to read, D is best looking and the wisp trail is the most original idea in the set; the brief weights both, and D's rows stay legible |

## Records

- D: 4–0 (winner)
- E: 3–1
- A: 2–2
- C: 1–3
- B: 0–4

## Revision iteration

One revision of D: the table panel was brightened (+22%) with a small
contrast lift inside a feathered mask, then a light unsharp mask —
targeting D's one weakness, row legibility at thumbnail size, without
touching any letterforms. Rematch D vs D-revised: the revision's rows
read clearly faster and the mood survived, so **D-revised is the final
`picture.jpg`** (1024×1024, 253,193 bytes).
