# maquette_design_v0 — Data Model Notes

## Source Structure

The report's local data source is `maquette_design_v0.sqlite`. The following datasets are registered in Apache Superset. `data_dictionary.csv` lists their source columns and types.

| Dataset | Record unit and role |
| --- | --- |
| Mesures | One row per reporting month, with sales, prior-year comparisons, running totals, gross margin, tonnage and client counts |
| Ventes | Invoice-line detail joined to the product, client and calendar dimensions |
| Calendrier | Daily calendar with Année, Mois, Annee_mois_aff and OrdreMois |
| Articles | Product identifiers, descriptions, families and units |
| Clients, Adresses | Client identifiers, categories, cities and address records |
| Factures, Factures_detaillees | Invoice headers and their product lines |
| Avoirs, Avoirs_detailles | Credit-note headers and lines; no credit-note records are present in this dataset |

The relationship keys are:

- `Factures_detaillees.DocEntry` → `Factures.DocEntry`
- `Factures.Date` → `Calendrier.Date`
- `Factures.CardCode` → `Clients.CardCode`
- `Factures_detaillees.ItemCode` → `Articles.ItemCode`
- `Adresses.CardCode` → `Clients.CardCode`

`Ventes` provides the invoice-line join for analysis by product, client and reporting month.

## Time and Quantity Conventions

`Année` identifies the reporting year. `Annee_mois_aff` identifies a reporting month in `YYYY-MM` form. Current-year and prior-year fields in Mesures are aligned to the same reporting month; filtering Année selects the current reporting year for both series.

`ca_ytd` and `ca_ytd_n1` are running sales totals within their respective calendar years. `tonnage_ytd` and `tonnage_ytd_n1` are the equivalent running mass totals. These running totals are not additive across months.

`Quantity` is recorded in kilograms, while `Tonnage` and the tonnage measures are in tonnes. Gross margin is a monetary amount. The client-count field in Mesures repeats the reporting year's distinct-client count across its monthly records, so it is not additive across months. `Volume clients` counts distinct invoice headers for a client category.

## Existing Saved Metrics

| Dataset | Saved metric | Source aggregation |
| --- | --- | --- |
| Mesures | 001_CA_HT | SUM(ca_ht) |
| Mesures | 001b_CA_N-1_HT | SUM(ca_n1) |
| Mesures | 002_CA_YTD_HT | MAX(ca_ytd) within each reporting month |
| Mesures | 003_CA_YTD_N-1_HT | MAX(ca_ytd_n1) within each reporting month |
| Mesures | 004_EC_CA_YTD_VS_N-1 | SUM(ca_ht) − SUM(ca_n1) |
| Mesures | Marge Brute | SUM(marge_brute) |
| Mesures | Volume Tonnage | SUM(tonnage) |
| Mesures | Nombre de clients | MAX(nombre_clients) |
| Mesures | Tonnage N | MAX(tonnage_ytd) within each reporting month |
| Mesures | Tonnage N-1 | MAX(tonnage_ytd_n1) within each reporting month |
| Ventes | Quantity | SUM(Quantity) |
| Ventes | Volume clients | COUNT(DISTINCT DocEntry) |
| Ventes | Clients distincts | COUNT(DISTINCT CardCode) |
