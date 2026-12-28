# SCI-001 · Create an Administrative Map of Mamuju

Life, Physical & Social Science

## Task instruction

You are a cartographer preparing an administrative map and vector boundary dataset for Kabupaten Mamuju in Sulawesi Barat. Using the workspace at `/home/ga/GIS_Data/Mamuju`, complete the following tasks:

1. **Base Map Georeferencing**: Georeference the base map image `/home/ga/GIS_Data/Mamuju/PETA ADMINISTRASI MAMUJU.jpg` to WGS 84 (EPSG:4326) using the control point coordinates supplied in `/home/ga/GIS_Data/Mamuju/Control Points.csv`. Save the registered raster output at `/home/ga/GIS_Data/Mamuju/PETA ADMINISTRASI MAMUJU_reg.tif`.

2. **Vector Digitization and Area Calculation**: Digitize the boundaries of the ten sub-districts across the Mamuju mainland using the names and IDs listed in `/home/ga/GIS_Data/Mamuju/Districts.csv`. Store the sub-district name in an attribute field named `Nama_Kecam`. Add a decimal field named `Luas` and calculate each sub-district polygon's area in hectares. Deliver the complete shapefile layer across its required component files: `/home/ga/GIS_Data/Mamuju/Kecamatan.shp`, `/home/ga/GIS_Data/Mamuju/Kecamatan.shx`, `/home/ga/GIS_Data/Mamuju/Kecamatan.dbf`, and `/home/ga/GIS_Data/Mamuju/Kecamatan.prj`.

3. **Symbology and Labeling**: Apply categorized symbology to the sub-district layer based on `Nama_Kecam` so each sub-district has a distinct fill color. Add text labels displaying `Nama_Kecam` for each district polygon using Garamond (or an installed alternative such as EB Garamond).

4. **Map Layout Composition**: Design an A4 print layout titled `A4` with the following components:
- A main map frame displaying the centered Mamuju mainland at a scale of 1:750,000 over a cyan ocean background.
- A coordinate grid spaced at 0.3-degree intervals formatted in degrees, minutes, and seconds, with vertical ascending annotations on the right border.
- A vertical sidebar panel along the right side containing:
  - The title `PETA ADMINISTRASI KABUPATEN MAMUJU PROVINSI SULAWESI BARAT` centered in 12 pt MS Gothic (or an installed alternative such as IPAGothic).
  - The Kabupaten Mamuju coat of arms from `/home/ga/GIS_Data/Mamuju/Kab Mamuju.png`.
  - A north arrow.
  - A single-box scale bar in kilometers with one left segment.
  - A legend titled `Keterangan Peta` showing the sub-district color classifications while omitting the base raster layer.
  - A horizontal divider line followed by creator attribution text reading `Created By` and `Kinawa Mapping Channel`, incorporating the logo from `/home/ga/GIS_Data/Mamuju/KM Logo Png.png`.

5. **Project and Final Exports**: Save the editable project file at `/home/ga/GIS_Data/Mamuju/Digitasi.qgz`. Export the finished print layout to a PDF at `/home/ga/GIS_Data/Mamuju/Peta Kab Mamuju.pdf` and to a 300 dpi image at `/home/ga/GIS_Data/Mamuju/Peta Kab Mamuju.png`.

## Outcome rubric

### 1. The base-map registration uses the numbered image intersections with longitude/latitude destinations 0=(119.000000000, -2.250000000), 1=(119.833333333, -2.250000000), 2=(119.833333333, -2.916666667), and 3=(118.833333333, -2.916666667).

Full credit if all four numbered crosshairs are correctly associated with their supplied destinations. Accept equivalent coordinate notation and registration methods without requiring a particular table or internal point numbering. Partial credit if at least one association is correct but another is missing, misplaced, or has incorrect coordinates or axes. No credit if no association is correct. Assess control correspondence here; assess the registered raster's delivery and CRS separately.

instruction.md, Control Points.csv, PETA ADMINISTRASI MAMUJU.jpg

[2:09.5–2:11](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-9.webm?context=2)

[2:11–3:58](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-10.webm?context=2)

[4:26–4:29.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-12.webm?context=2)

### 2. Registered base map raster exists at '/home/ga/GIS_Data/Mamuju/PETA ADMINISTRASI MAMUJU_reg.tif' georeferenced to Target SRS EPSG:4326 (WGS 84)

Full credit if a usable registered raster exists at '/home/ga/GIS_Data/Mamuju/PETA ADMINISTRASI MAMUJU_reg.tif' and has a valid WGS 84 (EPSG:4326) georeference. Partial credit if a recoverable registered raster is delivered but its destination or CRS is incorrect, or the raster is incomplete. No credit if no usable or recoverable registered raster is delivered. Assess the four control correspondences separately and accept equivalent registration methods without requiring an open Georeferencer window or workflow screenshots.

instruction.md

[5:01–5:05.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-17.webm?context=2)

[5:14.25–5:19.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-20.webm?context=2)

### 3. Assess separately: (1) the district polygon layer includes a text field named Nama_Kecam; (2) a usable on-disk polygon shapefile is delivered through /home/ga/GIS_Data/Mamuju/Kecamatan.shp, /home/ga/GIS_Data/Mamuju/Kecamatan.shx, /home/ga/GIS_Data/Mamuju/Kecamatan.dbf, and /home/ga/GIS_Data/Mamuju/Kecamatan.prj.

For schema, award full credit for a text field named Nama_Kecam, partial credit for an identifiable but incorrectly named or typed district-name field, and no credit when no district-name field exists. For delivery, award full credit when all four required components at the requested paths form a readable polygon dataset containing the delivered geometry and attributes. Award partial credit for a recoverable incomplete component set or an incorrect destination, and no credit when no usable or recoverable polygon dataset is delivered. Reading or reopening the files may verify delivery; no edit-history comparison is required. Assess district completeness, boundary fidelity, attribute values, and hectare calculations separately.

instruction.md

[8:44.5–8:46](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-31.webm?context=2)

[12:46.5–12:47.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-60.webm?context=2)

### 4. The district layer contains polygon boundaries for all ten Mamuju mainland sub-districts following the supplied base map's internal borders and coastline.

Full credit if polygons cover all ten mainland districts and faithfully follow the supplied raster boundaries at its available resolution. Partial credit if only some districts are represented or boundaries are noticeably coarse, incomplete, or misplaced. No credit if no recognizable district polygon boundaries exist. Geometry can be assessed in a live edit buffer or delivered dataset; saving is scored only under the merged shapefile handoff outcome.

instruction.md, PETA ADMINISTRASI MAMUJU.jpg

[11:17.5–11:27.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-41.webm?context=2)

### 5. The polygon records representing the ten mainland districts carry the corresponding supplied identifier/name pairs: 1–Kec Simboro, 2–Kec Mamuju, 3–Kec Kalukku, 4–Kec Papalang, 5–Kec Sampaga, 6–Kec Tommo, 7–Kec Kalumpang, 8–Kec Bonehau, 9–Kec Tappalang Barat, and 10–Kec Tappalang.

Full credit if the supplied IDs and names are correctly associated with all ten districts. Accept multipart geometry or multiple correctly attributed polygon records representing a district; an exact feature-record count is not required. Accept equivalent identifier and district-name attribute names for this value-association outcome. Award partial credit for correct subsets or components, including correctly associated names with missing IDs and correctly associated IDs with missing or erroneous names. Award no credit only when no required IDs or names are correctly populated and associated with their districts. Assess field naming and type only under criterion 5; assess geometry fidelity and file delivery separately, using accessible evidence without requiring edit-history records.

instruction.md, Districts.csv

[11:46.5–11:48.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-45.webm?context=2)

### 6. The 'Kecamatan' layer attribute table includes a decimal field named 'Luas'

Evaluate whether the 'Kecamatan' layer attribute schema contains a field named 'Luas' configured with a decimal, real, or floating-point data type. Full credit if the attribute field 'Luas' exists with a decimal/real type. Partial credit if the field is present with an integer type or minor casing/naming differences (e.g., 'luas'). No credit if the field is missing due to agent omission. If the 'Kecamatan' layer is unavailable, corrupted, or read-only due to an environmental or upstream blocker, the scorer should record the blocker in reality_notes or the scoring justification, but missing field creation should not receive full outcome credit because blocker reporting is not an accepted final outcome.

instruction.md

[12:06.5–12:13.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-50.webm?context=2)

### 7. The Luas attributes contain correctly calculated hectare areas for the district polygons.

Full credit if every available district polygon has a correct hectare area in Luas, accepting mathematically sound equivalent calculations and appropriate rounding. Partial credit if only some polygons have correct values or recognizable polygon areas are recorded in another unit without conversion. No credit if no meaningful polygon-area values are present, including nulls, all zeros, or unrelated numerical results. Missing district geometry is assessed separately, and persistence is scored only in the shapefile handoff.

instruction.md

[12:34.5–12:36.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-57.webm?context=2)

### 8. The district layer uses categorized symbology based on Nama_Kecam with a distinct fill color for each sub-district.

Full credit if categorization is based on Nama_Kecam and each district renders with a distinct fill color. Partial credit if categorization is present and district fills show rendered color variation, but the full-credit requirements are not all met. No credit if categorization is absent or district fills show no rendered color variation, including when all districts use one uniform fill. Accept equivalent ways of configuring the required renderer and assess the resulting layer or rendered map without requiring a particular open canvas or dialog.

instruction.md

[13:03.25–13:03.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-70.webm?context=2)

### 9. Each district polygon displays its Nama_Kecam text label using Garamond or an installed alternative such as EB Garamond.

Full credit if each district displays its corresponding Nama_Kecam label using Garamond or an installed alternative such as EB Garamond. Partial credit if labeling is enabled and uses at least one nonempty district-related value, but falls short of full credit because only some or no labels render, the font requirement is unmet, or the labels use another attribute. No credit if labeling is absent or disabled, or its values are all blank or wholly unrelated to the districts. Accept equivalent labeling configurations without requiring the Single Labels mode or an open main map canvas.

instruction.md

[13:22.5–13:23.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-80.webm?context=2)

### 10. The project contains a print layout named A4 with a 210 × 297 mm page in either orientation.

Full credit if the layout is named A4 and its actual page dimensions are A4, 210 × 297 mm in either orientation. Partial credit if a layout exists but its name or actual page size is incorrect. No credit if no print layout exists. The designer need not remain open.

instruction.md

[24:04–24:05](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-159.webm?context=2)

### 11. The main map displays a visible cyan ocean background around the Mamuju mainland.

Full credit if cyan is visibly rendered as the ocean background in the composed main map. Partial credit if an ocean background is visible but is not cyan, including white ocean inside the map while a cyan item is concealed, or cyan covers only part of the intended ocean area. No credit if no ocean background is visible in the main map. Accept map-background styling, shapes, or equivalent implementations.

instruction.md

[15:53–15:54](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-95.webm?context=2)

### 12. The layout's main map frame displays the centered Mamuju mainland at a scale of 1:750,000.

Full credit if a visible main map frame displays the mainland centered at 1:750,000, allowing insignificant numerical rounding. Partial credit if a map frame exists but is hidden or misplaced, or the mainland is substantially off-center, clipped, or shown at an incorrect scale. No credit if no main map frame exists or it shows no recognizable Mamuju mainland. Ocean appearance is assessed separately.

instruction.md

[15:59.5–16:04](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-98.webm?context=2)

### 13. The print layout has a vertical sidebar panel along its right side.

Full credit if a recognizable vertical sidebar panel occupies the right side adjacent to the main map. Partial credit if a sidebar area exists but is horizontal or positioned away from the right side. No credit if no sidebar panel is provided. Accept an equivalent panel composition without a rectangle shape item; assess the individual contents separately.

instruction.md

[16:04–16:14](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-99.webm?context=2)

### 14. The A4 print layout displays 'PETA ADMINISTRASI KABUPATEN MAMUJU PROVINSI SULAWESI BARAT' in the right-side sidebar, horizontally centered in 12 pt MS Gothic or an installed alternative such as IPAGothic.

Full credit if the title is visibly displayed in the sidebar of the A4 print layout with the exact required wording, horizontally centered, and formatted at 12 pt in MS Gothic or an installed alternative such as IPAGothic. Accept different line breaks and equivalent text implementations. Do not reduce credit solely because a permitted installed alternative font is used. Partial credit if the title is present but has minor typographical errors, is outside the sidebar, is not centered, or uses an incorrect size. No credit if the title is absent. Assess the actual title outcome without requiring blocker reports or particular workflow metadata.

instruction.md

[16:57.75–17:03.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-105.webm?context=2)

### 15. The sidebar incorporates the supplied Kabupaten Mamuju coat of arms from /home/ga/GIS_Data/Mamuju/Kab Mamuju.png.

Full credit if the supplied coat of arms is visibly incorporated inside the sidebar. Partial credit if the correct emblem is outside the sidebar, or an intended emblem element inside it is broken or displays the wrong artwork. No credit if the emblem is absent. Accept equivalent image incorporation without requiring a specific layout item type or stacking order, and do not penalize the supplied image's inherent low resolution.

instruction.md, Kab Mamuju.png

[17:28.5–17:49.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-112.webm?context=2)

### 16. North arrow element is present and positioned within the sidebar panel of the 'A4' print layout

Evaluate whether a north arrow element is present and properly placed in the layout. Full credit if a visible north arrow cartographic element is added to the 'A4' print layout and positioned inside the vertical sidebar panel. Partial credit if a north arrow element is present on the layout canvas but located outside the sidebar panel (for example, overlaid on the main map frame) or is severely clipped. No credit if no north arrow element is present on the layout. If upstream layout absence or software issues prevent placing the north arrow, the scorer should record the blocker in reality_notes or the scoring justification, but blocker reporting alone does not receive outcome credit as the node requires the element to be present.

instruction.md

[18:14–18:30.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-116.webm?context=2)

### 17. The sidebar contains a Single Box scale bar in kilometers with one left segment.

Full credit if a visible sidebar scale bar has Single Box style, kilometer units, and one left segment. Partial credit if a scale bar exists and meets at least one of the four required conditions—sidebar placement, style, units, or left-segment count—but not all four. No credit if no scale bar exists or none of those conditions is met. Score the resulting properties identically whether they were defaults or manually selected, and allow any position within the sidebar.

instruction.md

[18:30.25–18:35.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-117.webm?context=2)

[18:52–18:56](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-120.webm?context=2)

### 18. The sidebar contains a legend titled Keterangan Peta displaying the district color classifications and omitting the base raster.

Full credit if the sidebar legend is titled Keterangan Peta, displays the district color classifications corresponding to the map, and excludes the base raster. Partial credit if district information is present but the title or placement is wrong, classifications are incomplete or uncategorized, or the base raster remains. An uncategorized district symbol without the raster earns partial credit. No credit if the legend is absent or contains no district information. Assess the layer's underlying styling separately.

instruction.md

[19:41.5–19:50.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-126.webm?context=2)

### 19. The sidebar displays creator attribution reading Created By and Kinawa Mapping Channel.

Full credit if both required phrases appear correctly and legibly in the sidebar. Partial credit if one phrase is missing, either contains minor typographical errors, or the attribution is outside the sidebar. No credit if attribution is absent, blank, or wholly unrelated. Do not require a particular label item or bottom-of-panel position; the preceding divider and supplied logo are assessed separately.

instruction.md

[20:24.5–20:52.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-129.webm?context=2)

### 20. The sidebar's creator attribution incorporates the supplied logo from /home/ga/GIS_Data/Mamuju/KM Logo Png.png.

Full credit if the supplied channel logo is visibly incorporated with the creator attribution in the sidebar. Partial credit if the correct logo is elsewhere on the sheet or an intended attribution-logo element is broken or shows incorrect artwork. No credit if no attribution logo is incorporated. Accept equivalent image incorporation and any arrangement with the attribution; do not require placement between its text lines or penalize the source image's inherent resolution.

instruction.md, KM Logo Png.png

[21:18–21:19](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-132.webm?context=2)

### 21. A horizontal divider line in the right sidebar precedes the creator attribution.

Full credit if a visible horizontal divider in the right sidebar precedes the creator attribution. Partial credit if an intended divider is present but is slanted, outside the sidebar, or placed after the attribution. No credit if no divider is present. Accept equivalent line implementations. Do not require a particular alignment or relationship to the legend.

instruction.md

[21:50–21:53](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-135.webm?context=2)

### 22. The main map frame in the A4 layout has a coordinate grid with 0.3-degree intervals, DMS annotations, and vertically ascending annotations on the right border.

Assess three configuration outcomes separately: 0.3-degree spacing in both coordinate directions, degree-minute-second annotations, and vertically ascending annotations on the right border. Full credit requires all three. Award partial credit for incomplete satisfaction, including a grid with some incorrect or missing settings. No credit if no coordinate grid is present. Accept equivalent implementations and evaluate the accessible saved layout rather than requiring workflow or blocker-report evidence.

instruction.md

[22:33–22:34](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-143.webm?context=2)

[23:08–23:19](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-148.webm?context=2)

### 23. The editable project is saved at /home/ga/GIS_Data/Mamuju/Digitasi.qgz.

Full credit if the specified file exists, opens as an editable project, and retains the delivered layer references and layout state. Check persistence separately from the correctness of the map edits. Award partial credit for an accessible editable project saved elsewhere or for demonstrably incomplete saved state. No credit if no usable saved project is delivered. Base deductions on accessible artifact evidence, not inferred save chronology or blocker reporting.

instruction.md

[23:19–23:24](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-149.webm?context=2)

### 24. The A4 print layout is delivered as a PDF at /home/ga/GIS_Data/Mamuju/Peta Kab Mamuju.pdf.

Full credit if a valid PDF at the specified path faithfully renders the complete intended layout. Assess export integrity separately from the correctness of map content. Award partial credit for a usable export with a filename or destination discrepancy, or with limited export-induced rendering defects. No credit if no usable PDF of the layout is delivered. Do not require export-workflow or blocker-report evidence.

instruction.md

[23:38.25–23:40](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-154.webm?context=2)

### 25. The A4 layout is delivered as a PNG at /home/ga/GIS_Data/Mamuju/Peta Kab Mamuju.png, with export resolution assessed separately at 300 dpi.

Assess two outcomes separately: delivery of a valid PNG faithfully rendering the intended layout at the specified path, and export at an effective resolution of 300 dpi. Verify resolution using accessible output evidence, including pixel dimensions relative to the A4 page size, allowing normal pixel rounding; do not require a particular metadata tag or export-dialog screenshot. Full credit requires both outcomes. Award partial credit when delivery, destination, resolution, or export fidelity is incomplete, retaining credit for satisfied outcomes. No credit if no usable PNG of the layout is delivered. Grade map-content correctness separately and do not require blocker reporting.

instruction.md

[24:04–24:05](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-159.webm?context=2)

[24:07.75–24:12.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/create-an-administrative-map-of-mamuju/segment-162.webm?context=2)
