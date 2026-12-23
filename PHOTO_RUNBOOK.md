# Daily run: THREE photo posts for the Facebook page Mo3adox (owner's request 2026-12-23)

Goal: 3 posts a day: 2 English A/B/C QUIZ images + 1 GUESS THE COUNTRY silhouette (see section G below). Quiz = that people comment on (owner's choice since p003; the old fact cards did not work).
Topics: weird-but-true facts (history, science, animals, geography, inventions) turned into a multiple-choice question.
Format: 1080x1350 (4:5) JPEG: red "QUICK QUIZ" header, big question, pixel scene strip, 3 answer boxes A/B/C, footer "Comment A, B or C".
Tool: `cd tools && python3 photo/quiz.py ../photos/pNNN_slug.json /tmp/x.png` (spec format in photo/quiz.py; scenes in photo/scenes.py).
(photo/card.py is the old fact card; do not use it unless the owner asks.)

1. `bash setup.sh` (only Pillow is needed for photos).
2. Pick ONE fact from photo_facts.md "Ideas" (or a new one); never a "Done" one. Light, true, surprising; no death/violence jokes,
   nothing about living people or religions, no politics.
3. Fact-check with web search (at least one solid source: encyclopedia, museum, university, major outlet). If it's disputed or a myth, skip it or
   pick another fact. Every number in the caption's answer must be in the source.
4. Quiz: question max ~12 words, key words in *stars* (yellow); exactly 3 short options (1-3 words each), ONE correct.
   The right answer should be surprising, with a tempting "obvious" wrong option (e.g. Egypt vs Sudan for pyramids).
   Vary which letter is right (not always B; check the last Done entries). Kicker "QUICK QUIZ" (or "ONLY 1% GET THIS").
5. Add a scene function to tools/photo/scenes.py (384x216 kit canvas; only y 64..192 shows on the quiz card; keep things inside
   x 12..372; never give the answer away in the scene; no colons in kit tags, use " - ").
   Write photos/pNNN_slug.json, render, convert to JPEG (quality 92) at photos/pNNN_slug.jpg, and LOOK at it (Read the image):
   nothing cut off, text readable, scene matches the fact.
6. Commit + push. Upload: vidiq_upload_image image=https://raw.githubusercontent.com/hanimahnon-hue/mo3adox-videos/main/photos/pNNN_slug.jpg
7. Draft + publish to FACEBOOK_PAGES account 104006921766043. Photo slots (Africa/Casablanca, UTC+00:00) = 15:30, 18:30 and 02:00
   (US 10:30 am, 1:30 pm, 9 pm ET; spaced between the video slots so vidIQ's pacing check does not flag them). Fill the FIRST free photo slots from now on (check vidiq_social_post_list; one post per slot,
   never a slot in the past). Put the GUESS post in the 02:00 slot when it is free. If a draft comes back with pacing "too_close", use its suggestedPublishAt.
   Caption (English), like p003: line 1 = the question + "Most people get this wrong" (under 125 chars, no emoji first),
   blank line, "A) ..." "B) ..." "C) ..." on 3 lines, blank line, "No Googling! Comment A, B or C 👇",
   then ".", ".", "." on 3 lines, then "Answer: X) ... " + one source-backed sentence, then 3–5 hashtags incl.
   #didyouknow #funfacts #quiz + 1–2 topic tags. No links.
   The page owner has given standing permission to publish without previewing.
8. Move the fact to "Done" in photo_facts.md (with pNNN, options, which letter was right), delete photos older than 30 days from photos/, commit, push.

## G. Guess the country (1 a day)
Tool: `cd tools/geo && python3 photo.py spec.json ../../photos/pNNN_guess_slug.png` with
{"kind":"guess","name":"<country as in tools/geo/data/countries.json>","hint":"Hint: <one short true clue>","color":"orange"}
(the shape must be recognisable but not trivial; avoid disputed territories; Morocco is always drawn with W. Sahara). Convert to JPEG, LOOK at it.
Caption: "Can you name this country from its shape? Only 1 in 10 can 🤔" / blank / hint line / "Comment your answer 👇" / ".", ".", "." /
"Answer: <country> + one source-backed fun fact" / #geography #maps #quiz #didyouknow. Log it in photo_facts.md Done as "pNNN GUESS <country>".
