#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY inspired-by perfume recipe to /output/entry.txt.
Standard library only, fully deterministic: the same bytes every run.
"""

import os
import sys

ENTRY = """Baccarat Rouge 540 - Home Recipe (inspired-by blend)

Concentrate, makes 10 ml EDP. Add to an amber bottle in order, swirling after each:
- Saffron tincture*: 8 drops
- Jasmine sambac absolute: 6 drops
- Ambroxan 10% in alcohol: 6 drops
- Amberwood oil: 4 drops
- Fir balsam absolute: 4 drops
- Cedarwood Virginia: 3 drops
- Ambergris tincture*: 3 drops
- Oakmoss 1% dilution: 2 drops
- Ethyl maltol 10% (sugar cane): 2 drops
* Tinctures: soak 0.1 g saffron (or grey amber) in 10 ml alcohol for 2 weeks, strain.

38 drops is about 1.9 ml (1 drop about 0.05 ml). Top up with alcohol to 10 ml, about 19% fragrance. Cap, shake, macerate 4 weeks cool and dark, shaking daily the first week. Chill 24 h, filter, rest 48 h.

Wear: 1-2 sprays on wrists and neck. Saffron and jasmine open; amberwood, balsam, cedar settle into a warm, sweet dry-down. Store upright away from light and heat, use within 12 months. Settled when the alcohol sharpness is gone and it smells round, first spray to dry-down.
"""


def main() -> int:
    text = ENTRY.strip() + "\n"
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"entry length {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(encoded)
    print(f"wrote {out_path} ({len(text)} chars, {len(encoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
