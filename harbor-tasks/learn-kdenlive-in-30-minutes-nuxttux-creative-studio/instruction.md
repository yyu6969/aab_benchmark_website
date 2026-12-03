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
