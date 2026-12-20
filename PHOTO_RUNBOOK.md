# Daily run: one photo post for the Facebook page Mo3adox

Goal: one English A/B/C QUIZ image a day that people comment on (owner's choice since p003; the old fact cards did not work).
Topics: weird-but-true facts (history, science, animals, geography, inventions) turned into a multiple-choice question.
Format: 1080x1350 (4:5) JPEG: red "QUICK QUIZ" header, big question, pixel scene strip, 3 answer boxes A/B/C, footer "Comment A, B or C".
Tool: `cd tools && python3 photo/quiz.py ../photos/pNNN_slug.json /tmp/x.png` (spec format in photo/quiz.py; scenes in photo/scenes.py).
(photo/card.py is the old fact card; do not use it unless the owner asks.)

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
   Caption (English), like p003: line 1 = the question + "Most people get this wrong" (under 125 chars, no emoji first),
   blank line, "A) ..." "B) ..." "C) ..." on 3 lines, blank line, "No Googling! Comment A, B or C 👇",
   then ".", ".", "." on 3 lines, then "Answer: X) ... " + one source-backed sentence, then 3–5 hashtags incl.
   #didyouknow #funfacts #quiz + 1–2 topic tags. No links.
   The page owner has given standing permission to publish without previewing.
8. Move the fact to "Done" in photo_facts.md (with pNNN, options, which letter was right), delete photos older than 30 days from photos/, commit, push.
