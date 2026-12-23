# Daily run: one "What Life Was Like" short (page Mo3adox)

Series: "What Life Was Like" — how ordinary people lived in the past (food, jobs, school, homes, hygiene, travel, medicine, fun).
Vertical 1080x1920, 40–58 s, pixel-art scenes + big subtitles, English narration for a US audience. Light and surprising, never gory.

1. Setup: `bash setup.sh`.
2. Pick ONE new topic from life_topics.md (never repeat a Done topic). Number it lNN (next after the last Done).
3. Fact-check with web search. Every number, name and date must be backed by a source. Legends are said as "legend says".
4. Write 11–15 short sentences, 110–140 words total. Sentence 1 = a question hook ("Before X, how did people...?").
   Second-to-last = a question to the viewer ("Could you...?"). Last = "Follow for more of what life was like."
   Save work/lNN_slug/sents.json.
5. Voice: `python3 tools/tts.py am_michael 1.15 work/lNN_slug/vo.wav work/lNN_slug/sents.json` → must print dur ≤ 57. If longer, cut words.
6. Scenes: copy tools/episodes/l01.py to tools/episodes/lNN.py, change Ep("../work/..."), one scene per sentence.
   Canvas 384x216, keep everything between x=20 and x=364 (edges are cropped). Kit: tools/kit.py (people, city, room, outdoor, sea, tags, captions).
7. Optional REAL archive photo (only if the shell can reach upload.wikimedia.org — test `curl -sI -m 10 https://upload.wikimedia.org | head -1`):
   find on Wikimedia Commons (WebSearch/WebFetch the File: page) ONE photo whose licence says Public domain or CC0, download the original to work/lNN_slug/photo.jpg,
   and add `E.photos = [(start, end, "../work/lNN_slug/photo.jpg", "Library of Congress / public domain")]` (2.5–4 s, on the sentence it illustrates).
   Never use a photo without a clear public-domain/CC0 licence. If the host is blocked, skip this step (animation only).
8. Check: `cd tools && PYTHONPATH=episodes python3 build_short.py lNN ../work/lNN_slug stills "TITLE" <6–12 times>` and LOOK at stills.png.
   TITLE = 2–3 words in caps, ≤ 16 chars (e.g. "BEFORE FRIDGES", "1900 SCHOOL"). Fix anything floating, cropped or unreadable.
9. Render: `cd tools && PYTHONPATH=episodes python3 build_short.py lNN ../work/lNN_slug ../videos/lNN_slug.mp4 "TITLE"`.
10. Commit + push the mp4 (pull --rebase first), then vidiq_video_upload url=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/videos/lNN_slug.mp4
11. Draft + publish to FACEBOOK_PAGES 104006921766043 at 21:00 Africa/Casablanca (UTC+00:00) on the first date from today with no "What Life Was Like" short already scheduled at 21:00
    (check vidiq_social_post_list). If the draft returns pacing "too_close", use its suggestedPublishAt. The page owner has given standing permission to publish these without previewing.
    Caption: hook line + 1 surprising fact line + the viewer question + 👇, then #history #historyfacts #didyouknow #oldentimes #whatlifewaslike
12. Move the topic to Done in life_topics.md (with lNN and FB date), delete videos/l*.mp4 older than 7 days, commit, push.
