# Daily run: make one episode and schedule it on Facebook (page Mo3adox)

Series: "History's Dumbest Moments" — funny, TRUE history stories, pixel-art, ~1.5–2.5 min, 16:9, English narration for a US audience.

1. Setup: `bash setup.sh` (installs deps, downloads the free voice model into models/).
2. Pick ONE new topic (see topics.md; never repeat a "Done" topic). Light and funny; no story whose joke is people dying, no mocking living people or religions.
3. Fact-check with web search before writing. Every number and name in the script must be backed by a source; if a story is legend, say "legend says".
4. Write 20–30 short sentences (style: see tools/episodes/*.py and their scripts in git history). Ends with "Follow for more of history's dumbest moments."
   Save as work/epNN_slug/sents.json (a JSON list of strings).
5. Voice: `python3 tools/tts.py am_puck 1.0 work/epNN_slug/vo.wav work/epNN_slug/sents.json`
6. Scenes: copy a file from tools/episodes/ to tools/episodes/eNN.py, change `Ep("...")` to the work folder path, and write one scene per sentence with the kit (people, animals, props, backgrounds in tools/kit.py). Check: `cd tools && python3 episodes/eNN.py stills <times>` then look at stills.png. Fix anything floating, cropped or unreadable.
7. Render: `cd tools && python3 build.py <module> <work folder> ../videos/epNN_slug.mp4` (module must be importable: run from tools/ with episodes on PYTHONPATH).
8. Commit + push the mp4 under videos/, then import it into vidIQ with vidiq_video_upload url=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/videos/epNN_slug.mp4
9. Draft + publish to FACEBOOK_PAGES account 104006921766043 (page "Mo3adox") with publishAt = 23:30 Africa/Casablanca (UTC+00:00) on the FIRST date from today on that has no long episode already scheduled at 23:30 on that page (check with vidiq_social_post_list, statuses scheduled), and an English caption: one hook line, 1–2 lines, a question + 👇, 4–5 hashtags incl. #history #funnyhistory #didyouknow.
   The page owner has given standing permission to publish these episodes without previewing them.
10. Move the topic to "Done" in topics.md, delete videos older than 7 days from videos/, commit, push.

THUMBNAIL (owner, 2027-01-01): Facebook uses the FIRST frame as the thumbnail. The engines no longer fade in from black; after rendering, check frame 0 is not black (`ffmpeg -ss 0 -i X.mp4 -frames:v 1 f.png` and look). For an old mp4: `python3 tools/fix_thumb.py in.mp4 out.mp4 2.0`.
