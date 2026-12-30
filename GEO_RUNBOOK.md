> STOPPED by the owner on 2026-12-30: no more geography shorts. The daily task now makes 5 trending-news map shorts: see NEWS_RUNBOOK.md.

# Daily run: 5 geography shorts for the Facebook page Mo3adox

Format: vertical 1080x1920, 25–40 s, English narration (US audience), map explainer with highlights, captions with *yellow* keywords.
Engine: tools/geo/geomap.py (cairo vector map, fast: ~3 min per short). Example: tools/geo/examples/africa_true_size.json.

1. `bash setup.sh` and `pip install --break-system-packages -q cairocffi`.
2. Pick 5 NEW topics (geo_topics.md; never a "Done" one). Fact-check every number/name with web search.
3. Per short: write 7–11 short sentences in work/geoNN/sents.json (end with a question or "Follow for more maps").
   HOOK RULE (owner, 2026-12-29): sentence 1 is ALWAYS an intriguing QUESTION that makes the viewer stay to the end for the answer,
   and the answer comes only later in the video (not in sentence 1). Examples: "Which river crosses the Equator twice?",
   "Why is it already 6 p.m. in one part of Russia when it's 8 a.m. in another?", "Where did 90% of this lake go?".
   Show the question as a TITLE on screen in shot 1 (plus the caption) so it reads without sound. The FB caption's title line is the same question.
   Voice: `python3 tools/tts.py am_michael 1.1 work/geoNN/vo.wav work/geoNN/sents.json` (writes vo.json timings).
4. Write work/geoNN/scene.json: one shot per sentence (start/end from vo.json). Every country/state named in the narration
   gets a region highlight on that beat (see geomap.py docstring: region, pin, dot, path, line, number, title, caption, card;
   region "moveTo" slides a country at true size; groups like "@africa"). Country names follow data/countries.json
   (e.g. "United States of America", "W. Sahara", "Dem. Rep. Congo").
   Morocco: always draw Morocco and W. Sahara together in the same colour (never a border line between them on a highlight).
5. Check: `python3 tools/geo/geomap.py stills work/geoNN/scene.json work/geoNN/sheet.png <times>` and look at it.
6. Render: `python3 tools/geo/geomap.py work/geoNN/scene.json videos/geo_slug.mp4`.
7. Push the mp4s, import each with vidiq_video_upload url=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/videos/geo_slug.mp4
8. Schedule each on FACEBOOK_PAGES account 104006921766043 into the FIRST FREE slots among 13:00, 17:00, 20:00, 22:00 and 01:00 (next date), max 5 geo shorts a day (owner, 2026-12-28)
   Africa/Casablanca (UTC+00:00), from today on (check vidiq_social_post_list for already scheduled posts). Caption in English:
   title line with 1–2 emoji, 2–3 short lines of facts, a question with 👇, 4–6 hashtags incl. #geography #maps #didyouknow.
   The page owner has given standing permission to publish without previewing.
9. Add the 5 topics to "Done" in geo_topics.md, commit, push.
