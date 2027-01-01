# Daily run: FIVE map photos, each with caption + hashtags (owner's request 2026-12-31)
Goal: PREPARE 5 original map infographics a day (US audience, English) and SEND them to the owner in the chat. DO NOT publish or schedule anything: the owner posts them himself, unless he asks otherwise.
Style: the "one map, one question, bold colours" format of big geography pages, always our own design. Never copy another page's image, name or logo.

1. `pip install --break-system-packages matplotlib shapely pyproj pillow` ; `ls maps | tail -5` for the next number mNNN.
2. Pick 5 topics from maps_topics.md (never one in Done): about 4 on US states + 1 on the world or Europe. Mix subjects and use at least 4 different themes.
   No partisan politics, crime, death or health rankings, no religion or race rankings.
3. Get the DATA from a primary or solid source (Census, NOAA, BLS, USDA, USGS, FAA, World Bank, Eurostat...): a value for all 50 states, with its year. Cross-check at least 5 values, the top and the bottom with a second source.
   Never fill gaps from memory or invent numbers. If the full table can't be found, choose another topic.
4. Draw with tools/maps/mapkit.py, `make(spec)`; example: tools/maps/examples/hottest_2026-12-31.py.
   spec: out, region us|world|europe, theme ocean|paper|night|forest|ember|mint, title (string or [line1,line2]), sub, value {name: category},
   colors {category: hex}, labels {name: text} (optional; short text), legend [(hex,text)], fact, fact2, source, nodata, edge (border colour), dots (small countries: names or (lon,lat,category)).
   US names are full state names; world names are Natural Earth's (the tool prints unknown ones). Morocco is always drawn with the Sahara (built in).
   A different layout is welcome: extend mapkit.py.
5. LOOK at every image (Read): no cut or overlapping text, readable on a phone, colours match the legend, the fact line agrees with the map.
6. Caption for each (English): line 1 a hook under 125 characters; 1-2 lines with a surprising, checked fact; a question that makes people name their state/country; then 5 hashtags (#maps #geography + 3 on the topic). No links. Save all five in maps/captions_YYYY-MM-DD.txt.
7. Save the JPEGs as maps/mNNN_slug.jpg; add the 5 topics to Done in maps_topics.md (add new ideas when fewer than 15 are left); delete maps/*.jpg older than 14 days; git pull --rebase; commit; push.
8. Send the 5 JPEGs with SendUserFile, then a reply in Moroccan Darija (Latin letters): for each photo its number and title, and its caption + hashtags in a code block ready to copy.
