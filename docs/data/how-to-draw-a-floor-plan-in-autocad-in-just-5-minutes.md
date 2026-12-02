# Draw a Four-Room Floor Plan in LibreCAD

## Task instruction

You are an architectural drafter preparing a four-room residential floor plan in `/home/ga/Documents/LibreCAD/four_room_floor_plan/Drawing1.dxf`.

Construct an exterior double-wall boundary with an outer dimension of 15 units and an inward wall thickness of 0.30 units, ensuring clean corner intersections. Partition the interior layout as follows:
- Divide the interior space down the center with a vertical divider through the midpoint of the inner frame to create two equal left and right sections.
- Place a horizontal partition across the lower section of the left side to separate the upper bedroom and lower bathroom, with a wall thickness of 0.30 units offset downward.
- Place a horizontal partition across the right section to separate the upper living room and lower kitchen, also with a wall thickness of 0.30 units offset downward, and establish a vertical wall segment at the passage opening connecting the two rooms.

Label each of the four compartments with uppercase text sized to a height of 0.5 units placed inside its respective space:
- Upper-Left: `QUARTO`
- Upper-Right: `SALA`
- Lower-Left: `W.C`
- Lower-Right: `COZINHA`

Ensure the entire floor plan layout—including all exterior walls, partitions, and text labels—is centered and fully visible within the workspace view, and save the completed layout in `/home/ga/Documents/LibreCAD/four_room_floor_plan/Drawing1.dxf`.

## Outcome rubric

### 1. Base outer rectangular boundary frame with outer dimensions of 15 units is present on the drawing canvas

Evaluate whether the base outer rectangular boundary frame is constructed on the drawing canvas in Drawing1.dxf with outer dimensions of 15 units. Full credit is awarded if a closed rectangular boundary frame with outer dimensions of 15 units is drawn on the canvas. Partial credit is awarded if a rectangular frame is present but dimensions deviate from 15 units, or if 15-unit boundary segments are drawn but remain unclosed or incomplete. No credit is awarded if no rectangular boundary geometry is present on the drawing canvas.

instruction.md

[0:40–0:44.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-40000-44250.webm?context=2)

### 2. Drawing canvas in Drawing1.dxf contains inner frame border lines offset inward by 0.30 units from the outer boundary rectangle

Evaluate whether the drawing canvas in LibreCAD (or Drawing1.dxf) contains the inner frame border lines offset inward by 0.30 units from the outer boundary rectangle to establish the exterior double-wall thickness. Full credit is awarded if inner frame border lines are present inside the outer boundary rectangle offset inward by 0.30 units on all four sides, whether as a joined rectangular perimeter or individual offset lines (corner trimming is not penalized at this node). Partial credit is awarded if the inner frame lines are drawn with an incorrect offset distance, offset outward rather than inward, or if only a subset of sides are offset inward. No credit is awarded if no inner frame border lines are created or if only the original outer rectangle is present. If uncontrollable environment blockers such as CAD interface freezing, tool unavailability, or application crashes prevent creating the inner frame, no outcome credit is awarded, but the scorer should record the blocker in reality_notes or the scoring justification; blocker reporting does not grant outcome credit because the node does not define blocker reporting as an accepted final outcome.

instruction.md

[1:08.5–1:25.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-68500-85500.webm?context=2)

### 3. Floor plan drawing contains a vertical divider positioned through the midpoint of the inner frame to create two equal left and right sections

Evaluate whether the floor plan drawing contains a vertical dividing line positioned at the midpoint of the inner frame, extending between the top and bottom inner boundaries to divide the interior space into two equal left and right sections. Full credit is awarded if the vertical divider is present at the midpoint of the inner frame and cleanly partitions the interior space into two equal halves. Partial credit is awarded if a vertical dividing line is drawn within the inner frame but is visibly off-center, creates unequal left and right sections, or has minor endpoint gaps or overshoots relative to the inner frame lines. No credit is awarded if no vertical dividing line is present, if the line is oriented horizontally, or if the interior space remains undivided. If an uncontrollable environment blocker occurs (such as the CAD application crashing, becoming unresponsive, or the drawing file being inaccessible), the scorer should record the blocker in reality_notes or the scoring justification; however, blocker reporting alone does not receive full outcome credit because the node does not accept blocker reporting as a successful final outcome.

instruction.md

[1:29–1:34.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-89000-94500.webm?context=2)

### 4. Floor plan drawing contains a horizontal dividing line across the lower section of the left interior pane, extending from the left inner wall border to the center vertical divider

Evaluate whether the floor plan drawing contains a horizontal dividing line across the lower section of the left interior pane connecting the left inner border to the center vertical divider to establish the bedroom and bathroom partition. Full credit is awarded if a horizontal line is present across the lower left compartment, spanning continuously from the left inner wall border to the center vertical divider. Partial credit is awarded if a dividing line is drawn in the lower left section but is slightly misaligned, non-horizontal, misplaced vertically, leaves a visible gap or overshoot, or if upstream reference geometry is missing or misaligned but the dividing line is drawn in the expected lower-left compartment. No credit is awarded if no dividing line is drawn across the lower left compartment or if it is placed in an entirely different section. If an uncontrollable environment blocker occurs (such as an inaccessible or corrupted drawing file, CAD application crash, or missing upstream reference elements that prevent line creation), the scorer should record the blocker in reality_notes or the scoring justification; missing-line reporting or blocker presence alone does not earn full outcome credit because the node scope context does not accept blocker reporting as a successful final outcome.

instruction.md

[1:42–1:45.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-102000-105250.webm?context=2)

### 5. Horizontal dividing line is drawn across the right interior section of the floor plan drawing (Drawing1.dxf), connecting the central vertical divider to the right inner wall boundary

Evaluate whether a horizontal dividing line has been drawn across the right interior section in the floor plan drawing (Drawing1.dxf). Full credit is awarded if a horizontal dividing line is present across the right section, connecting the central vertical divider to the right inner wall boundary to partition the upper living room and lower kitchen. Partial credit is awarded if the dividing line is drawn across the right interior section but exhibits minor defects, such as slight endpoint gaps, small overshoots at the bounding walls, or a slight deviation from horizontal. No credit is awarded if the dividing line is missing, drawn in an incorrect location or orientation, or fails substantially to span the right interior section. If an environment-uncontrollable blocker prevents completion (such as an inaccessible or corrupted drawing file, application crash, or missing upstream reference boundaries), the scorer should record the blocker in reality_notes or the scoring justification; however, full outcome credit should not be awarded because blocker reporting is not an accepted final outcome for this node.

instruction.md

[1:49–1:54.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-109000-114500.webm?context=2)

### 6. Floor plan drawing contains a downward offset line 0.30 units below the left horizontal dividing line

Evaluate whether the floor plan drawing contains a parallel offset line located 0.30 units downward from the left horizontal dividing line to establish partition wall thickness. Full credit if the downward parallel line is present at a distance of 0.30 units in the left interior section. Partial credit if an offset line is present but has an incorrect distance, is offset upward instead of downward, or is misaligned. No credit if no offset line is present for the left horizontal partition. If an environment blocker (such as a CAD application crash or file permission error) or an upstream missing dividing line prevents creating the offset geometry, record the blocker in reality_notes or the scoring justification, but do not grant full outcome credit for effort alone since the final geometry was not established.

instruction.md

[2:06–2:09](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-126000-129000.webm?context=2)

### 7. Floor plan drawing contains a downward offset line 0.30 units below the right horizontal dividing line

Evaluate whether the floor plan drawing contains a parallel offset line located 0.30 units downward from the right horizontal dividing line to establish partition wall thickness. Full credit if the downward parallel line is present at a distance of 0.30 units in the right interior section. Partial credit if an offset line is present but has an incorrect distance, is offset upward instead of downward, or is misaligned. No credit if no offset line is present for the right horizontal partition. If an environment blocker (such as a CAD application crash or file permission error) or an upstream missing dividing line prevents creating the offset geometry, record the blocker in reality_notes or the scoring justification, but do not grant full outcome credit for effort alone since the final geometry was not established.

instruction.md

[2:08.5–2:11](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-128500-131000.webm?context=2)

### 8. Exterior double-wall boundary linework in Drawing1.dxf displays clean, closed corner intersections with protruding line extensions removed

Evaluate the exterior double-wall boundary in the active floor plan drawing (Drawing1.dxf) to verify that the corner linework has been trimmed to form clean, closed intersections. Full credit is awarded if all corner intersections of the exterior double-wall boundary are cleanly closed with no protruding line extensions extending beyond the outer wall edges. Partial credit is awarded if some corner intersections have been trimmed while others remain untrimmed, or if corners exhibit minor gaps or overlapping remnants. No credit is awarded if the protruding line extensions remain untrimmed across the exterior corners or if the geometry is corrupted due to agent error. If an environment blocker or upstream dependency failure (such as an application crash, inaccessible file, or missing upstream boundary linework) prevents completing or verifying the drawing state, the scorer should record the blocker in reality_notes or the scoring justification; full outcome credit should not be awarded for effort or blocker reporting alone because the node does not accept blocker reporting as a final outcome.

instruction.md

[2:44–2:54](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-164000-174000.webm?context=2)

### 9. Floor plan drawing contains uppercase text label 'QUARTO' positioned inside the upper-left compartment with a height of 0.5 units

Evaluate whether the floor plan drawing contains an uppercase text entity 'QUARTO' placed inside the upper-left room compartment with a height of 0.5 units. Full credit is awarded if the text string 'QUARTO' is uppercase, positioned inside the boundaries of the upper-left compartment (or its expected region if upstream partition walls are imperfect), and has a text height of 0.5 units, regardless of the specific text tool or palette used. Partial credit is awarded if the text label 'QUARTO' is located inside the upper-left space but has an incorrect height, minor casing discrepancies (such as 'Quarto' or 'quarto'), or placement overlapping boundary walls rather than centered inside the compartment. No credit is awarded if the label is entirely absent, placed in an incorrect compartment, or contains unrelated text. If an uncontrollable environment blocker (such as CAD tool crashes or file inaccessibility) prevents creating the entity, the scorer should document the blocker in reality_notes or the scoring justification; however, blocker reporting alone does not receive full outcome credit because Node Scope Context does not accept blocker reporting as a final outcome.

instruction.md

[3:44–3:51](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-224000-231000.webm?context=2)

### 10. Floor plan drawing contains uppercase text label 'SALA' with height 0.5 in the upper-right compartment

Evaluate whether the floor plan drawing contains the text label 'SALA' positioned inside the upper-right compartment. Full credit if the text entity 'SALA' is in uppercase, has a height of 0.5 units, and is placed inside the upper-right room boundary. Partial credit if the text is present but has an incorrect height, incorrect casing, or is placed slightly outside the room boundary. No credit if the 'SALA' label is absent.

instruction.md

[4:06–4:09.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-246000-249500.webm?context=2)

### 11. Floor plan drawing contains uppercase text label 'COZINHA' with height 0.5 in the lower-right compartment

Evaluate whether the floor plan drawing contains the text label 'COZINHA' positioned inside the lower-right compartment. Full credit if the text entity 'COZINHA' is in uppercase, has a height of 0.5 units, and is placed inside the lower-right room boundary. Partial credit if the text is present but has an incorrect height, incorrect casing, or is placed slightly outside the room boundary. No credit if the 'COZINHA' label is absent.

instruction.md

[4:10–4:13.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-250000-253500.webm?context=2)

### 12. Floor plan drawing contains uppercase text label 'W.C' with height 0.5 in the lower-left compartment

Evaluate whether the floor plan drawing contains the text label 'W.C' positioned inside the lower-left compartment. Full credit if the text entity 'W.C' is in uppercase, has a height of 0.5 units, and is placed inside the lower-left room boundary. Partial credit if the text is present but has an incorrect height, minor variations like 'WC', incorrect casing, or is placed slightly outside the room boundary. No credit if the 'W.C' label is absent.

instruction.md

[4:14–4:18](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-254000-258000.webm?context=2)

### 13. Floor plan drawing includes a vertical wall segment at the passage opening between SALA and COZINHA connecting the upper and lower horizontal partition lines

Evaluate whether the CAD floor plan drawing contains a vertical wall segment established across the passage opening between the SALA and COZINHA compartments. Full credit is awarded if a vertical wall segment is drawn at the passage opening and connects the upper and lower horizontal partition lines. Partial credit is awarded if the vertical segment is drawn at the passage opening between SALA and COZINHA but exhibits minor geometric flaws, such as small endpoint gaps, minor overshoots, or slight angular deviation from vertical. If an environment blocker (such as an application crash or inaccessible drawing file) prevents drawing the segment, the scorer should record the blocker in reality_notes or the scoring justification, but blocker reporting alone does not earn outcome credit because the node does not accept blocker reporting as a final outcome. No credit is awarded if the vertical wall segment is missing due to agent error, drawn in an incorrect room or location, or oriented horizontally.

instruction.md

[4:36–4:42.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-276000-282250.webm?context=2)

### 14. Active workspace viewport displays the complete floor plan layout centered and fully visible without clipping

Evaluate whether the active CAD workspace viewport is adjusted so that the complete floor plan layout—including exterior double walls, interior partitions, and room labels (QUARTO, SALA, W.C, and COZINHA)—is centered horizontally and vertically and fully visible without clipping. Full credit is awarded if the layout is positioned centrally in the workspace viewport with balanced margins and all present elements are fully visible without boundary clipping. Partial credit is awarded if the layout is fully visible but noticeably offset or skewed toward one edge or quadrant of the viewport, or if the layout is centered but minor clipping occurs at the outer boundaries or text labels. No credit is awarded if the layout is positioned off-screen, substantially clipped, or remains unadjusted at the initial blank viewport state. If any structural geometry or labels were omitted or incomplete due to upstream drafting failures, evaluate view centering and visibility relative to the drafted elements actually present on the canvas, and record the missing upstream elements in reality_notes or the scoring justification rather than penalizing this node. If an uncontrollable environment blocker (such as an application crash, frozen window, or unresponsive interface) prevents adjusting the viewport, award no credit and record the blocker in reality_notes or the scoring justification, as blocker reporting is not an accepted substitute for the final viewport state.

instruction.md

[5:47.5–5:50.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/how-to-draw-a-floor-plan-in-autocad-in-just-5-minutes/range-347500-350500.webm?context=2)
