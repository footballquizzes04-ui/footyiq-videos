# You Back Then: how to make and post videos

This folder is the toolkit for Rhys's YouTube history channel **You Back Then** (handle @KeepItSortedGB, the former Footy IQ channel). Scheduled Claude runs follow this file. Rhys has asked for the channel to run fully automatically and for videos to go public with no review (30 Dec 2026). Research behind these rules is in the "Why" notes at the bottom (updated 30 Dec 2026).

## Schedule
- **Windsor's trial plan allows only 1 YouTube upload a day** (it resets at midnight Pacific, 8am UK). So:
- **One Short every day except Saturday, public at 7pm UK.** The daily run (Sun-Fri) makes it earlier in the day and uploads it as private with `publish_at` 19:00 Europe/London, so it goes public by itself.
- **One long video every week, public on Sunday at 10am UK.** The weekly run makes and uploads it on Saturday morning (after the 8am reset), scheduled for Sunday 10am. Saturday's upload is the long video, so there's no Saturday Short. If Rhys upgrades Windsor, a Saturday Short can come back.
- If an upload fails with "daily YouTube upload limit", don't retry. Log it, push, and send Rhys the finished file (SendUserFile) with its title, description and tags so he can upload it himself.
- **Sunday's 7pm Short is a clip from that morning's long video**, so the new video gets a push on day one.
- Upload to **YouTube only** (no TikTok or Instagram).

## Before every upload: check the channel
Windsor has two YouTube accounts. **You Back Then is account `302046` (taylor4rhys@gmail.com).** Account 300143 (footballquizzes04@gmail.com) is the old footyiq40 channel: never upload there. Call `get_connectors` for `youtube`, then `get_data` (connector `youtube`, accounts [the id], fields `channel_title`, `date_preset` `last_7dT`). **Only upload if `channel_title` is "You Back Then".** If no connected account gives that title, don't upload. Log it, push, and tell Rhys to reconnect at https://onboard.windsor.ai?datasource=youtube and pick the You Back Then channel. If the account id has changed, update it here.

## Setup (every run starts fresh)
1. Clone this repo, `cd history`, run `bash setup.sh` (installs, downloads the voice, builds fonts and maps; about 2 minutes). It should end with `SETUP OK`.
2. Work in `history/job/` (ignored by git). Clear it first: `rm -rf job && mkdir job`.

## Making a Short (vertical 1080x1920)
1. Pick the next item in `queue.md`. If the queue is empty, pick a new fact (see "Choosing facts").
2. **Check every fact with web search** against at least two good sources (museums, national archives, universities, NASA, encyclopaedias). If a fact can't be confirmed, drop it or pick another. Never guess numbers.
3. **Length: let the story set it.** Fact Shorts about 25-45 seconds; story clips 45-90 seconds if every line earns its place. Never pad.
4. **Write the ending first, then the opening.** The last line should pay off the first line, and ideally lead straight back into it, so the replay feels natural (a loop). The final frame should match or echo frame 1.
5. Write `job/script.txt` in the format of `examples/fact_short_script.txt`: each line is a paragraph, `{name}` starts a shot, `+0.4` is the pause after the paragraph. Write numbers and years as words. Short, spoken sentences.
   - **First line (about 8 spoken words):** the most specific surprising thing — a number, a name, a date — said from frame 1. No intro, no "did you know", no channel name. Useful patterns: "Everyone knows X. Almost nobody knows Y." / "[Exact number]. That's [what it means]." / "[Thing] came before [thing that sounds later]." / "[Common belief] is wrong."
   - The headline on screen says the same hook in 2 lines, readable without sound.
   - Raise a question early and answer it near the end, not in the middle.
   - Put the viewer in it where natural ("if you'd been ten years old...").
   - **Clips from a long video:** must make sense with no context. Last line: a short spoken nudge, e.g. "The full story is on the channel." (The Related video link can only be set by hand in Studio; see "Things the tools can't do".)
6. Write `job/short.py` based on `examples/fact_short.py` (a fresh topic) or `examples/clip_short.py` (a clip that reuses scenes from the D-Day long video). For Rome clips, the scenes are in `examples/rome_long_video.py` (load it with `TIMING=examples/rome_timing.json`; each scene is a function `s_<name>(c,t,p,A)` drawn at 1920x1080, so crop or re-lay it for 1080x1920). Keep the house style: bold-outlined cartoon characters with dot eyes, a two-line headline at the top, big white captions low in the frame, typewriter date stamps, red accents. **Something must move in the first second.** Every shot moves; a new picture at least every 2-3 seconds.
7. Write `job/sound.py` based on `examples/fact_short_sound.py`: `from soundkit import *`, music with `sec(...)` (change mood by section, never one loop), ambience with `bed(...)`, effects that match the pictures (`th`, `wh`, `tick`, `thunder`, `scrib`, `typ`, `eng`, `prop`, `boom`), then `finish()`. **Every video needs music and sound effects, never just the voice.** End the sound so it joins cleanly back onto the start.
8. Before rendering, preview stills: `PYTHONPATH=tools:job:examples TIMING=job/t.json python3 job/short.py s 1 5 9 ...` (after `python3 tools/voice.py` has made `job/t.json`). Look at `job/sheet.jpg`: frame 0 (is the hook readable at a glance?), the middle, the last frame. Fix overlaps, cut-off text and empty frames.
9. `bash render.sh`. It ends with `RENDER OK`. Look at `job/check.jpg`. Loudness should be about -14 LUFS.
10. `bash upload.sh job/out.mp4` prints the public URL.
11. Check the channel (above), then upload with the Windsor.ai connector: `youtube_upload_video`, the account id, `privacy_status` private, `publish_at` today 19:00 Europe/London (with offset), `made_for_kids` false, `category_id` 27 (Education).
    - **Title:** the hook in plain words, main idea in the first 40 characters, then `#Shorts` plus 2 hashtags; under 100 characters. Use words people search for (the event, person or place).
    - **Description:** 2-3 sentences, "New history every day on You Back Then.", the sources, "Narrated with an AI voice.", 3 hashtags.
    - 10-16 tags.
12. Add a line to `log.md` (date, title, video id, length, sources) and tick the item in `queue.md`. Commit and push to `main`.

## Making the weekly long video (8-12 minutes, 1920x1080)
1. Take the next topic in `queue.md` under "Long videos". Search YouTube for the title idea first. If near-identical videos exist, find a fresher angle. A famous subject plus one specific, surprising question works best.
2. **Title and thumbnail first.** Title under about 60 characters, main idea at the front, one clear promise. Thumbnail: 2-3 big words plus a character or object, readable at phone size, not repeating the title.
3. Research properly: 6+ good sources, and note anything disputed. Write a script about 1,200-1,600 spoken words. Follow `examples/long_video_script.txt`:
   - **The first 30 seconds deliver the title's promise.** Cold open mid-scene, voice from the first second, no logo or channel intro. Say the topic's key words out loud early (captions are searched).
   - Stakes, then mini-stories that each answer one question and raise the next. A new question or a change of scene about every 60-90 seconds, so there are no flat stretches.
   - A twist about halfway, and an ending that lands. No "thanks for watching" outro. Last line points at the next video ("Next Sunday: ...").
4. Build it the way `examples/long_video.py` and `examples/long_video_sound.py` do (that's the D-Day video). Reuse `tools/lib.py`: characters (`char`, `close`), maps (`Map`, `chart`), sea, sky, beaches, calendars, stamps, labels.
5. Render in parts in two processes and join them. **The file must be under 95 MB** (Windsor's limit is 100 MB): encode with `-b:v` set so that size ÷ duration fits, e.g. 1.4M for 8 minutes.
6. Make a thumbnail like `examples/thumbnail.py` (two or three big words plus a character). Save a copy as `job/thumb.jpg`: 1280x720 JPEG, quality 90, **under 2 MB**. Commit the PNG to `assets/`.
7. Check the channel, host with `bash upload.sh <file>`, upload with `publish_at` **Sunday 10:00 Europe/London**. Chapters in the description (first at 0:00). Sources listed. "Narrated with an AI voice."
8. **Then set the thumbnail:** `bash upload.sh job/thumb.jpg thumb.jpg` (this replaces the hosted video, so only after the video upload has finished), then Windsor `youtube_update_video_thumbnail` with the video id and the printed URL. YouTube only accepts custom thumbnails from a verified channel; if it's refused, log it and tell Rhys (he verifies at youtube.com/verify with a phone number).
9. Plan the next week's daily Shorts in `queue.md`: Sunday's Short = the strongest clip from this video; about 4 clips in all (each tells its own story) and 3 facts.
10. **Weekly review (every run):** pull last week's numbers with Windsor `get_data` (connector `youtube`, fields `video_title`, `published_at`, `views`, `engaged_views`, `average_view_percentage`, `average_view_duration`, `likes`, `comments`, `shares`, `subscribers_gained`, `date_preset` `last_30dT`). Add a short dated note to "What's working" below: which hooks and topics did best, and one change to try. Benchmarks: Shorts 60%+ average viewed is decent, 70-90% is strong, over 100% means replays; long videos about 30-40% average viewed and 60%+ still watching at 30 seconds. Judge Shorts by engaged views, not the public view count.

## What's working (update weekly)
- 30 Dec 2026: the first four uploads (16-17 Dec, posted by hand) have 1-2 views each and 1 subscriber. They're too new and too few to judge. The old Footy IQ football Shorts got about 900-1,200 views at 45-56% average viewed, so the format can reach people.
- 2 Jan 2027: the only upload that has taken off is the D-Day story clip "Her birthday weather report changed D-Day" (30 Dec): 38 views, 21 engaged, 48% average viewed, 2 likes, against 1-2 views for every other video. It was a clip about one named, ordinary person with a small human detail (her 21st birthday, "please check, please repeat"). The 31 Dec and 1 Jan fact Shorts don't show in Windsor's data yet. 48% is still below the 60% bar, so the first seconds need to be tighter. Change to try: build Shorts and long-video sections around one named person and one small human moment, and open on that person from frame 1 rather than on a number. This week's Rome video leads its mini-stories with named people (Claudius pelted with bread, Germanicus and Tiberius, Heron the steersman).

## Choosing facts
- Surprising, specific and checkable. A number or comparison people can picture.
- Mix eras and places, not just Britain or war. Mix formats (fact, clip, map, "on this day", comparison) so the channel never looks mass-produced: YouTube doesn't pay templated, repetitive channels.
- Use "on this day" when a date fits.
- Avoid: anything graphic or gory, living people, current politics, conspiracy theories, medical claims.
- Correction on file: the striking workers were the royal tomb builders at Deir el-Medina (about 1157 BC), not the Great Pyramid builders.

## Things the tools can't do
- The upload tool can't set the **Related video link** on a Short (it's Studio-only). Rhys can add it in YouTube Studio (Content > the Short > Related video > the long video) on a computer; it takes a minute and is the best way to send Shorts viewers to long videos.
- No pinned comments (the tool can only reply to comments). Use the spoken nudge instead.
- If the Windsor upload fails with a sign-in error, stop and log it: Rhys must reconnect YouTube at https://onboard.windsor.ai?datasource=youtube.

## AI voice and labels
The narrator is a stock synthetic voice that doesn't imitate a real person, and the pictures are clearly cartoons, so YouTube's "altered or synthetic content" label isn't required. Keep "Narrated with an AI voice." in every description anyway: YouTube says disclosure doesn't reduce reach or earnings, and it may tick the label by itself when the description mentions it.

## Voice
Kokoro `bm_george` (British man), loaded by `tools/voice.py`. Whole paragraphs at a time so it flows.

## Why (research, 30 Dec 2026)
- **Timing.** Shorts do best in the evening: Buffer (1.8M videos) found 6-11pm best and Friday the strongest day; SocialPilot (301k videos) says 6-7pm; a survey of 507 creators named 6-8pm and Saturday. Long videos do best in the morning, and Sunday 10am was Buffer's single best slot; SocialPilot also lists Sunday 8-10am. Hence 7pm Shorts and Sunday 10am long videos. Consistency matters more than the exact hour for Shorts.
- **Shorts ranking.** YouTube shows a Short to a small group, then widens or narrows reach based on viewed vs swiped away, how long people stay, replays and shares. Swipe-away rate in the first seconds is the first test.
- **Shorts length.** 1of10 (916k Shorts, 2026) found 46-90 second Shorts became big hits about 15% more often than the same channel's 21-30 second ones, and 2-3 minute ones 59% more often; for channels under 10k subs the result wasn't conclusive. A creator survey favoured under 30 seconds. So: no padding, but longer story clips are fine when they hold attention.
- **Loops.** Endings that lead back into the opening raise replays; write the ending first.
- **Long videos.** YouTube's own retention report treats the first 30 seconds as the intro; keeping 60%+ there is good. Title and thumbnail must match what the first 30 seconds show.
- **Shorts to long videos.** YouTube's guide: add a Related video link, make clips stand alone, nudge in the last 5 seconds, and make the long video address the Short's topic within its first 5-10 seconds.
