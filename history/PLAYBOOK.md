# You Back Then: how to make and post videos

This folder is the toolkit for Rhys's YouTube history channel **You Back Then** (handle @KeepItSortedGB, the former Footy IQ channel). Scheduled Claude runs follow this file. Rhys has asked for the channel to run fully automatically and for videos to go public with no review (30 Dec 2026).

## Schedule
- **One Short every day, public at 7pm UK.** The daily run makes it earlier in the day and uploads it as private with `publish_at` 19:00 Europe/London, so it goes public by itself.
- **One long video every week, public on Saturday at 12pm UK.** The weekly run makes it on Thursday evening.
- Upload to **YouTube only** (no TikTok or Instagram).

## Setup (every run starts fresh)
1. Clone this repo, `cd history`, run `bash setup.sh` (installs, downloads the voice, builds fonts and maps; about 2 minutes). It should end with `SETUP OK`.
2. Work in `history/job/` (ignored by git). Clear it first: `rm -rf job && mkdir job`.

## Making a Short (about 30-50 seconds, vertical 1080x1920)
1. Pick the next item in `queue.md`. If the queue is empty, pick a new fact (see "Choosing facts").
2. **Check every fact with web search** against at least two good sources (museums, national archives, universities, NASA, encyclopaedias). If a fact can't be confirmed, drop it or pick another. Never guess numbers.
3. Write `job/script.txt` in the format of `examples/fact_short_script.txt`: each line is a paragraph, `{name}` starts a shot, `+0.4` is the pause after the paragraph. Write numbers and years as words. Short, spoken sentences. Open with the surprising bit in the first line, no intro. Put the viewer in it where natural ("if you'd been ten years old...").
4. Write `job/short.py` based on `examples/fact_short.py` (a fresh topic) or `examples/clip_short.py` (a clip that reuses scenes from the D-Day long video). Keep the house style: bold-outlined cartoon characters with dot eyes, a two-line headline at the top, big white captions low in the frame, typewriter date stamps, red accents. Every shot moves. One shot per `{name}` in the script.
5. Write `job/sound.py` based on `examples/fact_short_sound.py`: `from soundkit import *`, music with `sec(...)` (change mood by section, never one loop), ambience with `bed(...)`, effects that match the pictures (`th`, `wh`, `tick`, `thunder`, `scrib`, `typ`, `eng`, `prop`, `boom`), then `finish()`. **Every video needs music and sound effects, never just the voice.**
6. Before rendering, preview stills: `PYTHONPATH=tools:job:examples TIMING=job/t.json python3 job/short.py s 1 5 9 ...` (after `python3 tools/voice.py` has made `job/t.json`). Look at `job/sheet.jpg` and fix overlaps, cut-off text and empty frames.
7. `bash render.sh`. It ends with `RENDER OK`. Look at `job/check.jpg`. Loudness should be about -14 LUFS.
8. `bash upload.sh job/out.mp4` prints the public URL.
9. Upload with the Windsor.ai connector: `youtube_upload_video`, account `300143`, `privacy_status` private, `publish_at` today 19:00 Europe/London (with offset), `made_for_kids` false, `category_id` 27 (Education). Title ends with `#Shorts` plus 2 hashtags, under 100 characters. Description: 2-3 sentences, "New history every day on You Back Then.", the sources, "Narrated with an AI voice.", 3 hashtags. 10-16 tags.
10. Add a line to `log.md` (date, title, video id, sources) and tick the item in `queue.md`. Commit and push to `main`.

## Making the weekly long video (8-12 minutes, 1920x1080)
1. Take the next topic in `queue.md` under "Long videos". Search YouTube for the title idea first. If near-identical videos exist, find a fresher angle.
2. Research properly: 6+ good sources, and note anything disputed. Write a script with a cold open (mid-scene, voice from the first second), stakes, mini-stories that each answer one question and raise the next, a twist about halfway, and an ending that lands. About 1,200-1,600 spoken words. Follow `examples/long_video_script.txt`.
3. Build it the way `examples/long_video.py` and `examples/long_video_sound.py` do (that's the D-Day video). Reuse `tools/lib.py`: characters (`char`, `close`), maps (`Map`, `chart`), sea, sky, beaches, calendars, stamps, labels.
4. Render in parts in two processes and join them. **The file must be under 95 MB** (Windsor's limit is 100 MB): encode with `-b:v` set so that size ÷ duration fits, e.g. 1.4M for 8 minutes.
5. Make a thumbnail like `examples/thumbnail.py` (two or three big words plus a character). The upload tool can't set it yet; note in `log.md` that the thumbnail is in the repo.
6. Upload with `publish_at` Saturday 12:00 Europe/London. Chapters in the description. Sources listed. "Narrated with an AI voice."
7. Plan the next week's daily Shorts in `queue.md`: about 4 clips from this video (each tells its own story) and 3 facts.

## Choosing facts
- Surprising, specific and checkable. A number or comparison people can picture.
- Mix eras and places, not just Britain or war. Mix formats so the channel isn't mass-produced looking (YouTube doesn't pay templated channels).
- Use "on this day" when a date fits.
- Avoid: anything graphic or gory, living people, current politics, conspiracy theories, medical claims.
- Correction on file: the striking workers were the royal tomb builders at Deir el-Medina (about 1157 BC), not the Great Pyramid builders.

## Things the tools can't do
- The upload tool can't set the Related video link on a Short or upload a custom thumbnail. Rhys may add these himself.
- If the Windsor upload fails with a sign-in error, stop and log it: Rhys must reconnect YouTube at https://onboard.windsor.ai/app/youtube.

## Voice
Kokoro `bm_george` (British man), loaded by `tools/voice.py`. Whole paragraphs at a time so it flows.
