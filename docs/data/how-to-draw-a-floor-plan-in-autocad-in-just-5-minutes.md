# Draw a Four-Room Floor Plan in LibreCAD

## Task instruction

You are an architectural drafter preparing a four-room residential floor plan in `/home/ga/Documents/LibreCAD/four_room_floor_plan/Drawing1.dxf`.

Construct an exterior double-wall boundary with an outer dimension of 15 units and an inward wall thickness of 0.30 units, ensuring clean corner intersections. Partition the interior layout as follows:
- Divide the interior space down the center with a vertical divider through the midpoint of the inner frame to create two equal left and right sections.
- Place a horizontal partition across the lower section of the left side to separate the upper bedroom and lower bathroom, with a wall thickness of 0.30 units offset downward.
- Separate the upper living room from the lower kitchen with a horizontal partition 0.30 units thick, offset downward.
- Leave passage openings between W.C and QUARTO, between QUARTO and SALA, and between SALA and COZINHA so that all four rooms are reachable from one another. Include a vertical wall segment at the SALA–COZINHA passage.

Label each of the four compartments with uppercase text sized to a height of 0.5 units placed inside its respective space:
- Upper-Left: `QUARTO`
- Upper-Right: `SALA`
- Lower-Left: `W.C`
- Lower-Right: `COZINHA`

Ensure the entire floor plan layout—including all exterior walls, partitions, and text labels—is centered and fully visible within the workspace view, and save the completed layout in `/home/ga/Documents/LibreCAD/four_room_floor_plan/Drawing1.dxf`.

## Outcome rubric

### 1. The floor plan contains a closed exterior boundary with at least one overall outer dimension of 15 units.

Full credit is awarded when a closed exterior boundary has an overall outer dimension of 15 units. Do not require a rectangular or square outline or prescribe a second dimension. Partial credit is awarded when recognizable exterior-boundary geometry is present but the dimension is incorrect or the boundary is incomplete or unclosed. No credit is awarded when no meaningful exterior-boundary geometry is present. Assess inward wall thickness and corner cleanup separately.

instruction.md

[0:43.25–0:44.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-4.webm?context=2)

### 2. The exterior double-wall boundary has an inner perimeter offset inward by 0.30 units from the outer boundary.

Full credit is awarded when the inner perimeter establishes an inward wall thickness of 0.30 units around the exterior boundary. Accept equivalent joined or separate CAD geometry without requiring a rectangular outline, four sides, particular entity types or a particular construction method. Assess corner trimming separately. Partial credit is awarded for incomplete perimeter coverage, an incorrect offset distance or an outward offset. No credit is awarded when no inner-perimeter geometry establishes a double wall. Score observable geometry; blocker reporting neither substitutes for the outcome nor changes credit earned by completed portions.

instruction.md

[1:08.5–1:25.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-12.webm?context=2)

### 3. The floor plan contains a vertical divider through the midpoint of the inner frame, creating equal left and right sections.

Full credit is awarded when a vertical divider extends across the interior between the top and bottom inner boundaries at the inner frame's midpoint and creates equal left and right sections. Accept equivalent CAD geometry without prescribing an entity type or construction method. Partial credit is awarded for a recognizable vertical division that is off-center, produces unequal sections or has endpoint gaps or overshoots. No credit is awarded when no meaningful vertical division is present, including when only a horizontal divider exists. Score observable geometry; blocker reporting alone does not satisfy the outcome, and unavailable execution history must not affect credit. Assess this partition by its overall alignment and extent. The intended passage can interrupt the wall. Score whether the passage is clear under the room-connectivity criterion.

instruction.md

[1:28.25–1:34.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-15.webm?context=2)

### 4. The floor plan contains a horizontal partition across the lower-left interior, separating the upper bedroom from the lower bathroom.

Full credit is awarded when a horizontal partition spans the lower-left interior overall between the left inner boundary and the central divider and establishes the upper-bedroom/lower-bathroom separation. Accept equivalent CAD geometry and openings that preserve the recognizable room separation. Do not impose an exact vertical coordinate within the lower section. Partial credit is awarded for a recognizable partition with orientation defects, unintended connection gaps, overshoots, incomplete extent or missing or misaligned reference geometry. No credit is awarded when no meaningful lower-left partition exists or the partition is entirely elsewhere. Assess the 0.30-unit downward wall thickness separately. Score observable geometry without requiring runtime-blocker evidence or reporting. Assess this partition by its overall alignment and extent. The intended passage can interrupt the wall. Score whether the passage is clear under the room-connectivity criterion.

instruction.md

[1:44.25–1:45.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-19.webm?context=2)

### 5. A horizontal partition across the right interior separates the upper living room from the lower kitchen.

Full credit is awarded when horizontal partition geometry spans the right interior overall between the central divider and the right inner boundary and establishes the upper-living-room/lower-kitchen separation. Allow the passage opening and equivalent segmented CAD geometry; do not require an uninterrupted line, exact partition elevation or exact opening width. Partial credit is awarded for a recognizable partition with unintended gaps, overshoots, incomplete extent or deviations from horizontal. No credit is awarded when no meaningful right-side horizontal partition exists or the geometry is entirely elsewhere. Do not treat the passage opening as missing partition geometry. Assess the 0.30-unit downward thickness and vertical passage-wall segment as separate outcomes. Score observable geometry without requiring runtime-blocker evidence or reporting. Assess this partition by its overall alignment and extent. The intended passage can interrupt the wall. Score whether the passage is clear under the room-connectivity criterion.

instruction.md

[1:45.75–1:54.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-21.webm?context=2)

### 6. Floor plan drawing contains a downward offset line 0.30 units below the left horizontal dividing line

Evaluate whether the floor plan drawing contains a parallel offset line located 0.30 units downward from the left horizontal dividing line to establish partition wall thickness. Full credit if the downward parallel line is present at a distance of 0.30 units in the left interior section. Partial credit if an offset line is present but has an incorrect distance, is offset upward instead of downward, or is misaligned. No credit if no offset line is present for the left horizontal partition. If an environment blocker (such as a CAD application crash or file permission error) or an upstream missing dividing line prevents creating the offset geometry, record the blocker in reality_notes or the scoring justification, but do not grant full outcome credit for effort alone since the final geometry was not established.

instruction.md

[2:01–2:11](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-24.webm?context=2)

### 7. Floor plan drawing contains a downward offset line 0.30 units below the right horizontal dividing line

Evaluate whether the floor plan drawing contains a parallel offset line located 0.30 units downward from the right horizontal dividing line to establish partition wall thickness. Full credit if the downward parallel line is present at a distance of 0.30 units in the right interior section. Partial credit if an offset line is present but has an incorrect distance, is offset upward instead of downward, or is misaligned. No credit if no offset line is present for the right horizontal partition. If an environment blocker (such as a CAD application crash or file permission error) or an upstream missing dividing line prevents creating the offset geometry, record the blocker in reality_notes or the scoring justification, but do not grant full outcome credit for effort alone since the final geometry was not established.

instruction.md

[2:01–2:11](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-24.webm?context=2)

### 8. Exterior double-wall boundary linework in Drawing1.dxf has clean, closed corner intersections without protruding extensions.

Evaluate the final exterior double-wall corner geometry. Award full credit when all corners of both wall boundaries meet cleanly without gaps, protruding extensions, or overlapping remnants that impair the intersections. Accept equivalent line, polyline, or other boundary geometry regardless of construction method; no trimming history is required. Award partial credit when some corners meet the requirement or the remaining defects are minor. Award no credit when the relevant boundary geometry is absent or the exterior corners show no meaningful satisfaction of the requirement. Base scoring on accessible final-state evidence, without attributing defects to the solver or requiring unavailable execution history. Record verification blockers separately; effort or blocker reporting alone does not establish the completed geometry.

instruction.md

[2:20–3:00.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-27.webm?context=2)

### 9. Floor plan drawing contains the uppercase label 'QUARTO' at text height 0.5 units inside the upper-left compartment.

Award full credit when the readable label is exactly 'QUARTO', uppercase, at text height 0.5 units, and wholly inside the upper-left compartment or its identifiable intended region if separately graded partitions are imperfect. Any position inside the compartment qualifies; individual label centering is not required. Accept equivalent label representations and creation methods when the requested content and size can be verified. Award partial credit for recognizable but incomplete satisfaction, including incorrect height, casing or spelling errors, wall overlap, or a correct label placed in the wrong compartment. Award no credit when the label is absent or there is no recognizable attempt at the assigned label. Evaluate accessible final-state evidence; record verification blockers separately without requiring unavailable execution history. Effort or blocker reporting alone does not establish the label.

instruction.md

[3:37.25–3:41.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-36.webm?context=2)

[3:50.5–3:53.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-42.webm?context=2)

### 10. Floor plan drawing contains the uppercase label 'SALA' at text height 0.5 units inside the upper-right compartment.

Award full credit when the readable label is exactly 'SALA', uppercase, at text height 0.5 units, and wholly inside the upper-right compartment or its identifiable intended region if separately graded partitions are imperfect. Any position inside the compartment qualifies. Accept equivalent label representations and creation methods when the requested content and size can be verified. Award partial credit for recognizable but incomplete satisfaction, including incorrect height, casing or spelling errors, wall overlap, or incorrect compartment placement. Award no credit when the label is absent or there is no recognizable attempt at the assigned label. Evaluate accessible final-state evidence without requiring a particular CAD entity type or unavailable execution history.

instruction.md

[3:37.25–3:41.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-36.webm?context=2)

[3:55.25–4:06](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-45.webm?context=2)

[4:09–4:12](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-47.webm?context=2)

### 11. Floor plan drawing contains uppercase text label 'COZINHA' with height 0.5 in the lower-right compartment

Evaluate whether the floor plan drawing contains the text label 'COZINHA' positioned inside the lower-right compartment. Full credit if the text entity 'COZINHA' is in uppercase, has a height of 0.5 units, and is placed inside the lower-right room boundary. Partial credit if the text is present but has an incorrect height, incorrect casing, or is placed slightly outside the room boundary. No credit if the 'COZINHA' label is absent.

instruction.md

[3:37.25–3:41.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-36.webm?context=2)

[3:55.25–4:06](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-45.webm?context=2)

[4:12–4:16](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-48.webm?context=2)

### 12. Floor plan drawing contains uppercase text label 'W.C' with height 0.5 in the lower-left compartment

Evaluate whether the floor plan drawing contains the text label 'W.C' positioned inside the lower-left compartment. Full credit if the text entity 'W.C' is in uppercase, has a height of 0.5 units, and is placed inside the lower-left room boundary. Partial credit if the text is present but has an incorrect height, minor variations like 'WC', incorrect casing, or is placed slightly outside the room boundary. No credit if the 'W.C' label is absent.

instruction.md

[3:37.25–3:41.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-36.webm?context=2)

[3:55.25–4:06](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-45.webm?context=2)

[4:16–4:19](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-49.webm?context=2)

### 13. The floor plan contains a vertical wall segment at the passage opening between SALA and COZINHA.

Full credit is awarded if a vertical wall segment is present at the passage opening between the upper-right living room and lower-right kitchen. The brief does not prescribe an exact opening coordinate, segment length, or pair of endpoints. Partial credit is awarded if the segment is recognizably at that opening but has minor attachment gaps, overshoots, or a slight deviation from vertical. No credit is awarded if the segment is absent, horizontal, or located away from the passage between those rooms. Record any environment blocker in the scoring justification; reporting a blocker does not substitute for the required geometry. Assess the vertical segment here and the clear route through all three openings under the room-connectivity criterion.

instruction.md

[4:41.5–4:42.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-55.webm?context=2)

### 14. The plan has a clear interior passage through each of the three shared partitions: W.C–QUARTO, QUARTO–SALA, and SALA–COZINHA.

Full credit requires a direct, unobstructed opening through the full wall thickness for each named pair, so the three passages form a continuous interior route. The rooms must remain distinguishable on opposite sides of each opening. Accept any opening position or width that provides the connection. A line still spanning the passage on either wall face closes that connection. Award partial credit when one or two of the three passages are present and no credit when none is present.

instruction.md

[5:48–5:50.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-60.webm?context=2)

### 15. Active workspace viewport displays the complete floor plan layout centered and fully visible without clipping

Evaluate whether the active CAD workspace viewport is adjusted so that the complete floor plan layout—including exterior double walls, interior partitions, and room labels (QUARTO, SALA, W.C, and COZINHA)—is centered horizontally and vertically and fully visible without clipping. Full credit is awarded if the layout is positioned centrally in the workspace viewport with balanced margins and all present elements are fully visible without boundary clipping. Partial credit is awarded if the layout is fully visible but noticeably offset or skewed toward one edge or quadrant of the viewport, or if the layout is centered but minor clipping occurs at the outer boundaries or text labels. No credit is awarded if the layout is positioned off-screen, substantially clipped, or remains unadjusted at the initial blank viewport state. If any structural geometry or labels were omitted or incomplete due to upstream drafting failures, evaluate view centering and visibility relative to the drafted elements actually present on the canvas, and record the missing upstream elements in reality_notes or the scoring justification rather than penalizing this node. If an uncontrollable environment blocker (such as an application crash, frozen window, or unresponsive interface) prevents adjusting the viewport, award no credit and record the blocker in reality_notes or the scoring justification, as blocker reporting is not an accepted substitute for the final viewport state.

instruction.md

[5:48–5:50.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/segment-60.webm?context=2)

### 16. The completed floor plan is saved as an editable DXF file at `/home/ga/Documents/LibreCAD/four_room_floor_plan/Drawing1.dxf`.

Full credit is awarded if an editable DXF at the exact required destination persistently contains the final drafted state. Partial credit is awarded if the final state is saved as an editable DXF under an incorrect filename or directory, or if the required file contains an earlier drafted state that omits subsequent changes. No credit is awarded if the work exists only in the active session, only the unchanged blank starter remains saved, or no readable editable DXF is produced. Assess geometry, labels, and workspace composition under their existing outcomes rather than deducting for those defects again here.

instruction.md
