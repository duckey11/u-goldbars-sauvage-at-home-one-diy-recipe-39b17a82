"""Write the Sauvage at Home DIY recipe to entry.txt.

Standard library only. Fully deterministic: no network, no randomness,
no clock. The entry text is a fixed string; main() only writes it out.
"""

import os

ENTRY = """Sauvage at Home: One DIY Inspired-By Recipe

10.0 mL concentrate. Top: Calabrian bergamot 2.5 mL. Heart: lavender 1.5 mL, Sichuan pepper 0.5 mL, nutmeg 0.3 mL, star anise 0.4 mL. Base: 10% ambroxan 2.5 mL, vanilla absolute 1.3 mL. Carrier: perfumer's alcohol 1.0 mL.

Method: mix base first, ambroxan plus vanilla; rest 10 minutes. Add heart oils, bergamot last. Cap and swirl gently for 30 seconds. Macerate 48 hours, cool, dark. Day 2: add 0.2 mL bergamot only if top is flat. Dilute 10 mL concentrate with 57 mL perfumer's alcohol: about 67 mL at 15% (eau de toilette). Rest 2 weeks, cool, dark. Chill, filter if cloudy, bottle.

Wear: 2-3 sprays on pulse points, lasts 4-6 hours.

Safety: patch test first, a drop of diluted blend on the inner arm, wait 24 hours. Bergamot is phototoxic: no sun on sprayed skin 12 hours. Alcohol is flammable: no flame, mix in fresh air. Store cool, dark, away from children. Not on broken skin. Use perfumer's alcohol, high-proof ethanol, never rubbing alcohol."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(out_dir, 0o755)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
