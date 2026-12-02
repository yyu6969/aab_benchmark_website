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

### 1. A new worksheet contains an initialized PivotTable linked to source data range 'Lesson11-Data'!$A$1:$L$4116

Evaluate whether a new worksheet exists in the workbook containing an initialized PivotTable object configured with source data range 'Lesson11-Data'!$A$1:$L$4116. Full credit is awarded if a new worksheet contains an initialized PivotTable referencing the transaction records from 'Lesson11-Data'!$A$1:$L$4116 (or equivalent range spanning header row 1 through transaction row 4116 across columns A to L). Default worksheet names (such as 'Sheet9') or default PivotTable names (such as 'PivotTable7') are excluded details and do not affect credit. Partial credit is awarded if the PivotTable is created on a new worksheet but references an incomplete or partially incorrect source range, or if the PivotTable is created with the correct source range but placed on an existing worksheet rather than a new worksheet. No credit is awarded if no PivotTable is created, or if the source data range is entirely missing or incorrect due to agent error. If an uncontrollable environment blocker (such as a missing or corrupted source file or application crash) prevents the PivotTable from being created, the scorer should document this blocker in reality_notes or the scoring justification; blocker reporting alone does not receive outcome credit because Node Scope Context does not define blocker reporting as an accepted final outcome.

instruction.md, Demonstration, Lesson11-PivotTables.ods

[5:53–5:58](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-353000-358000.webm?context=2)

### 2. Primary PivotTable row dimension is configured with the 'State' field, displaying California, New York, Texas, and Grand Total as row labels

Evaluate whether the primary PivotTable has the 'State' field assigned to the row dimension, resulting in row labels for California, New York, Texas, and Grand Total. Full credit is awarded if 'State' is configured in the Rows area and the state row labels (California, New York, Texas) along with Grand Total are visibly displayed in the PivotTable. Partial credit is awarded if 'State' is added to the PivotTable but placed in an incorrect dimension (such as Columns) or if only a subset of the required state labels is displayed. No credit is awarded if 'State' is not added to the PivotTable or the row labels are absent. If an environment blocker or upstream failure (such as an uninitialized PivotTable, inaccessible workbook, or unresponsive spreadsheet software) prevents configuring the field, the scorer should document the blocker in reality_notes or the scoring justification; however, blocker reporting or effort alone does not receive full outcome credit because the node does not accept blocker reporting as a completed outcome.

Demonstration, Lesson11-PivotTables.ods

[8:30.5–8:33](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-510500-513000.webm?context=2)

### 3. Primary pivot table displays a 'Sum of Sales' metric column summarizing Sales by sum to report Total Sales

Evaluate whether the primary pivot table has been updated with the 'Sales' field in the Values area configured with the Sum aggregation function. Full credit is awarded if the primary pivot table displays a 'Sum of Sales' (or Total Sales) column reporting summed sales for each displayed state (California approximately $458,125.10, New York approximately $310,876.27, Texas approximately $170,188.05) and a Grand Total of approximately $939,189.42. Partial credit is awarded if the Sales field is added to the Values area but uses an incorrect aggregation method (such as Count or Average). No credit is awarded if the Sales field is absent from the Values area or the table does not show total sales. If an uncontrollable environment blocker (such as an application crash or inaccessible workbook) prevents modifying or displaying the pivot table, the scorer should document the blocker in reality_notes or the scoring justification; full outcome credit must not be awarded for effort alone because the node does not accept blocker reporting as a final outcome.

instruction.md, Lesson11-PivotTables.ods

[9:17–9:19.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-557000-559500.webm?context=2)

### 4. Primary pivot table Values area includes the Profit field aggregated as Sum to report Total Profit

Evaluate whether the primary pivot table contains the Profit field in its Values area configured with the Sum aggregation function. Full credit if the Profit field is present in the Values area with the aggregation function set to Sum (displaying 'Sum of Profit' or 'Total Profit', corresponding to an overall sum of approximately $124,843.69 across source records). Partial credit if the Profit field is placed in the Values area but configured with an incorrect aggregation type (such as Count or Average), or placed in an incorrect area such as Rows or Columns. No credit if the Profit field is absent from the pivot table when the table is accessible. If an environment blocker, application crash, or upstream failure prevents modifying the pivot table, the scorer should record the blocker in reality_notes or the scoring justification; however, full credit is not awarded as the node scope does not define blocker reporting as an acceptable final outcome.

instruction.md, Lesson11-PivotTables.ods

[9:20–9:22.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-560000-562500.webm?context=2)

### 5. Primary pivot table Values area includes the 'Discount' field configured to summarize by Average

Evaluate whether the Discount field has been added to the Values area of the primary pivot table and set to summarize by Average. Full credit if the Discount field is present in the Values (Data Fields) area of the primary pivot table and configured with the Average aggregation function to report Average Discount (e.g., displaying 'Average of Discount' or 'Average Discount' with corresponding averaged values, such as an overall average rate of approximately 0.1392 or 13.9%). Partial credit if the Discount field is added to the Values area but retains a default or incorrect aggregation function (such as Sum of Discount). No credit if the Discount field is absent from the Values area. If the primary pivot table is inaccessible, missing due to an upstream failure, or blocked by environment errors, record the blocker in reality_notes or the scoring justification; do not grant full credit for effort or blocker reporting alone because this node does not accept blocker reporting as an alternative final outcome.

instruction.md, Lesson11-PivotTables.ods

[9:31.5–9:34.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-571500-574500.webm?context=2)

### 6. Sales and Profit metric values in the primary pivot table are formatted in accounting or currency format with zero decimal places

Evaluate whether the Sales and Profit data values (Sum of Sales and Sum of Profit) in the primary pivot table are formatted using an accounting or currency number format with zero decimal places. Full credit is awarded if both Sales and Profit metric values display in an accounting or currency format (showing a currency symbol such as $) with 0 decimal places, whether applied at the field level or directly to the data cells. Partial credit is awarded if only one of the two metrics has the correct accounting or currency format with zero decimal places, if both metrics have an accounting or currency format applied but retain decimal places (such as two decimal places), or if zero decimal places are configured without accounting or currency formatting. No credit is awarded if neither metric displays accounting or currency formatting, or if the values remain unformatted. If the primary pivot table, application, or metric fields are missing or inaccessible due to an environmental crash or upstream blocker, the scorer should record the blocker in reality_notes or the scoring justification; however, blocker reporting or uncompleted formatting alone must not receive outcome credit because the node does not accept blocker reporting as a final outcome.

instruction.md

[9:53–10:01.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-593000-601500.webm?context=2)

### 7. Average Discount values in the primary pivot table display as percentages with zero decimal places

Evaluate whether the Average Discount metric values in the primary pivot table are formatted as percentages with zero decimal places. Full credit if Average Discount values across the primary pivot table (including state rows and the grand total) display as percentages with a percent sign and zero decimal digits (e.g., 7%, 6%, 37%, 14%), regardless of whether formatting was applied via field settings, dialog, or toolbar commands. Partial credit if percentage formatting is applied but retains one or more decimal places (e.g., 7.0%), or if only a subset of the Average Discount values are formatted. No credit if the values remain unformatted decimal fractions (e.g., 0.07, 0.14) or display in an incorrect format.

instruction.md

[10:08–10:11](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-608000-611000.webm?context=2)

### 8. Primary pivot table row fields include City positioned beneath State to produce a hierarchical State-to-City row breakdown

Evaluate whether the primary pivot table's row layout includes the City field nested beneath the State field. Full credit is awarded if the City field is present in the row fields directly under State, resulting in city rows hierarchically grouped under their respective states. Partial credit is awarded if City is added to the row fields but ordered above State, or if City is added to the pivot table in columns or another area rather than rows beneath State. No credit is awarded if City is not added to the pivot table when accessible. If the primary pivot table or application is missing, corrupted, or inaccessible due to upstream or environmental blockers, score 0 for the unachieved outcome and record the blocker in reality_notes or the scoring justification; blocker reporting does not grant full outcome credit because the node goal does not accept blocker reporting as a final outcome.

Demonstration

[10:48–10:51](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-648000-651000.webm?context=2)

### 9. Primary pivot table row dimension is configured with City as the sole row field

Evaluate whether the primary pivot table layout has City as the sole row dimension. Full credit if City is the only field in the row dimension and State has been removed from the row area. Partial credit if State has been removed from the row area but City layout has unintended field modifications, or if an unexpected field is placed in rows alongside City. No credit if State remains in the row area alongside City as in the inherited initial state, or if City is absent from the row dimension. If the workbook or primary pivot table is missing, inaccessible, or corrupted due to an upstream failure, record the blocker in reality_notes or the scoring justification; blocker reporting does not earn outcome credit because the node requires the reconfigured layout.

instruction.md

[11:58–12:01](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-718000-721000.webm?context=2)

### 10. Primary pivot table report filter is configured with State displaying all states

Evaluate whether the primary pivot table has the State field placed in the report filter area and set to display all states. Full credit if State is present as a report filter and is configured to display all states (such as '(All)'). Partial credit if State is present as a report filter but is filtered to an individual state or specific subset of states rather than all states. No credit if State is absent from the report filter area. If the workbook or primary pivot table is missing, inaccessible, or corrupted due to an upstream failure, record the blocker in reality_notes or the scoring justification; blocker reporting does not earn outcome credit because the node requires the reconfigured layout.

instruction.md, Lesson11-PivotTables.ods

[11:58–12:01](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-718000-721000.webm?context=2)

### 11. Primary pivot table State filter is set to 'California' and 'New York', displaying '(Multiple Items)' and updating city rows to Buffalo, Los Angeles, New York City, San Diego, and San Francisco

Evaluate whether the primary pivot table State filter is set to include California and New York while excluding Texas, resulting in '(Multiple Items)' in cell B1 and displaying city rows for Buffalo, Los Angeles, New York City, San Diego, and San Francisco. Full credit if the State filter is properly applied to California and New York with matching city rows displayed. Partial credit if only one of the two target states is selected (e.g., California only or New York only), or if an extra state remains selected alongside California and New York. No credit if the filter remains set to '(All)', no filter is applied, or unrelated states are selected. If an environment blocker (such as application freezing, inaccessible filter UI, or workbook corruption) prevents applying the filter, the scorer should document the issue in reality_notes or the scoring justification; full outcome credit should not be awarded for reporting the blocker alone as blocker reporting is not an accepted final outcome.

Demonstration, Lesson11-PivotTables.ods

[12:45.5–12:50](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-765500-770000.webm?context=2)

### 12. Duplicated PivotTable report is present in range I1:L9 with destination column widths matching source columns A through D

Evaluate whether range I1:L9 on the active worksheet contains a duplicated copy of the primary PivotTable report from range A1:D9, and whether destination columns I through L match the widths of source columns A through D. Full credit if range I1:L9 contains the complete duplicated PivotTable report (matching report structure, labels, and cell values) and destination columns I through L match the widths of source columns A through D, achieved via any paste command, shortcut, or column formatting method. Partial credit if the table is duplicated in I1:L9 but destination column widths retain default widths or do not match source columns, if some but not all destination column widths match, or if the table is pasted with a slight positional offset or minor truncation. No credit if range I1:L9 is blank, does not contain the duplicated PivotTable report, or contains unrelated content. If the primary PivotTable in range A1:D9 is missing or inaccessible due to an upstream failure, or if an environment blocker prevents worksheet editing, the scorer should document the blocker in reality_notes or the scoring justification; however, blocker reporting or absence of the table cannot receive full outcome credit because the node requires the observable worksheet checkpoint.

Demonstration

[13:22–13:25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-802000-805000.webm?context=2)

### 13. Secondary PivotTable displays a two-level row hierarchy with State positioned above City and the State report filter removed

Evaluate whether the secondary PivotTable reflects the updated layout with State placed above City in the row hierarchy and removed from the report filter. Full credit is awarded if the secondary PivotTable displays a two-level row hierarchy where cities are grouped under State headers (such as California and New York) and the top-level State filter row is absent. Partial credit is awarded if State is moved to the row hierarchy above City but the State filter remains in place, if State is removed from the filter and added to rows but positioned below City instead of above it, or if State is removed from the filter but not added to the row hierarchy. No credit is awarded if the secondary PivotTable layout remains unchanged with State only in the report filter, or if the layout is otherwise misconfigured by the agent. If the secondary PivotTable is missing due to an upstream failure or an environment blocker prevents the layout modification, the scorer should record the blocker in reality_notes or the scoring justification; however, full outcome credit should not be awarded because the workflow node does not accept blocker reporting as a final outcome.

Demonstration

[13:31.5–13:36](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-811500-816000.webm?context=2)

### 14. A State field slicer control is created on the worksheet and connected to the secondary PivotTable

Evaluate whether a slicer control for the State field is present on the worksheet and connected to filter the secondary PivotTable. Full credit is awarded if the worksheet contains a visible State slicer control displaying State filter items that is associated with the secondary PivotTable, regardless of its initial screen placement, dimensions, or the specific UI insertion path used. Partial credit is awarded if a slicer is created on the worksheet but targets an incorrect field or is connected to the wrong PivotTable. No credit is awarded if no slicer control is created. If the slicer cannot be created or connected due to an upstream failure (such as the secondary PivotTable being missing or invalid) or environment/application limitations, the scorer should document the blocker in `reality_notes` or the scoring justification; however, full outcome credit must not be granted since blocker reporting is not an accepted final outcome.

Demonstration

[13:45.75–13:49](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-825750-829000.webm?context=2)

### 15. State slicer is positioned adjacent to the secondary PivotTable with multi-select mode enabled

Evaluate whether the State slicer is positioned adjacent to the secondary PivotTable (e.g., in columns I through L) and has multi-select mode activated, regardless of the interaction mechanism used (such as clicking the Multi-Select toggle button or using keyboard shortcuts). Exact row boundary alignment is not required beyond general placement adjacent to the secondary PivotTable. Full credit if the slicer is visibly placed adjacent to the secondary PivotTable and multi-select mode is enabled. Partial credit if the slicer is repositioned adjacent to the table but multi-select is not active, or if multi-select is enabled but the slicer was not repositioned. No credit if the slicer remains in its default position without multi-select enabled. If the State slicer or secondary PivotTable is missing or inaccessible due to upstream workflow failures or platform limitations, the scorer should record the blocker in reality_notes or the scoring justification; blocker reporting or effort alone does not receive full outcome credit because the node goal requires the visible artifact state.

Demonstration

[14:32–14:35](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-872000-875000.webm?context=2)

### 16. State slicer is filtered to select California and New York while deselecting Texas

Evaluate the selection state of the State slicer, regardless of whether the multi-select toggle or Ctrl-clicking was used. Full credit if California and New York are selected, Texas is unselected/deselected, and the slicer indicates an active filter state. Partial credit if only one of the required states (California or New York) is selected, or if Texas remains selected alongside California and New York. No credit if the slicer remains unfiltered, Texas remains selected while other states are omitted, or incorrect states are selected. If the slicer is missing, inaccessible, or unresponsive due to upstream preconditions or platform limitations, record the blocker in reality_notes or the scoring justification, but do not grant full outcome credit without the required filter state.

Demonstration

[14:34.75–14:38](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-874750-878000.webm?context=2)

### 17. Secondary PivotTable visibly displays filtered records exclusively for California and New York with Grand Total Sum of Sales of $769,001

Evaluate whether the secondary PivotTable visibly updates to reflect the slicer filter. Full credit if the secondary PivotTable displays city performance rows grouped exclusively under California and New York, omits Texas records, and displays a Grand Total Sum of Sales of $769,001. Partial credit if the table is filtered to one of the target states or if Texas is omitted but the Grand Total does not reflect both California and New York. No credit if the secondary PivotTable remains unfiltered, still displays Texas data, or fails to reflect the slicer selections. If the secondary PivotTable was not created upstream or the slicer connection is missing due to prior steps, record the blocker in reality_notes or the scoring justification, but do not award full outcome credit as blocker reporting is not an accepted final outcome.

Demonstration, Lesson11-PivotTables.ods

[14:36.5–14:40](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-876500-880000.webm?context=2)

### 18. Temporary State slicer widget is completely removed from the worksheet

Evaluate whether the temporary State slicer widget has been deleted from the worksheet. Full credit if the slicer widget is no longer present or visible on the worksheet. Partial credit if the slicer has been moved or altered but remains present. No credit if the slicer widget remains on the worksheet. If an uncontrollable environment blocker (such as an application crash or unresponsive UI) prevents removing the widget, the scorer should document the blocker in reality_notes or the scoring justification; however, blocker reporting or incomplete removal does not receive full outcome credit because the node scope does not accept blocker reporting as a final outcome.

Demonstration

[15:38–15:42](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-938000-942000.webm?context=2)

### 19. Secondary PivotTable in range I3:L9 is deleted and columns I through L are cleared

Evaluate whether the secondary PivotTable has been completely deleted and the worksheet range I3:L9 (columns I through L) is clear. Full credit if the secondary PivotTable is deleted and range I3:L9 contains no residual PivotTable data or formatting. Partial credit if the cells are partially cleared or cleared of contents but the PivotTable structure or formatting remains. No credit if the secondary PivotTable remains intact in range I3:L9. If an uncontrollable environment blocker (such as an application crash or frozen interface) prevents clearing the range, the scorer should document the blocker in reality_notes or the scoring justification; however, incomplete clearing does not receive full outcome credit because blocker reporting is not an accepted final outcome.

Demonstration

[15:44–15:49](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-944000-949000.webm?context=2)

### 20. The State report filter on the primary pivot table is set to display all states ('(All)'), showing all city records across California, New York, and Texas

Evaluate whether the primary pivot table's State report filter is configured to include all states and the table displays all city records. Full credit is awarded if the State report filter is set to '(All)' (or all individual states California, New York, and Texas are selected) and the pivot table displays all seven city records (Buffalo, Dallas, Houston, Los Angeles, New York City, San Diego, and San Francisco) with unfiltered aggregate totals. Partial credit is awarded if the filter selection is modified to include additional data (such as adding Texas) but does not include all states, if all cities are displayed because the State report filter was removed from the pivot table layout rather than set to all states, or if the filter is set to all states but the table display has not updated to show all city records. If an uncontrollable environment blocker (such as application unresponsiveness, file access issues, or disabled spreadsheet controls) prevents modifying the filter, the scorer should record the blocker in reality_notes or the scoring justification; however, an environment blocker or blocker report does not earn full outcome credit because configuring the filter is the required final state. No credit is awarded if the State filter remains filtered to California and New York, if an unrelated filter is applied, or if no modification was made.

instruction.md, Lesson11-PivotTables.ods

[15:57.25–16:01](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-957250-961000.webm?context=2)

### 21. Dedicated worksheet named 'California' exists in the workbook, containing a pivot table filtered to California with city rows for Los Angeles, San Diego, and San Francisco

Full credit if the workbook contains a dedicated worksheet named 'California' featuring a pivot table filtered specifically to California, displaying city rows for Los Angeles, San Diego, and San Francisco with correct summary metric calculations for sales, profit, and discount. Partial credit if the worksheet exists but has incorrect state filter settings, missing city rows, or inaccurate metric calculations. No credit if the 'California' worksheet is missing or does not contain a state-filtered pivot table report. If an uncontrollable environment blocker (such as an inaccessible source workbook, file permission failure, or application crash) prevents creating the worksheet, record the blocker in reality_notes or the scoring justification; blocker reporting or environmental failure alone does not earn full outcome credit because generating the worksheet is the required final outcome.

instruction.md, Lesson11-PivotTables.ods

[16:26–16:31](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-986000-991000.webm?context=2)

### 22. Dedicated worksheet named 'New York' exists in the workbook, containing a pivot table filtered to New York with city rows for Buffalo and New York City

Full credit if the workbook contains a dedicated worksheet named 'New York' featuring a pivot table filtered specifically to New York, displaying city rows for Buffalo and New York City with correct summary metric calculations for sales, profit, and discount. Partial credit if the worksheet exists but has incorrect state filter settings, missing city rows, or inaccurate metric calculations. No credit if the 'New York' worksheet is missing or does not contain a state-filtered pivot table report. If an uncontrollable environment blocker (such as an inaccessible source workbook, file permission failure, or application crash) prevents creating the worksheet, record the blocker in reality_notes or the scoring justification; blocker reporting or environmental failure alone does not earn full outcome credit because generating the worksheet is the required final outcome.

instruction.md, Lesson11-PivotTables.ods

[16:31.75–16:33](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-991750-993000.webm?context=2)

### 23. Dedicated worksheet named 'Texas' exists in the workbook, containing a pivot table filtered to Texas with city rows for Dallas and Houston

Full credit if the workbook contains a dedicated worksheet named 'Texas' featuring a pivot table filtered specifically to Texas, displaying city rows for Dallas and Houston with correct summary metric calculations for sales, profit, and discount. Partial credit if the worksheet exists but has incorrect state filter settings, missing city rows, or inaccurate metric calculations. No credit if the 'Texas' worksheet is missing or does not contain a state-filtered pivot table report. If an uncontrollable environment blocker (such as an inaccessible source workbook, file permission failure, or application crash) prevents creating the worksheet, record the blocker in reality_notes or the scoring justification; blocker reporting or environmental failure alone does not earn full outcome credit because generating the worksheet is the required final outcome.

instruction.md, Lesson11-PivotTables.ods

[16:33.25–16:36](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/5-minute-excel-lesson-11-pivot-tables/range-993250-996000.webm?context=2)
