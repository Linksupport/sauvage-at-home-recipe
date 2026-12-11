# DIY Sauvage-inspired entry — working notes

## Formula draft (concentrate, ~2.0 g, becomes 10 ml EdP at 20%)

| Material                        | Amount | % of concentrate | Role                      |
|---------------------------------|--------|------------------|---------------------------|
| Bergamot FCF essential oil      | 0.95 g | 47%              | Top, bulk of the opening  |
| Lavender 40/42 essential oil    | 0.35 g | 18%              | Heart backbone            |
| Sichuan pepper oil              | 0.18 g | 9%               | Heart, peppery sparkle    |
| Star anise essential oil        | 0.08 g | 4%               | Heart accent (very potent)|
| Ambroxan crystals               | 0.28 g | 14%              | Base, ambergris anchor    |
| Vanillin (or vanilla absolute)  | 0.16 g | 8%               | Base, sweet warmth        |

Total concentrate: 2.00 g (~2 ml). Dilute with 8 ml perfumer's alcohol (96%) →
10 ml at 20% EdP. Ambroxan = 0.28 g / 10 ml = 2.8% of final — strong and
long-lasting without the synthetic blast of an overdose.

## Consistency check (post-review fix)
- Concentrate sums to exactly 2.00 g. ✔
- 2 g concentrate in 10 ml final = 20% concentration, matching the claim. ✔
- Alcohol added: ~8 ml, so final volume ≈ 10 ml. ✔
- Ambroxan 0.28 g = 2.8% of the finished perfume: plausible for an
  ambroxan-driven modern EdP; the earlier 1.5 g (15% of final) was an overdose. ✔

## Balance
- Top : heart : base = 0.95 : 0.61 : 0.44 — bergamot-dominant top like the
  reference; pepper-lifted lavender heart; anise a trace (it is potent and
  licorice-heavy); ambroxan-vanillin base.
- Substitution note: black pepper oil 0.12 g if Sichuan pepper is unavailable;
  vanilla absolute 0.20 g in place of vanillin.

## Recipe text history
- v1: 1,043 chars — over cap, cut.
- v2: 877 chars — math inconsistent per reviewer (9.8 g concentrate + 8 ml
  alcohol ≠ 10 ml at 20%; ambroxan overdosed).
- v3: 829 chars — math fixed (2.0 g concentrate, 10 ml at 20%, ambroxan 2.8%
  of final); audit flagged: dissolution order, solubility at chill, scale
  resolution for 0.08 g anise, "~3%" approximation, FCF rationale unstated.
- v4 (final): 965 chars — fixes applied: crystals dissolved in the alcohol
  first; chill+filter explicitly catches any ambroxan precipitate; anise drops
  fallback for coarse scales; FCF labeled phototoxin-free; exact 2.8% stated.
  Recipe text identical to what main.py writes.

## Review-round audit (line by line against BRIEF.md's 5 criteria) — no changes made yet

**Criterion 1 — short DIY recipe, bergamot top / peppered lavender + anise heart /
ambroxan + vanilla base:** ✔ All six materials present in the correct roles:
bergamot 0.95 g opens; Sichuan pepper 0.18 g + lavender 0.35 g + anise 0.08 g form
the heart; ambroxan 0.28 g + vanillin 0.16 g base. Line 41 header states the target.
Weak point: none.

**Criterion 2 — note architecture in believable order and balance:** ✔ Ratios
top:heart:base = 0.95:0.61:0.44 g (47:31:22%). Bergamot-dominant top mirrors the
reference. Heart is pepper-lifted lavender with anise as a 4% trace (correct — anise
is potent and easily turns licorice). Base is ambroxan-forward, which suits the
reference's signature. Weak point: the accord line says "ambroxan anchors (~3% of
final)" — an approximation (2.8%); fine, but could state 2.8% exactly.

**Criterion 3 — every material with a workable proportion:** ✔ All six amounts are
in grams (0.08–0.95 g), weighable on a 0.01 g kitchen/jewelry scale. Weak point:
0.08 g star anise and 0.16 g vanillin are at the edge of a 0.01 g scale's accuracy
and below the resolution of most kitchen scales; drops/volume fallback might be
kinder (anise oil ~1 g/ml, so ~3 drops; vanillin is a powder — grams are right).
Also substitution amounts (black pepper 0.12 g, vanilla absolute 0.20 g) are given —
measurable. ✔

**Criterion 4 — maceration and dilution with real timings, diluent, final
concentration:** ✔ 14-day maceration, cool/dark, shaken daily; diluent named
(perfumer's alcohol 96%); final concentration stated twice (header "10 ml at 20%",
steps "make 10 ml of 20% EdP"); 48 h rest + 24 h chill + filter. Weak point: order is
arguably inverted for solids — ambroxan and vanillin dissolve far more easily in
alcohol than in the oily concentrate; standard practice is to dissolve crystals in a
portion of the alcohol first. Also 0.28 g ambroxan in 8 ml of 96% ethanol: solubility
~1 g per 10 ml is borderline (2.8% ≈ 28 g/L, under the ~50–100 g/L some sources
report, but cold temperature during the 24 h chill could crash crystals out —
which is partly why the chill+filter step exists; not a blocker, but worth a line
or a pre-dissolution step). Vanillin at 0.16 g dissolves easily. Bergamot: FCF is
specified — good, since natural bergamot is phototoxic; "FCF" (furocoumarin-free)
keeps it skin-safe. The text does not say *why* FCF matters; a patch-test line is
already present, so acceptable.

**Criterion 5 — safety notes (patch test, flammable alcohol, ventilation, storage):**
✔ All four present: patch-test inner arm 48 h; flammable – no heat or flame; work
ventilated; store cool, dark, tightly capped. Weak point: none of the four missing;
could add "keep away from children/pets" but that is beyond the brief's four.

**Character cap:** ✔ 829 / 1000 (len(), UTF-8) — 171 chars of headroom, enough to fix
the flagged weak points.

## Flagged weak points (candidates for the next revision, not applied yet)
1. Ambroxan/vanillin dissolution order: dissolve crystals in a portion of the
   alcohol before mixing with the oils (easier, safer solubility).
2. Ambroxan-in-alcohol solubility at 2.8%: fine at room temperature; the 24 h chill
   may precipitate — the filter step handles it, but a half-sentence would show
   awareness.
3. Scale resolution: 0.08 g anise is ~3 drops if a scale lacks 0.01 g precision.
4. "~3%" vs exact 2.8% for ambroxan in final.
5. FCF choice rationale (phototoxicity) not stated — only the patch test covers it.

## Character count
Final text (v4): 965 characters (len(), UTF-8) — under the 1000 cap.

## Revision round (v4) — audit fixes applied
1. Dissolution order: ambroxan + vanillin now dissolved in the 8 ml alcohol
   before the oils are added. ✔
2. Ambroxan solubility: chill step now explicitly says "filter off any ambroxan
   crystals", acknowledging possible precipitation at 2.8% in the cold. ✔
3. Scale resolution: star anise gets a drops fallback (~3 drops). ✔
4. "~3%" replaced by exact 2.8% of final. ✔
5. FCF rationale: labeled phototoxin-free. ✔
Math still consistent: 2.0 g concentrate (0.95+0.35+0.18+0.08+0.28+0.16) in
10 ml = 20%; ambroxan 0.28/10 ml = 2.8%. All four safety notes retained.

## Test run (v4)
Ran: `python3 main.py out_test` — wrote out_test/entry.txt, 965 characters,
matching this text; /output/entry.txt refreshed the same run cycle.
