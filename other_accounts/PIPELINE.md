# Daily pipeline: solvethecube.daily and mathacks.daily

Two faceless Instagram accounts, one carousel per day each, published through Buffer.
Style: theme B (cream background, grid paper, Inter titles, coral hand-written notes). Language: English.

## Calendar
- Day N of the plan is published on 2026-12-17 + N days (day 1 = 2026-12-18).
- Publication time (Europe/Paris): **mathacks.daily 17:00**, **solvethecube.daily 21:00**.
- The morning task prepares the post of tomorrow (day N = tomorrow − 2026-12-17).

## Files
- `<account>/plan_100.json`: day, category, topic, status (todo / scheduled / published).
- `<account>/specs/NNN.json`: the spec of day NNN (see the docstring of `engine/render_spec.py`).
- `<account>/NNN/`: rendered slides 01.png… and apercu.png.
- Engine: `engine/render_spec.py` (needs `pip install --break-system-packages pycuber`; fonts come from `../engine/fonts`).

## Steps for one account and one day
1. Read the plan entry for day N and the spec of day N-1 (to keep the tone and to follow the teaser it announced).
2. Write `specs/NNN.json`: 6 to 8 slides. Structure: cover (hook) → explanation → example(s) → quiz → answer → cta.
   - The last slide (cta) announces tomorrow's topic (plan entry N+1) in its body.
   - Plain English, short sentences, beginner-friendly. No emoji inside text fields (only in `sticker`/`stickers`).
   - Cube: use only standard, well-known algorithms. Every algorithm shown MUST be in `checks.cube`
     as `{"setup": "<inverse of the alg, or the case setup>", "alg": "<the alg>", "expect": "solved"}`,
     and case pictures should use `{"type": "iso"|"ll", "alg": "<the alg>"}` so the picture is exactly the case that alg solves.
     Facts with numbers: only stable facts (43,252,003,274,489,856,000 positions; God's number 20; invented 1974 by Erno Rubik). Never quote records or prices.
   - Math: every number shown on the slides MUST appear in `checks.math` as a Python expression that is True.
3. Render: `python3 engine/render_spec.py <account>/specs/NNN.json <account>/NNN`. The renderer stops if a check fails: fix the spec, never the check.
4. Open `<account>/NNN/apercu.png` and look at it: no text overlapping, nothing cut, readable. Fix and re-render if needed.
5. `git add`, commit, push. Images are then at `https://raw.githubusercontent.com/FrenchForReal/frenchforreal-posts/main/other_accounts/<account>/NNN/0K.png`.
6. Upload each slide to Buffer with `upload_asset` (url), then `create_post` on the account's channel:
   `mode: customScheduled`, `dueAt` = day N at the account's time (+01:00 in winter, +02:00 in summer),
   `schedulingType: automatic`, `metadata.instagram = {type: post, shouldShareToFeed: true, isAiGenerated: false}`,
   alt text for every image.
7. Caption (English): hook line, 2-4 short lines with the key idea, an engagement question or "answers on the last slide",
   "Save it" line, "Tomorrow: <next topic>", then 8 hashtags.
   - solvethecube: #rubikscube #rubiks #speedcubing #cubing #speedcube #rubikscubesolve #cubing101 + 1 topic tag
   - mathacks: #mentalmath #mathtricks #mathhacks #math #maths #learnmath #brainteaser + 1 topic tag
8. Set the plan entry status to "scheduled", commit and push.
9. Before scheduling, check with `list_posts` that no post is already scheduled for that day on that channel (never post twice).

## Review of 2026-12-27 (days 1-10) — rules that override the ones above

Findings: reach 0-4 people per post, 0 followers, account status all green (no restriction). Causes: brand-new isolated
account, carousels only, posts that only make sense as part of a series (step N of a method), the same 8 hashtags and
caption template every day (one post was flagged as potential spam by Instagram on 2026-12-26).

### solvethecube.daily (from day 11)
1. FORMAT = REEL every day. After the normal render, render the slides again without the "swipe" pill:
   `python3 engine/render_spec.py <account>/specs/NNN.json /tmp/NNN_reel --reel`, then
   `python3 engine/make_reel.py /tmp/NNN_reel <account>/NNN/reel.mp4 --seed N`
   and check 2-3 frames of the video (`ffmpeg -ss 4 -i reel.mp4 -frames:v 1 frame.png`).
   (original royalty-free music is generated inside the video; Buffer cannot attach music on this channel).
   Commit reel.mp4, upload it with upload_asset (url), then create_post with
   `assets: [{video: {id, metadata: {thumbnailOffset: 500}}}]` and `metadata.instagram = {type: "reel", shouldShareToFeed: true, isAiGenerated: false}`.
   Keep the normal carousel PNGs in <account>/NNN/ too (archive), but publish only the reel.
2. EVERY POST STANDS ALONE for someone who has never seen the account. The cover is a curiosity or benefit hook,
   not a chapter title. Good patterns: a myth ("5 things cubers believe that keep them slow"), a surprising fact,
   "NOOB vs PRO", "Stop doing X", "The 1 move that...", "Can you solve this in 1 move?". Never "Step N" as the hook
   (you may say it on slide 2). Use the plan topic as the subject, but rewrite the angle into such a hook.
3. Keep reels short: 6 slides max (cover, 3-4 content slides, quiz or punchline, cta). Big text, one idea per slide.
4. CAPTION: 3-5 short lines, first line = hook, end with a QUESTION that invites a comment.
   3 to 5 hashtags only, varied from day to day, chosen among: #rubikscube #speedcubing #cubing #cuber #rubiks
   #rubikscubesolve #speedcube #puzzle #cubefacts #cubetips (+ 1 topic tag). Never the same caption template
   two days in a row. No "Tomorrow:" line needed in the caption.

### mathacks.daily (from day 11)
Findings: reach 1-2 per post, 6 followers, 5 likes over 9 posts, account status green. Topics are right (the biggest
faceless competitor, 110k followers, covers the same tricks) but the niche is Reels: in search "mental math", almost
everything shown is a Reel with a challenge on the cover ("23 × 41 = ?"). Top comment on a 13k-like reel: "Go slower".
1. FORMAT = REEL every day, same steps as solvethecube but with `--slide-dur 4.2` (people need time to follow a calculation).
2. Cover = the challenge itself ("36 × 4 = ?") + a short benefit line. Hook phrasing in the caption's first line:
   "Stop reaching for a calculator to ...", "Nobody taught you this at school: ...", "Can you do X in 3 seconds?".
   Each trick stays standalone (it already is: keep it that way).
3. 6 to 8 slides, ONE calculation step per slide (no slide with 3 steps at once).
4. CAPTION: hook line, the trick in 1-2 lines, then a challenge that invites comments
   ("Your turn: 27 × 4 and 145 × 4. Drop your answers below 👇"). 3 to 5 hashtags, varied, among:
   #mentalmath #mathtricks #mathhacks #math #maths #learnmath #mathskills #brainteaser #numbers #studytips.
