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
