# Still Unsolved: two genuinely different LOOKS (written 2027-01-02 by reels-owner)

## Why
"Still Unsolved" is a Facebook Reels Page of short films about real unsolved mysteries (real public-domain archive
pictures + narration). We are in a 30-day trial of several different FORMATS side by side, judged by whether a format's
typical film reaches far more strangers and earns follows. The rule for a format: a stranger would not guess two formats
came from the same template. Today we laid the first frames of seven formats side by side and they are ONE template:
dark slate background, the picture in the top half, a big amber condensed caption in the same band, the same mono header
strip "STILL UNSOLVED · <title>" at the top, the same footer. (See /tmp/fmtgrid/grid.png, top row = 0.1 s, bottom = 1.5 s.)
The FAST format (~20 s, a new picture about every two seconds) and the REAL FOOTAGE format (moving archive film) should
each LOOK different from the first frame. That is your job. Full-sized, the version a top short-form video editor would
make, not a tweak of the old frame.

## The renderer
`~/byclaude/video/shorts/build_short.py <spec.json>`: one file, ~260 lines, PIL frames + ffmpeg. A spec is
`~/byclaude/video/shorts/su-<name>.json` (beats with `vo`, `cap`, `img`, optional `motion`; top-level `frame` band|bleed,
`voice`, `out`, `footer`, `badge`...). Frames are drawn by `compose()` / `compose_bleed()` / `motion_overlay()`;
`clip()` adds a slow zoom; `motion_clip()` lays a moving clip under an overlay; a final concat adds the fade-out + loudnorm.
Narration audio per beat already exists in `~/byclaude/video/shorts/short-su-<name>/audio/NN.mp3` for every queued film.

## Build
1. Add a top-level spec key `"look"` with two new values, leaving the existing band/bleed output byte-for-byte unchanged
   for specs without it (check by re-rendering one old film and comparing frames):
   - `"look": "native"` for FAST films: the picture fills the whole 9:16 screen edge to edge (cropped from the
     `images916/B0N.png` or the original `images/` file, with real motion: a faster push or pan than the house zoom, a hard
     cut every beat, a small punch-in on the first frame). NO header strip, NO slate, NO amber band. Captions the way
     native Reels/TikTok archive edits do them: the spoken words, 2-4 at a time, white bold sans with a black outline or a
     soft dark box, centred a little below the middle, timed across the beat (split the beat's `vo` into chunks spread
     over the audio length; exact word timing is not required). The case title appears once, small, in the first 1.5 s.
     A short brand mark may sit small in a corner. The end beat ("Still unsolved.") is its own clean card in this look.
   - `"look": "reel-film"` for REAL FOOTAGE films: looks like a piece of old film on screen, different from both the house
     frame and "native": e.g. the moving clip full screen with its real film grain, a thin date/place slate in a
     typewriter or stencil face (e.g. "1927 · OAKLAND"), captions as lower-third subtitles in a cream/white serif or
     mono, a projector-style vignette. Your design judgment decides; it must read as different in the first frame.
   Fonts: only those in `~/byclaude/video/fonts/` (Anton, Barlow, IBM Plex Mono; all OFL) or other OFL fonts you download
   into that folder with their licence file beside them.
2. Reuse the existing narration: add a flag (e.g. `--reuse-audio`) that skips TTS when `audio/NN.mp3` exists for every
   beat, so re-rendering costs $0. NEVER call the TTS endpoint for these films. Keep each beat's duration as it is.
3. Re-render in the new look (write output to `short-su-<name>.mp4` only at the very end, via a temp file + `mv`):
   - native: fccardenio fcglyndwr fcpaititi fcirishcrown fcraphael fcnativity fcfaberge fcbathurst fcklimt fcark
   - reel-film: ftearhart ftdole ftscorpion ftuap ftsnoopy
   Set `"look"` in each su json. Keep the words, pictures and clips exactly as they are: a blind fact check already
   passed on them; do not change any narration, caption wording, date or picture choice. If the new look forces a text
   change (a caption too long for 2-4 word chunks is fine; it is split, not rewritten), say so in your notes.
4. Check your own work like an editor: extract frames at 0.1 s, 1 s, 3 s and the last second of each film at 270 px wide
   and LOOK at them (Read tool). Text never covers a face or the key object; nothing cut off at the edges; no black
   first frame; captions readable on a phone. Make `~/byclaude/video/reels_lab/analysis/looks-0102/grid.png`: first
   frames of one house film (short-su-pdmajorana.mp4), one old-look fast film and your new native and reel-film films.
5. Upload each re-rendered file: `FORCE=1`-style single upload. Run for ONE file at a time:
   `cd ~/byclaude/video/review-worker && source ~/.config/cloudflare/keys.env && export PATH=~/.local/share/fnm/aliases/default/bin:$PATH CLOUDFLARE_DISABLE_TELEMETRY=1 WRANGLER_SEND_METRICS=false CLOUDFLARE_EMAIL="$CF_PWHITE_EMAIL" CLOUDFLARE_API_KEY="$CF_PWHITE_KEY" && ~/FeelBetterBot.com/node_modules/.bin/wrangler r2 object put "byclaude-video/short-su-<name>.mp4" --file ~/byclaude/video/shorts/short-su-<name>.mp4 --content-type video/mp4 --remote`
   then confirm `curl -s -o /dev/null -w '%{size_download}' https://byclaude-video-review.pw3.workers.dev/m/short-su-<name>.mp4`
   equals the local file size. (A cron posts these films live: fast ones at 19:00 UTC, footage at 23:45 UTC, and it
   refuses to post if the R2 copy differs from the local file. So do not replace a fast film's local file between
   18:40 and 19:10 UTC, or a footage film's between 23:25 and 23:55 UTC; do the local replace and the upload back to back.)

## Walls
- $0 spend. No TTS, no image generation, no paid API. Nothing posted, scheduled, deleted or sent anywhere: the cron posts.
- Do not touch films other than the 15 listed, the house look, or any file in `reels_lab/` except your notes and the grid.
- No copyrighted fonts, music or footage.

## Notes and finish
Keep a progress file `~/byclaude/video/reels_lab/looks-progress.md` (one line per step, so a restart can resume).
Finish with a short result: what each look is, which films were re-rendered and uploaded (sizes match), anything you
could not do, and the grid path.
