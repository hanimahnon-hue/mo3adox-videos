# Daily run: one "What Life Was Like" short from REAL archive footage (page Mo3adox)

The page owner wants REAL old film footage (not drawings): how ordinary people lived in the past (school, jobs, homes, food, cities, travel, fun).
Vertical 1080x1920, 40-58 s: archive film in the middle, big subtitles below, English narration (US audience), film's own sound low underneath.
Reference: work/l01_duckcover/ (cuts.json, sents.json) and tools/build_archive.py.

1. Setup: `bash setup.sh`.
2. Find ONE public-domain film on archive.org that is not in life_topics.md Done. Best: the Prelinger collection (collection:prelinger) or U.S. government films.
   Search: curl "https://archive.org/advancedsearch.php?q=collection%3Aprelinger+AND+subject%3A%28school%29&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&fl%5B%5D=licenseurl&rows=20&output=json"
   Check the item: curl https://archive.org/metadata/<id> -> licenseurl must say publicdomain (or the film is a U.S. federal government work, or published in the U.S. before 1930). If not clear, pick another film.
   Download the best .mp4 (or .mpeg) to work/lNN_slug/raw.* in its own folder, then make a clean copy:
   `ffmpeg -i raw.mp4 -vf "scale=640:480,setsar=1" -c:v libx264 -crf 16 -c:a aac film.mp4` (use the real display aspect; 4:3 for most old films).
3. Watch it: contact sheets with timestamps (`ffmpeg -i film.mp4 -vf "fps=1/5,scale=192:144,drawtext=...:text='%{pts\:hms}',tile=10x12" -frames:v 1 sheet.jpg`), then 1-second sheets of the parts you want. LOOK at them.
4. Fact-check with web search: what the film is, who made it, the year, and every fact in the script.
5. Script: 12-15 short sentences, 100-130 words. Sentence 1 = the most surprising thing, shown on screen. Each sentence describes what that clip SHOWS.
   Second-to-last = a question to the viewer. Last = "Follow for more of what life was like." Save sents.json.
   Add value (story, context, facts): never just re-post the film; that is what keeps it monetizable on Facebook.
6. Voice: `python3 tools/tts.py am_michael 1.12 work/lNN_slug/vo.wav work/lNN_slug/sents.json` -> dur must be <= 56.
7. cuts.json: {"film": "../work/lNN_slug/film.mp4", "credit": "Footage: <Title> (<year>), <maker>. Public domain.", "clips": [one start second per sentence], "film_volume": 0.12}
8. Check: `cd tools && python3 build_archive.py ../work/lNN_slug stills "TITLE"` (one still per sentence) and LOOK: each still must match its sentence. Fix starts until they do.
   TITLE = 2-3 words caps, <= 16 chars (e.g. "SCHOOL IN 1951").
9. Render: `cd tools && python3 build_archive.py ../work/lNN_slug ../videos/lNN_slug.mp4 "TITLE"`. Look at 2 frames of the mp4.
10. Commit + push the mp4 (pull --rebase first; keep it < 90 MB), vidiq_video_upload url=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/videos/lNN_slug.mp4
11. Draft + publish to FACEBOOK_PAGES 104006921766043 at 21:00 Africa/Casablanca (UTC+00:00) on the first date with no "What Life Was Like" short at 21:00
    (vidiq_social_post_list). If the draft returns pacing "too_close", use its suggestedPublishAt. Standing permission: publish without previewing. Do not buy the vidIQ captions/pause edits.
    Caption: hook line + 1 surprising fact + the viewer question + 👇 + "Real footage: <film> (<year>), public domain." + #history #vintage #oldfootage #didyouknow #whatlifewaslike
12. Add the film to Done in life_topics.md (lNN, archive.org id, FB date). Delete videos/l*.mp4 older than 7 days. Commit, push.

THUMBNAIL (owner, 2027-01-01): Facebook uses the FIRST frame as the thumbnail. The engines no longer fade in from black; after rendering, check frame 0 is not black (`ffmpeg -ss 0 -i X.mp4 -frames:v 1 f.png` and look). For an old mp4: `python3 tools/fix_thumb.py in.mp4 out.mp4 2.0`.
