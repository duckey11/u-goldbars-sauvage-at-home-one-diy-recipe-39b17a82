#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a single original inspired-by DIY fragrance recipe to entry.txt.
Fully deterministic: no dates, randomness, clock, or network access.
"""

import os
from pathlib import Path

ENTRY = """Sauvage at Home: One DIY Inspired-By Recipe

Concentrate (10.0 mL total)
- Calabrian bergamot oil: 3.0 mL
- Lavender oil: 1.5 mL
- Sichuan pepper oil: 0.5 mL
- Star anise oil: 0.4 mL
- Ambroxan 10% dilution: 2.0 mL
- Vanilla absolute: 1.6 mL
- Perfumer's alcohol (carrier): 1.0 mL

Method
1. Base first: stir ambroxan and vanilla together.
2. Add heart: lavender, Sichuan pepper, star anise.
3. Add the top last: bergamot. Cap and swirl gently.
4. Macerate 48 hours, cool and dark.
5. Dilute: 10 mL concentrate + 55 mL perfumer's alcohol for about 65 mL at about 15% (eau de toilette).
6. Rest 2 weeks, cool and dark. Chill and filter if cloudy, then bottle.

Safety
- Patch test first: a diluted drop on the inner arm, wait 24 hours.
- Alcohol is flammable: keep away from flame, mix with ventilation.
- Bergamot is phototoxic: avoid sun on sprayed skin for 12 hours.
- Store cool and dark, away from children; not on broken skin.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    resolved = out_dir.resolve()
    if resolved != Path("/output"):
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
