# Daily run: 1 USA news video + 4 photo maps for the Facebook page "Coiffeur sgogo agadir" (via Metricool)

OWNER UPDATE 2026-12-31 (replaces the 5-videos-a-day plan below): from 2027-01-01, every day = ONE map video about USA news + FOUR photo maps, posted automatically.
- VIDEO (1): the best USA news story of the day, made with steps 1-6 below. Slot 19:00. Read "5 videos" below as "1 video".
- PHOTO MAPS (4): follow MAPS_RUNBOOK.md steps 1-7 (topics, verified data, mapkit, LOOK, caption + 5 hashtags) with these differences:
  4 maps, not 5; they ARE scheduled on this page (its "do not publish" rule is for the Mo3adox page only); the footer must not say MO3ADOX: put "brand": "" in the spec;
  captions in maps/captions_coif_YYYY-MM-DD.txt; add the topics to Done in maps_topics.md with "(Coiffeur page)". That list is shared: never reuse a Done topic.
  Schedule: createScheduledPost, facebookData {"type":"POST"}, media = https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/maps/<file>.jpg, slots 21:30, 00:00, 02:00, 04:00.
  STYLE the owner approved on 2026-12-31 ("khdam b7al hado"): maps/m001 to m005: big title, one bold map, value on every state, side chips or a table for small states, colour legend, one surprising fact.
  Examples for this page: tools/maps/examples/coif_2026-12-31.py (m006-m009; option small={state:text} = table for states too small to label).
- METRICOOL LIMIT: on 2026-12-31 the 19:00 post failed with "You have reached your Metricool account limit" after 20 posts published in December. createScheduledPost still ACCEPTS posts over the limit; they only fail at publishing time.
  So at the start of each run call getScheduledPosts for the last 2 days and look for status ERROR. If the limit is reached, still make everything, send the video, the 4 JPEGs and the captions
  in the chat (SendUserFile + SendUserMessage) so the owner can post them by hand, and tell him plainly. Never buy or upgrade.

## Original plan (2026-12-30), video steps still valid

Owner request (2026-12-30): stop the Barber Stories; instead research Google Trends every day and make 5 shorts a day in the MAP style, US audience, English,
posted automatically without previewing. The page is for monetization: original work only.

1. `bash setup.sh`, `pip install --break-system-packages -q cairocffi`. `git pull --rebase` first.
2. Trends: WebFetch `https://trends.google.gg/trending?geo=US` (live list; trends.google.com gives an old copy and the shell cannot reach it), and WebSearch (extended)
   "Google Trends trending searches today United States <date>". Then find the MAP ANGLE behind a trend: the best shorts explain the "why / where" behind what people search
   (power grid emergency -> "Why does Texas have its own power grid?"; California rain -> "Can a river flow through the sky?").
   Mix: about 3 straight from the trends list, up to 2 from the week's buzz (weather, space, records, new state rankings, holidays, travel, sports geography).
   Do NOT repeat a topic in coif_topics.md, nor a story in news_topics.md / geo_topics.md Done (other pages of the same owner).
   NEVER: deaths, crime, disasters with victims, wars/attacks, elections or partisan fights, health advice, private people, rumors.
3. Fact-check every sentence with 2 reputable sources (WebFetch the pages). Neutral, no speculation, dates on numbers that change.
4. Script: 8-10 short sentences, 28-42 s. Sentence 1 = intriguing QUESTION, also the TITLE in shot 1; the answer comes later. Last = question to the viewer + "Follow for more maps."
   Reference specs: tools/geo/examples/specs_2026-12-30_coif.py (copy its header helpers; new file specs_<date>_coif.py; `python3 <specs> sents|scene <slug>` writes work/coif_<slug>/).
   Voice: `python3 tools/tts.py am_michael 1.1 work/coif_<slug>/vo.wav work/coif_<slug>/sents.json </dev/null`. Every place named is highlighted on its beat.
5. Look = dark earth theme, no watermark. ALWAYS: `export GEO_THEME=night GEO_BRAND=""` before geomap.py.
   Stills: `python3 tools/geo/geomap.py stills work/coif_<slug>/scene.json sheet.png <times>` -> LOOK, fix cut labels and overlaps.
   Render 2 at a time in the background: `python3 tools/geo/geomap.py work/coif_<slug>/scene.json videos/coif_<slug>.mp4`. Check duration, sound and a few frames.
   Map engine only: no photos, logos, footage or other creators' videos. Do not copy the private "Kaz" skill engine into this public repo.
6. Commit and push the mp4s and specs, then schedule with Metricool createScheduledPost: blogId 9324578, network facebook, facebookData {"type":"REEL","title":...}, autoPublish true,
   media = https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/videos/coif_<slug>.mp4, timezone Africa/Casablanca.
   Slots (Casablanca; US afternoon and evening): 19:00, 21:30, 00:00, 02:00, 04:00 (the last three = next date). getScheduledPosts first, one post per slot, max 5 a day.
   Posts marked draft are old barber videos the owner stopped: leave them as drafts, they do not occupy a slot.
   Caption: question + 1-2 emoji, 2-3 short fact lines, "Sources: ...", a question with 👇, 4-6 hashtags incl. #maps #usa #didyouknow.
7. Add the topics to coif_topics.md Done (date, slug, slot, sources), delete videos/coif_* and videos/b* older than 7 days, `git pull --rebase`, commit, push.
Quality over count: skip a video that is not good or not checkable and say so. No vidIQ credits, buy nothing.

THUMBNAIL (owner, 2027-01-01): Facebook uses the FIRST frame as the thumbnail. The engines no longer fade in from black; after rendering, check frame 0 is not black (`ffmpeg -ss 0 -i X.mp4 -frames:v 1 f.png` and look). For an old mp4: `python3 tools/fix_thumb.py in.mp4 out.mp4 2.0`.
