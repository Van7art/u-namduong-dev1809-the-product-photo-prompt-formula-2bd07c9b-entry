# Design notes — The Product Photo Prompt Formula

## Task constraints

- One reusable prompt formula: fill-in template + one filled example on a
  specific small product, under 120 words.
- Hard gate: program writes UTF-8 text to `/output/entry.txt`, 1–780 chars.
- Judge (commercial product photographer, pairwise): template+example
  present; all slots (lighting/background/angle/lens/style) locked, no
  guessing; new product swaps in with 1–2 word changes; example resolves
  into a shootable scene; plain/compact, paste-ready today.

## Three variants built and compared

- **A — explicit labeled slots** (776 chars, 96 words). Each photographic
  decision is a labeled slot with a concrete default; the only placeholder
  is `[COLOR/MATERIAL + PRODUCT]`. Example mirrors the template
  slot-for-slot in identical order.
- **B — flowing sentence** (779 chars, 94 words). Most natural single
  prompt, but slots are buried in prose, angle/lens unlabeled, and fitting
  the gate cost the "large"/"white" lighting specifics.
- **C — formula + negative lock** (753 chars, 81 words). Strongest negative
  list, but paying for it dropped wide margins, large/white lighting
  detail, and "photorealistic"; style slot weakest.

Early drafts ran 876–1222 chars; all three were compressed (articles and
filler dropped, negative list slash-joined) until each passed the gate, so
the comparison was fair. Full texts and scoring: `variants.md` alongside
the entry folder.

## Why A won

Clearest reusability proof (labeled slots, one placeholder, exact-mirror
example), most completely locked decisions (large diffused softbox
upper-left + white reflector fill; seamless pure-white, glossy surface,
soft shadow; 3/4 front at 30° above; 85mm f/8 deep focus; photorealistic
commercial, true color, sharp legible label, 1:1, wide margins; negative
list against hands/props/clutter/warped text/logo/blur), and still inside
both limits with margin. Example product — matte black wireless earbuds
case — is small, specific, visually strong on white, and trivially swapped
(e.g. "glossy red lipstick tube") without touching any other word.

## Final counts

- 776 characters (gate ≤ 780)
- 96 words (limit < 120)

## Verification

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
python3 -c "s=open('/tmp/entry.txt',encoding='utf-8').read(); \
print(len(s), len(s.split()))"
```

`main.py` also asserts both limits before writing, so a future edit that
breaks the gate fails loudly instead of submitting an invalid entry.
