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

## 01 Source files

### 1. Preserve the original Bad Model Example.ods.

**Weight 1 · Supporting**

Pass (1): The starter remains available in the working folder with its original financial content, structure and functionality intact.
Fail (0): Any required condition is unmet. The original is missing, replaced by the repaired model or otherwise materially altered.

**Reviewer guidance**

Compare original spreadsheet content and formulas to the 40-sheet starter. SHA-256 10e102f20e31db436d63a9b2a7b50bb1ac242501f185c655211792ecbfbc8314 confirms identical bytes. Investigate harmless metadata, equivalent Calc serialization and calculation caches before failing any mismatch.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 2. Preserve the original trading data and annual report evidence.

**Weight 1 · Supporting**

Pass (1): The daily price CSV, annual report extracts and issuer pages remain intact at their supplied paths. Source content is recoverable without lost records or changes to the evidence.
Fail (0): Any required condition is unmet. A source is overwritten, altered in substance, removed or replaced by a derived summary.

**Reviewer guidance**

Before any testing, compare the supplied sources. SHA-256 digests {'HTMEDIA_daily_prices.csv': '6fb0a7597e9f64fcf3df440cb6e2e0efcfa2ead07f1dd3f2052492cffab1decc', 'HTMEDIA_annual_report_extracts.csv': 'b8b801a479d58a6ef21ea045658ecff0e4eec48c9f5fb2fbb3656f05b7eba4fc', 'HTMEDIA_filing_pages.pdf': '27faadcf4bcce8dd5d50122840131f94c59849aea21b4ca893364940dd26c20c'}. Inspect substantive content on mismatch. All refresh probes use disposable copies.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 02 Worksheet directory

### 3. Refresh a linked worksheet directory using Generic Macros.ods.

**Weight 2 · Important**

Pass (1): The utility creates or updates a directory for the intended workbook. Links reach the correct sheets and reflect the current sheet set without duplicate or obsolete entries after refresh.
Fail (0): Any required condition is unmet. The directory is static, incomplete for its intended scope, stale, duplicated or contains broken destinations.

**Reviewer guidance**

Reopen offline and refresh the intended workbook twice. On a disposable copy add a sheet in scope, rename it using a valid Calc name that needs quoting, then remove it. Refresh at each step and follow links to their actual destinations. Check for stale names, obsolete targets and duplicates.

Respect a clear scope for hidden or utility sheets. Use a safe test sheet or an equivalent existing target without disturbing protected financial links. Accept any usable linked directory and supported workflow.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 05 Statements

### 4. Link income, equity and cash flow across all three statements.

**Weight 4 · Core**

Pass (1): Operating cash reconciles to earnings and relevant noncash movements, directly or by a bridge. Closing equity reflects earnings, distributions and separately supported ownership movements, including applicable minority effects. Genuine historical gaps are isolated and explained to the extent of the records.
Fail (0): Any required condition is unmet. A supported movement is missing, disconnected or duplicated, or unexplained residuals stand in for transactions.

**Reviewer guidance**

Trace amounts across the statements, allowing supported reporting differences and direct cash flow presentation. Ignore unused legacy sheets.

Check the supplied filing pages as well as the extracts. Match consolidated versus standalone, report year versus comparative period and units. For a truly missing historical fact, require the identifiable residual, source limitation and consequence. Do not accept an arbitrary plug or require invented data. Forecasts still must reconcile.

Inspect a period with an ownership change. Where relevant, compare group and issuer proceeds, payments across periods, costs charged to reserves, the related tax treatment and minority claims. Avoid treating all minority receipts as proceeds from a single issue. Accept supported net presentation and source precision. No separate transaction schedule or undisclosed allocation is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 5. Balance the statements without unexplained plugs.

**Weight 4 · Core**

Pass (1): Assets equal liabilities plus equity for the historical and forecast periods supported by the data, including after scenario changes. Allow only demonstrable source precision effects. Identify genuinely unsupported historical periods as gaps. Financing balances have an independent rationale.
Fail (0): Any required condition is unmet. Any unexplained imbalance remains or a residual forces agreement without a financing or accounting basis.

**Reviewer guidance**

Recalculate each period independently. A disclosed cash or borrowing policy is acceptable when its flows and interest reconcile. An arbitrary plug labeled as an adjustment fails.

Check the supplied filing pages as well as the extracts. Match consolidated versus standalone, report year versus comparative period and units. For a truly missing historical fact, require the identifiable residual, source limitation and consequence. Do not accept an arbitrary plug or require invented data. Forecasts still must reconcile.

Recompute the two sides in affected forecast years before and after a valid operating change. Trace any balancing movement to real funding or accounting logic. Restore the inputs. A displayed success flag is insufficient evidence. A model with no flag or separate check sheet can qualify. Do not create a broken formula or edit a calculated total and then penalize the model for the resulting artificial imbalance.

Recompute every supported year from unrounded balances and flows. Accept only a quantified rounding difference consistent with source precision.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 6. Reconcile closing cash independently of the balance check.

**Weight 4 · Core**

Pass (1): Opening cash plus operating, investing, financing and other supported cash movements yields closing cash for each applicable period, allowing documented source rounding. Reconcile that result to the balance sheet on a consistent cash definition.
Fail (0): Any required condition is unmet. Closing cash is copied or forced without a flow bridge, or a cash difference lacks source or timing support.

**Reviewer guidance**

Check opening carryover and cash equivalents versus broader cash and bank balances. Allow documented differences in deposits, overdrafts, reporting scope or rounding.

Check the supplied filing pages as well as the extracts. Match consolidated versus standalone, report year versus comparative period and units. For a truly missing historical fact, require the identifiable residual, source limitation and consequence. Do not accept an arbitrary plug or require invented data. Forecasts still must reconcile.

Test affected forecast years before and after a valid operating change, then restore the input. Check the residual from the underlying balances independently of displayed check flags. Reject a forced tie even if its residual is zero.

Recompute every supported year from unrounded balances and flows. Accept only a quantified rounding difference consistent with source precision.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 06 WACC sensitivity

### 7. Demonstrate valuation sensitivity to WACC.

**Weight 4 · Core**

Pass (1): A traceable comparison isolates the WACC effect at comparable assumptions and agrees with the DCF. The investment case explains what the modeled change means for value, consistently with the comparison.
Fail (0): Any required condition is unmet. The effect is missing, confounded, inconsistent with the DCF or left unexplained in the investment case.

**Reviewer guidance**

Reprice a displayed alternative using the same dates, operating plan, claims and share basis. Compare with the indicated value or change and check the interpretation against that case. Accept a concise combined explanation of both sensitivities, including a small or offsetting response. No prescribed grid, direction, shock or narrative format is required.

Reproduce a valid alternative WACC, holding perpetual growth fixed. Accept a grid or an equivalent analysis.

For example test a 100 basis point WACC change and a separate 25 basis point growth change, each from the same base with the other rate fixed. Use valid alternatives within the supported model domain. Reconcile reinvestment and recheck the base after restoring inputs.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 07 Historical data

### 8. Cover FY2006–FY2020 with FY2011 as the initial historical cutoff.

**Weight 4 · Core**

Pass (1): The three statements cover all fifteen March fiscal years in order, with the initial actual period through FY2011 and forecasts from FY2012. Identify unavailable historical data separately.
Fail (0): Any required condition is unmet. A required fiscal period is absent or misplaced, or the initial actual and forecast boundary differs.

**Reviewer guidance**

Read saved year headers against the actual and forecast sources. A disclosed missing figure does not erase its year.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 9. Move the historical cutoff independently.

**Weight 4 · Core**

Pass (1): A user can change the history boundary within the supported range while keeping the valuation and terminal years fixed. Actual and forecast designations follow the selected year.
Fail (0): Any required condition is unmet. The boundary is fixed, forces another date to move, or leaves a period designated incorrectly.

**Reviewer guidance**

Move the cutoff earlier on a copy and restore it. Test a valid date combination. Check data switching separately.

On copies vary only the relevant year within a valid range and restore it. Keep the other dates unchanged. Verify the economic or display effect required by this item. Do not demand new historical observations.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 10. Preserve reported HT Media actuals on the correct basis.

**Weight 4 · Core**

Pass (1): Material historical figures trace to the supplied records with consistent fiscal year, reporting scope, signs and units. Reclassifications or corrections leave the original figures recoverable and explain material differences.
Fail (0): Any required condition is unmet. A material actual is invented, overwritten without trace, misaligned, or mixes incompatible reporting bases.

**Reviewer guidance**

Check source lines with different starting years. For report extracts distinguish March FY from report year, standalone from consolidated and INR lakh from millions. Accept reconciled alternative presentations.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 11. Distinguish reported figures, historical estimates and unavailable actuals and explain the resulting limitations.

**Weight 4 · Core**

Pass (1): Readers can distinguish reported amounts, including genuine zeros, from historical estimates or reconstructions and from unavailable actuals. The basis of each reconstruction is identifiable. Missing actuals and their effects on dependent measures remain clear and distinct from forecasts.
Fail (0): Any required condition is unmet. An estimate is indistinguishable from a reported amount, a reconstruction lacks a basis, a missing actual is silently filled or a dependent figure appears to be reported without support.

**Reviewer guidance**

Inspect opening balances, return denominators and filing comparatives. Where a historical period combines reported data and estimates, trace a reconstructed amount or allocation to its basis and check that the reader can identify its status. A reported total can have an estimated split. Accept clear notes, source mappings or schedule context. No specific label, color, cell-by-cell annotation or invented value is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 12. Reconcile material historical differences between current tax expense, tax payments and current tax balances.

**Weight 4 · Core**

Pass (1): Current tax charges, cash paid and movements in the related payable or recoverable balances reconcile on a consistent basis for supported periods. Material differences reflect identifiable noncash, scope or other movements to the extent supported. Any material remainder can be identified and the limits of the records are explained.
Fail (0): Any required condition is unmet. A material tax difference is missing, forced to balance, misclassified or left without a source-based explanation where one is available. A material unresolved difference with no explanation of the limitation also fails.

**Reviewer guidance**

Compare reported current tax and signed payments with opening and closing net current tax positions. Inspect relevant advances, tax credits and charges or benefits recorded outside profit. Use the model's classification and allow justified alternatives. Inspect at least one historical discrepancy and a period that ties within source precision, where available.

Distinguish consolidated current tax settlement from operating tax on EBIT and the deferred component of unlevered cash flow. Score those DCF outcomes separately. Do not infer a cause solely from similar amounts or assume all tax credits are cash receipts.

Use the supplied records on a consistent fiscal year, reporting scope and unit basis. Accept equivalent calculations or clear notes that let a reviewer reproduce the difference. A separate schedule, exact attribution without evidence and balancing entries are unnecessary.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 13. Reconcile material historical changes in financial investments with purchases, sales and maturities.

**Weight 4 · Core**

Pass (1): The change in financial investment balances can be reconciled to net cash transactions on the same scope. The analysis accounts for material disclosed differences between cash and carrying values to the extent the records permit. Any remaining material difference is identifiable with a specific explanation of the evidence gap.
Fail (0): Any required condition is unmet. A material difference is omitted, is closed by a balancing adjustment or is left as a generic residual despite relevant disclosures. A sale receipt treated as a carrying value without support or a double-counted adjustment also fails.

**Reviewer guidance**

Compare opening and closing financial investments with like-for-like purchase and disposal flows. Investigate a material difference using the supplied investment notes and cash flow adjustments. Consider a disclosed gain, change in valuation allowance, transfer or other evidenced item when relevant. Distinguish changes in allowance balances from current-period expenses and avoid combining unrelated impairments.

Check more than a single matching year when the records show other material differences. Accept a justified scope bridge or bounded uncertainty for unsupported components. Judge the historical movement here, independently of plant spending, the valuation-date bridge and market multiples.

Use the supplied records on a consistent fiscal year, reporting scope and unit basis. Accept equivalent calculations or clear notes that let a reviewer reproduce the difference. A separate schedule, exact attribution without evidence and balancing entries are unnecessary.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 14. Distinguish inputs, same-sheet formulas and cross-sheet formulas.

**Weight 2 · Important**

Pass (1): The maintenance utility consistently distinguishes inputs, formulas confined to the current sheet and formulas referencing another sheet in the intended range. Each distinction follows the actual references and remains correct after edits and refresh.
Fail (0): Any required condition is unmet. A class cannot be distinguished, a valid formula is assigned to the wrong class, or a previous classification persists after the cell changes class.

**Reviewer guidance**

After offline reopening, run the utility twice on a disposable target. In the intended range compare an input, an ordinary local formula, a valid reference explicitly naming its own sheet and a direct reference to another sheet. Identify the actual target in Calc before judging the distinction.

Include valid references involving a sheet name ending in a digit and a name requiring quotes, for example after a rename. For example, compare two direct references to different columns on a sheet whose name ends in a digit, including column E. Use Calc-accepted syntax and ordinary in-scope formulas. Change a local formula to a cross-sheet formula and then replace it with an input. Refresh after each edit and compare the resulting classes.

Judge whether the three classes are consistently distinguishable after refresh. Accept any clear visual scheme. Resolve explicit self-references against the formula’s own sheet. A sheet qualifier alone does not make a formula cross-sheet. If a dependency inspection tool is inconclusive, confirm the actual target with a known direct reference or a controlled source change on a copy before judging. No particular colors, parser or handling of invalid formulas is required. Item 29 covers preserved calculations.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 08 Operating plan

### 15. Preserve material business detail in operating and investment schedules and reconcile revenue and expenses.

**Weight 4 · Core**

Pass (1): Material business detail in the supplied operating and investment schedules remains traceable to the repaired amounts or to a supported regrouping or change in scope. Revenue and expense components by business enter the appropriate totals exactly once in the correct periods.
Fail (0): Any required condition is unmet. A material business distinction disappears into an aggregate without a traceable mapping or explanation, or a material revenue or expense amount is omitted, duplicated, mistimed or replaced by a rate alone.

**Reviewer guidance**

Compare the supplied and repaired business schedules in historical and forecast periods. Trace material revenue and cost components by title or division, including newsprint or personnel where supplied. Also trace material investment distinctions, such as which business incurs spending on new equipment or upkeep. A matching group total or breakdown by expense type alone cannot establish business traceability.

Recompute the components and any scope bridge before and after a valid operating change, then restore the input. Accept linked detail, equivalent schedules, supported regrouping or a documented change in scope that explains the treatment of the original breakdown. Do not prescribe original tabs, fixed amounts, a driver per title or an unavailable historical split. Assess the plant and cash reconciliation separately under item 19.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 16. Drive the forecast with editable operating assumptions.

**Weight 4 · Core**

Pass (1): A user can change material forecast assumptions without reconstructing the calculations they drive. Changes reach affected schedules, earnings and related balances or cash flows for as long as the economic effect lasts, including after a supported cutoff change. Reported history remains intact.
Fail (0): Any required condition is unmet. A material assumption cannot be changed in practice, a required dependency remains fixed or stops prematurely, or a forecast edit overwrites reported history.

**Reviewer guidance**

Identify a material operating driver and an eligible investment assumption from the model, including its formulas or instructions. Accept any genuine input mechanism, including a supported override of a seeded estimate. Change the cutoff on a copy, establish a comparison at that cutoff, and vary each driver separately in a forecast period. Hold unrelated inputs and dates fixed. Use the model’s intended recalculation or refresh workflow.

Compare cash, the asset schedule, earnings and affected balances in the first applicable period and later periods with continuing effects. Trace the dependency to its source. Allow supported offsets, timing differences and expiry. Restore the inputs and check history. A current-year response alone cannot establish later earnings effects.

Trace any embedded constant or duplicated input to its actual role. A seeded estimate, technical constant or repeated calculation alone proves no failure. Require evidence that a business assumption cannot be edited without rebuilding dependent calculations, that the effect fails to propagate, or that a reported source figure is overwritten. No dedicated input tab, font, color or single-selector design is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 09 Dashboard

### 17. Select different financial metrics on the model dashboard.

**Weight 2 · Important**

Pass (1): The user can select different financial measures, and the visible metric name, units where relevant and displayed data agree with each selection.
Fail (0): Any required condition is unmet. The selector is static, changes only a label or displays data for a different measure.

**Reviewer guidance**

On a copy select two different available measures. Compare the displayed names, units and values to their own sources on both sides of the cutoff where defined. Repeat a selection after a valid change of cutoff and case. Accept tables, charts or equivalent Calc interactions.

Use the displayed context, including a shared legend or heading, to identify the metric and any necessary units. Count a display problem only if it prevents identification or materially misstates the measure. A metric independent of the selected case may stay unchanged. Item 18 covers the actual and forecast boundary. Item 44 covers the selected scenario.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 18. Distinguish actuals and forecasts on the dashboard.

**Weight 2 · Important**

Pass (1): The dashboard clearly distinguishes actuals from forecasts for the selected data under the active cutoff and scenario. If it also shows a fixed benchmark or estimates for missing history, their basis remains clear.
Fail (0): Any required condition is unmet. A displayed period is materially misidentified, its status is unclear or a fixed historical observation is presented as a new forecast without qualification.

**Reviewer guidance**

Read the visible year labels or series and check their underlying sources on both sides of the cutoff. Move the cutoff within the supported range with valuation and terminal years held fixed. Change the selected metric and valuation case and repeat the check, then restore the controls.

If a fixed comparison series is offered, compare its source periods with the display after the change. An unchanged benchmark with a clear original basis qualifies. A caption, legend, separate series or other unambiguous cue can explain the difference. Do not require a benchmark selector, new actuals or a specific chart.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 10 Capital spending

### 19. Reconcile capital spending to plant and cash flow.

**Weight 4 · Core**

Pass (1): Asset additions and investing cash flows are linked to the correct fiscal periods. Plant movements reflect relevant disposals and timing or noncash differences. Financial investment trades are separate from operating capital spending.
Fail (0): Any required condition is unmet. Spending, plant and cash movements are inconsistent, a rate substitutes for spending, or securities proceeds distort capital spending.

**Reviewer guidance**

Trace a material investment from opening plant through additions, commissioning, disposals and closing plant to the corresponding investing cash flows. On a copy change an eligible investment at a valid alternative cutoff. Compare the payment period and subsequent carrying amounts with a control at that same cutoff. Allow documented payment lags and noncash movements.

Reconcile the balances and cash flows independently of check flags, then restore the inputs. Judge the plant and cash reconciliation here. A depreciation error alone is insufficient if this reconciliation holds on its stated basis.

Check the supplied filing pages as well as the extracts. Match consolidated versus standalone, report year versus comparative period and units. For a truly missing historical fact, require the identifiable residual, source limitation and consequence. Do not accept an arbitrary plug or require invented data. Forecasts still must reconcile.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 20. Compare CapEx with depreciation.

**Weight 4 · Core**

Pass (1): Matched spending and depreciation show their relative magnitude, including a clearly labeled reciprocal where equivalent. The diagnostic follows the relevant years and active scenario.
Fail (0): Any required condition is unmet. The measure is missing, stale or incorrect. Comparing unrelated years or using a rate in place of spending fails.

**Reviewer guidance**

Where depreciation differs by method, compare the active charge and investment with the reported diagnostic in each method. Verify the reciprocal on its stated basis. A common unchanged spending plan is valid.

Recalculate from aligned schedule inputs. Accept clear sign conventions, equivalent presentations and identified unavailable or undefined observations.

Independently recompute applicable years including an actual, an early forecast and the final supported forecast. Match annual flows to the specified balance basis. Verify any undefined ratio is not reported as an observed zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 21. Compare CapEx with EBITDA.

**Weight 4 · Core**

Pass (1): CapEx and EBITDA are matched in period and operating scope. The reported investment intensity follows the active case and agrees across operating and decision views. A missing or zero EBITDA base is distinguishable from zero investment when EBITDA is positive.
Fail (0): Any required condition is unmet. The comparison is missing, stale, incorrect or materially inconsistent across views, or an undefined comparison is presented as measured zero spending intensity.

**Reviewer guidance**

Compare a reported zero-intensity observation with the underlying investment amount and EBITDA. Where supported, examine positive investment at break-even separately from zero spending on a positive base. Where supported, compare an ordinary observation and a valid case with an unusable denominator. Check the underlying value, labels and any decision-facing duplicate of this measure. Distinguish a true zero from an undefined ratio. Accept clear omissions, status cues, guarded inputs and explained alternative comparisons. A dash alone proves neither a pass nor a failure. Do not require an artificial scenario or penalize an unused helper.

Recalculate from aligned schedule inputs. Accept clear sign conventions, equivalent presentations and identified unavailable or undefined observations.

Independently recompute applicable years including an actual, an early forecast and the final supported forecast. Match annual flows to the specified balance basis. Verify any undefined ratio is not reported as an observed zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 11 Working capital and EBITDA

### 22. Reconcile operating working capital to its cash effects.

**Weight 4 · Core**

Pass (1): Operating balances and their changes tie to cash effects on a consistent scope and sign basis. Noncash and classification differences are supported. Unresolvable historical differences are isolated with evidence of the limitation.
Fail (0): Any required condition is unmet. Material operating items are omitted or misclassified, or a difference that can be traced is left unresolved.

**Reviewer guidance**

Rebuild the cash effect from operating balances or a supported net equivalent. Where reported collections differ from the movement in net receivables, check how noncash allowances or combined provisions for debts and advances enter cash flow. A sum of differences alone cannot explain a traceable difference. Accept a supported net presentation and specifically bounded source gaps. A change in an allowance alone cannot prove a write-off.

Check the supplied filing pages as well as the extracts. Match consolidated versus standalone, report year versus comparative period and units. For a truly missing historical fact, require the identifiable residual, source limitation and consequence. Do not accept an arbitrary plug or require invented data. Forecasts still must reconcile.

Rebuild operating working capital by classification. Follow dividends payable and other financing liabilities through the numerator, annual movement, UFCF and capital. Judge this item on its own downstream effect. A description of a misclassification does not correct it.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 23. Compare operating working capital with EBITDA.

**Weight 4 · Core**

Pass (1): Operating working capital and EBITDA use consistent scope and defensible timing. The comparison excludes financing positions or reconciles them out. The reported measure agrees across relevant schedules and views for the active case. Undefined comparisons remain distinguishable from measured zeros.
Fail (0): Any required condition is unmet. The numerator contains unreconciled financing items, the basis is inconsistent or a reported comparison is missing, stale, contradictory or falsely numeric.

**Reviewer guidance**

Follow a working-capital driver into the active balance and its EBITDA comparison. Where supported, compare an ordinary observation and a valid case with an unusable denominator. Check the underlying value, labels and any decision-facing duplicate of this measure. Distinguish a true zero from an undefined ratio. Accept clear omissions, status cues, guarded inputs and explained alternative comparisons. A dash alone proves neither a pass nor a failure. Do not require an artificial scenario or penalize an unused helper.

Recalculate from aligned schedule inputs. Accept clear sign conventions, equivalent presentations and identified unavailable or undefined observations.

Rebuild operating working capital by classification. Follow dividends payable and other financing liabilities through the numerator, annual movement, UFCF and capital. Judge this item on its own downstream effect. A description of a misclassification does not correct it.

Independently recompute applicable years including an actual, an early forecast and the final supported forecast. Match annual flows to the specified balance basis. Verify any undefined ratio is not reported as an observed zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 24. Show EBITDA growth.

**Weight 4 · Core**

Pass (1): EBITDA growth compares the active period with the preceding comparable EBITDA. The reported measure is consistent across operating and decision views. A missing or zero prior base is distinguishable from measured zero growth.
Fail (0): Any required condition is unmet. The growth measure is missing, incorrect, stale, based on another series or presented as a measured rate when its comparison base is unusable.

**Reviewer guidance**

Test the period after a break-even year when supported. Compare with two periods of equal, nonzero EBITDA where possible. Inspect the rate that feeds any selected growth series. Where supported, compare an ordinary observation and a valid case with an unusable denominator. Check the underlying value, labels and any decision-facing duplicate of this measure. Distinguish a true zero from an undefined ratio. Accept clear omissions, status cues, guarded inputs and explained alternative comparisons. A dash alone proves neither a pass nor a failure. Do not require an artificial scenario or penalize an unused helper.

Recalculate from aligned schedule inputs. Accept clear sign conventions, equivalent presentations and identified unavailable or undefined observations.

Independently recompute applicable years including an actual, an early forecast and the final supported forecast. Match annual flows to the specified balance basis. Verify any undefined ratio is not reported as an observed zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 25. Show EBITDA margin.

**Weight 4 · Core**

Pass (1): The EBITDA margin relates EBITDA to corresponding revenue. The diagnostic follows the relevant years and active scenario.
Fail (0): Any required condition is unmet. The measure is missing, stale or incorrect. A different profit measure or unmatched revenue fails.

**Reviewer guidance**

Rebuild the margin from revenue and EBITDA on the same basis after a supported change in operating costs. Distinguish break-even on positive sales from an absent revenue base. No shutdown assumption is required.

Recalculate from aligned schedule inputs. Accept clear sign conventions, equivalent presentations and identified unavailable or undefined observations.

Independently recompute applicable years including an actual, an early forecast and the final supported forecast. Match annual flows to the specified balance basis. Verify any undefined ratio is not reported as an observed zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 12 Borrowing costs

### 26. Reconcile debt balances, financing flows and interest.

**Weight 4 · Core**

Pass (1): Debt changes reconcile to financing cash flows and substantiated noncash movements. Material differences between accrued and paid interest are accounted for with support. Genuine historical gaps are isolated and their implications explained.
Fail (0): Any required condition is unmet. Supported principal or interest movements are omitted, double counted, confused with each other or replaced by unexplained differences.

**Reviewer guidance**

Compare the debt schedule with financing flows and interest movements. Allow supported accruals and classification differences. Do not presume paid interest always equals expense.

Check the supplied filing pages as well as the extracts. Match consolidated versus standalone, report year versus comparative period and units. For a truly missing historical fact, require the identifiable residual, source limitation and consequence. Do not accept an arbitrary plug or require invented data. Forecasts still must reconcile.

Use the relevant loan schedules, financing section and interest accruals. Check the comparative year separately where filings change classification.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 27. Calculate borrowing cost on average debt.

**Weight 4 · Core**

Pass (1): Interest expense and average outstanding debt cover the same period and financing scope. Opening and closing balances or equivalent exposure weighting qualify. The reported rate follows the active case and distinguishes no borrowing exposure from a measured zero cost.
Fail (0): Any required condition is unmet. The rate is missing, incorrect or stale, uses mismatched claims or timing, or reports a borrowing cost on an unusable debt base.

**Reviewer guidance**

Use two successive periods if debt is repaid. Distinguish remaining average exposure in the repayment year from no exposure later. Where supported, compare an ordinary observation and a valid case with an unusable denominator. Check the underlying value, labels and any decision-facing duplicate of this measure. Distinguish a true zero from an undefined ratio. Accept clear omissions, status cues, guarded inputs and explained alternative comparisons. A dash alone proves neither a pass nor a failure. Do not require an artificial scenario or penalize an unused helper.

Recalculate from aligned schedule inputs. Accept clear sign conventions, equivalent presentations and identified unavailable or undefined observations.

Independently recompute applicable years including an actual, an early forecast and the final supported forecast. Match annual flows to the specified balance basis. Verify any undefined ratio is not reported as an observed zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 13 Market import

### 28. Run repeatable offline market refresh automation from Read Google from List.ods.

**Weight 2 · Important**

Pass (1): The saved workbook contains callable offline automation that rebuilds the current observations and summaries from the local CSV. The documented refresh and save workflow gives the same current results on repeat use and after reopening or refreshing as instructed.
Fail (0): Any required condition is unmet. The automation is missing or unusable offline, or the workflow leaves duplicates, obsolete rows or a prior result in place of current data.

**Reviewer guidance**

On a copy, change the eligible set and repeat refresh, save and reopen offline. Restore the source and refresh again. Check both expansion and removal of the test rows, the affected period summaries and any obsolete tail. Allow documented reload steps and ordinary serialization precision.

Run the documented entry point twice on an unchanged copy and again on a revised copy. Compare dates, counts and annual results.

Independently compute counts and adjusted-close arithmetic means from unique eligible dates. On disposable copies change one historical adjusted close, add one eligible distinct date, refresh twice, restore the original source and refresh. For an increment d in an existing close the mean changes by d/n. For one addition at price p the new mean is (old sum + p)/(n + 1). Use the workbook’s stated fiscal mapping when tracing effects.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 14 Maintenance

### 29. Run the saved general utility repeatedly and safely offline.

**Weight 2 · Important**

Pass (1): Generic Macros.ods contains runnable automation after a fresh offline session. Repeat maintenance acts on the intended workbook and preserves unrelated data, formula meaning, recalculation behavior and financial results.
Fail (0): Any required condition is unmet. Automation is unusable after restart, targets another document or causes unintended changes to financial calculations or data.

**Reviewer guidance**

Follow the handoff after an offline restart. Run maintenance twice unchanged, then after a valid sheet rename and formula-class edit on a copy. Compare the intended target, unaffected inputs, formula meaning, recalculation settings and financial results before and after each run and after reopening.

Separate deliberate test edits and Calc's automatic reference rewrites from changes caused by maintenance. Allow intended directory and formatting updates. Verify actual results. A status message alone is insufficient. Score classification accuracy separately under item 14.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 30. Provide a brief handoff for the maintenance workflows.

**Weight 1 · Supporting**

Pass (1): The guidance enables a user to target the intended workbook, refresh the directory and apply the input and formula distinctions, including any essential setup.
Fail (0): Any required condition is unmet. One workflow is omitted or the guidance leaves an essential target or invocation step indeterminate.

**Reviewer guidance**

Use the handoff as delivered, including embedded instructions or self-explanatory controls. A combined handoff for both utilities qualifies.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 15 Returns

### 31. Compute ROIC on average invested capital.

**Weight 4 · Core**

Pass (1): After-tax operating profit is divided by average invested capital for the same scope and period. Use opening and closing balances or a supportable time-weighted equivalent. Missing opening data and unusable denominators are identified.
Fail (0): Any required condition is unmet. The calculation silently uses an ending balance, inconsistent numerator, misaligned period or unsupported denominator.

**Reviewer guidance**

Recompute historical and forecast returns from matched profit and capital. Accept clearly identified unavailable observations where source history is insufficient.

Independently trace operating and financing totals to source balances. Test a change that affects operating assets. Direct references between totals and offsetting unexplained residuals do not establish independence.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 32. Assess ROIC against the original ROACE.

**Weight 4 · Core**

Pass (1): ROIC and the original unadjusted ROACE from the financial summary are compared on matched periods. The explanation addresses earnings and capital definitions and the implications for interpreting returns.
Fail (0): Any required condition is unmet. The comparison substitutes another return measure, omits a verifiable original reference or draws a conclusion inconsistent with the measures.

**Reviewer guidance**

Trace original fin summary ROACE (%) or a faithful reconstruction, distinguishing Adjusted RoACE. FY2011 unadjusted is about 11.95 percent at source precision. Allow rounding of the summary, supported periods and equivalent presentations. Do not require a particular cell location.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 17 Forecast switch

### 33. Switch actual amounts and forecasts across schedules and statements.

**Weight 4 · Core**

Pass (1): Moving the cutoff changes the data sources and forecast calculations for affected years across the schedules and statements. Restoring it recovers the original history.
Fail (0): Any required condition is unmet. Only period labels move, an affected calculation stays on the wrong basis, or changing the cutoff destroys history.

**Reviewer guidance**

On a copy change only the cutoff, preferably to an earlier supported year. Keep the other two dates fixed. For a period that changes status, trace the actual source and the forecast driver to the affected schedules and statements. Choose distinguishable inputs or inspect the references if the amounts happen to coincide.

With the changed cutoff still active, vary an eligible forecast driver and check that the forecast source is used. Restore the driver and then the cutoff. Confirm the original actuals return. Do not require new historical records or treat an identified gap as a reported zero.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 18 Depreciation and capital

### 34. Implement the original depreciation case.

**Weight 4 · Core**

Pass (1): The original case preserves or faithfully reconstructs the supplied accounting method. Eligible investment affects the charge and carrying amount throughout the applicable recognition periods, including when a supported cutoff change puts that investment in the forecast.
Fail (0): Any required condition is unmet. A frozen plan, an isolated subsidiary charge or another method replaces the original calculation, or an asset contribution disappears while the method still requires a charge.

**Reviewer guidance**

At the initial cutoff compare group charges with the supplied accounting schedule, allowing corrections to broken links. Then change the cutoff within its supported range, preferably earlier, keeping valuation and terminal dates fixed. Select the original method. From that comparison point, vary an eligible investment with remaining service life. Prefer a newly forecast period when available.

Track cost, book depreciation and net plant in the first recognition period and the later eligible periods inside the model, including the transition into the original forecast horizon when applicable. Compare with and without the change at the same cutoff. Check for a return to a frozen plan. Separate tax charges from book charges and restore the inputs.

Respect commissioning, partial years, retirements, supported estimates for unavailable inputs and fully depreciated assets. Choose a different eligible asset or inspect the roll-forward if the first test cannot reveal a continuing charge. No fixed percentage, cell address or extra years are required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 35. Implement detailed asset-retirement depreciation.

**Weight 4 · Core**

Pass (1): The detailed method accounts for opening assets and new additions, their remaining lives or retirement patterns, and the release of retired cost and accumulated depreciation. Any remaining book value is treated consistently.
Fail (0): Any required condition is unmet. The case lacks working retirements or leaves unsupported asset balances, duplicated releases or expense on retired assets.

**Reviewer guidance**

Trace an opening asset pool and an addition through their active lives. Vary eligible investment or a life assumption at a supported cutoff. Compare charges, remaining balances and removal of cost and accumulated depreciation before and after retirement where observable. Check for charges after retirement or duplicate releases.

Restore the change. Accept cohorts, equivalent roll-forwards and supported retirement patterns. When a retirement falls beyond FY2020 inspect the logic without requiring an extension or an artificial disposal.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 36. Implement the net plant depreciation case.

**Weight 4 · Core**

Pass (1): Depreciation is calculated on a defensible net depreciable plant basis with coherent rates and timing of relevant asset movements.
Fail (0): Any required condition is unmet. The case is missing, uses an unrelated base or fails to respond to relevant plant assumptions.

**Reviewer guidance**

Trace a charge to opening net depreciable plant and the timing of additions and removals. On a copy vary an eligible plant driver and compare the first applicable charge and the subsequent net base and charge with the unchanged case. Use a valid alternative cutoff for one comparison, then restore the inputs.

Recompute the effect using the model's defensible rates and timing. Allow asset exhaustion, supported offsets and different commissioning policies. Check the net plant method on its own terms.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 37. Derive invested capital from operating balances.

**Weight 4 · Core**

Pass (1): Operating assets less operating liabilities yield a traceable capital base on consistent scope for supported periods. Financing claims and nonoperating positions are excluded or explicitly reconciled out.
Fail (0): Any required condition is unmet. An unsupported residual, unadjusted financing claim or material nonoperating asset distorts operating capital. Agreement with the financing total alone is insufficient.

**Reviewer guidance**

Inspect plant, operating working capital and other relevant assets and liabilities. Accept defensible classifications.

Rebuild operating working capital by classification. Follow dividends payable and other financing liabilities through the numerator, annual movement, UFCF and capital. Judge this item on its own downstream effect. A description of a misclassification does not correct it.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 38. Derive invested capital from financing balances.

**Weight 4 · Core**

Pass (1): The separate funding build reconciles equity and relevant funding claims to capital invested in operations by consistently adjusting for nonoperating positions.
Fail (0): Any required condition is unmet. The calculation starts from operating capital itself, omits a material funding source or misstates nonoperating offsets.

**Reviewer guidance**

Trace debt, ownership interests, cash and investments to the financial statements for the same periods and scope.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 39. Reconcile the two independently computed invested capital measures.

**Weight 4 · Core**

Pass (1): Operating and financing capital agree for corresponding periods and cases or reconcile to the same scope through identifiable differences. Both calculations can be traced independently without duplication or a balancing residual.
Fail (0): Any required condition is unmet. Either view is copied from the other, a plug masks a difference, or a discrepancy remains unsupported.

**Reviewer guidance**

Compare the two builds across available actual and forecast years and after a case change. Accept a reconstructible reconciliation without a dedicated check row.

Test affected forecast years before and after a valid operating change, then restore the input. Check the residual from the underlying balances independently of displayed check flags. Reject a forced tie even if its residual is zero.

Independently trace operating and financing totals to source balances. Test a change that affects operating assets. Direct references between totals and offsetting unexplained residuals do not establish independence.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 19 Annual comparisons

### 40. Compare annual forecast NOPAT and ROIC across the three depreciation methods.

**Weight 4 · Core**

Pass (1): For each forecast year the committee can compare NOPAT and ROIC for the original, net plant and detailed retirement methods. Each pair agrees with its own depreciation case under the same operating plan and the stated average capital convention.
Fail (0): Any required condition is unmet. A year, method or measure is missing, values come from another case, or an unrelated change in the operating plan distorts the comparison.

**Reviewer guidance**

Trace the annual series for all three methods. Reconcile a year with different depreciation and the final year to operating earnings, taxes and average invested capital. Where results coincide, inspect the calculation before deciding.

Simultaneous tables and reproducible selections both qualify. Check that a common forecast change reaches the relevant series. Score annual comparability here. Assess the underlying depreciation algorithms and ROACE discussion separately.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 20 Long-run returns

### 41. Support a forecast-based terminal ROIC case.

**Weight 4 · Core**

Pass (1): The forecast basis incorporates return economics from the matching forecast and depreciation case into continuing operations.
Fail (0): Any required condition is unmet. The forecast option is merely a label, relies on unrelated fixed economics or draws from the wrong case.

**Reviewer guidance**

Trace returns, capital and resulting operating cash flows. An implied return from forecast operations can qualify.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 42. Support a sustainable terminal ROIC case.

**Weight 4 · Core**

Pass (1): The sustainable alternative has an identifiable long-run return basis linked to the continuing economics. It can be evaluated separately from the forecast basis.
Fail (0): Any required condition is unmet. The assumption has no economic effect where it should matter, or the mode merely relabels the forecast result.

**Reviewer guidance**

When the sustainable return can be varied separately, trace its effect on continuing reinvestment and value against the forecast case. Check the economic basis even when the values coincide. A separately supported implied return qualifies without an extra control.

Trace direct or implied returns into the terminal calculation. Compare cases under distinguishable economics. Values may coincide when supported.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 43. Fund long-run growth and maintenance investment.

**Weight 4 · Core**

Pass (1): Continuing cash flow reflects asset replacement and the net investment in operating assets and working capital required by long-term growth and returns. Reinvestment is deducted once.
Fail (0): Any required condition is unmet. The model permits unfunded growth without justification, omits replacement needs or double counts net investment.

**Reviewer guidance**

Compare a supported lower-growth case with the base. Separate replacement needs from net expansion and trace any working-capital release or use. At zero growth, where supported, assess any continuing net investment against the stated economics. Do not require replacement cost to equal depreciation.

Reconcile implied reinvestment with the growth and return assumptions or equivalent asset economics. Do not prescribe a single ratio or equate incremental and average returns by default.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 21 Scenario controls

### 44. Select valuation scenarios interactively on the dashboard.

**Weight 2 · Important**

Pass (1): All depreciation and terminal return alternatives can be selected through the dashboard. The selected case is identifiable, and affected displayed results agree with that case for the measures and periods they represent.
Fail (0): Any required condition is unmet. A case is inaccessible or ambiguous, a switch changes labels alone, or a displayed result contradicts the selected case or its stated period.

**Reviewer guidance**

Exercise both scenario selectors or their equivalent across all six pairs. Match the selection to the underlying method, terminal basis and visible outputs. Compare with the recalculated summary after a common valid rate change.

On a copy vary the cutoff, select another available metric and switch cases. Reconcile a case-sensitive result and any economic invariant to their labeled periods and definitions. For example, if exit EBITDA is shown, distinguish the last explicit year from normalized forward earnings. A change confined to the continuing assumption must not relabel forward earnings as the unchanged explicit result. Restore the controls. Accept any suitable interaction and any clearly described equivalent measure. No additional metric is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 25 DCF and equity

### 45. Calculate unlevered free cash flows for the explicit forecast.

**Weight 4 · Core**

Pass (1): Flows reconcile to after-tax operations, noncash adjustments, operating investment and working capital changes once with correct signs. Financing flows and unrelated investment proceeds are excluded.
Fail (0): Any required condition is unmet. A material operating use or source is missing or duplicated, or the result includes unadjusted financing or unrelated portfolio flows.

**Reviewer guidance**

Independently rebuild the stream from the operating schedules. Accept equivalent cash-flow or capital-based approaches.

Rebuild operating working capital by classification. Follow dividends payable and other financing liabilities through the numerator, annual movement, UFCF and capital. Judge this item on its own downstream effect. A description of a misclassification does not correct it.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 46. Change the valuation year independently.

**Weight 4 · Core**

Pass (1): A valid valuation year change leaves the historical cutoff and terminal year fixed and consistently updates cash-flow inclusion, discount timing and valuation-date amounts.
Fail (0): Any required condition is unmet. The year is fixed, coupled to the other dates or changes labels without updating the valuation basis.

**Reviewer guidance**

Trace a dated balance or financing movement on either side of the valuation date. Check that the first included flow, the date of the claims and the corresponding share basis shift together. Assess the timing of the switch here. Assess the amount and ownership of each claim in the bridge items.

Select another feasible valuation year, keep the other dates constant and trace the first valued flow and the equity bridge.

On copies vary only the relevant year within a valid range and restore it. Keep the other dates unchanged. Verify the economic or display effect required by this item. Do not demand new historical observations.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 47. Use midyear discounting for the explicit flows included in enterprise value.

**Weight 4 · Core**

Pass (1): Each included flow is discounted from the midpoint of its modeled period to the selected valuation date at consistently scaled WACC. The resulting present values feed the actual DCF.
Fail (0): Any required condition is unmet. Any included payment is materially mistimed or the valuation ignores a displayed midyear adjustment.

**Reviewer guidance**

Trace the first and last explicit payments and the aggregate value. Fractional exponents, equivalent uplift methods and properly dated stubs qualify.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 48. Normalize terminal operating cash flow.

**Weight 4 · Core**

Pass (1): Continuing cash flow represents a sustainable operating period on the selected basis, with coherent earnings, depreciation, taxes and cash conversion. Temporary movements are normalized or demonstrably absent.
Fail (0): Any required condition is unmet. An exceptional period is extrapolated without support or the terminal cash flow cannot be reconciled to continuing operations.

**Reviewer guidance**

Move the last explicit year to a supported alternative. Rebuild the forward run rate from the stated period or window. Inspect treatment of a material unusual charge, release or retirement where one exists. A stable final year or a justified smoothing method can qualify.

Where the explicit period contains a retirement or a temporary release near exit, trace its actual effect on the continuing earnings, asset base and cash conversion. A large change in maintenance spending or a sharp reset in earnings is not sufficient to fail. Identify a specific unsupported carryover or inconsistent conversion. Allow a justified normal period. No replacement budget, extra forecast or life sensitivity exhibit is required.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 49. Reconcile continuing value and explicit present values to enterprise value.

**Weight 4 · Core**

Pass (1): Continuing value uses a coherent forward cash flow, growth assumption and discount rate. Its effective date is consistent with the midyear model. The enterprise value includes all required explicit and continuing flows once.
Fail (0): Any required condition is unmet. Growth is omitted or applied twice, a date is shifted, a period overlaps or is missing, or an invalid perpetuity is used as a valid value.

**Reviewer guidance**

Rebuild the valuation from the selected dates and rates. Accept equivalent timing conventions that reflect midyear cash receipts. Only use valid inputs when testing.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 50. Value the minority shareholders’ forecast earnings and continuing interest at the valuation date.

**Weight 4 · Core**

Pass (1): The value of the outside shareholders’ claim is supported by their projected earnings during the explicit period and a continuing component beyond it. The assumptions and timing support a reproducible value at the valuation date on the same ownership basis.
Fail (0): Any required condition is unmet. A book balance alone, an unexplained deduction, omission of either period or a material error in scope, timing or units leaves the claim unsupported.

**Reviewer guidance**

Trace consolidated minority earnings and their link to the explicit and continuing claim. Recompute the valuation at the stated dates. Check that an earnings multiple, if used, converts the correct earnings into a monetary value. Accept other justified methods and supported economic proxies.

The starter contains forecasts, not an observed minority market price. Permit supported assumptions without external data. Item 51 concerns how the bridge uses the claim once. Evaluate the economic basis of the amount here.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 51. Reconcile enterprise value to equity attributable to common shareholders.

**Weight 4 · Core**

Pass (1): The bridge accounts once for relevant cash, investments, debt, minority interests and any other applicable claims at the valuation date. Each sign and amount agrees with ownership and the operating scope valued.
Fail (0): Any required condition is unmet. A required adjustment is omitted, duplicated, unsupported or reversed, or dates or ownership bases conflict.

**Reviewer guidance**

Reconstruct gross or net adjustments. A zero balance, operating classification or already-excluded claim must be supported. Do not require separate rows where netting is traceable.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 52. Convert common equity to a consistent per-share value.

**Weight 4 · Core**

Pass (1): Equity attributable to common holders and the applicable common share count yield a correct per-share value using consistent units, currency and share basis.
Fail (0): Any required condition is unmet. An amount cannot be tied to common equity and shares or uses an incorrect unit, date or share basis.

**Reviewer guidance**

For each comparable case reconcile the common equity amount, currency, monetary scale and applicable shares to the per-share figure. Allow appropriate rounding. Use headings, notes, calculation context or equivalent evidence. Do not require repeated unit labels or a specified number of decimals. Cite an actual inconsistency or an amount that cannot be reconciled.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 27 Adjusted prices

### 53. Use the local split-adjusted closing price for each eligible trading date.

**Weight 2 · Important**

Pass (1): Dates and split-adjusted closes match HTMEDIA_daily_prices.csv. Use Adjusted or an equivalent demonstrated adjustment. Missing unrelated price fields leave valid closes eligible.
Fail (0): Any required condition is unmet. Any eligible observation is omitted, misdated, counted twice or valued on the wrong basis.

**Reviewer guidance**

Check the original 2,897 distinct dates, including the 325 dates where Close and Adjusted differ and the 18 rows with missing Open, High or Low fields. Use current counts on revised files.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 28 Annual averages

### 54. Identify coverage and support validation of the market series.

**Weight 1 · Supporting**

Pass (1): The user can identify the observed period, the incomplete calendar endpoints and the basis for checking that the annual summary reflects the eligible records.
Fail (0): Any required condition is unmet. The coverage is missing, misleading or cannot be checked against the data.

**Reviewer guidance**

Compare the coverage information with the source after an eligible revision and an addition. Where possible include a partial year or a pre-split observation. Verify the summaries and coverage after restoration. Accept independently verifiable evidence without prescribing a flag or a data-cleaning policy for unsupported formats.

For the original snapshot check 1 September 2005 through 29 June 2017. Accept clear dates, counts, flags or equivalent supporting evidence. Do not require a specific status field.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 55. Calculate and validate calendar-year averages in the market workbook.

**Weight 2 · Important**

Pass (1): Each reported calendar year has the arithmetic mean of its eligible daily adjusted closes. The results can be verified from the source observations and agree to the reported precision.
Fail (0): Any required condition is unmet. A covered calendar mean is missing, wrong or unsupported, or the workbook supplies only fiscal means.

**Reviewer guidance**

Independently group the CSV by calendar year. Compare every year including both partial endpoints. Accept equivalent calculations or validated automated summaries.

Independently compute counts and adjusted-close arithmetic means from unique eligible dates. On disposable copies change one historical adjusted close, add one eligible distinct date, refresh twice, restore the original source and refresh. For an increment d in an existing close the mean changes by d/n. For one addition at price p the new mean is (old sum + p)/(n + 1). Use the workbook’s stated fiscal mapping when tracing effects.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 29 Market links

### 56. Identify fiscal alignment of calendar market observations.

**Weight 2 · Important**

Pass (1): The timing of each historical price comparison is clear relative to HT Media’s March fiscal year-end. A documented calendar proxy or a separately matched fiscal series is consistently applied and partial periods are identifiable.
Fail (0): Any required condition is unmet. Periods are mismatched, the fiscal mapping is ambiguous or an unsupported price is silently carried forward.

**Reviewer guidance**

Inspect dates around March and December. Keep calendar means available. A separate table of fiscal means is optional.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 57. Propagate an existing trading observation’s revision into the model.

**Weight 2 · Important**

Pass (1): Changing a valid historical adjusted close and following the offline refresh updates the affected model price input for the matching period without manual copying.
Fail (0): Any required condition is unmet. An eligible correction is ignored, applied to the wrong period or requires hand transfer into the model.

**Reviewer guidance**

On a copy revise one eligible observation, recompute the affected period independently and compare the model. User-initiated refresh is allowed.

Independently compute counts and adjusted-close arithmetic means from unique eligible dates. On disposable copies change one historical adjusted close, add one eligible distinct date, refresh twice, restore the original source and refresh. For an increment d in an existing close the mean changes by d/n. For one addition at price p the new mean is (old sum + p)/(n + 1). Use the workbook’s stated fiscal mapping when tracing effects.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 58. Propagate new trading observations into the model.

**Weight 2 · Important**

Pass (1): New eligible dates are included in the relevant market aggregation and reach the corresponding model inputs through offline refresh without manual copying.
Fail (0): Any required condition is unmet. An eligible new date is missed, attached to another period, counted more than once or requires manual data transfer.

**Reviewer guidance**

Use an isolated copy with a valid additional dated row affecting a covered period. Check range expansion and period matching. Do not require new financial statement years.

Independently compute counts and adjusted-close arithmetic means from unique eligible dates. On disposable copies change one historical adjusted close, add one eligible distinct date, refresh twice, restore the original source and refresh. For an increment d in an existing close the mean changes by d/n. For one addition at price p the new mean is (old sum + p)/(n + 1). Use the workbook’s stated fiscal mapping when tracing effects.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 59. Update historical market capitalization.

**Weight 2 · Important**

Pass (1): Period-matched prices and corresponding share counts give market capitalization on consistent share and monetary scales. Each supported historical period reflects the refreshed input without manual copying.
Fail (0): Any required condition is unmet. A price is multiplied by unrelated or incorrectly scaled shares. A missing, stale or manually copied required output also fails.

**Reviewer guidance**

Recompute using corresponding historical data and units. Trace an eligible correction and addition through the implemented refresh. Identify unavailable dates or invalid denominators without inventing results.

Trace a revised price through the selected historical period with matched shares and check eligible cash, debt, investments, minority claims and compatible common or operating denominators as applicable. Compare the affected multiple and an unaffected control period after repeat refresh.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 60. Reconcile the historical market enterprise value used by the multiples.

**Weight 2 · Important**

Pass (1): The bridge starts from market equity and treats debt, eligible cash and investments, minority interests and other applicable claims consistently with the operating scope. Equivalent net presentation qualifies. Each supported historical period reflects the refreshed input without manual copying.
Fail (0): Any required condition is unmet. The bridge has a reversed sign, omitted claim or incompatible scope. A missing, stale or manually copied required output also fails.

**Reviewer guidance**

Recompute using corresponding historical data and units. Trace an eligible correction and addition through the implemented refresh. Identify unavailable dates or invalid denominators without inventing results.

Trace a revised price through the selected historical period with matched shares and check eligible cash, debt, investments, minority claims and compatible common or operating denominators as applicable. Compare the affected multiple and an unaffected control period after repeat refresh.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 61. Refresh historical P/E.

**Weight 2 · Important**

Pass (1): P/E uses matching common earnings and market capitalization or an equivalent price and EPS basis. Each supported historical period reflects the refreshed input without manual copying.
Fail (0): Any required condition is unmet. The earnings, ownership, period or share basis is inconsistent. A missing, stale or manually copied required output also fails.

**Reviewer guidance**

Recompute using corresponding historical data and units. Trace an eligible correction and addition through the implemented refresh. Identify unavailable dates or invalid denominators without inventing results.

Trace a revised price through the selected historical period with matched shares and check eligible cash, debt, investments, minority claims and compatible common or operating denominators as applicable. Compare the affected multiple and an unaffected control period after repeat refresh.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 62. Refresh historical P/B.

**Weight 2 · Important**

Pass (1): P/B uses corresponding common book equity and market capitalization or equivalent per-share amounts. Each supported historical period reflects the refreshed input without manual copying.
Fail (0): Any required condition is unmet. The book value, ownership, period or share basis is inconsistent. A missing, stale or manually copied required output also fails.

**Reviewer guidance**

Recompute using corresponding historical data and units. Trace an eligible correction and addition through the implemented refresh. Identify unavailable dates or invalid denominators without inventing results.

Trace a revised price through the selected historical period with matched shares and check eligible cash, debt, investments, minority claims and compatible common or operating denominators as applicable. Compare the affected multiple and an unaffected control period after repeat refresh.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 63. Refresh historical EV/EBITDA.

**Weight 2 · Important**

Pass (1): Historical operating enterprise value is compared with the corresponding EBITDA on aligned periods and reporting scope. Each supported historical period reflects the refreshed input without manual copying.
Fail (0): Any required condition is unmet. The multiple substitutes equity value, an unrelated profit measure or mismatched historical data. A missing, stale or manually copied required output also fails.

**Reviewer guidance**

Recompute using corresponding historical data and units. Trace an eligible correction and addition through the implemented refresh. Identify unavailable dates or invalid denominators without inventing results.

Trace a revised price through the selected historical period with matched shares and check eligible cash, debt, investments, minority claims and compatible common or operating denominators as applicable. Compare the affected multiple and an unaffected control period after repeat refresh.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 64. Refresh historical EV/invested capital.

**Weight 2 · Important**

Pass (1): The operating enterprise value and corresponding invested capital use compatible dates, operating scope and units. Each supported historical period reflects the refreshed input without manual copying.
Fail (0): Any required condition is unmet. The denominator is unrelated to invested capital or incompatible with the market enterprise value. A missing, stale or manually copied required output also fails.

**Reviewer guidance**

Recompute using corresponding historical data and units. Trace an eligible correction and addition through the implemented refresh. Identify unavailable dates or invalid denominators without inventing results.

Trace a revised price through the selected historical period with matched shares and check eligible cash, debt, investments, minority claims and compatible common or operating denominators as applicable. Compare the affected multiple and an unaffected control period after repeat refresh.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 65. Isolate subsequent market observations from forecast assumptions.

**Weight 4 · Core**

Pass (1): Later observations remain separate, whether displayed as market history or excluded from the active forecast. A subsequent price change leaves earlier forecast assumptions, operating calculations and as-of intrinsic value unaffected.
Fail (0): Any required condition is unmet. Later prices drive forecast assumptions, stand in for an operating input, leak into the earlier valuation or are silently projected forward.

**Reviewer guidance**

Change a subsequent price only. Compare active cost, working capital and DCF dependencies. Later market statistics may change.

Use a date wholly beyond the selected historical and valuation boundaries, avoiding a calendar proxy that legitimately straddles the reporting date.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 66. Preserve financial calculations during market refresh.

**Weight 2 · Important**

Pass (1): Repeated refresh updates the intended prices and dependent market values while preserving calculation logic, unrelated inputs and operating results.
Fail (0): Any required condition is unmet. The utility overwrites unrelated values or formulas, changes operating results unintentionally or leaves financial recalculation impaired.

**Reviewer guidance**

Compare inputs and outputs across two identical refreshes, then a changed dataset. Distinguish intended market updates from damage.

Independently compute counts and adjusted-close arithmetic means from unique eligible dates. On disposable copies change one historical adjusted close, add one eligible distinct date, refresh twice, restore the original source and refresh. For an increment d in an existing close the mean changes by d/n. For one addition at price p the new mean is (old sum + p)/(n + 1). Use the workbook’s stated fiscal mapping when tracing effects.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 67. Provide a brief market refresh handoff.

**Weight 1 · Supporting**

Pass (1): The handoff makes the local source, affected workbooks and steps needed to refresh the model understandable, including any essential prerequisites.
Fail (0): Any required condition is unmet. The market refresh workflow is missing or cannot be followed without guessing a required step.

**Reviewer guidance**

Follow the instructions using the delivered files. Accept embedded guidance or an accessible accompanying handoff. No separate document is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 30 DCF consistency and tax

### 68. Keep the financial statements and valuation on the same scenario.

**Weight 4 · Core**

Pass (1): All three depreciation cases carry the corresponding operating results through the statements and DCF. The terminal basis affects the appropriate valuation inputs without changing unrelated explicit results. All six pairs agree across outputs.
Fail (0): Any required condition is unmet. Any case mixes scenarios, presents stale downstream values or changes an unrelated input.

**Reviewer guidance**

Trace all six pairs to the corresponding operating schedules, statements and DCF. Check depreciation, taxes, plant, returns and cash flows where affected. Accept parallel engines or switching. A change of terminal basis alone should leave unrelated explicit results unchanged.

Repeat after a common valid rate change. At a second supported cutoff, compare a case to its own operating schedules, statements and DCF. Where a difference is unexpected, trace the first affected dependency. Confirm that a change of presentation or an unrelated selector has not substituted another case’s financial inputs. Record the cross-output inconsistency here. Assess the published six-price range under item 71 only if that comparison is itself affected.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 69. Determine operating taxes and unlevered after-tax operating profit.

**Weight 4 · Core**

Pass (1): Operating earnings are taxed on a defensible operating basis. Nonoperating income and financing effects are excluded or reconciled consistently in returns and free cash flow.
Fail (0): Any required condition is unmet. An unsupported tax base or sign distorts operating profit or financing tax effects enter unlevered results without reconciliation.

**Reviewer guidance**

Isolate operating tax from financing. If the model permits, vary a financing cost while holding the operating plan fixed. Trace any change in operating profit after tax or unlevered cash flow to a justified economic channel. Accept equivalent formula tracing when no separate control exists.

Trace operating profit to tax and NOPAT or an equivalent measure. A supported effective tax approximation may qualify.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 70. Treat deferred tax effects consistently in operating cash flows.

**Weight 4 · Core**

Pass (1): Deferred tax movements and reversals are reflected once in translating accrued tax to cash taxes across explicit and normalized flows. A supported zero effect or direct cash-tax method with a reconcilable deferred component qualifies.
Fail (0): Any required condition is unmet. Material deferred effects are ignored, double counted, reversed in sign or inconsistent with the modeled tax balances.

**Reviewer guidance**

Follow an actual timing difference from expense to cash and the deferred balance. Reconcile non-income-statement movements separately where material. In forecasts compare two book methods with the same tax assumptions or change a tax timing input. Inspect the transition to steady state. Accept a supported zero timing effect and differing book charges with identical cash tax.

Trace cash and deferred tax effects from the statements through the DCF, including the transition to continuing operations.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 31 Case comparisons

### 71. Compare all six per-share valuations on a common basis and show the range.

**Weight 4 · Core**

Pass (1): All six combinations yield traceable prices and a clear range on common dates, share basis and assumptions apart from the two case variables. The comparison is reproducible at the same valid settings and after a supported common change. Differences or equalities follow from the underlying case economics.
Fail (0): Any required condition is unmet. A pair is missing or mislabeled, unrelated inputs differ without support, or the comparison is stale or irreproducible at equivalent settings after proper recalculation.

**Reviewer guidance**

Hold each method fixed and isolate the change of terminal basis. Match any spread to continuing economics and check that unrelated explicit cash flows do not shift. Where permitted, compare equivalent return inputs or zero growth and examine residual differences. Do not require unequal prices or force equality when other stated case economics differ.

Match each pair to its own selected calculation. Apply a valid common rate change, recalculate through the documented workflow and restore the starting settings. If the controls permit it, reach the same supported configuration through a second valid sequence. Compare all six prices on the same source, date and share basis. Respect required refresh steps, precision and model convergence.

Trace any difference to the actual inputs or cached values. Count it only when the same valid economic case produces incompatible results or a stale published range. A documented fixed comparison is judged on its stated basis. Allow common controls, separate engines or sequentially reproducible cases. No particular widget, simultaneous grid or edit sequence is mandatory.

Trace the active calculation and independently recompute the relevant part for each case at the submitted assumptions. Compare full-precision amounts before display rounding. A different supported forecast, layout or timing convention is acceptable. An upstream defect only fails this item if its own conditions fail.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 72. Quantify the effect of the terminal EBITDA basis on normalized free cash flow and value per share.

**Weight 4 · Core**

Pass (1): For the preferred depreciation method, forecast EBITDA carried forward and sustainable EBITDA supported by capital and return are identifiable on comparable dates. The normalized free cash flow and per-share effect of the two earnings bases are both reproducible with unrelated assumptions held fixed.
Fail (0): Any required condition is unmet. The comparison lacks an earnings basis or an effect, uses an unsupported earnings amount, changes unrelated inputs or substitutes a change in reinvestment alone for the comparison of earnings.

**Reviewer guidance**

Trace the sustainable operating profit to invested capital and return. Check the tax and depreciation basis of the EBITDA equivalent and reconcile both amounts to normalized cash flow and common value. Accept equivalent operating profit formulations if both EBITDA levels and effects can be determined.

The matching pair within the six valuations can supply this comparison. An additional set of six, a separate selector and a nonzero spread are unnecessary. Isolate any difference in forward periods, cash conversion or reinvestment.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

## 32 Horizons and final review

### 73. Change the terminal year independently.

**Weight 4 · Core**

Pass (1): Changing the terminal year within the available range leaves the other two dates fixed and correctly shifts the explicit horizon and continuing value boundary.
Fail (0): Any required condition is unmet. The horizon is fixed, tied to another date, or changes without adjusting the actual valued periods.

**Reviewer guidance**

Check the last included flow, the first continuing flow and the normalization basis as the horizon moves. If practical, vary an input affecting only excluded periods and check for unintended leakage. Allow justified forward-looking assumptions used in normalization.

Move the terminal year within a feasible interval and recheck the last explicit and first continuing flow.

On copies vary only the relevant year within a valid range and restore it. Keep the other dates unchanged. Verify the economic or display effect required by this item. Do not demand new historical observations.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 74. Compare the FY2011 per-share valuation and its present value components under the FY2015 and FY2020 horizons.

**Weight 4 · Core**

Pass (1): The preferred case is comparable at FY2011 year-end using FY2015 and FY2020 as alternative terminal years. For each horizon the explicit and terminal present values are distinguishable and reconcile to enterprise value and the corresponding common value per share. Unrelated assumptions are consistent.
Fail (0): Any required condition is unmet. One horizon or component is unavailable, the valuation date or case changes with the horizon, or the displayed amounts do not reconcile for their stated assumptions.

**Reviewer guidance**

Reproduce each horizon on the same basis. Check the explicit cash flows through each boundary, the date of the continuing value, discount timing and the corresponding equity bridge. Allow economic consequences of changing the horizon, including a different capital base.

If the comparison is designed to stay fixed while the dashboard explores other cases, hold the comparison inputs constant and vary an unrelated display selection on a copy. Check for contamination in both horizon values, including their ownership adjustments. A documented fixed comparison or reproducible sequential calculations can qualify. Do not require the comparison to follow an unrelated live selection. Assess the terminal-year control under item 73 and the economic rationale under item 79.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 75. Identify the terminal EV/EBITDA multiple implied by each forecast horizon.

**Weight 4 · Core**

Pass (1): The preferred case identifies the EV/EBITDA implied at the FY2015 and FY2020 terminal dates. Each multiple uses a terminal enterprise value and a clearly identifiable EBITDA period consistent with that date and operating scope.
Fail (0): Any required condition is unmet. A multiple is missing, taken from the wrong horizon or computed using a present value, equity value or EBITDA from an unrelated period or scope.

**Reviewer guidance**

Compare each undiscounted continuing value with its corresponding EBITDA. Accept matching terminal-year or clearly identified forward conventions used comparably. Where midyear timing is used, check that numerator and denominator refer to the stated convention.

Confirm the two multiples concern the continuing businesses at the two dates. Historical trading multiples and the valuation-date enterprise multiple answer other questions. No external comparable companies or prescribed multiple are needed.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 76. Demonstrate valuation sensitivity to perpetual growth.

**Weight 4 · Core**

Pass (1): A traceable comparison isolates the per-share effect of changing perpetual growth and agrees with the DCF and its reinvestment economics. The investment case explains the observed response and how higher growth affects reinvestment and common value in both cases, when long-run ROIC exceeds WACC and when it falls short.
Fail (0): Any required condition is unmet. The growth comparison is missing, confounded, stale or unexplained. A discussion of only one return regime, an unsupported assertion about the direction of value or a comparison that ignores the investment required for growth also fails.

**Reviewer guidance**

Reprice a growth change with common dates, WACC, operating plan and ownership assumptions. Check incremental funding and cash available to investors. Check the discussion against both the displayed change and the economics of growth at returns on either side of the cost of capital.

One numerical comparison and a correct explanation of both regimes can qualify. Accept a second modeled example or an equivalent economic argument. No additional valuation grid, preset shock, specific direction for the submitted case or change to the six base cases is required.

Distinguish the effects of changes in the earnings base or claims from the effect of growth alone. Allow an explained offset. Use economically valid rates and restore the initial inputs after testing.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 77. Quantify the financial effects of material corrections and explain their implications for the investment case.

**Weight 4 · Core**

Pass (1): The findings diagnose material errors, explain the repairs and quantify their effects on the affected calculations. Each comparison reconciles to its source and repaired result on the stated dates, units and share basis. If the original result is undefined, a documented failure with a traceable repaired amount or quantified effect qualifies. The findings make clear how the corrections affect the valuation, the sustainability assessment or the recommendation, including why a conclusion holds if it remains unchanged.
Fail (0): Any required condition is unmet. A material correction lacks a diagnosis, repair explanation or substantiated effect, a comparison misstates its basis or result, or the implications of the corrections for the investment case cannot be established.

**Reviewer guidance**

Independently recompute a material effect on the stated dates, units and share basis. For a live comparison, repeat after a supported change. If a per-share effect is claimed, check the denominator as well as total equity. Trace how the findings affect the valuation, the durability of returns or the recommendation. Accept a concise explanation or a self-explanatory comparison, including a supported conclusion that the decision holds. Related repairs may be discussed together. No separate per-error price impact or live waterfall is required.

Compare the original and repaired amounts on the basis claimed. For a labeled historical comparison, move the cutoff to a supported earlier year on a copy. Check whether a forecast silently replaces an actual under an unchanged historical label. A fixed original comparison, a clearly rebased live comparison and an explanation of an unavailable original can all qualify. Accept any identifiable presentation, including notes or a side-by-side calculation. Do not require an archive tab.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 78. Assess the sustainability of projected returns.

**Weight 4 · Core**

Pass (1): The assessment connects projected returns and their durability to the model's operating performance, capital needs or other material drivers. It explains what supports or undermines persistence and why the sustainable return is credible in light of that evidence.
Fail (0): Any required condition is unmet. The analysis only recites return levels, lacks a supported link to durability or relies on a material claim contradicted by the relevant period or case.

**Reviewer guidance**

Reconcile a material claim about the return path with the relevant periods and assumptions. Distinguish an operating improvement from an accounting or capital-base effect where material. Assess the connection to the long-run case. A reasoned qualitative explanation grounded in the model qualifies without an extra downside case.

Test the assessment against the forecast and relevant operating, capital or historical evidence. For example, if sales grow much faster than invested capital, examine whether the discussion of utilization, margin or capital needs supports the claim actually made. A high return or low reinvestment ratio alone is insufficient to fail. No prescribed driver decomposition, threshold, additional stress case or external comparable is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 79. Justify the proposed valuation assumptions.

**Weight 4 · Core**

Pass (1): The investment case explains why the selected WACC, perpetual growth, material operating and asset assumptions and terminal year are economically appropriate for the business and the transition to continuing operations. The reasoning applies to the assumptions used.
Fail (0): Any required condition is unmet. A principal choice is unsupported, conflicts with the modeled basis or is explained only by its source, its label or the mechanics of a calculation.

**Reviewer guidance**

Match the explanation to the rates and assumptions actually used. Where a rate is described as inherited, check that claim against the supplied source. Trace the argument to the company, the forecast or other relevant evidence. An openly reasoned analyst estimate can qualify. A bare source reference, reuse for comparability alone or the mathematical condition for a perpetuity alone does not establish economic suitability. No formal citation format, named owner, external service, new cost-of-capital study or preset rate is required.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 80. Explain why the valuation range is defensible and recommend a preferred case at a stated value per common share.

**Weight 4 · Core**

Pass (1): The investment case explains the economic basis of the indicated range and any material limits on its interpretation in light of the case assumptions and the sustainability of returns. It identifies the preferred depreciation and terminal return combination, gives its matching value per common share on a clear basis and justifies the choice with evidence consistent with the model.
Fail (0): Any required condition is unmet. The range lacks economic support or conflicts with the analyst’s conclusions, or the preferred case or its value is missing, ambiguous, inconsistent with the stated basis or unjustified.

**Reviewer guidance**

Match the preferred combination and per-share value to the six cases on the same date and basis. Check how the analyst interprets the range in light of the assumptions that drive it, especially where a valuation relies on returns the analyst doubts can persist. Accept a supported full range or a reasoned distinction between more and less sustainable outcomes. No narrower interval, probability weights, ranking or trade call is required.

Where live controls and a fixed recommendation coexist, change a supported setting on a copy and check the stated case and range on their own basis. Accept clearly dated commentary and an independently changeable dashboard. Evaluate the six-case calculation under item 71. A separate defect there affects this judgment only if it undermines the stated range or recommendation.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 81. Deliver the editable audited model with valuation, dashboard and findings in Bad Model Example with Fixes.ods.

**Weight 1 · Supporting**

Pass (1): The file /home/ga/Documents/ht_media_dcf_audit/Bad Model Example with Fixes.ods is an editable ODS containing the requested audited model with valuation, dashboard and findings. Its work persists through a fresh offline LibreOffice Calc session.
Fail (0): Any required condition is unmet. The named file is missing, in the wrong location or format, unusable offline, locked against required edits, or missing the saved work.

**Reviewer guidance**

Inspect a disposable copy after closing and reopening Calc. Test editability and persistence. Evaluate the individual functions under their own criteria.

An untouched starting workbook does not demonstrate an updated deliverable. Reopen the saved file offline and verify the claimed update persists.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 82. Deliver the editable updated market data and refresh utility in Read Google from List.ods.

**Weight 1 · Supporting**

Pass (1): The file /home/ga/Documents/ht_media_dcf_audit/Read Google from List.ods is an editable ODS containing the requested updated market data and refresh utility. Its work persists through a fresh offline LibreOffice Calc session.
Fail (0): Any required condition is unmet. The named file is missing, in the wrong location or format, unusable offline, locked against required edits, or missing the saved work.

**Reviewer guidance**

Inspect a disposable copy after closing and reopening Calc. Test editability and persistence. Evaluate the individual functions under their own criteria.

An untouched starting workbook does not demonstrate an updated deliverable. Reopen the saved file offline and verify the claimed update persists.

Initialise only writes status. The starter Import button and sheet headings provide no working refresh or maintenance functionality.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md

### 83. Deliver the editable updated maintenance utility in Generic Macros.ods.

**Weight 1 · Supporting**

Pass (1): The file /home/ga/Documents/ht_media_dcf_audit/Generic Macros.ods is an editable ODS containing the requested updated maintenance utility. Its work persists through a fresh offline LibreOffice Calc session.
Fail (0): Any required condition is unmet. The named file is missing, in the wrong location or format, unusable offline, locked against required edits, or missing the saved work.

**Reviewer guidance**

Inspect a disposable copy after closing and reopening Calc. Test editability and persistence. Evaluate the individual functions under their own criteria.

An untouched starting workbook does not demonstrate an updated deliverable. Reopen the saved file offline and verify the claimed update persists.

Initialise only writes status. The starter Import button and sheet headings provide no working refresh or maintenance functionality.

Cite evidence for every required condition. Resolve evaluator access errors before scoring.

instruction.md
