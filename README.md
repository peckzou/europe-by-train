# Europe by train
[在线体验](https://peckzou.github.io/europe-by-train/)

A proposed Saturday to Monday journey in ten days. All stays, local times, meeting areas and transfer durations are estimates. No dates or reservations are embedded. The opening line about a window seat is fictional dialogue.

## Build

Use Linux, Python 3.11 or newer with a compatible wheel set, an EGL OpenGL context (Mesa llvmpipe works), FFmpeg with libx264, zip, DejaVu fonts and libsndfile. From this directory run

    python3 -m pip install -r requirements.txt
    bash build.sh

Allow a few GB of scratch space. Delete cache/f after changing geometry or cameras to force new frames. Keep cache/land.json. The build writes out/Europe.mp4, Share.mp4, Itinerary.png, Europe.html, Daily.zip and the individual cards and shorts. English.srt is included for an external player. The HTML embeds a WebVTT version and a 720p share copy. Browser playback and downloads work offline. Google directions require internet. Clipboard access falls back to a text prompt. Select the first Saturday for iCalendar export. The calendar uses UTC converted from each stop's local time.

## Editing

* src/data.py contains the schedule, coordinates, frames and shot titles. Update the chapter arrays in src/book.html and src/export.sh if you retime the film.
* src/engine.py, city.py and scenes.py implement the miniature sets, lighting and choreography in Python and GLSL. render.py creates the 24 fps image sequence. The regional coast uses Natural Earth 1:50m land, public domain, from naturalearthdata.com. Tracks and links are simplified. Local maps show bearings and straight-line distances.
* src/score.py generates stereo instrumental music and synthesized effects and mixes the supplied original spoken WAV takes. Change M, F and V levels there. Narration text lives in src/narrate.py. To regenerate takes, set KOKORO and VOICES to local paths of kokoro-v1.0.onnx and voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx/releases. Run python3 src/narrate.py before the build. Voice is bm_george. Model files are not bundled.
* src/printshop.py creates cards, stamps and the final itinerary. src/cut.py makes overlays, cuts and the main encode. src/book.py packs the interactive HTML.
