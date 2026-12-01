# Weekly build kit
- `content.py`: reels (beats) + carousels (slides) + captions for one week. Copy to a new week, rewrite.
- `render.py`: renders in the HobbyIQ Stories template (navy radial bg, Barlow Condensed + Figtree, green #86e04e kicker, numbered steps, logo footer). `python3 render.py all` -> out/*.mp4 (1080x1920, 30fps) and out/*.png (1080x1350). Needs playwright + google-chrome + ffmpeg. Run it from this folder.
- `mk.py`: builds Metricool createScheduledPost payloads; set B to the week folder's raw URL.
- Push media to ig/<week>/ on this branch, then schedule from
  https://raw.githubusercontent.com/HobbyIQ/HobbyIQ-V1/social-media/ig/<week>/<file>
Cadence: Reel daily 10:00 ET, carousel Tue/Thu/Sat 18:00 ET; existing Stories at 12:00 ET.
