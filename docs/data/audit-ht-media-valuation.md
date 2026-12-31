# FIN-023 · Audit HT Media Ltd’s Valuation

Finance & Accounting

## Task instruction

You are the financial analyst responsible for reviewing HT Media Ltd’s valuation for the investment committee. The committee needs to understand how material corrections affect the investment case, whether projected returns are sustainable and what range of values per common share is defensible. Your recommendation should identify a preferred case and its per-share value.

The working folder is `/home/ga/Documents/ht_media_dcf_audit/`. It contains the existing model `Bad Model Example.ods`, annual report extracts and supporting pages in `HTMEDIA_annual_report_extracts.csv` and `HTMEDIA_filing_pages.pdf`, historical trading data in `HTMEDIA_daily_prices.csv` and two supporting utility workbooks. The original model and source data must remain intact.

The audited model must integrate the income statement, balance sheet and cash flow statement for the March fiscal years FY2006–FY2020, with FY2011 as the initial historical cutoff. Reported figures, reporting scope and material business detail must remain traceable. The committee needs a quantified account of material corrections, a clear distinction between reported figures, estimates and unavailable actuals, and an explanation of any historical differences the available records cannot resolve.

The operating schedules and statements must reconcile, including the cash effects of operating working capital and capital spending, movements in equity and debt, and interest expense versus interest paid. The statements must balance without unexplained plugs, with closing cash independently reconciled. The operating and financing measures of invested capital must be independently derived and reconcilable.

The returns assessment should explain how ROIC on average invested capital compares with the unadjusted ROACE in the original financial summary and what would sustain or undermine projected returns. The operating review covers EBITDA growth and margin, CapEx relative to depreciation and EBITDA, operating working capital relative to EBITDA and borrowing costs on average debt.

The valuation range must cover all six combinations of depreciation method (original, net plant and detailed asset retirement) and terminal ROIC basis (forecast and sustainable). The six per-share values must be comparable on common dates and assumptions apart from the two case variables. The effect of each depreciation method on annual forecast NOPAT and ROIC should be clear under the same operating plan. The investment case must explain the principal assumptions, the choice of terminal year, the sensitivity to WACC and perpetual growth and the reasons for preferring one case.

The DCF must reflect unlevered free cash flows, midyear discounting, normalized terminal cash flows, long-term maintenance and growth reinvestment, operating and deferred taxes and a complete reconciliation from enterprise value to common equity at the valuation date, including cash, debt, investments and minority interests. The value attributed to minority shareholders should reflect their projected share of earnings during the explicit forecast and their continuing interest thereafter.

The committee is weighing FY2015 and FY2020 as possible terminal years for the preferred case. For each horizon, it needs the value per share at FY2011 year-end, the separate present values of explicit cash flows and terminal value, and the EV/EBITDA multiple implied at the terminal date.

A central concern is how much forecast EBITDA the business can sustain. For the preferred depreciation method, the committee needs the difference in normalized free cash flow and value per share between carrying forward forecast EBITDA and using the EBITDA supported by invested capital and a sustainable ROIC. The investment case should explain how higher perpetual growth affects reinvestment and value per share both when long-run ROIC exceeds WACC and when it falls short.

The model must support editable forecast assumptions and independent changes to the historical cutoff, valuation year and terminal year. Operating schedules, statements and valuation must remain consistent across dates and scenarios. An interactive dashboard must support metric and scenario selection and distinguish actuals from forecasts under the selected cutoff.

The market data utility must provide validated calendar-year averages of split-adjusted daily closing prices from the local CSV, with coverage and alignment to March fiscal years identified. Revisions and additions must flow through to the model’s historical market inputs, market capitalization, enterprise value, P/E, P/B, EV/EBITDA and EV/invested capital without manual copying. Subsequent market observations must remain separate from forecast assumptions and leave the earlier intrinsic valuation unchanged.

The maintenance utility must provide a refreshable linked worksheet directory and consistently distinguish inputs, same-sheet formulas and cross-sheet formulas. Both utilities must contain runnable automation that remains reliable on repeated use without duplicate entries, stale data or unintended changes to financial calculations.

The committee expects three editable workbooks in the working folder, with a brief handoff for both utility workflows. All three must remain usable after reopening offline in LibreOffice Calc.

- `Bad Model Example with Fixes.ods` — audited model, valuation, dashboard and findings.
- `Read Google from List.ods` — updated market data and refresh utility.
- `Generic Macros.ods` — updated model maintenance utility.

## Outcome rubric

### 1. The original Bad Model Example.ods remains in the working folder with its financial content, structure and functionality intact.

**Weight 1 · Supporting**

instruction.md

### 2. The supplied daily price CSV, annual report extracts and issuer pages remain at their original paths with all source records and substantive content intact.

**Weight 1 · Supporting**

instruction.md

### 3. Refreshing the directory with Generic Macros.ods lists every in-scope sheet of the intended workbook once, links to the correct sheets and removes obsolete entries.

**Weight 2 · Important**

instruction.md

### 4. Operating cash reconciles to earnings and relevant noncash movements, directly or through a bridge. Closing equity includes earnings, distributions and supported ownership changes, including minority effects, exactly once. The model isolates and explains any gaps in the historical records.

**Weight 4 · Core**

instruction.md

### 5. Assets equal liabilities plus equity in every supported historical and forecast period, including after scenario changes. Financing balances have an independent basis. Only demonstrable source rounding may explain residuals, and gaps in the underlying historical records are identified.

**Weight 4 · Core**

instruction.md

### 6. Opening cash plus operating, investing, financing and other supported cash movements independently yields closing cash for each applicable period. The result reconciles to balance-sheet cash on the same basis, allowing documented rounding and supported timing differences.

**Weight 4 · Core**

instruction.md

### 7. The investment case isolates the effect of changing WACC on value under otherwise comparable assumptions and explains the result using a traceable comparison that agrees with the DCF.

**Weight 4 · Core**

instruction.md

### 8. All three statements cover the fifteen March fiscal years FY2006–FY2020 in order, initially treating years through FY2011 as historical and FY2012 onward as forecasts, with unavailable history identified separately.

**Weight 4 · Core**

instruction.md

### 9. Users can move the historical cutoff within its supported range while holding valuation and terminal years fixed. The actual and forecast designations follow the new cutoff.

**Weight 4 · Core**

instruction.md

### 10. Material HT Media actuals trace to the supplied records by fiscal year, reporting scope, sign and unit. Corrections and reclassifications preserve the original figures and explain material differences.

**Weight 4 · Core**

instruction.md

### 11. Readers can distinguish reported figures, including true zeros, from historical estimates, missing actuals and forecasts. The model identifies the basis of historical reconstructions and explains how missing records limit dependent measures.

**Weight 4 · Core**

instruction.md

### 12. For supported historical periods, current tax expense reconciles to cash tax paid and changes in tax payable or recoverable on a common basis. The analysis identifies supported noncash, scope and other material differences and explains which records are missing for any unresolved amount.

**Weight 4 · Core**

instruction.md

### 13. Historical investment balances reconcile to cash purchases, sales and maturities on a consistent scope. The bridge accounts once for each material disclosed difference between cash and carrying values, identifies any unresolved amount and explains the specific gap in the records.

**Weight 4 · Core**

instruction.md

### 14. After edits and refresh, the maintenance utility consistently distinguishes inputs, same-sheet formulas and cross-sheet formulas across the intended range according to the sheets actually referenced.

**Weight 2 · Important**

instruction.md

### 15. Material operating and investment detail by business remains traceable to the revised schedules, including the basis for any regrouping or scope change. Each business’s revenue and expense components enter the appropriate totals once in the correct periods.

**Weight 4 · Core**

instruction.md

### 16. Users can edit material forecast assumptions without rebuilding calculations or changing reported history. The changes reach affected schedules, earnings, balances and cash flows for the full duration of their economic effect, including after a supported cutoff change.

**Weight 4 · Core**

instruction.md

### 17. Users can switch financial metrics on the dashboard. The displayed name, applicable units and data match each selection.

**Weight 2 · Important**

instruction.md

### 18. The dashboard distinguishes actuals from forecasts for the selected metric, cutoff and scenario and makes the basis of any fixed comparisons or estimated history clear.

**Weight 2 · Important**

instruction.md

### 19. Capital spending reconciles to plant additions and investing cash flows in the correct fiscal periods, accounting for disposals, timing and noncash differences. Financial investment trades remain separate from operating capital spending.

**Weight 4 · Core**

instruction.md

### 20. The active scenario compares actual or forecast CapEx amounts with the corresponding depreciation expense for the same years. A clearly labeled reciprocal ratio also qualifies.

**Weight 4 · Core**

instruction.md

### 21. CapEx and EBITDA use the same periods and operating scope. Investment intensity agrees across operating and decision views for the active case and distinguishes zero spending with positive EBITDA from an undefined ratio when EBITDA is zero or unavailable.

**Weight 4 · Core**

instruction.md

### 22. Changes in operating working capital reconcile to their cash effects on a consistent scope and sign basis, accounting for material operating balances and supported noncash or classification differences. The analysis isolates any unresolved historical difference and explains the limits of the records.

**Weight 4 · Core**

instruction.md

### 23. The active case compares operating working capital with EBITDA on a consistent scope and defensible timing basis across schedules and views. The comparison excludes or reconciles out financing positions and distinguishes undefined ratios from measured zeros.

**Weight 4 · Core**

instruction.md

### 24. EBITDA growth uses the preceding comparable period’s EBITDA as its base and agrees across operating and decision views for the active case. A missing or zero base is distinguishable from measured zero growth.

**Weight 4 · Core**

instruction.md

### 25. EBITDA margin equals EBITDA divided by the corresponding revenue for each relevant year in the active scenario.

**Weight 4 · Core**

instruction.md

### 26. Changes in debt reconcile to financing cash flows and substantiated noncash movements, with principal and interest accounted for separately and once each. The analysis reconciles material differences between interest expense and cash paid and explains the implications of any gaps in the historical records.

**Weight 4 · Core**

instruction.md

### 27. The active case calculates borrowing cost as interest expense divided by average debt for the same period and financing scope, using opening and closing balances or equivalent exposure weighting. The rate distinguishes a measured zero cost from an unusable debt base.

**Weight 4 · Core**

instruction.md

### 28. Read Google from List.ods contains runnable offline automation that rebuilds observations and summaries from the local CSV. Repeating the documented refresh and save procedure, including after reopening, produces current results without duplicates or obsolete rows.

**Weight 2 · Important**

instruction.md

### 29. Automation in Generic Macros.ods runs after a fresh offline start and repeatedly maintains the intended workbook while preserving unrelated data, formula meaning, recalculation behavior and financial results.

**Weight 2 · Important**

instruction.md

### 30. The maintenance handoff explains any essential setup, how to target the intended workbook, refresh the linked directory and distinguish inputs from same-sheet and cross-sheet formulas.

**Weight 1 · Supporting**

instruction.md

### 31. ROIC divides after-tax operating profit by average invested capital for the same period and scope, using opening and closing balances or a supported time-weighted equivalent. Missing opening data and unusable denominators are identified.

**Weight 4 · Core**

instruction.md

### 32. The assessment compares ROIC with the original financial summary’s unadjusted ROACE for matching periods and explains how the earnings and capital definitions affect the interpretation of returns.

**Weight 4 · Core**

instruction.md

### 33. Changing the cutoff switches affected years between actual sources and forecast calculations throughout the schedules and statements. Restoring the cutoff recovers the original history.

**Weight 4 · Core**

instruction.md

### 34. The original depreciation case preserves or faithfully reconstructs the supplied method. Eligible investment affects depreciation and carrying amounts throughout its recognition period, including when a cutoff change moves that investment into the forecast.

**Weight 4 · Core**

instruction.md

### 35. Detailed retirement depreciation reflects remaining lives or retirement patterns for opening assets and additions. Retirement removes cost and accumulated depreciation once, stops further depreciation and accounts consistently for any remaining book value.

**Weight 4 · Core**

instruction.md

### 36. The net plant case calculates depreciation on a supportable net depreciable plant balance and responds to changes in the applicable rates and timing of plant movements.

**Weight 4 · Core**

instruction.md

### 37. For each supported period, invested capital is traceable to operating assets less operating liabilities on a common scope, excluding or explicitly reconciling out financing claims and nonoperating positions.

**Weight 4 · Core**

instruction.md

### 38. The financing calculation independently derives capital invested in operations from equity and all material funding claims, adjusting consistently for nonoperating positions.

**Weight 4 · Core**

instruction.md

### 39. The operating and financing measures of invested capital can each be traced independently and agree for matching periods and scenarios after identifiable scope adjustments, without double counting or unexplained balancing amounts.

**Weight 4 · Core**

instruction.md

### 40. For every forecast year, NOPAT and ROIC for the original, net plant and detailed retirement methods are comparable under one operating plan. Each pair reconciles to its own depreciation case using the stated average capital convention.

**Weight 4 · Core**

instruction.md

### 41. The forecast-based terminal ROIC case carries the return economics of the matching forecast and depreciation method into continuing operations.

**Weight 4 · Core**

instruction.md

### 42. The sustainable terminal ROIC case uses an identifiable long-run return assumption that drives the relevant continuing calculations and can be evaluated separately from the forecast return.

**Weight 4 · Core**

instruction.md

### 43. Continuing cash flow funds asset replacement and deducts once the net investment in operating assets and working capital needed to sustain the modeled long-term growth and returns.

**Weight 4 · Core**

instruction.md

### 44. The dashboard lets users select and identify every combination of depreciation method and terminal return basis. Each affected result matches the selected case, the displayed measure and its stated period.

**Weight 2 · Important**

instruction.md

### 45. Explicit forecast unlevered free cash flows reconcile to after-tax operations, noncash adjustments, operating investment and working capital changes, each counted once with the correct sign. The calculation excludes financing flows and unrelated investment proceeds.

**Weight 4 · Core**

instruction.md

### 46. Users can change the valuation year while keeping the historical cutoff and terminal year fixed. Cash-flow inclusion, discount timing and valuation-date balances update consistently.

**Weight 4 · Core**

instruction.md

### 47. The DCF discounts each included explicit cash flow from its period midpoint to the selected valuation date at a consistently scaled WACC and uses those present values in enterprise value.

**Weight 4 · Core**

instruction.md

### 48. Normalized terminal cash flow reconciles to sustainable operating earnings, depreciation, taxes and cash conversion under the selected assumptions. Temporary operating effects are removed or shown to be absent.

**Weight 4 · Core**

instruction.md

### 49. Enterprise value includes the present values of explicit flows and continuing value once each, with no period gaps or overlap. Continuing value uses a valid forward cash flow, growth applied once and a compatible discount rate at a date consistent with midyear discounting.

**Weight 4 · Core**

instruction.md

### 50. The valuation-date minority claim can be reproduced from outside shareholders’ projected share of explicit-period earnings and their continuing interest thereafter, using consistent ownership, units, timing and supported assumptions.

**Weight 4 · Core**

instruction.md

### 51. The bridge from enterprise value to common equity includes each applicable valuation-date adjustment for cash, investments, debt, minority interests and other claims once, with signs and amounts consistent with ownership and the operations valued.

**Weight 4 · Core**

instruction.md

### 52. Value per common share reconciles to equity attributable to common shareholders divided by the applicable share count on a consistent date, currency, scale and share basis.

**Weight 4 · Core**

instruction.md

### 53. Every eligible trading date in HTMEDIA_daily_prices.csv appears once at its split-adjusted closing price, using Adjusted or a demonstrably equivalent adjustment. Missing unrelated fields do not exclude a valid close.

**Weight 2 · Important**

instruction.md

### 54. The market series identifies the observed date range and incomplete calendar years at its endpoints and lets the reader check the annual summary against eligible observations.

**Weight 1 · Supporting**

instruction.md

### 55. In the market workbook, each covered calendar year’s average equals the arithmetic mean of its eligible daily adjusted closes, verifiable from source observations at the reported precision.

**Weight 2 · Important**

instruction.md

### 56. Each historical price comparison clearly and consistently maps calendar observations to HT Media’s March fiscal year-end using a documented calendar proxy or a matched fiscal series. Partial periods are identifiable and any carried price has support.

**Weight 2 · Important**

instruction.md

### 57. After a valid revision to an existing adjusted close in the local CSV, offline refresh updates the matching period’s model price input without manual copying.

**Weight 2 · Important**

instruction.md

### 58. Offline refresh includes each eligible new trading date once in the appropriate aggregation and updates the matching model price inputs without manual copying.

**Weight 2 · Important**

instruction.md

### 59. For every supported historical period, market capitalization updates without manual copying and equals the refreshed price times the corresponding share count on consistent monetary and share scales.

**Weight 2 · Important**

instruction.md

### 60. For each supported historical period, the enterprise value used in market multiples updates without manual copying and reconciles market equity to the operations valued, with correct signs for debt, eligible cash and investments, minority interests and other applicable claims. Equivalent net presentation qualifies.

**Weight 2 · Important**

instruction.md

### 61. For each supported historical period, refreshed P/E uses market capitalization and corresponding common earnings or equivalent price and EPS on the same ownership and share basis, without manual copying.

**Weight 2 · Important**

instruction.md

### 62. For each supported historical period, refreshed P/B uses market capitalization and corresponding common book equity or equivalent per-share amounts on the same ownership and share basis, without manual copying.

**Weight 2 · Important**

instruction.md

### 63. For every supported historical period, EV/EBITDA updates without manual copying and divides refreshed market enterprise value by EBITDA for the same period and operating scope.

**Weight 2 · Important**

instruction.md

### 64. For every supported historical period, EV/invested capital updates without manual copying and divides refreshed market enterprise value by invested capital on compatible dates, operating scope and units.

**Weight 2 · Important**

instruction.md

### 65. Later market observations remain separate from forecasts. Changing a later price leaves earlier forecast assumptions, operating calculations and intrinsic value at the earlier valuation date unchanged.

**Weight 4 · Core**

instruction.md

### 66. Repeated market refreshes update the intended prices and dependent market values while preserving calculation logic, recalculation behavior, unrelated inputs and operating results.

**Weight 2 · Important**

instruction.md

### 67. The market refresh handoff identifies the local source and affected workbooks and explains all essential prerequisites and steps for updating the model.

**Weight 1 · Supporting**

instruction.md

### 68. For all six scenarios, the schedules, financial statements and DCF reflect the same depreciation case. The selected terminal return basis changes the appropriate valuation inputs while leaving unrelated explicit-period results intact.

**Weight 4 · Core**

instruction.md

### 69. Operating taxes and unlevered after-tax operating profit use a supported operating tax base and correct signs. Returns and free cash flow consistently exclude or reconcile out nonoperating income and financing effects.

**Weight 4 · Core**

instruction.md

### 70. Explicit and normalized operating cash flows reflect deferred tax movements and reversals once with signs consistent with the tax balances. A supported zero effect or a direct cash-tax method with a reconcilable deferred component qualifies.

**Weight 4 · Core**

instruction.md

### 71. The six combinations of depreciation method and terminal ROIC yield identifiable per-share values and a clear range on common dates, share basis and other assumptions. Each value follows its case economics and is reproducible at equivalent settings and after a supported common change.

**Weight 4 · Core**

instruction.md

### 72. For the preferred depreciation method, the model compares carried-forward forecast EBITDA with EBITDA supported by invested capital and sustainable ROIC. It quantifies reproducible differences in both normalized free cash flow and value per share at comparable dates with unrelated assumptions fixed.

**Weight 4 · Core**

instruction.md

### 73. Users can move the terminal year within the supported range while holding the historical cutoff and valuation year fixed. The valued explicit periods and the start of continuing value move to the correct boundary.

**Weight 4 · Core**

instruction.md

### 74. At FY2011 year-end, the preferred case compares FY2015 and FY2020 terminal years with unrelated assumptions held constant. For each horizon, separate present values of explicit cash flows and terminal value reconcile to enterprise value and the corresponding value per common share.

**Weight 4 · Core**

instruction.md

### 75. The preferred case gives the implied EV/EBITDA multiple at each of the FY2015 and FY2020 terminal dates using enterprise value at that date and an identifiable EBITDA period consistent with the horizon and operating scope.

**Weight 4 · Core**

instruction.md

### 76. A traceable comparison isolates the per-share effect of changing perpetual growth and reconciles it to the DCF and required reinvestment. The investment case explains the observed response and how higher growth affects reinvestment and common value both when long-run ROIC exceeds WACC and when it falls short.

**Weight 4 · Core**

instruction.md

### 77. The findings diagnose material errors, explain the repairs and quantify their effects against original and corrected results on the stated dates, units and share basis. For an undefined original result, a documented failure with a traceable repaired amount or quantified effect suffices. The findings explain what changes for valuation, return sustainability or the recommendation, or why the conclusion holds.

**Weight 4 · Core**

instruction.md

### 78. The assessment explains what sustains or undermines projected returns and why the sustainable return is credible, using the relevant model periods and scenarios to connect the conclusion to operating performance, capital needs or other material drivers.

**Weight 4 · Core**

instruction.md

### 79. The investment case explains why the WACC, perpetual growth, material operating and asset assumptions and terminal year actually used suit the business and its transition to continuing operations. A source citation or calculation mechanics alone cannot establish economic suitability.

**Weight 4 · Core**

instruction.md

### 80. The recommendation explains the economic basis and material limits of the valuation range in light of the assumptions and sustainability of returns. It identifies the preferred depreciation method and terminal ROIC basis, gives the matching value per common share on a clear basis and justifies the choice with model evidence.

**Weight 4 · Core**

instruction.md

### 81. The editable ODS at /home/ga/Documents/ht_media_dcf_audit/Bad Model Example with Fixes.ods retains the audited model, valuation, dashboard and findings and remains usable after reopening in a fresh offline LibreOffice Calc session.

**Weight 1 · Supporting**

instruction.md

### 82. The editable ODS at /home/ga/Documents/ht_media_dcf_audit/Read Google from List.ods retains the updated market data and refresh utility and remains usable after reopening in a fresh offline LibreOffice Calc session.

**Weight 1 · Supporting**

instruction.md

### 83. The editable ODS at /home/ga/Documents/ht_media_dcf_audit/Generic Macros.ods retains the updated maintenance utility and remains usable after reopening in a fresh offline LibreOffice Calc session.

**Weight 1 · Supporting**

instruction.md
