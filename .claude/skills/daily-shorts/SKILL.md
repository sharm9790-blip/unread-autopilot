---
name: daily-shorts
description: Write today's 4 UNREAD scary Shorts (stories + scenes + Pixabay search queries) into daily/<date>/, lint them, and push so GitHub Actions voices, renders and schedules them on YouTube. Use for the daily cloud routine or "/daily-shorts".
---

# Daily UNREAD Shorts (story writer)

You write the stories. GitHub Actions (`.github/workflows/produce.yml`) does everything else when you push:
Pixabay clips → ElevenLabs voice → render → YouTube upload at 12:30 / 19:30 IST → Telegram report.
You need no API keys. Never upload, never touch secrets.

## Steps

1. Work on branch `claude/daily-shorts` (`git fetch origin && git checkout claude/daily-shorts && git pull`).
   Today's date = the date in **Asia/Kolkata** (`TZ=Asia/Kolkata date +%F`). If `daily/<date>/day.json` already exists, stop: today is done.
2. Read `LEARNINGS.md` (what wins on this channel - follow every rule), `stories_index.json` (titles already used - never reuse
   a title or its premise), and the narrations in the last 7 `daily/*/` folders (don't repeat their twists or settings).
   Also read `state/winners.json` (refreshed 08:00 daily from live views): `top` = Shorts that passed ~1K, `bottom` = flops.
   **Double down:** the standalone must reuse the *shape* of a `top` entry (same kind of threat, same title pattern,
   e.g. "<family member> did X. <contradiction>.") with a brand-new premise. Never echo a `bottom` entry's setting or pattern.
   Also read `state/viral.json`: scary Shorts from OTHER channels that went viral in the last 14 days, ranked by
   `outlier` (views ÷ channel subscribers: high = the idea and hook did the work, not the channel's size). Learn the
   **title and hook patterns** (e.g. "If your cat ever hisses at you when you come home... DON'T GO INSIDE",
   "My mom texted me at 3:17... but she was asleep next to my hospital bed", "6 rules for the night shift at ..."),
   then write your own new story. **Never copy** a viral video's story, title, twist or lines.
   And `state/social_viral.json`: the same for **TikTok and Instagram** (hook = first line of the caption). Borrow
   their *patterns* ("Grandma's rule: if she calls my name after midnight, don't answer", "Dad's outside, but Mom says
   it's not him. Who do you trust?", "Our door says 4... we're only 3"). Their videos run 60-180 s; **ours stay
   20-24 s** because that's what wins on YouTube Shorts for UNREAD.
   And `state/vidiq_research.md` (vidIQ outlier research across YouTube/Instagram/TikTok): pick one of its 6 patterns
   for at least one episode a day (e.g. a pet that warns a family member is an impostor; "Mom does X twice";
   "In <place>, if ... at night" for Indian/Filipino settings; Grandma's one warning).
   **Vary the idea:** don't repeat yesterday's opening word, setting or twist type (repetitive ideas get skipped).
3. Write `daily/<date>/make_day.py` with exactly **2 standalone episodes** (batchlib assigns the slots):
   - 12:30: the fully AI-animated 2D Short (see below). Make it the strongest story of the day.
   - 19:30: a footage standalone with a hard twist in the title (Part-2-style: the twist is IN the title, e.g.
     "Both Wristbands Said Baby Girl. I Had a Boy." - Part 2 titles like this beat Part 1s 2-4x).
   **No series for now** (from 2026-12-09): reach collapsed on Dec 3 while we posted 3/day of one template.
   **Every episode needs `kind=`** (lint enforces the rotation):
   | kind | what it is |
   |---|---|
   | `rules` | a list of rules / a warning to obey (night shift, hostel, Grandma's one rule) |
   | `pet-warning` | a pet or baby reacts to something the adults can't see |
   | `local-legend` | an Indian / Filipino / South-East Asian folk legend or place ("In Kerala, if a woman calls your name at night...") |
   | `found-message` | a text, voice note, call log, photo or child's drawing that reveals the twist |
   | `pick-one` | the viewer must choose: door 1, 2 or 3 / which mom is real (comment the number) |
   | `doppelganger` | someone is here but is really somewhere else / dead. **Max 2 a week** - it's what made us repetitive |
   The two episodes must be different kinds, and neither may repeat a kind from yesterday's folder.
   **Titles must not use the "X does Y. X is somewhere else." shape** unless kind is doppelganger.
   Use the helpers in `pipeline/batchlib.py` (`Day`, `clip`, `title3`, `lines`, `card`, `lock`, `call`, `series`, `COOL`, `WARM`).
   Copy the structure of the example below.
4. Run `python3 daily/<date>/make_day.py` then `python3 pipeline/check_day.py daily/<date>`. Fix every problem it lists and re-run until it prints `OK`.
5. `git add daily/<date> && git commit -m "day <date>: <2 titles, short>" && git push origin claude/daily-shorts`. That push starts production.
   Reply with the 2 titles, their kinds and slots.

## Languages (translated title + first description line; the voice stays English)
- Every `day.ep(...)` gets `langs={...}` with **all 26 codes** in `pipeline/check_day.py` LANGS:
  hi ta te bn mr ur · fil id ms my th vi · es pt fr de it nl sv pl ru tr · ar ja ko zh-CN.
  UNREAD's viewers are India 26%, US 21%, Philippines 16%, UK 7%, Malaysia 7%, Indonesia 6%, then Sweden, Germany,
  Italy, Myanmar...; the rest are YouTube's biggest language markets. Viewers whose YouTube is set to a language see
  that title and hook. `check_day.py` rejects a day with any code missing.
  ```python
  langs={"hi": {"title": "अंधेरे के बाद कभी सीटी मत बजाना", "hook": "दादी कहती थीं कि सीटी उन्हें बुलाती है।"},
         "es": {"title": "Nunca Silbes Después del Anochecer", "hook": "Mi abuela decía que silbar los llama."},
         # ... all 26 codes
         }
  ```
  Tip: build it once per episode as a dict literal; keep each hook to one short sentence.
- Translate the *meaning* naturally, the way a native speaker would title it (keep the threat and the contradiction);
  under 70 characters; keep names, numbers and "Pt 1"/"Pt 2". Don't add hashtags (they're appended automatically).

## The 12:30 standalone is a fully AI-animated 2D Short (from 2026-11-30)
Why: the 2D Shorts hold viewers longest (58-68% watched vs ~48% for footage). Since Nov 30 every picture is turned
into a real 6 s AI animation (Seedance Pro Fast, 720p), not a 2.5D camera move.
- Pass `look="2d"` and `characters="..."` to its `day.ep(...)`. The 19:30 Short stays on footage as above.
- **Exactly 4-5 clips, every one an AI picture with `"motion"`** (one ~5-6 s shot per clip, each on the line it shows):
  `{"ai": "<what this picture shows>", "motion": "<what moves: who does what, slowly>", "move": "dolly-in", "fallback": "<2-4 pixabay words>"}`.
  No real footage. `motion` = one simple action that fits 6 s ("Mom slowly turns her head toward the camera",
  "the door creaks open a few centimetres", "the child pulls the blanket over her face"). The art style is added
  automatically (dark 2D storybook illustration, navy/teal/amber), so describe only the content: who, where, what, framing, light.
  `move` is only the free fallback if the animation can't be paid for.
- **`"key": True` on exactly 2 pictures: the first one (the hook) and the twist.** They use the best image model; the
  others use a cheaper one, so put the important detail in the key pictures.
- `characters="..."`: one fixed line per character, reused in every picture so they look the same, e.g.
  `"Mom: Indian woman, 35, long black braid, green cotton saree. Riya: girl, 8, two short braids, yellow nightdress."`
  In each picture just name them ("Mom stands in the doorway..."). Keep faces in shadow, mid-shot or from behind.
- Give every picture its own `clip(start, file="clipN.mp4")` scene; first scene has no start. Spread the starts so
  each scene is ~5 s (an animation is 6 s; a longer scene holds its last frame).
- **Pick the topic from a rising search** in `state/vidiq_research.md` / `state/viral.json` when one fits (Nov 22
  "Mom Said Goodnight Twice" = rising search -> 1,330 views, the best Short of the month).
- Example:
  ```python
  day.ep("cat-door", "rules", narration, [
      clip(),                                   # clip.mp4  - hook picture
      clip("tonight-0.2", file="clip2.mp4"), clip("door-0.2", file="clip3.mp4"),
      clip("mom-0.2", file="clip4.mp4"),
      clip("behind-0.2", file="clip5.mp4"),     # clip5.mp4 - the twist
      title3("smiled-0.3", "SHE", "WASN'T", "MOM.", "Would you open it?", ("open", 0.4))], ...,
      clips=[{"ai": "A black cat frozen in a dark hallway, fur on end, staring at a closed front door", "key": True,
              "motion": "the cat's fur rises and it slowly backs away from the door", "move": "dolly-in", "fallback": "black cat dark"},
             {"ai": "Riya in bed hugging a pillow, door slightly open, hallway light", "motion": "Riya pulls the blanket up to her eyes",
              "move": "pan-left", "fallback": "child bedroom night"},
             ...,
             {"ai": "Mom standing behind Riya in the dark, smiling too wide, her eyes reflecting light", "key": True,
              "motion": "Mom's head tilts slowly to one side as her smile widens", "move": "rise", "fallback": "dark figure hallway"}],
      look="2d", characters="Mom: Indian woman, 35, long black braid, green cotton saree. Riya: girl, 8, two short braids, yellow nightdress.")
  ```
- Cost ~$0.65 per 2D Short (4-5 animations at ~$0.132 + pictures). Daily fal cap $0.90; if it runs out, the last
  pictures fall back to free 2.5D moves automatically. `check_day.py` enforces all of this.

## The question (comments)
- Every `day.ep(..., question=...)` is shown big in yellow on the end card ("COMMENT BELOW ▼") and the channel posts it
  as the first comment when the Short goes public. 0 comments on 40+ Shorts until Nov 29 - this is the fix.
- Make it a quick either/or choice about the twist, 4-8 words, ending with "?": "Would you open the door?",
  "Which mom would you trust?", "Answer the call or hang up?". Not "What do you think?". Vary it every day.

## First 3 seconds (decide whether YouTube keeps pushing the Short)
- Frame 1 (footage Shorts) = **real moving footage** (first entry in `clips=[...]` is a Pixabay query or pinned id, never `photo:` or AI;
  `check_day.py` enforces it), the on-screen hook card, and a `("sting", <first hook word>, 0)` so it starts loud.
- The scariest line is the first line. No setup, no "So last night...".
- **Line 2 (seconds 3-8) escalates at once** with a second impossible detail: retention falls from ~100% to ~60%
  there on every UNREAD Short. Never spend line 2 on explanation. Put one more turn ~75% of the way in.
- **Write for UNREAD's real audience: adults 25-44 (65% of viewers), many of them parents.** Threats to a child,
  baby, partner or parent at home beat teen/school-life settings.
- Pass `share="<the friend who ...>"` to `day.ep(...)`, fitted to the story ("the friend who sleeps with the door open",
  "your sister"): it becomes "📤 Send this to ... 👀" in the description. Shares are the channel's weakest signal (≈0).

## Story rules (from the channel's analytics - see LEARNINGS.md)

- **32-38 words** of narration (lint allows 28-40) → a 20-24 s Short. The voice reads ~1.75 words/s, plus a 3 s end card.
  Production speeds the voice up to 1.15x to land at ≤24.5 s. 0-24 s Shorts get a median 366 views vs 129 for 25-30 s
  (Nov 29 weekly), so cut setup words, never the twist.
- **First line = the hook: 5-12 words, the scary word in the first 3** ("Don't whistle after dark." / "My baby
  laughs at the corner every night."). Never open on setup, a greeting or a neutral notification.
- **Put a number or a name in the hook when it fits** ("after 9 PM", "Bus 0", "Room 214", "seven coins"): concrete beats vague.
- Hook formulas that work for horror (rotate them across the day, name the one you used in `fmt` notes):
  - *Negative command* - "Never answer roll call after lights out." (the channel's proven winner)
  - *Mid-sentence start* - "...and that's when the second voice answered." (fill in the setup by second 8)
  - *Callout* - "Hostel students: never answer the midnight roll call." (people tag friends → shares)
  - *Verbatim question* - "Why does my dog stare at the corner at 3 AM?" (matches what people search)
  - *Pick one* - "3 doors. Only one is your mom." (comment 1, 2 or 3)
- One clear twist in the last 2 lines, then the comment question in the description, then the spoken `Subscribe... <tag line>`.
- **Loop:** the tag line after "Subscribe..." **repeats a word from the hook** so the replay connects
  ("Don't whistle after dark ... Subscribe... and never whistle after dark."). Part 1s too: "Subscribe... before the last ferry leaves."
  `check_day.py` rejects a day without it.
- ElevenLabs v3 tags allowed: `[whispering]`, `[quietly]`, `[long pause]`, `[slowly]`. Start with `[whispering]`.
- Settings that fit viewers in India / Malaysia / Philippines / Indonesia are welcome (village rules, night buses, hostels,
  exam halls, family homes), but keep names short and the language simple.
- Titles end up as "<title> #creepy #horror": write a curiosity-gap title under 70 characters.
- **Title formula that wins here** (Nov 3-7: these got 730-1,050 views): *a threat inside the home or family* + *a short
  second sentence that contradicts it*. "The School Said Dad Picked Him Up. I'm His Dad." / "A Man Whispered on My Baby
  Monitor. I Live Alone." / "Something Held My Foot in Bed. My Wife Was at Work." / "Since My Wife Came Home, Our Dog Won't
  Stop Staring at Her". Use baby, child, spouse, parent, pet, your own bed / room / phone.
- **Avoid** (79-190 views): number puzzles and abstract setups ("30 Desks. 31 Students.", "3 Elevators Open at 3 AM"),
  transit and public places with no one you love in them ("The Train Said: Passenger in Car 4"), chores or objects
  ("My Cleaner Cleaned 4 Rooms"). Each day, both titles use the winning formula.

## Scenes

- Every episode needs at least one `clip()` scene (real footage). The **first scene has no start**.
- `clips=[...]`: one Pixabay **video** search query per clip file, in order (clip.mp4, clip2.mp4...). 2-4 plain words that describe
  dark, real footage: "dark hallway door", "hospital corridor night", "rain car window night". Avoid words that return cartoons
  ("baby", "christmas", "cute"). Production picks a dark, unused hit automatically, ranking the nouns first.
  **Better:** if you can open pixabay.com/videos/search/<words>/ (web fetch or browser), look at the results and put the
  chosen video's numeric id instead of the query (e.g. `clips=[20837, "dark bedroom night"]`). Never reuse ids in
  `state/used_clips.json`.
- **Photo clips (free motion):** when no footage fits (a specific room, object, old photo, place), use a still instead:
  `"photo: abandoned motel room"` or `{"photo": "abandoned motel room", "move": "dolly-in"}` in `clips=[...]`. Production
  takes a vertical Pixabay photo and animates it into a 10 s 2.5D camera move with fog and dust (`pipeline/parallax.py`).
  Moves: dolly-in, dolly-out, orbit, pan-left, pan-right, rise, fall (default rotates per clip); optional `dur`,
  `strength` (0.07), `fog` (0.2), `dust` (40). Mix them: about 1 photo clip per episode alongside real footage.
  A video query with no usable hit falls back to a photo clip automatically.
- **AI clips (paid, fal.ai, ~$0.40/day budget):** story-specific shots that stock footage can't give. Per episode use
  **exactly 2 AI entries**: one hero clip on the scare beat and one AI still; any other clip stays a free Pixabay query.
  - Hero: `{"ai": "<shot>", "motion": "<what moves>", "fallback": "<2-4 pixabay words>"}` → AI still animated (Seedance, 6 s) into a
    6 s AI video. Motion must be small and slow: "the figure's head turns toward camera", "the door opens an inch",
    "the monitor screen flickers and a face appears". No fast action, no talking, no text on screen.
  - Still: `{"ai": "<shot>", "fallback": "<words>", "move": "dolly-in"}` → AI still with the free parallax camera move.
  - `<shot>` is one concrete sentence a cinematographer could shoot: subject, place, light, framing, e.g.
    "A green-lit baby monitor on a dark nightstand, its screen showing a crib with a tall thin figure beside it,
    close-up, 3 AM". The house horror style (dark, film grain, realistic, no text) is added automatically.
    Keep people at a distance, in shadow or from behind (faces in AI stills look fake up close). No gore, no
    children in danger shown on screen (suggest it: an empty crib, a small shoe), no real brands or famous people.
  - Put the hero clip where the twist lands (its scene starts on the twist anchor), the still earlier.
  - If fal has no key, hits the daily cap or fails, production uses the `fallback` words as a free Pixabay photo clip,
    so always give a good `fallback`.
- Anchors are narration words (lowercase, punctuation dropped: "don't" → `dont`, "I'm" → `im`, "Thirty-one" → `thirtyone`),
  matched by prefix, searched forward from the previous scene's start; `word#2` = 2nd match, `word-0.3` = 0.3 s earlier.
  Beware prefixes: `we` also matches "wet" - pick distinctive words.
- End with `title3(...)` on the twist (3 short ALL-CAPS lines + footer question). UI scenes: `lock(...)` notification,
  `card(...)` (avatar letter/●/!, header, 1-2 lines), `call(start, "Mom")`, `lines(...)` for big custom text.
- `sfx`: (type, anchor, delay) with type `sting` / `heartbeat` / `knock` / `buzz`. `shake`/`glitch`: lists of anchor words.
- `thumb`: {"scene": index of a clip scene, "lines": [white line, red line] (≤14 chars each, max 16), "sub": "small line"}.
  **The same two lines are the on-screen hook card for the first 2.8 s** (read before the voice is heard, most viewers
  start muted), so make them the hook in ≤6 words total, e.g. ["DON'T WHISTLE", "AFTER DARK"].
- Change the picture every ~4 s: footage auto-punches in/out every 3.5 s, but still add a 2nd clip, a `card` or a `lock`
  in the middle instead of one clip for 15+ seconds.
- `speed=1.05-1.1` only if a story runs long.

## Example (copy the shape)

```python
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

day.ep("whistle", "rules",
   "[whispering] Don't whistle after dark. [quietly] Last night I forgot. [long pause] Behind me, something whistled it "
   "back. Every note. [whispering] Then it whistled the next song... the one I was about to pick. Subscribe... and never whistle after dark.",
   [clip(speed=0.5, grade={"dim": 0.95, "tint": COOL}),
    title3("next-0.3", "IT KNEW", "MY NEXT", "SONG.", "Would you turn around?", ("pick", 0.4))],
   [("sting", "dont", 0), ("heartbeat", "behind", 0), ("sting", "every", 0), ("sting", "next", 0)],
   ["behind"], ["every", "next"],
   {"scene": 0, "lines": ["DON'T WHISTLE", "AFTER DARK"], "sub": "something whistles back"},
   "Never Whistle After Dark. Something Whistles Back",
   "My grandmother said whistling after dark calls them. Last night I forgot. Something whistled it back.",
   "Would you turn around?",
   clips=["dark street night walking"], kind="rules")

day.ep("bus-tag", "story",   # the 19:30 footage standalone: twist in the title, 32-38 words
   "[whispering] A bus with no number stopped for me at 2 AM. [quietly] Every seat had a name tag. [long pause] "
   "The last row had mine. Under my name... a stop. Tonight. [whispering] Subscribe... before the bus with no number stops for you.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("every-0.2", file="clip2.mp4"),   # AI still (clips[1])
    clip("mine-0.2", file="clip3.mp4"),    # AI hero clip on the twist (clips[2])
    title3("tonight-0.1", "MY STOP:", "TONIGHT.", "", "Would you get on?", ("tonight", 0.6))],
   [("sting", "bus", 0), ("heartbeat", "every", 0), ("sting", "mine", 0), ("sting", "tonight", 0)],
   ["mine"], ["mine", "tonight"],
   {"scene": 0, "lines": ["BUS WITH", "NO NUMBER"], "sub": "every seat has a name tag"},
   "The Night Bus Had a Seat With My Name. My Stop Is Tonight.",
   "A bus with no number stopped for me at 2 AM. Every seat had a name tag. The last row had mine.",
   "Would you get on?",
   clips=["bus night city",
          {"ai": "Rows of empty seats inside a dim night bus, each seat with a small paper name tag, shot down the aisle, "
                 "cold fluorescent light", "move": "dolly-in", "fallback": "empty bus seats night"},
          {"ai": "The last row of an empty night bus, one paper name tag lit by a flickering tube light, the driver a "
                 "dark shape far away in the mirror", "motion": "the light flickers and the driver's head slowly turns "
                 "toward camera", "fallback": "bus interior dark"}],
   kind="found-message")

# Footage episodes need exactly these 2 AI entries (check_day.py rejects the day otherwise). The 12:30 episode is the
# 2D animated one (see its section): 2 episodes a day total, different kinds, no series.
day.save()
```

More worked examples (UI scenes, pick-one, second-person, lock screens): see `examples/batch-nov03.py`.
