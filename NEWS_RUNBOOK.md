# Daily run: 5 trending-news map shorts (world + USA) for the Facebook page Mo3adox

OWNER UPDATE 2026-12-30 (replaces the 2-a-day plan below): from 2026-12-31 on, make 5 trending-news map shorts a day,
a MIX of world and US stories (about 2–3 US + 2–3 world; English, US audience), and NO more geography shorts (geo task converted, geo posts cancelled).
Post them the SAME day in the slots 13:00, 17:00, 20:00, 22:00 and 01:00 (next date) Africa/Casablanca, one per slot, max 5 a day
(a slot already past: use the next free slot of the day, at least 30 min from now). Everything else below still applies (rules, safety list,
fact-checking with 2 reputable sources, question hook, map engine only). Where it says 2 stories / 15:00 and 21:00, read 5 stories / the 5 slots above.
For world stories also search world news (AP, Reuters, BBC, Al Jazeera English, NPR world) for the last 24–36 h. If fewer than 5 safe, checkable stories exist, make fewer and say so.

Owner request (2026-12-30): every day, find the latest US news that is creating buzz, make a short on it and post it the SAME day.
2 shorts a day, US audience, English, posted at 15:00 and 21:00 Africa/Casablanca (same time convention as GEO_RUNBOOK / the other Mo3adox posts).
Format: same as the geo shorts (tools/geo/geomap.py, 1080x1920, 25–40 s, voice tools/tts.py am_michael 1.1), a map explainer of the story.

1. `bash setup.sh` and `pip install --break-system-packages -q cairocffi`.
2. Find candidates: WebSearch (mode extended) for what is trending in US news in the last 24 hours (e.g. "trending news today US", Google Trends US,
   AP / Reuters / NPR / ABC / CBS / NBC top stories). Pick 2 stories that:
   - happened or broke in the last ~36 hours and are widely covered (at least 2 reputable outlets),
   - have a clear place to show on a map (a state, city, country, route, region) and numbers you can check,
   - are NOT in news_topics.md Done.
   NEVER pick: deaths, killings, crime, shootings, disasters or accidents with victims, wars/attacks, terrorism, elections, candidates or partisan fights,
   medical/health advice, a private person, rumors, or anything where facts are still unclear. Good: weather/space events, records, discoveries,
   economy/prices, travel, infrastructure, sports results, science, a new law already passed (stated neutrally), geography in the news.
3. Fact-check every sentence against at least 2 reputable sources (WebFetch the articles). Neutral tone, no opinions, no speculation. Say "as of <date>" if numbers may change.
4. Script: 7–11 short sentences in work/news_<slug>/sents.json. Sentence 1 is ALWAYS an intriguing QUESTION (see GEO_RUNBOOK hook rule) and is shown as a TITLE in shot 1.
   Last sentence: a question to the viewer + "Follow for more maps." Write scenes like GEO_RUNBOOK step 4 (every place named highlighted on its beat;
   ship element available; NUM / CARD for figures). Draw everything with the map engine: no photos, logos or footage from news outlets or other creators.
5. Stills: `python3 tools/geo/geomap.py stills ...` and LOOK at them; fix overlaps. Render: `python3 tools/geo/geomap.py work/news_<slug>/scene.json videos/news_<slug>.mp4`
   (render the 2 in parallel in the background with nohup and wait; one render can take ~5–8 min).
6. Push the mp4s, import each with vidiq_video_upload url=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/videos/news_<slug>.mp4
7. Schedule on FACEBOOK_PAGES account 104006921766043 today at 15:00 and 21:00 (if 15:00 has already passed, use the next free time today at least
   30 min from now and before 21:00; if both are past, post now-ish and at the next free evening time). Check vidiq_social_post_list first; if a draft returns
   pacing "too_close", use its suggestedPublishAt as long as it is still today. Never more than these 2 news shorts a day.
   Caption (English): the question as title line with 1–2 emoji, 2–3 short fact lines, "Source: <outlet names>", a question with 👇,
   hashtags #news #usa #maps #didyouknow + 1–2 topic tags. The page owner has given standing permission to publish without previewing.
8. Add both stories to news_topics.md Done (date, slug, FB time, sources), delete videos/news_* older than 7 days, git pull --rebase, commit, push.

THUMBNAIL (owner, 2027-01-01): Facebook uses the FIRST frame as the thumbnail. The engines no longer fade in from black; after rendering, check frame 0 is not black (`ffmpeg -ss 0 -i X.mp4 -frames:v 1 f.png` and look). For an old mp4: `python3 tools/fix_thumb.py in.mp4 out.mp4 2.0`.
