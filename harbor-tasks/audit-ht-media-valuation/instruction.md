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
