---
name: travel-itinerary-spreadsheet-format
description: Create, fill, review, or normalize a detailed travel itinerary spreadsheet in Google Sheets, Excel, or another supported spreadsheet format using a consistent 12-column A4 landscape layout, exact column widths, daily date grouping, cost formulas, output preference handling, and verification checks. Use when the requested output is an itinerary spreadsheet or an existing trip sheet needs layout and content cleanup.
license: MIT
---

# Travel Itinerary Spreadsheet Format

## 1. Resolve the target and output mode

- Follow the precedence, access checks, format capabilities, and preference rules in [`references/output-modes.md`](references/output-modes.md).
- When the user requests changes to an existing spreadsheet, test access read-only before attempting edits.
- Never request account passwords, OAuth codes, API keys, or other credentials in chat. Use the platform's normal connector authorization or document-sharing flow.
- Treat a one-time format choice as task-scoped. Persist a default output preference only when the user explicitly asks to use it for future itinerary tasks.

**Done when:** the target, access level, output format, fallback behavior, and whether the choice should persist are explicit.

## 2. Inspect the target

- Determine whether the task creates a new itinerary or updates an existing spreadsheet.
- Read available values, formulas, merges, formatting, column widths, frozen rows, and print settings before editing.
- Preserve intentional user edits and identify facts that require later confirmation, such as future schedules, fares, business hours, or booking rules.
- If the spreadsheet tool cannot inspect or apply a required property, state that limitation instead of claiming it was verified.
- For a new workbook, record that there is no existing content to preserve and continue with the selected output mode.

**Done when:** the current structure, editable scope, preserved choices, and verification limitations are known.

## 3. Apply the canonical schema

- Use exactly the 12 columns and widths in [`references/layout-spec.md`](references/layout-spec.md).
- Keep reservation guidance and reservation links together in one column.
- Place reservation information between meal recommendations and dining tips.
- Keep itinerary rows focused on the actual schedule; add separate summary blocks only when requested.

**Done when:** every itinerary row maps cleanly to the canonical 12-column order with no duplicate or obsolete columns.

## 4. Fill practical itinerary content

- Include useful transportation, area, place, food candidates, booking guidance, operational notes, estimated cost, and booking status where applicable.
- Put reservation advice and related URLs together. Use one URL per line when multiple links are needed.
- Distinguish official sources from third-party booking pages.
- Flag cancellation rules and time-sensitive facts that must be checked again near departure.
- When a destination offers transit or sightseeing passes, compare the planned paid trips and restrictions before recommending a pass; do not assume a pass is worthwhile merely because it is available.

**Done when:** each scheduled row contains enough information for a traveler to act without mixing unrelated planning notes into the timetable.

### Multi-stop alternatives

Keep a single substitute inline. For divergent routes, label column B 時段／方案 and start every branch row with A, B, etc. and its time. Under one merged date, keep each branch's transit, stops, meals and constraints in contiguous rows, not in another route's notes. Use labels as well as distinct colors. Write shared steps once, marking the join 共通. See [synthetic branch rows](examples/branches.csv); CSV cannot preserve styling or merges.

Read each path independently through the shared booking. For the example, use separate scenario totals outside the expense range: A = `=SUM(K2:K3,K6)`, B = `=SUM(K4:K5,K6)`. Never sum mutually exclusive estimates together. Count shared costs once per scenario. For a trip total include only the chosen scenario and other non-overlapping expenses. If undecided report separate totals, not a combined number. Preserve actual nonrefundable expenses even if a route is dropped.

## 5. Apply layout and styling

- Follow the print, typography, alignment, color, border, wrapping, and freezing rules in [`references/layout-spec.md`](references/layout-spec.md).
- Preserve consistent spacing and do not estimate widths when the tool can apply exact pixel values.
- Group repeated dates vertically and keep the time-of-day column immediately after the date.

**Done when:** the sheet is readable on screen and fits sensibly across A4 landscape pages without forcing all rows onto one page vertically.

## 6. Apply formulas and data rules

- Store numeric costs as numbers and format them as currency.
- Calculate the final total with a `SUM` formula rather than typing a fixed result.
- Preserve valid formulas and booking-status controls in an existing sheet.

**Done when:** currency cells are numeric where possible, the total is formula-driven, and editing controls remain usable.

## 7. Verify the result

Read back each edit before continuing. After inserting rows recheck the date merge, inherited formatting and SUM ranges; compare unchanged costs to the prior total. Read the finished sheet back and check:

1. column order and exact widths;
2. values, formulas, merges, wrapping, alignment, borders, and frozen row;
3. date weekdays and daily merge ranges;
4. missing or duplicate itinerary rows;
5. URLs and source labels;
6. booking, fare, schedule, and business-hour caveats;
7. currency formatting and total formula;
8. landscape print settings and obvious typographical errors;
9. output format, write destination, and any capability loss in the selected format.

Use [`examples/sample-itinerary.csv`](examples/sample-itinerary.csv) only as a structural example, not as factual travel advice.

**Done when:** all supported checks pass and the final report lists changes, unresolved facts, and tool limitations.
