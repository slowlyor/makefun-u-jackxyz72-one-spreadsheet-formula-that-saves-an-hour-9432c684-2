#!/usr/bin/env python3
"""Write the one-formula guide to /output/entry.txt (1-1000 chars)."""
import os

ENTRY = """THE ONE-CELL PIVOT (Google Sheets)
Paste in D1; keep D:E below it empty:
=QUERY(A2:B,"select A,sum(B) where A is not null group by A order by sum(B) desc label A 'Category',sum(B) 'Total'",0)

Example (A:B -> D:E):
Category|Amount -> Category|Total
Food|12             Travel|50
Travel|40           Food|20
Food|8
(blank)|99
Travel|10

When to use: month-end expenses, sales by rep, stock by SKU — any long list re-summarised by group. Append rows forever (open A2:B); totals re-sort themselves. No pivot to rebuild, no SUMIF dragged down 10,000 rows.

Error checklist:
- Total too low: B holds text "$12"; retype as plain 12, format as currency after.
- Same group twice: "Food", "food", "Food " are three groups; fix spelling/case/trailing spaces in A.
- #REF!: clear below/right of D1; never paste it inside A:B.
- Stray "Total" group: delete any total row in A:B; row-2 start keeps the header out (0 = no header).
- Blank-category rows (99) are ignored; give them a category to count them.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert "=QUERY(A2:B," in text
    for part in ("Example", "When to use:", "Error checklist:"):
        assert part in text, part
    # Example arithmetic: Travel 40+10=50, Food 12+8=20, blank 99 excluded.
    assert 40 + 10 == 50 and 12 + 8 == 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
