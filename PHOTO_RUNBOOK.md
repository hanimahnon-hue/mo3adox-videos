# Daily run: one photo post for the Facebook page Mo3adox

Goal: one English image a day that people comment on: a weird-but-true fact (history, science, animals, geography, inventions).
Format: 1080x1350 (4:5) JPEG, pixel-art scene from the kit + big fact text + an engagement line in the footer.
Tool: `cd tools && python3 photo/card.py ../photos/pNNN_slug.json /tmp/x.png` (spec format in photo/card.py; scenes in photo/scenes.py).

1. `bash setup.sh` (only Pillow is needed for photos).
2. Pick ONE fact from photo_facts.md "Ideas" (or a new one); never a "Done" one. Light, true, surprising; no death/violence jokes,
   nothing about living people or religions, no politics.
3. Fact-check with web search (at least one solid source: encyclopedia, museum, university, major outlet). If it's disputed or a myth, skip it or
   make it a "TRUE OR FALSE?" with the correct answer. Every number on the card must be in the source.
4. Rotate formats (look at the last Done entries):
   - kicker "DID YOU KNOW?"  footer "Did you know this? YES or NO"
   - kicker "TRUE OR FALSE?" footer "TRUE or FALSE? Answer below"  (answer goes in the caption after a blank line: "Answer: ...")
   - kicker "WHICH IS OLDER?" / "GUESS!" footer "Comment A or B"  (answer in the caption)
   Fact text: max ~14 words, key words in *stars* (yellow). Sub line: one short source-backed detail (max ~10 words).
5. Add a scene function to tools/photo/scenes.py (384x216 kit canvas; keep things inside x 12..372; no colons in kit tags, use " - ").
   Write photos/pNNN_slug.json, render, convert to JPEG (quality 92) at photos/pNNN_slug.jpg, and LOOK at it (Read the image):
   nothing cut off, text readable, scene matches the fact.
6. Commit + push. Upload: vidiq_upload_image image=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/photos/pNNN_slug.jpg
7. Draft + publish to FACEBOOK_PAGES account 104006921766043 at 12:00 Africa/Casablanca (UTC+00:00) on the FIRST date from today
   with no photo post already scheduled at 12:00 (check vidiq_social_post_list). If today 12:00 has passed, use tomorrow.
   Caption (English): line 1 = the hook (the fact as a question or a shock line, under 125 chars, no emoji first), 1–2 short lines of context,
   ONE ask ending in 👇 (YES/NO, TRUE/FALSE, A/B), 3–5 hashtags incl. #didyouknow #funfacts + 1–2 topic tags. No links.
   The page owner has given standing permission to publish without previewing.
8. Move the fact to "Done" in photo_facts.md (with pNNN, format), delete photos older than 30 days from photos/, commit, push.
