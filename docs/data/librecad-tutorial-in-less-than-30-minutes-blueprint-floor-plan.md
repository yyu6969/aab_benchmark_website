# Draft and Publish a Blueprint Floor Plan

## Task instruction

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

## Outcome rubric

### 1. The new floor-plan study drawing uses feet as its main drawing unit.

Full credit if the study's effective main drawing unit is Foot, including a correct default or inherited setting, regardless of which document is active. Partial credit if accessible document-specific settings show Foot selected but not yet applied. Otherwise, no credit for an incorrect effective unit. Do not distinguish identical document states using unavailable preference-edit history. Changes only to application defaults or video.dxf do not satisfy this outcome unless the study itself effectively uses feet.

instruction.md

[1:21–1:22.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-15.webm?context=2)

[1:39.5–1:40.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-27.webm?context=2)

### 2. The new floor-plan study's dimension unit scale factor is 1.

Full credit if the study's dimension unit scale factor, represented by Length Factor or an equivalent unit multiplier, is 1. Partial credit if 1 is entered but remains unapplied. No credit if the applied unit scale factor is incorrect or unconfigured. General Scale and text height are not scored here.

instruction.md

[1:39.5–1:40.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-27.webm?context=2)

### 3. The new floor-plan study's dimension text height is configured to 2.

Full credit if the study's effective dimension text height is 2. Partial credit for observable incomplete satisfaction, such as a document-specific settings dialog showing an unapplied height of 2, or only some study dimensions configured with the requested height. No credit if no observable satisfaction of the height-2 requirement is present. Do not distinguish identical document states based on unavailable adjustment history. Earlier exploratory values do not reduce credit once the requested configuration is complete.

instruction.md

[2:00.25–2:01.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-36.webm?context=2)

### 4. The new floor-plan study contains a layer named 'dimetion' with its pen color configured to Blue.

Full credit if the layer is named dimetion and its pen color is Blue, including standard CAD blue or color index 5. Partial credit if the intended annotation layer has a naming variation, an incorrect color, or an unapplied blue selection. No credit if no identifiable annotation layer exists. Annotation placement, text height, and unit scale are scored separately.

instruction.md

[3:48.75–3:49.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-54.webm?context=2)

### 5. Outer boundary rectangle linework spanning from corner coordinates (0, 0) to (28.45, 31.89) is present on layer '0'

Full credit if a closed editable rectangle, polyline, or equivalent connected wall segments span the specified opposite corners on layer 0. Partial credit if the boundary has minor coordinate deviations, a missing perimeter segment, or an incorrect layer. No credit if the exterior boundary is absent or fundamentally incorrect.

instruction.md

[4:26.25–4:28](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-63.webm?context=2)

### 6. Concentric interior wall rectangle spanning from (0.541667, 0.541667) to (27.908333, 31.348333) is drafted on layer '0'

Full credit if a closed editable rectangle, polyline, or equivalent connected wall segments form the specified inner perimeter on layer 0. Partial credit if the perimeter has minor coordinate deviations, incomplete edges, or an incorrect layer. No credit if the inner perimeter is absent or fundamentally misplaced.

instruction.md

[5:21.75–5:23](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-68.webm?context=2)

### 7. The new floor-plan study contains a vertical partition wall on layer '0' offset 11.25 ft horizontally from the lower-left inner wall corner and 0.375 ft thick.

Full credit if the partition has the specified offset and thickness on layer 0 and spans the interior vertically, whether represented by lines or an equivalent editable outline. Partial credit if it has a minor offset or thickness error, the wrong layer, or insufficient interior extent. No credit if absent, arbitrarily positioned, or fundamentally missized. Clean bottom termination is scored only under outcome_13f414d9d071afc7480b; an untrimmed intermediate rectangle is not required here.

instruction.md

[6:45–6:55](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-74.webm?context=2)

### 8. Both vertical edges of the new floor-plan study's vertical partition terminate cleanly against the bottom interior wall.

Evaluate the resulting geometry in the study drawing, accepting equivalent editable wall edges and ordinary CAD numerical precision. Award full credit when both edges meet the bottom interior wall without meaningful gaps or protrusions. Award partial credit when only one edge meets cleanly, or when the edges approach the correct boundary but retain limited gaps or overshoots. Award no credit when the required wall edges are absent or their bottom termination is fundamentally incorrect. Do not require an active workspace, a particular editing command or evidence of an attempted operation.

instruction.md

[7:50–7:55](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-84.webm?context=2)

### 9. The new floor-plan study contains a horizontal partition on layer '0' offset 11.49 ft vertically from the inner partition corner, 12 ft long and 0.375 ft thick.

Full credit if the horizontal partition has all specified dimensions and position on layer 0, using any equivalent editable geometry. Partial credit if the offset is correct but dimensions are inaccurate, the dimensions are correct but the offset is inaccurate, or the partition is on another layer. No credit if it is absent, incorrectly oriented, or fundamentally incorrect.

instruction.md

[9:14.5–9:23.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-90.webm?context=2)

### 10. An aligned linear dimension measuring the top exterior wall, approximately 28.5 ft, is present on the dimetion layer in the new floor-plan study.

Award full credit for an aligned linear dimension of the top exterior wall on dimetion. Accept the accurate 28.45 ft measurement implied by the specified exterior rectangle, reasonable rounding such as 28.5 ft, ordinary CAD numerical precision, and equivalent CAD dimension representations aligned with the wall. Allow a legible dimension-line offset from the wall; do not require an exact display string or unassigned placement coordinate. Award partial credit for an incorrect layer, a meaningful but limited alignment or endpoint error, or incomplete dimension geometry. Award no credit when no recognizable top exterior wall dimension is present. Assess the available drawing outcome without requiring runtime history or blocker-report fields.

instruction.md

[11:54–12:08.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-105.webm?context=2)

### 11. The new floor-plan study contains an aligned linear dimension measuring the right exterior wall on layer 'dimetion', approximately 31.87 ft, including the prescribed rectangle's exact 31.89 ft height.

Full credit if a CAD dimension measures between the right exterior wall's endpoints, is aligned with that wall, and is assigned to dimetion. Accept 31.89 ft for the prescribed rectangle, approximately 31.87 ft with reasonable drafting precision, equivalent dimension representations, numeric formatting, and readable annotation offsets. Partial credit for an approximately correct right-wall dimension on another layer, or for an actual endpoint, measurement, or placement error that leaves the intended dimension identifiable. Do not reduce credit merely because the correct prescribed geometry measures 31.89 ft. No credit if no dimension measuring the right exterior wall is present. Judge the available drawing outcome; application failures or missing execution records do not independently determine credit.

instruction.md

[11:54–12:08.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-105.webm?context=2)

### 12. The new floor-plan study contains the 'Bathroom-sink-E' fixture on layer 'Contour'.

Full credit if the study layout contains the recognizable complete Bathroom-sink-E library profile assigned to Contour, whether represented as a block or equivalent constituent geometry. Partial credit if it is on another layer, remains only outside the layout, or is an incomplete or alternative bathroom-sink profile. No credit if no bathroom-sink fixture is present. Do not require scale 1.0, rotation 0.0, an exact entity count, a staging operation, or Contour to remain active.

instruction.md

[12:46.25–12:46.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-126.webm?context=2)

### 13. The 'Bathroom-toilet-E' fixture is positioned within the new floor-plan study's upper bathroom enclosure on layer 'Contour'.

Full credit if the recognizable complete Bathroom-toilet-E library profile is within the upper bathroom enclosure with effective layer assignment to Contour. Accept suitable scales, rotations, and equivalent block or primitive representations without requiring exact coordinates, wall alignment, or entity counts. Partial credit if the requested profile is on another layer, overlaps enclosure walls, is in another room, or remains only in staging; also award partial credit for an identifiable incomplete or alternative toilet profile. No credit if no identifiable toilet fixture is present in the study. Retained staging copies do not independently reduce credit.

instruction.md

[12:52.5–13:02.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-133.webm?context=2)

### 14. The new floor-plan study layout contains the 'Kitchen-fridge-V' refrigerator on layer 'Contour'.

Full credit if the recognizable Kitchen-fridge-V profile populates the study layout on Contour, using any suitable scale, orientation, or equivalent editable representation. Partial credit if on another layer, left only in staging, or replaced by another refrigerator profile. No credit if absent. No particular room coordinates, position below the toilet, or viewport zoom is required.

instruction.md

[13:08–13:08.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-137.webm?context=2)

### 15. A square furniture component in the new floor-plan study has uniform scale factor 2 relative to its chosen source component and is assigned to layer 'Contour'.

Full credit if square furniture geometry is uniformly doubled relative to its library source and effectively assigned to Contour, whether inserted at scale 2, scaled in place, or represented by equivalent editable constituent geometry. Partial credit for nonuniform resizing, an incorrect factor, or correct doubled geometry on another layer. No credit if the component is absent or remains at its source size. Do not require a particular furniture filename, execution history, or removal of an unscaled source copy; room placement and diagonal detail are scored separately.

instruction.md

[14:13.25–14:13.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-156.webm?context=2)

[14:25.5–15:06.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-159.webm?context=2)

### 16. The square furniture component is positioned within the upper-left room of the new floor-plan study.

Full credit if the furniture component is fully within the upper-left room. Partial credit if it is in another room or partly intersects the room's walls. No credit if missing from the plan or left solely in staging. Evaluate size and outline-layer membership only under outcome_93aa1d5769b8ee73ca7d; an upstream size or layer error does not reduce placement credit again. Any placement method and retained staging copies are acceptable.

instruction.md

[15:19.5–15:21.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-167.webm?context=2)

### 17. The square furniture component in the new floor-plan study contains two corner-to-corner crossing diagonal lines on layer 'Contour'.

Full credit if two lines on Contour join opposite corners of the furniture square and form an X. Partial credit if only one diagonal is present, endpoints miss the corners, or diagonal linework is on another layer. No credit if neither diagonal exists or the lines are unrelated to the component. Do not deduct again for the component's room location or size, which are separately scored.

instruction.md

[15:41–15:41.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-175.webm?context=2)

### 18. A complete kitchen-sink fixture is positioned within the lower kitchen area of the new floor-plan study on layer 'Contour'.

Full credit if a complete kitchen-sink library profile is inside the lower kitchen area on Contour, allowing equivalent block or constituent geometry and suitable orientation. Partial credit if it is on another layer, slightly overlaps the enclosure walls, or is incomplete but recognizable. No credit if missing from the kitchen, left solely in staging, or corrupted beyond recognition. Do not require an exact primitive count or removal of staging copies.

instruction.md

[17:00.5–17:05](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-203.webm?context=2)

### 19. The new floor-plan study contains the d4 door profile on layer 'Contour', seated at the bathroom entrance with the requested vertically mirrored swing oriented correctly.

Full credit if a recognizable complete d4 profile, represented by a block or equivalent constituent geometry, is on Contour and aligned with the bathroom entrance, with the requested vertically mirrored swing oriented correctly for that opening. Do not impose reflection across a specifically vertical line: the instruction does not define the reflection axis. Partial credit if an identifiable bathroom-entry door is present but its alignment, swing, layer, or profile is incomplete or incorrect. No credit if the bathroom-entry door is absent or the linework is unrelated to that opening. Accept any method producing the required final state; staging and deletion of extra staging copies are not required.

instruction.md

[18:50.25–18:50.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-225.webm?context=2)

[20:11.5–20:37.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-233.webm?context=2)

### 20. The new floor-plan study contains an entrance threshold rectangle on layer '0' spanning the opening between approximately (12.17, 23.55) and (12.48, 23.14).

Full credit if a closed rectangle or equivalent four-sided linework spans the specified approximate opening on layer 0. Partial credit if it is slightly misaligned, incomplete, entirely on another layer, or only partly assigned to layer 0. No credit if absent or unrelated to the entrance opening. No specific tool, exact intermediate coordinates, or five-entity representation is required.

instruction.md

[20:38.25–20:47.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-235.webm?context=2)

[21:31.25–21:31.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-241.webm?context=2)

### 21. All layers containing dimension annotations or fixture graphics in '/home/host/Desktop/video.dxf' are enabled for printing.

Full credit if every populated dimension and fixture layer has printing or plotting enabled. In the supplied organization this includes Dimention, which contains both categories. Partial credit if only some relevant layers are enabled or an incorrect layer is configured while a relevant layer remains disabled. No credit if none of the relevant disabled layers is enabled. Accept equivalent layer organization and verification routes; an open print preview is not required.

instruction.md

[24:38.5–24:38.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-262.webm?context=2)

### 22. A valid preliminary PDF is exported to '/home/host/printme.pdf' at the requested preliminary stage, before final layer 0 styling.

Full credit if the specified path contains a non-empty, readable PDF faithfully representing the actual preliminary presentation drawing. Assess the requested pre-styling stage only from evidence accessible to the verifier; identical preliminary and final PDFs alone do not establish a sequencing failure. Allow partial credit for a PDF delivered elsewhere, an unreadable or truncated export, or an export demonstrably stale relative to the preliminary drawing state. No credit if no preliminary PDF is produced. Score framing, angular-dimension construction, plotting configuration, and wall styling under their separate outcomes; deduct here only for delivery or export-fidelity failures.

instruction.md

[24:54–24:56.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-269.webm?context=2)

[25:03.25–25:05](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-274.webm?context=2)

### 23. Layer '0' in 'video.dxf' has a line width of 0.20 mm and Black/White color (ACI 7).

Assess the achieved layer configuration in the accessible CAD workspace or drawing data. Full credit requires both 0.20 mm line width and Black/White color. Allow partial credit when only one requested attribute is correct, including correctly retaining the supplied Black/White color. No credit if neither requested attribute is correct. Do not require a particular editing method or evidence of attribute-edit history. Document any observed environment blocker without substituting effort or blocker reporting for the achieved configuration. Assess saving and PDF export separately.

instruction.md, video.dxf

[25:51.75–25:56.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-294.webm?context=2)

### 24. A valid final presentation PDF is exported to '/home/host/print.pdf' and reflects the actual final drawing state.

Full credit if the specified path contains a non-empty, readable PDF faithfully representing the actual final presentation drawing. Allow partial credit for delivery elsewhere, a corrupted or truncated export, or an export demonstrably missing updates present in the final drawing. No credit if no final PDF is produced. Assess synchronization using accessible drawing and PDF evidence. Score relocation, angular-dimension construction, plotting configuration, and layer 0 styling separately; deduct here for export loss or staleness rather than for the same underlying construction or configuration error.

instruction.md

[26:09.5–26:09.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-300.webm?context=2)

[26:20.25–26:20.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-306.webm?context=2)

### 25. The entire starting floor plan assembly in 'video.dxf' is moved into the supplied upper bordered presentation sheet frame.

Full credit if the complete assembly, including walls, toilet, doors and dimension annotations, is within the existing inner sheet frame and removed from its starting location. Accept any placement within that frame and equivalent layer organization. Partial credit for meaningful but incomplete relocation, including border clipping, omitted constituents, or starting-assembly geometry left behind through copying or moving only part of the assembly. No credit if no meaningful relocation occurs or the assembly is deleted. Do not require unassigned alignment, title-block clearance, general cleanup of unrelated entities, or removal of duplicate primitives inherited from the source.

instruction.md

[27:03–27:35.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-320.webm?context=2)

### 26. A readable 90° angular dimension annotation identifies the angle between the vertical interior partition and the bottom boundary wall in video.dxf.

Full credit if the annotation correctly communicates 90° between the requested wall elements. Accept equivalent angular notation and equivalent editable CAD constructions; do not require a particular entity encoding or unspecified formatting. Partial credit if an angular dimension identifies the correct walls but communicates an incorrect angle, or communicates 90° while referencing incorrect geometry. No credit if no angular dimension annotation is present. Assess the observable annotation outcome; blocker reporting is not a substitute for completion or an additional scoring requirement.

instruction.md

[27:45.5–27:46](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/librecad-tutorial-in-less-than-30-minutes-blueprint-floor-plan/segment-326.webm?context=2)

### 27. The complete new floor-plan study is saved as an editable DXF at '/home/host/Desktop/blueprint.dxf'.

Full credit if a valid editable DXF at the exact path preserves the completed study document and its changes. Partial credit if the study is saved under another filename or destination, or the target file omits changes present in the completed study. No credit if no usable study DXF is saved. Assess persistence and destination here; geometric and configuration correctness remain scored under their own outcomes.

instruction.md

### 28. The completed presentation drawing updates are saved in place as an editable DXF at '/home/host/Desktop/video.dxf'.

Full credit if the exact original path contains a valid editable DXF preserving the completed presentation changes. Partial credit if updates are saved only to another path or the target file remains stale relative to completed workspace changes. No credit if no usable updated presentation DXF is saved. Assess persistence and destination here; the correctness of framing, annotations, printability, and styling is scored under their existing outcomes.

instruction.md
