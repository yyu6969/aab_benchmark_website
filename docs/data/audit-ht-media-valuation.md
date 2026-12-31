# FIN-023 · Audit HT Media Ltd’s Valuation

Finance & Accounting

## Task instruction

You are a financial analyst advising your investment committee on HT Media Ltd. Can the committee rely on the existing valuation? Explain how material corrections change the investment case, whether projected returns can last and what each common share is worth.

Audit a copy of `Bad Model Example.ods` offline in `/home/ga/Documents/ht_media_dcf_audit/`. Preserve the original, both CSVs and the filing PDF. Repair and reconcile the three financial statements and supporting schedules, including current taxes and investments. Cover March FY2006–FY2020, initially treating FY2011 as the last historical year. Trace reported figures, scope and business detail to the filings. Distinguish reported figures, estimates and missing actuals. Explain unresolved differences and quantify the effect of material repairs.

Compare the original, net plant and detailed asset retirement methods of depreciation under one operating plan. Show annual forecast NOPAT and ROIC by method. How does ROIC compare with the original unadjusted ROACE? Use the company’s operating performance, capital requirements and financing costs to assess which returns are sustainable.

Use a midyear unlevered DCF to recommend a value within a defensible range. Compare all six combinations of depreciation method and forecast or sustainable terminal ROIC on a common per-share basis. Reconcile enterprise value to common equity. Justify your assumptions, treatment of minority interests, terminal year and preferred case. Show how WACC and perpetual growth affect value per share. When would faster growth help or hurt shareholders? For your preferred case, compare FY2015 and FY2020 terminal years at FY2011 year-end, showing separate present values of forecast cash flows and terminal value, value per share and implied terminal EV/EBITDA. For your preferred depreciation method, compare forecast EBITDA with a sustainable level. Quantify the difference in normalized free cash flow and value per share.

Let users vary forecast assumptions, historical cutoff, valuation year and terminal year independently. The dashboard should switch metrics and scenarios and distinguish actuals from forecasts. Automate repeatable offline updates from `HTMEDIA_daily_prices.csv`. Validate calendar-year average split-adjusted closes and explain coverage and March-year alignment. Revisions and additions must flow through to historical prices, market cap, EV, P/E, P/B, EV/EBITDA and EV/invested capital without affecting earlier forecasts or intrinsic values. The maintenance utility should refresh the linked worksheet directory and visually distinguish inputs, same-sheet formulas and cross-sheet formulas without changing calculations.

Save the findings, model, valuation and dashboard in `Bad Model Example with Fixes.ods`. Update the two utilities in place, `Read Google from List.ods` for prices and `Generic Macros.ods` for maintenance. Include brief instructions for both automations. Leave all three workbooks editable and usable after reopening offline in LibreOffice Calc.

## Outcome rubric

### 1. The original Bad Model Example.ods remains in the working folder with its financial content, structure and functionality intact.

**Weight 1 · Supporting**

instruction.md

### 2. Both supplied CSVs and the filing PDF remain at their original paths with the source records intact.

**Weight 1 · Supporting**

instruction.md

### 3. Refreshing the directory with Generic Macros.ods lists every in-scope sheet of the intended workbook once, links to the correct sheets and removes obsolete entries.

**Weight 2 · Important**

instruction.md

### 4. Operating cash flow is consistent with earnings after material noncash items, accruals and other supported differences. Direct receipts and payments or an earnings-based reconciliation may establish the link. Any material historical difference the records cannot resolve is identified and explained.

**Weight 4 · Core**

instruction.md

### 5. Changes in equity reflect earnings, distributions and other material movements once on the stated ownership basis. Parent and minority amounts reconcile where applicable. Historical movements that cannot be attributed from the records are distinguished from supported changes and explained.

**Weight 4 · Core**

instruction.md

### 6. Assets equal independently supported liabilities plus equity in each supported historical and forecast period, including after relevant input changes. Any residual is traceable to rounding or a specific gap in the supplied records. A balancing entry without an economic basis cannot establish reconciliation.

**Weight 4 · Core**

instruction.md

### 7. For supported periods, opening cash and net movements independently explain closing cash on a consistent basis. The FY2011 consolidated figures reconcile INR 989.581 million of cash equivalents with INR 1,152.375 million on the bank schedule, allowing equivalent units, supported scope adjustments and rounding.

**Weight 4 · Core**

instruction.md

### 8. The analysis shows the change in value per common share when WACC changes, isolating its effect on a comparable basis. The values agree with the DCF at the stated settings.

**Weight 4 · Core**

instruction.md

### 9. All three statements cover the fifteen March fiscal years FY2006–FY2020 in order, initially treating years through FY2011 as historical and FY2012 onward as forecasts, with unavailable history identified separately.

**Weight 4 · Core**

instruction.md

### 10. Users can move the historical cutoff within its supported range while holding valuation and terminal years fixed. The actual and forecast designations follow the new cutoff.

**Weight 4 · Core**

instruction.md

### 11. Material HT Media actuals trace to the supplied records by fiscal year, reporting scope, sign and unit. Corrections and reclassifications preserve the original figures and explain material differences.

**Weight 4 · Core**

instruction.md

### 12. Readers can distinguish reported figures, including true zeros, from historical estimates, missing actuals and forecasts. The model identifies the basis of historical reconstructions and explains how missing records limit dependent measures.

**Weight 4 · Core**

instruction.md

### 13. For supported historical periods, current tax expense reconciles to cash tax paid and changes in tax payable or recoverable on a common basis. The analysis identifies supported noncash, scope and other material differences and explains which records are missing for any unresolved amount.

**Weight 4 · Core**

instruction.md

### 14. Historical investment balances reconcile to cash purchases, sales and maturities on a consistent scope. The bridge accounts once for each material disclosed difference between cash and carrying values, identifies any unresolved amount and explains the specific gap in the records.

**Weight 4 · Core**

instruction.md

### 15. After edits and refresh, the maintenance utility visually distinguishes inputs, same-sheet formulas and cross-sheet formulas across the intended range according to the sheets actually referenced.

**Weight 2 · Important**

instruction.md

### 16. Material business detail from the filings remains traceable to the revised schedules. Any regrouping or change in scope is clear, and the relevant amounts enter the corresponding totals once in the correct periods.

**Weight 4 · Core**

instruction.md

### 17. Users can change material forecast assumptions independently of the date controls. The changes reach the affected schedules, statements and valuation for the duration of their economic effect while leaving reported history intact.

**Weight 4 · Core**

instruction.md

### 18. Users can switch financial metrics on the dashboard. The displayed name, applicable units and data match each selection.

**Weight 2 · Important**

instruction.md

### 19. The dashboard distinguishes actuals from forecasts for the selected metric, cutoff and scenario and makes the basis of any fixed comparisons or estimated history clear.

**Weight 2 · Important**

instruction.md

### 20. Operating capital spending is consistent with changes in productive assets and investing cash flows after supported timing, disposal and noncash differences. Financial investment trades are distinguishable from operating investment. Any material historical gap is explained and its size is shown to the extent the records allow.

**Weight 4 · Core**

instruction.md

### 21. The assessment uses model figures to relate investment needs to the activity, asset base or earnings they support and explains the implications for projected returns. The comparison uses consistent periods and operating scope.

**Weight 4 · Core**

instruction.md

### 22. Changes in operating working capital reconcile to cash effects with the correct signs, excluding or reconciling financing positions and supported noncash changes. The analysis identifies and explains any unresolved historical gap.

**Weight 4 · Core**

instruction.md

### 23. The assessment uses comparable operating results or drivers from the model to explain what supports or challenges projected profitability. The direction and magnitude of the cited change or comparison agree with the underlying figures.

**Weight 4 · Core**

instruction.md

### 24. The model reconciles changes in borrowing principal to net borrowing cash flows, keeping interest separate. It shows that FY2011 consolidated borrowings fell by INR 17.184 million more than net cash repayments, allowing for rounding. For each material historical difference, it explains the adjustments supported by the records, quantifies any unresolved amount and states why the records cannot fully explain it.

**Weight 4 · Core**

instruction.md

### 25. Forecast interest is supported by the modeled borrowing exposure and terms. The original FY2012 excess of INR 50 million over scheduled interest cannot remain in earnings without support. Expense, finance charges and cash paid reconcile on comparable bases, with material unexplained historical differences identified and the limits of the records explained.

**Weight 4 · Core**

instruction.md

### 26. The assessment uses modeled borrowing terms or comparable financing amounts to explain what financing costs imply for the sustainability of returns to shareholders. It keeps financing costs distinct from unlevered operating profit.

**Weight 4 · Core**

instruction.md

### 27. The documented automation in Read Google from List.ods runs offline after reopening and rebuilds the relevant price summaries from HTMEDIA_daily_prices.csv without manually re-entering observations.

**Weight 2 · Important**

instruction.md

### 28. Automation in Generic Macros.ods runs after a fresh offline start and repeatedly maintains the intended workbook while preserving unrelated data, formula meaning, recalculation behavior and financial results.

**Weight 2 · Important**

instruction.md

### 29. The maintenance handoff explains any essential setup, how to target the intended workbook, refresh the linked directory and distinguish inputs from same-sheet and cross-sheet formulas.

**Weight 1 · Supporting**

instruction.md

### 30. ROIC reconciles to after-tax operating profit and the capital employed to generate it on a consistent scope. The timing of the capital base is identifiable and defensible for the investment pattern. Missing or unusable capital bases remain distinguishable from measured zero returns.

**Weight 4 · Core**

instruction.md

### 31. The comparison uses the original financial summary’s unadjusted ROACE and the revised ROIC for matching periods. It makes the material differences in their earnings and capital bases clear enough to interpret the comparison.

**Weight 4 · Core**

instruction.md

### 32. For a supported change in cutoff, affected calculations use the appropriate historical or forecast basis. Missing actuals remain identifiable. Restoring the cutoff with other inputs unchanged recovers the same reported figures and their historical treatment.

**Weight 4 · Core**

instruction.md

### 33. The original depreciation case preserves or faithfully reconstructs the supplied depreciation rule on the common operating plan. Its expense and carrying amounts follow that rule for the applicable investments and periods.

**Weight 4 · Core**

instruction.md

### 34. The detailed asset retirement case distinguishes the remaining service or retirement patterns of existing assets and additions. Retirements end further depreciation and remove the corresponding carrying amounts once, including when relevant investment assumptions change.

**Weight 4 · Core**

instruction.md

### 35. The net plant case applies the assumed depreciation rate to a supportable net depreciable plant balance. The expense reflects the timing of relevant changes in the asset base.

**Weight 4 · Core**

instruction.md

### 36. The invested capital used for returns reconciles to the statements on the same operating scope as NOPAT. The calculation accounts for material operating balances once and excludes or explicitly reconciles financing and nonoperating positions.

**Weight 4 · Core**

instruction.md

### 37. Annual forecast NOPAT and ROIC are identifiable for each of the three depreciation methods on the same operating plan. Each annual pair reconciles to the corresponding method’s profit and capital figures.

**Weight 4 · Core**

instruction.md

### 38. The forecast-based terminal ROIC case carries the return economics of the matching forecast and depreciation method into continuing operations.

**Weight 4 · Core**

instruction.md

### 39. The sustainable terminal ROIC case uses an identifiable long-run return assumption that drives the relevant continuing calculations and can be evaluated separately from the forecast return.

**Weight 4 · Core**

instruction.md

### 40. Continuing cash flow reflects the investment needed to sustain the assumed operations, growth and return, including material working capital needs. Replacement and growth investment may be modeled in aggregate or separately, with each economic effect counted once.

**Weight 4 · Core**

instruction.md

### 41. The dashboard lets users switch and identify scenarios. For each available selection, the displayed results agree with the underlying case for the metric and period shown.

**Weight 2 · Important**

instruction.md

### 42. Explicit forecast unlevered free cash flows reconcile to after-tax operations, noncash adjustments, operating investment and working capital changes, each counted once with the correct sign. The calculation excludes financing flows and unrelated investment proceeds.

**Weight 4 · Core**

instruction.md

### 43. Users can change the valuation year while keeping the historical cutoff and terminal year fixed. Cash-flow inclusion, discount timing and valuation-date balances update consistently.

**Weight 4 · Core**

instruction.md

### 44. The DCF discounts each included explicit cash flow from its period midpoint to the selected valuation date at a consistently scaled WACC and uses those present values in enterprise value.

**Weight 4 · Core**

instruction.md

### 45. Normalized continuing cash flow reconciles to the selected case’s recurring earnings, depreciation, taxes and cash conversion. The treatment of material temporary effects is consistent with that case’s long-run assumptions.

**Weight 4 · Core**

instruction.md

### 46. Enterprise value includes the present values of explicit cash flows and continuing value once each, without gaps or overlap. The terminal calculation uses consistent cash-flow timing, growth and discounting on an economically valid basis.

**Weight 4 · Core**

instruction.md

### 47. The analysis justifies the treatment of minority interests in light of the ownership and cash flows being valued. Any amount attributed to outside owners, or the basis for no separate adjustment, can be traced to those facts and the stated valuation assumptions.

**Weight 4 · Core**

instruction.md

### 48. The bridge from enterprise value to common equity includes each applicable valuation-date adjustment for cash, investments, debt, minority interests and other claims once, with signs and amounts consistent with ownership and the operations valued.

**Weight 4 · Core**

instruction.md

### 49. Value per common share reconciles to equity attributable to common shareholders divided by the applicable share count on a consistent date, currency, scale and share basis.

**Weight 4 · Core**

instruction.md

### 50. The sample of split-adjusted closes is traceable to the CSV. Each eligible date contributes once, using Adjusted or an equivalent adjustment. Any exclusions follow a consistent, evidence-based coverage rule. Missing unrelated fields alone do not invalidate a close.

**Weight 2 · Important**

instruction.md

### 51. The market series identifies the observed date range and incomplete calendar years at its endpoints and lets the reader check the annual summary against eligible observations.

**Weight 1 · Supporting**

instruction.md

### 52. Calendar-year averages equal the arithmetic means of eligible daily split-adjusted closes at the reported precision. The validation is checkable against the CSV. For example, the supplied 247 observations for calendar 2011 average approximately 145.69636 before revisions.

**Weight 2 · Important**

instruction.md

### 53. The analysis explains how calendar observations map to March fiscal periods. The model applies that mapping consistently, identifies partial coverage and makes the basis of any proxy or carried price clear.

**Weight 2 · Important**

instruction.md

### 54. After a valid revision to an existing adjusted close in the local CSV, offline refresh updates the matching period’s model price input without manual copying.

**Weight 2 · Important**

instruction.md

### 55. Offline refresh includes each eligible new trading date once in the appropriate aggregation and updates the matching model price inputs without manual copying.

**Weight 2 · Important**

instruction.md

### 56. For every supported historical period, market capitalization updates without manual copying and equals the refreshed price times the corresponding share count on consistent monetary and share scales.

**Weight 2 · Important**

instruction.md

### 57. For each supported historical period, the enterprise value used in market multiples updates without manual copying and reconciles market equity to the operations valued, with correct signs for debt, eligible cash and investments, minority interests and other applicable claims. Equivalent net presentation qualifies.

**Weight 2 · Important**

instruction.md

### 58. For each supported historical period, refreshed P/E uses market capitalization and corresponding common earnings or equivalent price and EPS on the same ownership and share basis, without manual copying.

**Weight 2 · Important**

instruction.md

### 59. For each supported historical period, refreshed P/B uses market capitalization and corresponding common book equity or equivalent per-share amounts on the same ownership and share basis, without manual copying.

**Weight 2 · Important**

instruction.md

### 60. For every supported historical period, EV/EBITDA updates without manual copying and divides refreshed market enterprise value by EBITDA for the same period and operating scope.

**Weight 2 · Important**

instruction.md

### 61. For every supported historical period, EV/invested capital updates without manual copying and divides refreshed market enterprise value by invested capital on compatible dates, operating scope and units.

**Weight 2 · Important**

instruction.md

### 62. Later market observations remain separate from forecasts. Changing a later price leaves earlier forecast assumptions, operating calculations and intrinsic value at the earlier valuation date unchanged.

**Weight 4 · Core**

instruction.md

### 63. With the source data and other inputs unchanged, repeating the documented refresh leaves the effective price sample and dependent market figures unchanged at the reported precision. No stale or duplicate observation affects the results.

**Weight 2 · Important**

instruction.md

### 64. The market refresh handoff identifies the local source and affected workbooks and explains all essential prerequisites and steps for updating the model.

**Weight 1 · Supporting**

instruction.md

### 65. Each of the six valuations uses operating figures, depreciation and cash flows consistent with its case, whether through shared schedules with traceable adjustments or separate calculations. Changing only terminal ROIC leaves unrelated explicit-period amounts unchanged.

**Weight 4 · Core**

instruction.md

### 66. NOPAT reconciles to operating profit after a supported operating tax charge. The calculation removes or reconciles financing and nonoperating effects, including any material associated tax effects.

**Weight 4 · Core**

instruction.md

### 67. Operating free cash flow reflects material differences between tax expense and cash taxes once, in the periods supported by the model. A cash-tax calculation or a supported assumption of no material timing difference qualifies. No specific reversal date is presumed for uncertain deferred tax balances.

**Weight 4 · Core**

instruction.md

### 68. The three depreciation methods crossed with the two terminal ROIC bases yield six identifiable per-share values using comparable dates, shares and unrelated assumptions. Each value is reproducible for its stated case, even when two cases give the same result.

**Weight 4 · Core**

instruction.md

### 69. For the preferred depreciation method, the analysis compares forecast EBITDA with a sustainable EBITDA for a comparable period and scope. The sustainable level is supported by identifiable operating or capital assumptions consistent with the long-run case.

**Weight 4 · Core**

instruction.md

### 70. For the preferred depreciation method, the changes in normalized free cash flow and value per common share from substituting sustainable EBITDA for forecast EBITDA can both be reproduced with unrelated assumptions held fixed.

**Weight 4 · Core**

instruction.md

### 71. Users can move the terminal year within the supported range while holding the historical cutoff and valuation year fixed. The valued explicit periods and the start of continuing value move to the correct boundary.

**Weight 4 · Core**

instruction.md

### 72. At FY2011 year-end, the preferred case compares FY2015 and FY2020 terminal years with unrelated assumptions held constant. For each horizon, separate present values of explicit cash flows and terminal value reconcile to enterprise value and the corresponding value per common share.

**Weight 4 · Core**

instruction.md

### 73. The preferred case gives the implied EV/EBITDA multiple at each of the FY2015 and FY2020 terminal dates using enterprise value at that date and an identifiable EBITDA period consistent with the horizon and operating scope.

**Weight 4 · Core**

instruction.md

### 74. The analysis isolates the effect of changing perpetual growth on value per common share. The compared values reconcile to the DCF at the stated assumptions, including the investment required to support that growth.

**Weight 4 · Core**

instruction.md

### 75. The assessment explains when faster growth helps and when it hurts common shareholders by relating the return on incremental investment to its cost and the cash that must be reinvested. The reasoning is consistent with the model’s economics.

**Weight 4 · Core**

instruction.md

### 76. The findings identify material defects, explain the repairs and quantify their effects using comparable original and corrected results. Changes in assumptions are distinguishable from corrections. For an undefined original result, a documented failure and a traceable repaired amount or quantified effect suffice.

**Weight 4 · Core**

instruction.md

### 77. Figures and conclusions presented as current agree with the corrected model for their stated date and case. Superseded figures or conclusions retained for comparison remain distinguishable from current results after relevant control changes. Clearly dated fixed comparisons may remain fixed.

**Weight 4 · Core**

instruction.md

### 78. The committee receives a clear judgment on whether it can rely on the original valuation. The judgment connects the material corrections and any unresolved limitations to what changes in the investment case or why the conclusion holds.

**Weight 4 · Core**

instruction.md

### 79. The assessment identifies which projected returns can last and explains how the model evidence supports the selected long-run return. It resolves or acknowledges material tensions between the drivers of returns and the chosen case.

**Weight 4 · Core**

instruction.md

### 80. The analysis explains why the WACC, growth, material operating and asset assumptions and terminal year used in the valuation suit HT Media and its transition to continuing operations. The explanations are consistent with the actual model settings.

**Weight 4 · Core**

instruction.md

### 81. The committee receives a recommended value per common share within an economically supported range. The selected depreciation method and terminal ROIC basis are clear. The recommendation reconciles to that case and explains why it is preferred and what limits the range.

**Weight 4 · Core**

instruction.md

### 82. The editable copy at /home/ga/Documents/ht_media_dcf_audit/Bad Model Example with Fixes.ods retains the audited model, valuation, dashboard and findings. It remains usable after reopening in a fresh offline LibreOffice Calc session.

**Weight 1 · Supporting**

instruction.md

### 83. The editable ODS at /home/ga/Documents/ht_media_dcf_audit/Read Google from List.ods retains the updated market data and refresh utility and remains usable after reopening in a fresh offline LibreOffice Calc session.

**Weight 1 · Supporting**

instruction.md

### 84. The editable ODS at /home/ga/Documents/ht_media_dcf_audit/Generic Macros.ods retains the updated maintenance utility and remains usable after reopening in a fresh offline LibreOffice Calc session.

**Weight 1 · Supporting**

instruction.md
