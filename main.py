"""BTC Tomorrow: The Sharpest One-Line Call.

The call is anchored to the tape at entry time: BTC traded near
$47,822 late on Saturday 12 Dec 2026, up about 2.8% on the day, with
an intraday high of $48,288. Tomorrow is a Sunday, when spot books
run thin, so the single catalyst is technical and specific: a break
of that $48,288 high in thin Sunday liquidity forces shorts to
cover, and the squeeze carries the close to $48,650. One exact
level, one direction, no hedge.
"""

import os

LINE = (
    "BTC closes tomorrow at $48,650 as thin Sunday liquidity turns "
    "a break of today's $48,288 high into a short squeeze."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "gate: entry must be 1-160 characters"
    assert "$48,650" in LINE and "$48,288" in LINE, "exact call and level"
    assert "\n" not in LINE, "brief: a single sentence"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
