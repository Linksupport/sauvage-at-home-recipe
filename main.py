import sys
import pathlib

RECIPE = """DIY Sauvage-inspired eau de parfum: 10 ml at 20%.

Materials (2.0 g total concentrate):
- Bergamot FCF oil (phototoxin-free) 0.95 g
- Lavender 40/42 oil 0.35 g
- Sichuan pepper oil 0.18 g (black pepper 0.12 g substitutes)
- Star anise oil 0.08 g (~3 drops without a 0.01 g scale)
- Ambroxan crystals 0.28 g
- Vanillin 0.16 g (or vanilla absolute 0.20 g)

Steps: stir the ambroxan and vanillin into 8 ml perfumer's alcohol (96%) until
dissolved. Add the oils, cap, shake; macerate 14 days cool and dark, shaking
daily; rest 48 h; chill 24 h and filter off any ambroxan crystals; bottle in
glass. Result: 2.0 g concentrate in 10 ml = 20% EdP, ambroxan 2.8% of final.

Balance: bergamot-dominant top (47%); pepper lifts the lavender, anise a
trace; ambroxan anchors, vanillin warms.

Safety: patch-test inner arm 48 h before wearing; alcohol and oils are
flammable – no heat or flame; work ventilated; anise and ambroxan can
irritate; store cool, dark, tightly capped."""


def main() -> None:
    arg = sys.argv[1] if len(sys.argv) > 1 else "/output"
    out_dir = pathlib.Path(arg).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {out_path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
