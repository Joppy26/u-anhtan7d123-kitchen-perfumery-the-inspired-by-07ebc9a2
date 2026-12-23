#!/usr/bin/env python3
"""MakeFun entry: u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2

Deterministic, stdlib only. Writes /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""
import os
from pathlib import Path

ENTRY = """Santal 33-inspired DIY perfume (10.00g concentrate)
Top 1.50g: cardamom EO 0.70, violet leaf absolute 10% in ethanol 0.50, bergamot FCF EO 0.30.
Heart 3.00g: orris butter 10% 1.20, alpha-ionone 0.80, methyl ionone gamma 1.00.
Base 5.50g: sandalwood EO (or Javanol/Polysantol-type, pick one) 2.25, cedarwood Atlas EO 1.00, Iso E Super 1.20, ambroxan 0.60, leather accord 0.40, cade EO rectified 0.05.
Dilution: 1.80g concentrate + 8.20g perfumer's ethanol = 10g at 18%.
Method: weigh (0.01g scale); dissolve ambroxan/ionones in ethanol, add base, heart, then top; shake. Macerate sealed, dark/cool 3-4 weeks, shaking daily in week 1. Rest 48h, filter if cloudy, bottle as spray.
Safety: flammable; keep from eyes/flame. Check suppliers' IFRA/usage limits (esp. cade, violet leaf, cardamom); stay below the strictest. Patch-test inner elbow 24h; avoid broken/irritated skin; stop if irritation occurs. Personal experiment, not a replica.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"Wrote {out_dir / 'entry.txt'} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
