# Build State and City Pivot Reports in LibreOffice Calc

## Task instruction

You are a sales reporting analyst evaluating regional performance across retail markets. Update the transaction workbook at `/home/ga/Documents/lesson11_state_pivot_reports/Lesson11-PivotTables.ods` to provide city-level performance summaries by state.

Using the transaction records on the `Lesson11-Data` worksheet, construct a pivot table summarizing city performance. Configure the summary metrics to report:
- Total Sales (summed)
- Total Profit (summed)
- Average Discount (averaged)

Apply number formatting to the data values so that Sales and Profit display in an accounting or currency format with zero decimal places, and Average Discount displays as a percentage with zero decimal places.

Structure the primary pivot table layout with City as the row dimension and State as a report filter, set to display all states. Generate dedicated report filter worksheets for each state (`California`, `New York`, and `Texas`), where each state sheet contains the city breakdown and metric calculations filtered specifically for that state.

Save the completed workbook at `/home/ga/Documents/lesson11_state_pivot_reports/Lesson11-PivotTables.ods`.

## Outcome rubric

### 1. The workbook contains an editable pivot table that uses all transaction records from the `Lesson11-Data` worksheet as its source.

Full credit requires an editable pivot table whose source includes the headers and all supplied transaction records, allowing an equivalent source reference and placement on either an existing or a new worksheet. Partial credit applies when a pivot exists but its source omits records or includes an incorrect portion of the source table. Zero credit applies when no pivot exists or its source is missing or unrelated.

instruction.md

[5:56.25–5:57.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-5.webm?context=2)

### 2. The primary pivot table reports Total Sales by summing the Sales values for each displayed city.

Full credit requires Sales as a pivot data metric using Sum for each displayed city. Do not require a particular caption or require the caption to state the aggregation. Partial credit applies when Sales is included as a data metric but uses an incorrect aggregation, such as Count or Average. Zero credit applies when the Sales data metric is absent.

instruction.md

[9:17.5–9:18.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-31.webm?context=2)

### 3. The primary pivot table reports Total Profit by summing the Profit values for each displayed city.

Full credit requires Profit as a pivot data metric using Sum for each displayed city. Do not require a particular caption or require the caption to state the aggregation. Partial credit applies when Profit is included but uses an incorrect aggregation or is placed in a row or column dimension instead of serving as a data metric. Zero credit applies when Profit is absent from the pivot.

instruction.md

[9:21–9:21.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-33.webm?context=2)

### 4. The primary pivot table reports Average Discount by averaging the source Discount rates for each displayed city.

Full credit requires Discount as a pivot data metric using Average for each displayed city. Do not require a particular caption or require the caption to state the aggregation. Partial credit applies when Discount is included as a data metric but uses an incorrect aggregation, such as Sum. Zero credit applies when the Discount data metric is absent.

instruction.md

[9:33.25–9:33.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-43.webm?context=2)

### 5. Sales and Profit metric values in the primary pivot table are formatted in accounting or currency format with zero decimal places.

Full credit requires both monetary metrics to use accounting or currency formatting with zero decimal places throughout their data values, including any displayed totals. Accept valid accounting formats that omit currency symbols or display zero as a dash, whether applied through fields or cells. Partial credit applies if the full-credit conditions are not met but at least one monetary metric has accounting/currency formatting or explicitly configured zero-decimal formatting. Zero credit applies if neither metric has any required formatting component, including when both metrics are absent.

instruction.md

[10:00–10:07.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-51.webm?context=2)

### 6. Average Discount values in the primary pivot table display as percentages with zero decimal places.

Full credit requires every Average Discount data value, including any displayed total, to show a percent sign and zero decimal digits through any equivalent formatting method. Partial credit applies when percentage formatting retains decimal places or only some values have the required format. Zero credit applies when no Average Discount values have percentage formatting or the metric is absent.

instruction.md

[10:09.25–10:09.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-53.webm?context=2)

### 7. The primary pivot table uses City as a row dimension to provide city-level performance summaries.

Full credit if City is configured as a row dimension and provides the requested city-level summaries; additional row fields do not reduce credit when those summaries remain available. Partial credit if City is present in the row dimensions but grouping or layout defects leave the city-level summaries incomplete. No credit if City is absent from the row dimensions or the primary pivot table is missing. Assess the State report filter separately.

instruction.md

[11:58–11:59.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-63.webm?context=2)

### 8. The primary pivot table has State as a report filter configured to display all states.

Full credit if State is a pivot report filter and all state members are selected, whether represented by '(All)' or an equivalent selection. Partial credit if State is a report filter but selects only an individual state or subset. No credit if State is absent from the report filters or the primary pivot table is actually missing. Assess displayed transaction coverage separately. If access prevents verification, report the blocker and mark the affected evidence unverified; do not infer failure solely from verifier inaccessibility.

instruction.md

[15:59–15:59.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-116.webm?context=2)

### 9. The primary pivot table displays results covering all source transactions for Buffalo, Dallas, Houston, Los Angeles, New York City, San Diego, and San Francisco.

Full credit if all seven city rows display results covering the transactions from all three states. Partial credit if a city breakdown exists but omits one or more required cities or excludes some underlying transactions, including stale results after a filter change. No credit if no populated primary city breakdown exists. Assess displayed coverage here; the State report-filter configuration and the three aggregation calculations are scored under the earlier surviving outcomes.

instruction.md, Lesson11-PivotTables.ods

[15:59–15:59.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-116.webm?context=2)

### 10. A dedicated California worksheet contains California-specific city performance summaries with summed Sales, summed Profit, and averaged Discount.

Full credit if the workbook contains a dedicated worksheet named California reporting all California source cities, including Los Angeles, San Diego, and San Francisco, with correct Sales sums, Profit sums, and transaction Discount averages calculated exclusively from California records. A native pivot table or an equivalent state-specific report qualifies; no particular generation command is required. Partial credit if the worksheet or report is present but its state scope, city coverage, or one or more metric calculations are incomplete or incorrect. No credit if the dedicated worksheet is actually missing or contains no usable city performance report. Assess number formatting separately. Report verification blockers without treating verifier inaccessibility alone as proof of a missing outcome.

instruction.md, Lesson11-PivotTables.ods

[16:19.5–16:31.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-126.webm?context=2)

### 11. A dedicated worksheet named New York contains New York-specific city performance summaries with summed Sales, summed Profit, and averaged Discount.

Full credit if a dedicated worksheet named New York reports Buffalo and New York City with correct Sales sums, Profit sums, and transaction Discount averages calculated exclusively from New York records in Lesson11-Data. Accept a native pivot table or an equivalent state-specific report, with any metric captions, row order, cell locations, or generation method. Partial credit if a relevant worksheet or report is present but its sheet name, state scope, city coverage, or one or more metric calculations are incomplete or incorrect. No credit if no usable work toward the dedicated New York city report is present. Assess number formatting separately.

instruction.md

[16:31.75–16:33](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-128.webm?context=2)

### 12. A dedicated worksheet named Texas contains Texas-specific city performance summaries with summed Sales, summed Profit, and averaged Discount.

Full credit if a dedicated worksheet named Texas reports Dallas and Houston with correct Sales sums, Profit sums, and transaction Discount averages calculated exclusively from Texas records in Lesson11-Data. Accept a native pivot table or an equivalent state-specific report, with any metric captions, row order, cell locations, or generation method. Partial credit if a relevant worksheet or report is present but its sheet name, state scope, city coverage, or one or more metric calculations are incomplete or incorrect. No credit if no usable work toward the dedicated Texas city report is present. Assess number formatting separately.

instruction.md

[16:33–16:33.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-129.webm?context=2)

### 13. Sales and Profit data values on the California, New York, and Texas worksheets display in an accounting or currency format with zero decimal places, and their Average Discount data values display as percentages with zero decimal places.

Full credit if all three state reports use the required formats and zero decimal places throughout their metric data values, including any displayed totals. Partial credit if some required formatting components are satisfied but any report, metric, or decimal setting remains incorrect; this includes currency or percentage formatting retaining decimals, or explicit zero-decimal formatting without the required monetary or percentage style. No credit if no required formatting component is satisfied or none of the state reports contains assessable metric values. Accept equivalent field-level, cell-level, or style-based formatting. Assess formatting only, without rescoring state membership or calculations.

instruction.md

[16:19.5–16:31.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-126.webm?context=2)

[16:31.75–16:33](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-128.webm?context=2)

[16:33–16:33.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/segment-129.webm?context=2)

### 14. The completed workbook is saved in ODS format at /home/ga/Documents/lesson11_state_pivot_reports/Lesson11-PivotTables.ods.

Full credit if the workbook's final edited state is persisted as a readable ODS file at the exact required path. Partial credit if a readable ODS containing report work is saved, but at the wrong path or without all final edits persisted. No credit if no readable ODS containing report work is saved. Assess persistence, format, and destination here; report correctness is scored by the report outcomes.

instruction.md
