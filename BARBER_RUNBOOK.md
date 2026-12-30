> STOPPED by the owner on 2026-12-30: no more Barber Stories. The page now gets 5 trending map shorts a day, see COIF_RUNBOOK.md.

# Daily runs: "Barber Stories" shorts (Facebook page "Coiffeur sgogo agadir", via Metricool)

True, surprising stories about hair, barbers, beards and shaving. English, US audience, 35-50 s, 1080x1920. The page is for monetization, so every video must be original work.
Two runs a day, 3 videos each: **real** (archive pictures/film) and **toon** (cartoon). Reference episode for both: barber/episodes/b001_barber_pole/.

## Hard rules
- Never download, reuse or imitate shot by shot another creator's video. Only public-domain material (real) or our own drawings (toon).
- Real: check rights of every item. OK: Library of Congress items with no known restrictions, Met Open Access / other CC0, anything published in the U.S. before 1930, U.S. government works. If unclear, do not use it. archive.org uploader licence tags alone are not proof.
- Labels on screen are honest: true title and date of each picture. Never show a picture as something it is not. No racist or demeaning imagery, no nudity, no real gore.
- Fact-check every sentence with web search (2 sources for names, numbers, dates). Uncertain story -> "legend says" / "the story goes". No jokes about real living people, no logos or known characters in toon.
- Quality over count: if a video is not good, skip it and say so.

## Steps per video
1. `bash barber/setup.sh` once. Pick a topic NOT in Done in barber_topics.md (the two runs share that list: pull first).
2. Folder barber/episodes/bNNN_slug/ (bNNN = next free number, same scheme for both runs).
   sents.json: 10-14 short sentences, 95-125 words. #1 = the shocking claim (hook, under 3 s). Second-to-last = a question to the viewer. Last = "Follow for more barber stories." hot.json: words to show in red.
   Vary hooks and structures between videos: no template feel.
3. Voice: `python3 tools/tts.py am_michael 1.08 $E/vo.wav $E/sents.json` (alternate voices: am_puck, am_fenrir). Then `python3 barber/audio.py $E`.
4a. **real**: 12-17 pictures/film clips in $E/img/. Sources reachable from the shell: www.loc.gov/pictures/search/?q=...&fo=json (use the *v.jpg size on tile.loc.gov), archive.org (advancedsearch.php, metadata/<id>, download/<id>/<file>; Met Museum items have ids mma_*). commons.wikimedia.org is blocked.
    LOOK at a contact sheet of everything, then write shots.json (fields: top of barber/real.py). A new picture every 2-3 s; each must match its sentence; keep faces above the captions (y < 1250 of 1920). Do not reuse the b001 pictures as a crutch.
4b. **toon**: $E/scenes.py with s0..sN, one per sentence, using barber/toon.py (face, body, limb, hand, chair, tool, tag, pole, drop, shop, bg...). Draw new props for each story, always something moving, new backgrounds/colours, varied characters and skin tones.
5. `python3 barber/real.py $E s` or `python3 barber/toon.py $E s` -> LOOK at $E/stills.jpg (zoom into parts). Fix wrong matches, floating or cropped things, text overlaps.
6. Same command with `r` -> $E/out.mp4 (< 60 MB). Check its duration, sound and 6 frames.
7. Copy to videos/bNNNr_slug.mp4 (real) or videos/bNNNa_slug.mp4 (toon). `git pull --rebase`, commit, push to main (other daily runs push to the same repo). Commit the episode's json/scenes files too.
8. Schedule with Metricool createScheduledPost: blogId 9324578, network facebook, facebookData {"type":"REEL","title":...}, autoPublish true, media = the raw.githubusercontent.com URL, timezone Africa/Casablanca.
   Slots (Casablanca): **real** 14:00, 19:00, 00:30 - **toon** 16:30, 21:30, 03:00. First free ones from now on; getScheduledPosts first, one post per slot. 00:30 and 03:00 belong to the next date.
   Caption: hook + 1-2 lines + a question with 👇 + (real) "Real archive images: <sources>. Public domain." + 4-5 hashtags incl. #barber #barbershop #history.
9. barber_topics.md: move the topic to Done with number, style, date/slot. Delete videos/b* older than 7 days (Metricool keeps its own copy). Commit, push.

If Metricool refuses (plan limit, disconnected), stop scheduling, keep the videos, and report it. Never buy or upgrade anything, and spend no vidIQ credits.
