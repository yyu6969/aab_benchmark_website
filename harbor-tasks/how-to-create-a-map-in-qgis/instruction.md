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
