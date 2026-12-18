"""Write the JSON cleanup program, next-round prep.

Counting four-liner is lean but unexplained. This
prep keeps the same Map mechanism and adds the two
comments a clarity judge needs: first record wins,
numeric sort for negatives and max-safe ids.
Program text is 462 characters, gate cap 1000.
Empty array flows through with no special case.
"""

import os

PROGRAM = """// First record per id wins; later duplicates are dropped.
// Map preserves that rule exactly: set only when absent.
const rows = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const firstById = new Map();
for (const row of rows) if (!firstById.has(row.id)) firstById.set(row.id, row);
// Numeric sort: negatives and max-safe ids order correctly.
const clean = [...firstById.values()].sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(clean));"""


def main() -> None:
    """Write the 1000-character-max program, no trailing newline."""
    assert 1 <= len(PROGRAM) <= 1000 and PROGRAM.strip()
    assert "firstById.has" in PROGRAM and "a.id - b.id" in PROGRAM
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
