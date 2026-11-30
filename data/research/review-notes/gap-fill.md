# Review notes: priority gap fills (PRs #54 and #55)

Both merged Nov 30, 2026. Claude fixed these on `main` after merging:

1. #431: conviction changed to `May 11, 2001, bench trial` (Hayes v. State); crime date set to Dec 9, 1997 from the same opinion.
2. #498, #566, #614: suspect named in `criminals` (Meek, Parker, DePue), matching #429. When a known suspect died or was never tried, put them in `criminals` too, not only in `charge` or `notes`.
3. #548: the 28½-year term you found is now in `sentence`.
4. #632: the Ohio corrections details moved to `charge` and `sentence`; `conviction` is for when and how only, so it's blank until the verdict or plea is found.

Still open: #465 trial type (field says bench, local papers say jury). See `gap-list.md`.

For next time (minor):
- Don't put a total you added up yourself in a shown field (#518's "plus 60 years" is 30 + 3 × 10). Give the terms as the source states them.
- Prefer CourtListener or the court's own site over mirrors like hallapproved.com (#509).
- Don't cite today's statute for an old sentence (#565 cites the current W. Va. Code).
- When a stronger source contradicts a shown field, fix the field and note the old value, rather than only noting the conflict.
