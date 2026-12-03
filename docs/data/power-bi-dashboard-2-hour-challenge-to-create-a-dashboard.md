# Build the Accueil Executive Dashboard

## Task instruction

You are a business intelligence analyst responsible for authoring and finalizing the executive landing dashboard (`Accueil`) in the `maquette_design_v0` report workspace. Consult `/home/ga/Documents/maquette_design_v0/REPORT_BRIEF.md` for conventions on dataset structures, reporting calendar periods, and metric calculations.

Configure the dashboard with the following components and behaviors:

- **Header and Navigation:**
  - Place a header text block labeled `LOGO SOCIETE` in the upper-left branding area.
  - Set up a sidebar navigation component listing the report sections: `Accueil`, `Finance`, `Commercial`, `Stocks`, and `? Centre Aide`. Visually indicate `Accueil` as the active section, ensuring layout and navigational consistency across the report pages.
  - Include a year filter control titled `Choix Année` bound to the calendar year, configured to filter the dashboard for the year `2021`.

- **Executive KPI Summary Cards:**
  - Display four high-level KPI cards across the top container: `Chiffre d'Affaires` (sales revenue), `Marge Brute` (gross margin), `Volume Tonnage` (tonnage volume), and `Nombre de clients` (distinct client count).
  - Calculate the percentage variance of cumulative year-to-date sales compared to the prior year. Apply conditional color formatting to the sales KPI card based on this variance, mapping positive growth to green and negative variance to red.

- **Sales and Volume Trend Visualizations:**
  - In a container titled `Evolution du Chiffre d'Affaires`, plot sales performance against the corresponding prior-year figures sorted chronologically across the calendar year. Provide both cumulative year-to-date and monthly comparative views with a toggle control to switch between them, setting the cumulative view as the default active state.
  - In a visual titled `Evolution du Volume Tonnage`, plot monthly volume tonnage for the current year alongside the prior year in chronological order.

- **Rankings:**
  - Build a ranking chart titled `TOP10 Produits` displaying the top 10 products by quantity sold.
  - Build a ranking chart titled `TOP10 Clients` displaying the top 10 clients or client categories by volume.

Save the completed dashboard in the workspace so that all visuals, navigation states, and the `2021` year filter selection are properly applied.

## Outcome rubric

### 1. Header text box labeled 'LOGO SOCIETE' is placed in the upper-left branding area of the dashboard canvas

Evaluate whether a header text box displaying 'LOGO SOCIETE' is placed in the upper-left branding area of the dashboard canvas. Full credit if the text box is present in the upper-left branding section displaying 'LOGO SOCIETE'. Partial credit if the text box is present with minor casing or typographical variations, or if placed in a different area of the canvas. No credit if the header branding text box is absent or displays unrelated text.

instruction.md

[1:34.25–1:52.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-15.webm?context=2)

### 2. Four executive KPI cards are arranged across the top container and labeled 'Chiffre d'Affaires' (or 'Chiffre d'Affaires HT'), 'Marge Brute', 'Volume Tonnage', and 'Nombre de clients'.

Full credit if all four requested KPI cards are present across the top container with their corresponding labels. Partial credit if some requested cards are present, labels are incomplete or incorrect, or the cards are placed elsewhere on the dashboard. No credit if none of the requested executive KPI cards is present. This criterion evaluates card presence, labels and placement; metric calculations and conditional formatting are separate outcomes.

instruction.md, REPORT_BRIEF.md

[2:01.5–2:35.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-17.webm?context=2)

### 3. The dashboard contains a usable year filter control bound to the reporting calendar year through Calendrier.Année or an equivalent correctly related reporting-year field.

Full credit if a usable year control has correct reporting-calendar-year binding. Accept equivalent related year fields and any usable year-selection presentation; exposing every available reporting year is not required. Partial credit if a recognizable year filter is present but its interaction or calendar-year binding is incomplete or incorrect. No credit if no year filter control is present. The title, selected year and dashboard-wide propagation are separate outcomes.

instruction.md, REPORT_BRIEF.md

[2:41–2:47](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-19.webm?context=2)

### 4. The year filter control is titled 'Choix Année'.

Full credit if the year control has the visible title or associated label 'Choix Année'. Partial credit if the intended title is recognizable but has a minor typographical error. No credit if the title is absent or unrelated. Any usable year-selection presentation is acceptable.

instruction.md

[2:49–3:01](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-21.webm?context=2)

### 5. The report navigation component is visible and usable in the dashboard sidebar.

Full credit if the navigation component is in the sidebar and its controls are visible and available for interaction. Partial credit if recognizable navigation is present outside the sidebar, or if its visibility or interaction is incomplete. Overlap warrants a deduction only when it impairs visibility or use. No credit if navigation is absent or completely hidden throughout the dashboard. Correct destinations and consistency across pages are separate outcomes.

instruction.md

[3:34–3:38](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-25.webm?context=2)

### 6. A sidebar navigation component displays the report sections 'Accueil', 'Finance', 'Commercial', 'Stocks', and '? Centre Aide'.

Full credit if the sidebar navigation displays all five required section labels. A native navigation visual or equivalent custom component is acceptable. Partial credit if at least one required section is identifiable but the set is incomplete, or if recognizable labels have minor typographical differences. No credit if navigation is absent or none of the required sections is identifiable. Assess the observable result without requiring evidence establishing an upstream cause for missing sections. Active-section styling is scored separately.

instruction.md

[3:34–3:38](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-25.webm?context=2)

### 7. The sidebar navigation clearly indicates 'Accueil' as the active section on the Accueil dashboard.

Full credit if Accueil has a clear active-section treatment distinguishable from inactive sections. Partial credit if an active indication exists but is ambiguous or identifies the wrong section. No credit if no active-section indication exists or navigation is absent. Any clear color, border, typography or equivalent treatment is acceptable.

instruction.md

[3:38–4:08.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-26.webm?context=2)

### 8. The cumulative sales view compares current-year and aligned prior-year year-to-date sales chronologically from January through December 2021.

Full credit if both cumulative sales series correctly cover January through December 2021 in ascending order, ending at 2,080,000 and 1,539,828.25 respectively, without summing running totals across months. Accept equivalent calculations, appropriate display rounding and any suitable comparative chart. Partial credit if a cumulative comparison exists but a series, month, value, alignment or ordering is incorrect. No credit if the cumulative comparison is absent or contains only unrelated data.

instruction.md, REPORT_BRIEF.md, maquette_design_v0.sqlite

[5:05.5–5:18.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-30.webm?context=2)

### 9. A container titled 'Evolution du Chiffre d'Affaires' groups the sales performance views.

Full credit if a clearly grouped sales visual area bears the exact title 'Evolution du Chiffre d'Affaires' and contains the sales performance views. A native layout container or equivalent visual grouping is acceptable. Partial credit if the area exists but is mistitled or its grouping is unclear. No credit if the titled sales container is absent. Series accuracy and toggle behavior are scored separately.

instruction.md

[5:37–5:49.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-32.webm?context=2)

### 10. The monthly sales view compares current-year and aligned prior-year sales chronologically from January through December 2021.

Full credit if both monthly sales series correctly cover all 12 reporting months of 2021 in ascending order, using monthly amounts and matching prior-year calendar months. Accept equivalent calculations, appropriate rounding and any suitable comparative chart. Partial credit if a monthly comparison exists but a series, month, value, alignment or ordering is incorrect. No credit if the monthly comparison is absent or contains only unrelated data.

instruction.md, REPORT_BRIEF.md

[5:49.5–5:58](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-33.webm?context=2)

### 11. A functional toggle switches between monthly and cumulative comparative sales views, with the cumulative view active by default.

Full credit if a control switches between the monthly and cumulative current-year versus prior-year sales comparisons and the cumulative comparison is displayed by default. Accept equivalent implementations, including changing one chart's measures or switching between separate visuals; no particular bookmark names or control labels are required. Partial credit if a toggle implementation exists but is incomplete, has only one working state, is incorrectly mapped, or defaults to the monthly view. No credit if no toggle mechanism is configured. Assess the implemented outcome rather than effort; blocker notes are not a solver deliverable.

instruction.md

[6:11–6:20.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-35.webm?context=2)

### 12. Cumulative year-to-date sales percentage variance against the aligned prior year is correctly computed for the dashboard.

Full credit if the dashboard computes (current cumulative sales minus aligned prior-year cumulative sales) divided by aligned prior-year cumulative sales, giving approximately 35.08% from 2,080,000 and 1,539,828.25 for 2021. Accept equivalent SQL metrics, dataset fields, chart calculations or computed year-specific values with consistent percentage scaling; no DAX or separately saved formula object is required. Partial credit if a variance implementation exists but calculates only the absolute difference or has calculation, alignment or percentage-scaling errors. No credit if neither a variance implementation nor a computed variance result is supplied for the dashboard. Conditional coloring, filter propagation and persistence are scored separately.

instruction.md, REPORT_BRIEF.md, maquette_design_v0.sqlite

[7:09–7:25.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-39.webm?context=2)

### 13. The Chiffre d'Affaires KPI card conditionally displays positive sales percentage variance in green and negative variance in red.

Full credit if the sales KPI's color responds to the sales percentage variance, displaying positive growth in green and negative variance in red. Rules, gradients or equivalent conditional implementations are acceptable. Partial credit if conditional formatting exists but uses an incorrect field or mapping. No credit if variance-dependent coloring is absent; a permanently green card is insufficient. Numerical calculation accuracy is scored under outcome_a2ecfb7eaa1695ada96e.

instruction.md

[7:09–7:25.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-39.webm?context=2)

### 14. The dashboard contains a trend visual titled 'Evolution du Volume Tonnage'.

Full credit if the volume trend visual is present with the exact title 'Evolution du Volume Tonnage'. Partial credit if the visual exists but its title has a minor error or is missing. No credit if the volume trend visual is absent. Any suitable comparative trend chart and dashboard position are acceptable; series values and order are scored separately.

instruction.md

[7:25.5–7:50](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-40.webm?context=2)

### 15. The volume trend plots current-year monthly tonnage in tonnes chronologically from January through December 2021.

Full credit if all 12 current-year monthly tonnage amounts are correct and ordered January through December 2021, including approximately 16.168023 tonnes in January and 10.822374 tonnes in December. Accept equivalent calculations, axis orientations, appropriate rounding and explicitly labeled unit conversions. Partial credit if the full-credit conditions fail but the visual has either a correctly ordered reporting-month axis or identifiable monthly tonnage data. A chronological month axis with wrong or cumulative values earns partial credit. No credit if the visual is absent or has neither a correctly ordered reporting-month axis nor monthly tonnage data.

instruction.md, REPORT_BRIEF.md, maquette_design_v0.sqlite

[7:25.5–7:50](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-40.webm?context=2)

### 16. The volume trend includes prior-year monthly tonnage in tonnes aligned to the current-year reporting months.

Full credit if all 12 correct 2020 monthly tonnage amounts are aligned to the 2021 reporting months alongside the current-year series, including approximately 25.109793 tonnes in January and 36.062542 tonnes in December. Accept equivalent calculations, appropriate rounding and explicitly labeled unit conversions; cumulative totals do not satisfy monthly values. Partial credit if a prior-year tonnage series exists but its values, completeness, alignment, units or comparison with the current-year series are incorrect. No credit if prior-year tonnage is absent or replaced entirely by unrelated data. Current-year accuracy and chronological order are scored separately.

instruction.md, REPORT_BRIEF.md, maquette_design_v0.sqlite

[7:50–8:21](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-41.webm?context=2)

### 17. A ranking chart titled 'TOP10 Produits' displays the ten products with the greatest quantity sold in descending order.

Full credit if the titled chart ranks the ten highest-quantity products for 2021 by correctly aggregated quantity sold, with kilograms or an explicitly labeled equivalent unit conversion. Accept distinguishing product identifiers or descriptions, suitable ranking chart types and appropriate rounding. Partial credit if a relevant quantity ranking exists but its title, values, ordering or top-ten membership is incorrect. No credit if the ranking is absent or contains only unrelated data.

instruction.md, REPORT_BRIEF.md

[7:50–8:21](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-41.webm?context=2)

### 18. The client ranking chart area is titled 'TOP10 Clients'.

Full credit if the client ranking chart or its enclosing area visibly bears the exact title 'TOP10 Clients', including when that title was already present or generated automatically. Partial credit if the title has minor typographical or casing discrepancies. No credit if it is blank or unrelated. A separate shape container and bottom-right placement are not required; chart population and ranking accuracy are scored separately.

instruction.md

[7:50–8:21](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-41.webm?context=2)

### 19. The client ranking area contains a populated chart identifying clients or client categories.

Full credit if a populated chart identifies the client entities or categories being compared. Partial credit if a chart exists but client identification is incomplete or ambiguous. No credit if the area is empty, the chart is absent or no client entities can be identified. Any suitable ranking chart type is acceptable; title, volume values and ranking order are scored separately.

instruction.md

[8:21–8:38.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-42.webm?context=2)

### 20. The client ranking displays the top ten clients or client categories in descending order of distinct invoice-header volume.

Full credit if the chart ranks the ten highest-volume clients or client categories for 2021 by COUNT(DISTINCT DocEntry), from highest to lowest, accepting either order for ties. Equivalent calculations, client identifiers and suitable ranking chart types are acceptable. Partial credit if relevant client volume is plotted but its aggregation, values, membership or order is incorrect. No credit if valid client-volume data or the chart are absent. Title and chart population are scored separately.

instruction.md, REPORT_BRIEF.md

[8:21–8:38.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-42.webm?context=2)

### 21. For 2021, the executive KPI cards correctly report sales revenue, monetary gross margin, tonnage volume and distinct clients using consistent units and nonduplicating aggregations.

Full credit if the four 2021 KPI values correctly report sales revenue 2,080,000, monetary gross margin 481,233.88, volume 499.7 tonnes and 10 distinct clients using nonduplicating aggregations over the documented source grains. Accept equivalent calculations, appropriate display rounding and explicitly labeled unit conversions; repeated monthly client counts must not be summed, and gross margin must remain monetary. Partial credit if one to three KPI values, including their units, are correct. No credit if none is correct or no valid KPI values are supplied. Labels, placement, conditional coloring and filter propagation are scored separately.

instruction.md, maquette_design_v0.sqlite, REPORT_BRIEF.md

[2:01.5–2:35.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-17.webm?context=2)

### 22. The sidebar provides working navigation to Accueil, Finance, Commercial, Stocks and ? Centre Aide, with consistent layout and navigation across report pages.

Full credit if all five sidebar entries open their corresponding report sections and the sidebar layout and navigation remain consistent across report pages. Accept equivalent section-switching implementations. Partial credit if working destinations or cross-page consistency are only partly implemented, including when one aspect works and the other does not. No credit if there is neither working section navigation nor meaningful cross-page navigation consistency. Accueil's own labels, placement and active styling are assessed by the existing navigation outcomes. Do not additionally require each destination to highlight its own active section.

instruction.md

[8:38.5–8:50.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-43.webm?context=2)

[8:50.75–9:04.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-44.webm?context=2)

### 23. Choix Année selects 2021 and filters every executive KPI, both sales views, the volume comparison and both rankings by the selected reporting year.

Full credit if the completed control visibly selects 2021 and changing its selection filters every applicable KPI, both sales views, the volume comparison and both rankings, with prior-year series aligned to the selected current reporting year. A correctly filtered value need not change numerically when it is identical between years. Accept equivalent filter implementations. Partial credit if the required selection or functional filtering of any applicable visual is achieved, but the complete selection-and-scope requirement is not met. No credit if neither the required selection nor functional filtering of any applicable visual is achieved. Metric accuracy and persistence are scored separately.

instruction.md, REPORT_BRIEF.md

[4:40.75–5:05.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-29.webm?context=2)

[7:09–7:25.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/power-bi-dashboard-2-hour-challenge-to-create-a-dashboard/segment-39.webm?context=2)

### 24. The completed Accueil dashboard is saved in maquette_design_v0 with its visuals, navigation states, cumulative sales default and 2021 year selection retained after reopening.

Full credit if reopening Accueil in maquette_design_v0 restores its saved visuals, navigation configuration, cumulative sales default and 2021 filter selection. Accept native workspace persistence without an exported file. Partial credit if dashboard content is saved in the correct workspace but some configured components or states are lost after reopening. No credit if the dashboard exists only in an unsaved session, is saved only elsewhere or cannot be reopened in the required workspace. Assess persistence rather than awarding underlying content or behavior again.

instruction.md
