from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROWS = [['Hook clarity', 'Quality', '88', 'Review score'], ['Brand consistency', 'Quality', '91', 'Review score'], ['Claim safety', 'Risk gate', '93', 'Pass rate'], ['Visual coherence', 'Quality', '86', 'Review score'], ['A/B learning value', 'Experiment', '79', 'Decision score']]


def main() -> None:
    output = ROOT / "data" / "public_safe_results.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["indicator", "group", "value", "note"])
        writer.writerows(ROWS)
    print(f"Wrote {output.relative_to(ROOT)} with {len(ROWS)} public-safe rows.")


if __name__ == "__main__":
    main()
