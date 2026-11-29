# Live verification — ServiceNow developer instance, 29 November 2026

| Check | Result |
|---|---|
| Install UI Page `u_servo_weekly_stock_review` (Global) | Inserted, sys_id `223cbfd6ef790450388ee570c53acb77` |
| Installed page matches `servo-ui-page.xml` | SHA-256 of the stored `html` equals the packaged value (`8f7cfe3716300f6a…`) |
| Worked example on the instance | **Review 4 cartons (16 packs)** — expected demand 24, shortage 14, INR 19,200, regression chosen (error 0.00 vs 3.38) — `screenshots/01-servicenow-example-4-cartons.jpg` |
| Shelf stock changed from 8 to 30 | **Stock covers this week**, 0 packs, no task button — `screenshots/02-servicenow-stock-covers-week.jpg` |
| Open purchase review task | Native Task form opened as a new, unsaved record with short description and description pre-filled — `screenshots/03-servicenow-purchase-review-task-draft.jpg`. It was **not submitted**; no task record was created. |

## Defect found and fixed during live testing

The first install loaded but did nothing: no result, blank week date, and the 12 history lines shown on one line. ServiceNow removes line breaks from the page's `srcdoc` attribute when it renders the UI Page. That turned the first `// comment` into a comment that swallowed the whole calculation script (`plan` was undefined), and joined the sample history into a single line.

Fix (in `build.py`, the ServiceNow build only; the local `index.html` demo is unchanged):
1. `//` line comments are converted to `/* */` comments.
2. The sample history is loaded from a JavaScript string (`"2,8\n4,12…"`) instead of text inside the `<textarea>`.

`verify.cjs` now rebuilds the scenario: it extracts the page from `servo-ui-page.xml`, strips every line break, and checks that the calculation still loads, the sample history is identical to the local demo, and the example still costs INR 19,200. This check fails on the original package and passes on the fixed one.

Cosmetic note: the task text replaces the `·` in the product name with spaces, because the link only passes letters, numbers and basic punctuation into ServiceNow.
