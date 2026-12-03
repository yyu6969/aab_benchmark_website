# Edit and Export the FLIP Video in Kdenlive

## Task instruction

You are a video editor and compositor creating a promotional video mockup that features an assembled montage composited inside a green-screen computer display. Configure the editing workspace for a standard 1080p presentation at 30 fps.

Assemble the primary video montage from the provided source footage:
- Open with `/home/i/Videos/Flip - Assets/Video/2711145-uhd_3840_2160_24fps.mp4`, trimmed to begin at timecode `00:00:02:15` and cut at `00:00:06:17`.
- Transition into `/home/i/Videos/Flip - Assets/Video/4207144-hd_1920_1080_30fps.mp4` (using its playback zone from `00:00:00:15` to `00:00:04:17`), starting an overlap at `00:00:04:24` connected with a Curtain wipe transition set to a softness of 53.
- Continue the sequence with `/home/i/Videos/Flip - Assets/Video/12387281-hd_1920_1080_25fps.mp4`, retimed to 179% playback speed and color-graded using lift/gamma/gain adjustments.
- Follow with `/home/i/Videos/Flip - Assets/Video/4198456-hd_1920_1080_30fps.mp4`, and conclude with a return segment of `/home/i/Videos/Flip - Assets/Video/4207144-hd_1920_1080_30fps.mp4` that ends with a 01:16 cubic fade-out to black. Ripple trailing clips to eliminate gaps, and ensure all embedded camera audio is stripped from the video track.

Incorporate the title, graphic overlay, and soundtrack:
- Create a centered title clip displaying the text 'FLIP' with letter spacing set to 26, styled with the Gradient 2 preset, a drop shadow (blur 29, offset X: -8, Y: -3), and an active background. Place it above the opening footage through timecode `00:00:06:17`, animated vertically with cubic easing, transitioning in via an inverted Curtain wipe (softness 29) and transitioning out via a Cloud wipe.
- Position the logo overlay `/home/i/Videos/Flip - Assets/Graphics/logo.png` over the final video segment, scaled to 80% with a fade-in.
- Synchronize the background audio using `/home/i/Videos/Flip - Assets/Music/Good Energy - Dyalla.mp3` starting at timecode `00:00:02:10`, applying a fade-in and setting the track gain to -1 dB.

Nest the complete edited sequence into a compound sequence named 'Comp 1'. Composite this sequence into the computer display photo `/home/i/Videos/Flip - Assets/Images/pexels-cottonbro-5082565.jpg`:
- Scale the background image to fit the 1080p frame width (height 1280, vertical offset Y: -100) and chroma key the green screen area on the computer monitor to transparency.
- Position and scale the nested 'Comp 1' sequence behind the keyed display opening so that it fills the screen (scaled to approximately 34.53%, with dimensions 663×373 positioned at X: 597, Y: 334).

Purge unused media assets from the project to keep it clean. Save the editable project file at `/home/i/Videos/flip_project.kdenlive`. Export the primary finished video in H.264/AAC MP4 format to `/home/i/Videos/flip_video.mp4`, and queue a secondary render job targeting `/home/i/Videos/flip_video_2.mp4`.

## Outcome rubric

### 1. The editing workspace project profile is configured to 1080p (1920x1080) at 30 fps

Evaluate whether the active video editing project profile is configured to standard 1080p resolution at 30 fps. Full credit if the workspace profile reflects 1920x1080 (1080p) and 30 fps. Partial credit if either the resolution (1080p) or the frame rate (30 fps) is set correctly while the other parameter is missing or incorrect. No credit if the project profile remains unconfigured or set to unrelated resolution and framerate values.

instruction.md

[2:44.75–2:45.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-7.webm?context=2)

### 2. The montage opens at 00:00:00:00 with '2711145-uhd_3840_2160_24fps.mp4'.

Full credit if the specified source supplies the opening footage from the start of the montage, on any suitable track. Partial credit if it is the first footage but an unintended leading gap remains. No credit if another source opens the montage or the specified opening footage is absent. Source trims are scored separately.

instruction.md

[4:18.75–4:20.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-15.webm?context=2)

### 3. The in-point of clip '2711145-uhd_3840_2160_24fps.mp4' on the sequence timeline is trimmed to timecode 00:00:02:15

Evaluate whether the timeline instance of '2711145-uhd_3840_2160_24fps.mp4' begins playback at source timecode 00:00:02:15. Full credit if its source in-point matches that timecode, accepting equivalent project representations and editing methods. Partial credit if the in-point is trimmed forward and closely approximates the target. No credit if it remains at source timecode 00:00:00:00, only another clip is trimmed, or the source in-point is unrelated to the target. An attempted or blocked edit without the required resulting trim does not receive full outcome credit.

instruction.md

[5:22.25–5:24.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-21.webm?context=2)

### 4. The second montage segment uses '4207144-hd_1920_1080_30fps.mp4' from source timecode 00:00:00:15 to 00:00:04:17.

Full credit if the second segment actually uses the specified source zone, regardless of track or insertion method. Partial credit if the correct source is used with only one correct endpoint or either boundary within 1–2 frames of its target. No credit if the segment is absent, uses another source, or uses an unrelated source range. Camera-audio removal, overlap placement and wipe settings are scored separately.

instruction.md

[6:07.5–6:24.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-34.webm?context=2)

[6:46.25–6:54.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-37.webm?context=2)

### 5. '12387281-hd_1920_1080_25fps.mp4' follows the initial '4207144-hd_1920_1080_30fps.mp4' segment in the montage.

Full credit if the specified action footage is the next montage segment after the initial 4207144 segment, on any suitable track. Partial credit if the source is present but out of order. No credit if it is absent or replaced by another source. Presentation gaps, speed and grading are scored separately.

instruction.md, 12387281-hd_1920_1080_25fps.mp4

[6:54.5–9:13.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-38.webm?context=2)

### 6. '4198456-hd_1920_1080_30fps.mp4' follows '12387281-hd_1920_1080_25fps.mp4' in the montage.

Full credit if the specified sand-acrobatics footage is the next montage segment after 12387281, on any suitable track. Partial credit if it is present but out of order. No credit if it is absent or replaced by another source. Gaps are scored only under the merged continuity outcome.

instruction.md, 4198456-hd_1920_1080_30fps.mp4

[6:54.5–9:13.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-38.webm?context=2)

### 7. The montage concludes with a return segment of '4207144-hd_1920_1080_30fps.mp4' following '4198456-hd_1920_1080_30fps.mp4'.

Full credit if a return segment of the specified source follows 4198456 and supplies the final montage footage, on any suitable track. Partial credit if the return segment is present but misplaced or is not the final segment. No credit if it is absent. Gap removal and the final fade are scored separately.

instruction.md

[9:16.75–10:21](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-40.webm?context=2)

### 8. All montage footage instances are free of embedded camera audio on every timeline audio track.

Full credit if no embedded camera audio from the opening, second, fourth or return footage remains in the montage on any audio track; the assigned music may remain. Partial credit if some camera audio is removed but other camera-audio clips remain, or retained camera audio is only muted. No credit if camera audio remains and none has been removed or muted. Do not require removal from 12387281, which contains no audio.

instruction.md, 12387281-hd_1920_1080_25fps.mp4

[6:54.5–9:13.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-38.webm?context=2)

### 9. The concluding return segment of '4207144-hd_1920_1080_30fps.mp4' ends with a 00:00:01:16 cubic fade-out to black.

Full credit if the concluding return segment visibly fades to black over 00:00:01:16 with cubic easing, using any equivalent implementation. Partial credit if that segment has a fade-out but its duration, easing or black endpoint is incorrect. No credit if the target segment has no fade-out; applying the fade only to another clip does not earn credit.

instruction.md

[10:42.5–10:43](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-47.webm?context=2)

### 10. The supplied 'logo.png' artwork is visibly overlaid on the final montage video segment.

Full credit if the supplied logo is composited over the final video segment on any suitable layer. Partial credit if it appears in the montage but is misaligned with the final segment. No credit if it is absent, hidden, or replaced by different artwork. Scale and fade-in are scored separately.

instruction.md, logo.png

[10:54–10:56.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-51.webm?context=2)

### 11. The 'logo.png' overlay fades in at its beginning.

Full credit if the logo visibly fades in at its beginning, using any equivalent implementation and any nonzero fade duration. Partial credit if the logo has a fade only at the wrong edge. No credit if the logo has no fade. Track placement is not scored again here.

instruction.md

[11:32–11:33.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-53.webm?context=2)

### 12. The 'logo.png' overlay is scaled to 80%.

Full credit if the logo has the requested 80% scale or equivalent resulting dimensions, regardless of effect or layer. Partial credit if a scaling adjustment is made but the resulting scale is incorrect. No credit if the logo is absent or remains unscaled at its default size.

instruction.md

[12:15–12:17.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-59.webm?context=2)

### 13. The opening '2711145-uhd_3840_2160_24fps.mp4' segment cuts at montage timeline timecode 00:00:06:17.

Full credit if the opening segment ends at timeline 00:00:06:17 on any suitable track. Partial credit if its end differs by a few frames. No credit if it remains untrimmed or ends at an unrelated timecode. Its source in-point is scored only under outcome_0375f9f95947b3e2f72b.

instruction.md

[12:39.5–12:41.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-62.webm?context=2)

### 14. The assembled montage has no unintended presentation gaps between its footage segments after trimming and retiming.

Full credit if the final montage presents continuous footage between its segments. Any equivalent track arrangement qualifies, including blank areas on tracks covered by footage on another track. Partial credit if the montage is largely continuous but isolated unintended presentation gaps remain. No credit if substantial presentation gaps remain or the montage is not assembled. Assess the final project without requiring editing history or inferring the editor's intent. Trimming source ranges whose endpoints are unspecified does not itself justify a deduction. Do not require total durations 19:02, 17:02 or 16:03, or a boundary at 10:02. Source identity, order, overlap existence and timing, wipe settings and logo placement are scored in their own outcomes.

instruction.md

[27:02.5–27:04](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-208.webm?context=2)

### 15. The initial '4207144-hd_1920_1080_30fps.mp4' segment starts overlapping the opening '2711145-uhd_3840_2160_24fps.mp4' segment at montage timecode 00:00:04:24.

Full credit if the two specified segments overlap beginning at 00:00:04:24, using any suitable track arrangement. Partial credit if they overlap but the start differs slightly from the target. No credit if the overlap is absent or begins at an unrelated time. The wipe method and softness are scored separately.

instruction.md

[13:51–13:53.75](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-67.webm?context=2)

### 16. The transition across the overlap uses a Curtain wipe with softness 53.

Full credit if the overlapping clips are connected by a Curtain wipe with softness 53, using any equivalent transition implementation or track arrangement. Partial credit if a transition is present across the overlap but its wipe method or softness is incorrect or incomplete. No credit if no transition is applied across the overlap.

instruction.md

[15:13–15:16](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-75.webm?context=2)

### 17. Title clip displaying text 'FLIP' is created with letter spacing 26 and centered alignment

Evaluate whether a title clip exists in the project displaying the text 'FLIP', with letter spacing set to 26 and aligned to the horizontal and vertical center. Full credit if the title clip displays 'FLIP', has letter spacing set to 26, and is centered horizontally and vertically. Partial credit if the text 'FLIP' is created but letter spacing or centering is incorrect or incomplete. No credit if no title clip displaying 'FLIP' is present in the project.

instruction.md

[16:19.5–16:20](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-88.webm?context=2)

### 18. Title text is styled with the 'Gradient 2' preset and a drop shadow with blur 29 and offset X: -8, Y: -3.

Full credit if the title text uses the Gradient 2 preset and a drop shadow with blur 29 and offsets X: -8, Y: -3. Partial credit if either styling component is applied without the other, or if the shadow is applied with incorrect or incomplete settings. A correctly configured shadow without the gradient receives partial credit. No credit if neither the Gradient 2 preset nor a drop shadow is applied.

instruction.md

[16:40.5–16:47.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-97.webm?context=2)

### 19. The FLIP title canvas has background display enabled.

Full credit if the title editor's background display is enabled for the FLIP title. No credit if it is disabled or the title is absent. This binary setting has no separate partial-credit state and does not require baking the preview footage into the title.

instruction.md

[16:40–16:40.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-96.webm?context=2)

### 20. The FLIP title appears above the opening footage and extends through montage timecode 00:00:06:17.

Full credit if the title is composited above the opening footage and ends at 00:00:06:17, using any suitable layer. Partial credit if the title is present but its timing or layering is incorrect. No credit if it is absent from the montage. No exact title start time beyond placement over the opening footage is imposed.

instruction.md

[17:19.5–17:20.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-108.webm?context=2)

### 21. The FLIP title visibly moves vertically over time with cubic easing.

Full credit if the title has actual vertical movement with cubic easing, demonstrated by differing vertical positions over time or equivalent animation. Partial credit if vertical motion exists with incorrect easing, or cubic animation is configured but the vertical positions remain static. No credit if there is neither vertical motion nor relevant cubic animation. A single static cubic keyframe is insufficient for full credit.

instruction.md

[17:48–18:36](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-117.webm?context=2)

[18:37.5–18:38.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-119.webm?context=2)

### 22. The FLIP title transitions in through an inverted Curtain wipe with softness 29.

Full credit if the title entrance uses Curtain, inversion and softness 29 against the underlying footage, regardless of track labels. Partial credit if an entrance wipe exists but one or more required settings are incorrect. No credit if the title has no entrance wipe or the configured wipe affects only another object.

instruction.md

[19:25.75–19:39](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-128.webm?context=2)

### 23. The FLIP title transitions out through a Cloud wipe.

Full credit if a Cloud wipe removes the title at its end over the underlying footage, regardless of track labels. Partial credit if an outgoing wipe exists on the title but uses another method or does not function correctly. No credit if the title has no outgoing wipe or the transition affects only another object.

instruction.md

[19:44–19:51](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-131.webm?context=2)

### 24. The montage includes '/home/i/Videos/Flip - Assets/Music/Good Energy - Dyalla.mp3' as its background soundtrack.

Full credit if the specified music supplies the montage's background soundtrack on any suitable audio track. Partial credit if it is present but disabled or not routed into the mix. No credit if it is absent or replaced by different music. Start timing, fade and gain are scored separately.

instruction.md

[20:46.5–20:47.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-140.webm?context=2)

### 25. The 'Good Energy - Dyalla.mp3' soundtrack fades in at its beginning.

Full credit if a functional fade-in is applied at the beginning of the specified soundtrack, with no prescribed duration. Partial credit if a fade is present only at the wrong edge. No credit if the soundtrack has no fade. Track placement is not scored again here.

instruction.md

[21:48.5–21:50](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-144.webm?context=2)

### 26. The 'Good Energy - Dyalla.mp3' soundtrack has a track gain of -1 dB or an equivalent -1 dB gain adjustment.

Full credit if the soundtrack track gain is -1 dB, or an equivalent clip-level gain adjustment is -1 dB. Evaluate the base gain independently of fade envelopes. Partial credit if a gain adjustment is present but the value is incorrect. No credit if the soundtrack remains at unadjusted default gain or only another audio source is modified.

instruction.md

[22:11.5–22:13](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-150.webm?context=2)

### 27. '12387281-hd_1920_1080_25fps.mp4' is color-graded through non-identity lift/gamma/gain adjustments.

Full credit if the specified footage has active lift/gamma/gain adjustments that change its appearance, using the named effect or equivalent controls. No exact grade or numerical values are prescribed. Partial credit if the correct effect is attached but remains at identity settings, or another grading method changes the target footage without establishing lift/gamma/gain adjustments. No credit if the target footage has no grading treatment; grading only another clip earns no credit.

instruction.md

[22:33.5–22:36](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-154.webm?context=2)

### 28. The complete edited montage, including its title, logo, transitions and soundtrack, is nested into a compound sequence named 'Comp 1' used in the primary composition.

Full credit if a compound sequence named Comp 1 contains the complete edited montage and is used as the nested montage in the primary composition. Partial credit if nesting is complete but the name is incorrect, or only part of the edited assembly is nested. No credit if no edited assembly is nested; an empty sequence named Comp 1 is insufficient. Do not require particular track counts, selection borders or a specific nesting command.

instruction.md

[23:49.25–23:50.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-165.webm?context=2)

### 29. The supplied 'pexels-cottonbro-5082565.jpg' photograph surrounds the nested montage throughout the finished computer-display composition.

Full credit if the specified photograph is present from the beginning through the end of the finished montage composite and forms its surrounding computer mockup. Partial credit if the correct photograph is used but begins late, ends early or leaves an unintended tail. No credit if it is absent or replaced by another image. Do not require V2 or a fixed 17:02 duration; geometry and keying are scored separately.

instruction.md, pexels-cottonbro-5082565.jpg

[24:17–24:18](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-170.webm?context=2)

### 30. The 'pexels-cottonbro-5082565.jpg' photograph fits the 1920-pixel frame width with preserved aspect ratio, height 1280 and vertical offset Y: -100.

Full credit if the photograph spans the 1920-pixel frame width without distortion, has height 1280 and is positioned at Y=-100, using any equivalent implementation. Partial credit if a framing adjustment is made but width, aspect ratio, height or Y is incorrect. No credit if the photograph has no relevant framing adjustment or only another object is transformed.

instruction.md, pexels-cottonbro-5082565.jpg

[24:37–24:41.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-178.webm?context=2)

### 31. The green monitor display in 'pexels-cottonbro-5082565.jpg' is chroma-keyed to transparency so the underlying montage shows through.

Full credit if active chroma keying removes the photograph's green display area to transparency and reveals underlying content. Partial credit if keying is configured on the photograph but significant green remains or the display is only partly transparent. No credit if the photograph is not keyed or only another object is keyed. Do not require a particular keying effect, eyedropper method or track label.

instruction.md

[24:50.75–25:02.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-187.webm?context=2)

### 32. The nested 'Comp 1' montage fills the keyed monitor opening at X: 597, Y: 334 with dimensions 663×373 and approximately 34.53% scale.

Full credit if the nested montage is behind the keyed display and has the assigned position and dimensions, equivalent to approximately 34.53% scale, so it fills the opening. Partial credit if it is positioned near the display but its geometry is moderately incorrect. No credit if it remains full-frame, is absent from the display opening or only another object receives the adjustment. Any equivalent scaling and positioning implementation is accepted.

instruction.md

[25:10–25:23.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-192.webm?context=2)

### 33. The montage's '12387281-hd_1920_1080_25fps.mp4' segment plays at 179% speed.

Full credit if the specified montage segment plays at 179% or 1.79× speed, regardless of track or retiming method. Partial credit if the correct segment has a non-default speed other than 179%. No credit if it remains at 100%, is absent, or only another clip is retimed.

instruction.md

[26:25.5–26:57.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-203.webm?context=2)

### 34. The 'Good Energy - Dyalla.mp3' soundtrack begins at montage timecode 00:00:02:10.

Full credit if the specified soundtrack starts at exactly 00:00:02:10 on any suitable audio track. Partial credit if its start differs from that target by a few frames. No credit if it starts at an unrelated time or is absent. No audio-track lock operation is required.

instruction.md

[27:08–27:09.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-213.webm?context=2)

### 35. The complete finished computer-display promotional composition with its soundtrack is exported as H.264/AAC MP4 to /home/i/Videos/flip_video.mp4.

Full credit if a playable, complete export exists at /home/i/Videos/flip_video.mp4 with H.264 video and AAC audio and contains the finished monitor composition with its soundtrack. Partial credit if a usable export has the wrong filename, destination or encoding, omits part of the composition, omits the soundtrack, or exports only the internal full-frame montage instead of the monitor composite. No credit if no usable primary export exists. Assess export coverage and inclusion here; do not repeat deductions for exact title, transition, grading, geometry or mix parameters scored in the editing outcomes.

instruction.md

[28:40.75–28:41.25](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-226.webm?context=2)

[28:51.5–28:57.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-230.webm?context=2)

### 36. Secondary render job targeting /home/i/Videos/flip_video_2.mp4 is queued in the render job queue

Evaluate whether a secondary render job targeting /home/i/Videos/flip_video_2.mp4 is present in the editor's render queue. Full credit if the render queue contains a job configured with target path /home/i/Videos/flip_video_2.mp4 in queued, waiting, running, or completed status. Partial credit if a secondary job was added to the render queue but specifies an incorrect target path or filename. No credit if no secondary job was submitted to the render queue due to agent omission. If the render queue or editor crashes or fails due to an uncontrollable environment issue, record the blocker in reality_notes or the scoring justification, without granting full outcome credit for effort alone.

instruction.md

[28:50.75–28:51.5](https://yyu6969.github.io/aab_benchmark_website/assets/rubric-clips/learn-kdenlive-in-30-minutes-nuxttux-creative-studio/segment-229.webm?context=2)

### 37. The editable finished project is saved as a reopenable Kdenlive project at /home/i/Videos/flip_project.kdenlive.

Full credit if /home/i/Videos/flip_project.kdenlive exists, reopens as an editable project and preserves the finished assembly and compositing setup with resolvable required media. Partial credit if the editable project is saved under another filename or destination, or the saved version is incomplete or has unresolved media references. No credit if the work remains unsaved, the file cannot be opened as a project, or only rendered video is delivered. Do not rescore individual editing parameters here.

instruction.md
