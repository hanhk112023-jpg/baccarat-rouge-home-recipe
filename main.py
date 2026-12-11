#!/usr/bin/env python3
"""An original inspired-by home blend from Baccarat Rouge 540's public
notes — saffron, jasmine, amberwood, ambergris, fir balsam, cedar,
sugar cane, ambroxan, oakmoss — with drops, dilution and maceration.
"""
import os
import sys

RECIPE = (
    "Amber-Saffron Home Blend (inspired-by, not the commercial formula). "
    "Materials (perfumery suppliers): ambroxan, amberwood accord, "
    "saffron absolute 1% dilution, jasmine sambac absolute, fir balsam, "
    "cedarwood Virginia, ethyl maltol (sugar-cane sweetness), oakmoss "
    "absolute, perfumer's alcohol. Concentrate, in drops: ambroxan 40, "
    "amberwood accord 30, saffron 1% 12, jasmine 10, ethyl maltol 10% "
    "solution 8, fir balsam 5, cedarwood 5, oakmoss 2. Order: dissolve "
    "ambroxan and ethyl maltol in 2 ml alcohol first, add base notes, "
    "then heart, saffron last; rest 48 hours. Dilute to 18%: 1.8 ml "
    "concentrate plus 8.2 ml perfumer's alcohol in a 10 ml atomiser. "
    "Macerate 3-4 weeks in the dark, shaking weekly; the saffron "
    "softens and the amber turns syrupy. Wear: 2 sprays on pulse "
    "points, never rub. Store cool, dark, upright; patch-test first, "
    "oakmoss can irritate sensitive skin."
)
CAP = 1000  # the recipe gate is 1 to 1000 characters


def blend():
    text = " ".join(RECIPE.split())
    assert len(text) <= CAP, "recipe must fit the 1000-char gate"
    assert "Macerate 3-4 weeks" in text, "maceration time is stated"
    assert "18%" in text, "dilution to a wearable strength is stated"
    for note in ("saffron", "jasmine", "ambroxan", "oakmoss"):
        assert note in text, f"public note {note} belongs in the blend"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as bottle:
            bottle.write(text + "\n")
        os.chmod(out_path, 0o644)
    except OSError as err:
        print(f"entry write failed: {err}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(blend())
