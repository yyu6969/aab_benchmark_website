You are an architectural drafter preparing a residential floor-plan study and finalizing a presentation drawing package.

### 1. New Floor-Plan Study (`/home/host/Desktop/blueprint.dxf`)

In a fresh drawing workspace set to feet, construct a detailed floor plan organized across designated layers: primary walls and threshold linework on layer `0`, annotations on layer `dimetion` (configured with a blue pen, dimension text height of 2, and unit scale factor of 1), and interior components on layer `Contour`.

Draft the architectural framework using the following specifications:
- **Exterior Boundary:** An outer boundary rectangle from `(0, 0)` to `(28.45, 31.89)`.
- **Concentric Interior Wall:** An inner perimeter rectangle from `(0.541667, 0.541667)` to `(27.908333, 31.348333)`.
- **Vertical Partition:** A partition wall offset `11.25` ft from the lower-left inner wall corner with a thickness of `0.375` ft, trimmed so its edges terminate cleanly against the bottom interior wall.
- **Horizontal Partition:** A partition offset `11.49` ft vertically from the inner partition corner, spanning `12` ft in length with a thickness of `0.375` ft.
- **Boundary Dimensions:** On the `dimetion` layer, place aligned linear dimensions measuring the top exterior wall (approximately `28.5` ft) and the right exterior wall (approximately `31.87` ft).
- **Entrance Threshold:** On layer `0`, draw the entrance threshold rectangle across the opening between coordinates approximately `(12.17, 23.55)` and `(12.48, 23.14)`.

Populate the layout on layer `Contour` using the architectural symbols in `/home/host/LibreCAD_library/Blueprint`:
- Place the toilet fixture (`Bathroom-toilet-E`) within the upper bathroom enclosure and the sink fixture in the lower kitchen area.
- Insert the refrigerator (`Kitchen-fridge-V`) and bathroom sink (`Bathroom-sink-E`).
- Insert door symbol `d4`, mirror it vertically to orient the swing correctly, and seat it at the bathroom entrance opening.
- In the upper-left room, place a square furniture component scaled by a factor of 2, detailed with two corner-to-corner crossing diagonal lines.

Save the complete drawing to `/home/host/Desktop/blueprint.dxf`.

### 2. Sheet Framing, Linework Styling, and PDF Delivery (`/home/host/Desktop/video.dxf`)

Open the developed drawing at `/home/host/Desktop/video.dxf` (referencing `/home/host/Reference/video_reference.png` if needed for visual context of the initial layout). Complete the presentation sheet as follows:
- Move the entire floor plan assembly into the bordered title-block presentation sheet frame located above the starting plan location.
- Place a 90° angular dimension between the vertical interior partition and the bottom boundary wall.
- Verify that all dimension and fixture layers are set to print, and export a preliminary print deliverable to `/home/host/printme.pdf`.
- Update layer `0` wall linework to a line width of `0.20 mm` (black/white) and export the final styled sheet to `/home/host/print.pdf`.
- Save the updated drawing in place at `/home/host/Desktop/video.dxf`.
