"""Lint a day before it is committed (no API keys needed): every anchor word exists in the narration, in scene order;
narration length; subscribe line; clip queries vs clip files; titles not already used (stories_index.json).

Usage: python3 pipeline/check_day.py daily/<YYYY-MM-DD>     -> prints OK or the problems (exit 1)
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ANCHOR = re.compile(r"^(?P<tok>[a-z0-9:' ]+?)(?:#(?P<n>\d+))?(?P<off>[+-]\d+(?:\.\d+)?)?$")


def clean_words(text):
    text = re.sub(r"\[[^\]]+\]", " ", text)
    return ["".join(c for c in w.lower() if c.isalnum() or c == ":") for w in text.split()]


def find(words, spec, after):
    """index of the anchor word (prefix match, n-th after `after`), or None"""
    if spec is None or isinstance(spec, (int, float)):
        return after
    m = ANCHOR.match(str(spec).strip().lower())
    if not m:
        return None
    tok, n = m["tok"].strip().replace("'", ""), int(m["n"] or 1)
    for i, w in enumerate(words):
        if i >= after and w and w.startswith(tok):
            n -= 1
            if n == 0:
                return i
    return None


# translated title + hook on every Short: UNREAD's viewer countries (IN 26%, PH 16%, MY 7%, ID 6%, SE, DE, IT, MM...)
# plus YouTube's largest language markets. Codes from youtube i18nLanguages (83 supported).
# story types: rotate so the channel doesn't look mass-produced (every title was "X is here. X is elsewhere" until Dec 8)
KINDS = {"rules": "a list of rules / a warning to obey (night shift, hostel, grandma's rule)",
         "pet-warning": "a pet or baby reacts to something the adults can't see",
         "local-legend": "an Indian / Filipino / South-East Asian folk legend or place ('In Kerala, if...')",
         "found-message": "a text, voice note, call log, photo or drawing that reveals the twist",
         "doppelganger": "a family member is here but is really somewhere else / dead (max 2 a week)",
         "pick-one": "the viewer must choose: door 1, 2 or 3 / which mom is real"}


def recent_kinds(day_dir, days):
    """kinds used by the previous `days` daily folders (by folder date)."""
    import datetime
    base = os.path.dirname(day_dir)
    d0 = datetime.date.fromisoformat(os.path.basename(day_dir))
    out = []
    for i in range(1, days + 1):
        dd = os.path.join(base, (d0 - datetime.timedelta(days=i)).isoformat())
        for f in sorted(os.listdir(dd)) if os.path.isdir(dd) else []:
            sj = os.path.join(dd, f, "story.json")
            if os.path.exists(sj):
                out.append(json.load(open(sj)).get("kind") or "")
    return out


LANGS = ["hi", "ta", "te", "bn", "mr", "ur",          # India / South Asia
         "fil", "id", "ms", "my", "th", "vi",          # South-East Asia
         "es", "pt", "fr", "de", "it", "nl", "sv", "pl", "ru", "tr",  # Europe / Americas
         "ar", "ja", "ko", "zh-CN"]                     # Middle East / East Asia


def check(day_dir):
    day = json.load(open(os.path.join(day_dir, "day.json")))
    index = json.load(open(os.path.join(ROOT, "stories_index.json")))
    used = {t.lower() for t in index["titles"]}
    problems = []
    if len(day["order"]) != 2:
        problems.append(f"expected 2 standalone episodes (12:30 animated + 19:30 footage), got {len(day['order'])}")
    times = sorted(t[11:16] for t in day["schedule"].values())
    if times != ["12:30", "19:30"]:
        problems.append(f"slots {times}: need two standalones at 12:30 and 19:30 (no series for now)")
    kinds = [json.load(open(os.path.join(day_dir, sl, "story.json"))).get("kind") for sl in day["order"]]
    for sl, kd in zip(day["order"], kinds):
        if kd not in KINDS:
            problems.append(f"{sl}: kind={kd!r} - pass kind= one of: {', '.join(KINDS)}")
    if len(set(kinds)) != len(kinds):
        problems.append(f"both episodes have kind {kinds[0]!r} - use two different story types")
    yday = set(recent_kinds(day_dir, 1))
    if yday & set(kinds):
        problems.append(f"kind(s) {sorted(yday & set(kinds))} were used yesterday - rotate to a different type")
    dop = recent_kinds(day_dir, 6).count("doppelganger") + kinds.count("doppelganger")
    if dop > 2:
        problems.append(f"'doppelganger' used {dop} times in 7 days (max 2) - it's what made the channel repetitive")
    looks = {slug: json.load(open(os.path.join(day_dir, slug, "story.json"))).get("look") for slug in day["order"]}
    two_d = [sl for sl, lk in looks.items() if lk == "2d"]
    if len(two_d) != 1 or day["schedule"][two_d[0]][11:16] != "12:30":
        problems.append(f"exactly one 2D Short a day, the 12:30 standalone (look='2d'); found {two_d or 'none'}")
    for slug in day["order"]:
        ep = os.path.join(day_dir, slug)
        st = json.load(open(os.path.join(ep, "story.json")))
        words = clean_words(open(os.path.join(ep, "narration.txt")).read())
        p = lambda msg: problems.append(f"{slug}: {msg}")
        if not 28 <= len(words) <= 40:
            p(f"{len(words)} words (keep 32-38: target 20-24 s; 0-24 s Shorts get ~3x the views of 25-30 s ones)")
        if "subscribe" not in words:
            p("narration has no 'Subscribe...' line")
        else:  # loop: the closing tag line echoes the hook so the replay connects
            first = re.split(r"[.!?]", re.sub(r"\[[^\]]+\]", " ", open(os.path.join(ep, "narration.txt")).read()).strip())[0]
            hook_w = {w for w in clean_words(first) if len(w) >= 4}
            tail = words[len(words) - words[::-1].index("subscribe"):]
            if not hook_w & set(tail):
                p(f"closing line after 'Subscribe...' must repeat a word from the hook ({', '.join(sorted(hook_w)) or first!r})")
            if len(clean_words(first)) > 12:
                p(f"hook sentence has {len(clean_words(first))} words (keep it 5-12)")
        for ln in st.get("thumbnail", {}).get("lines", []):
            if len(ln) > 16:
                p(f"thumb/hook card line {ln!r} is {len(ln)} chars (max 16, it is read at frame 1)")
        if st.get("series"):
            p("no series for now (Dec 2026 reach test): two standalones a day")
        if st["title"].lower() in used:
            p(f"title already used: {st['title']}")
        prev = 0
        for k, s in enumerate(st["scenes"]):
            if k == 0 and s.get("start"):
                p("first scene must not have a start")
            i = find(words, s.get("start"), prev) if k else 0
            if i is None:
                p(f"scene {k} start {s.get('start')!r} not found after word {prev}")
                continue
            for key in ("note_at", "red_at", "figure_at", "eyes_at"):
                if s.get(key) and find(words, s[key], i) is None:
                    p(f"scene {k} {key} {s[key]!r} not found")
            for ln in (s.get("lines", []) if s["type"] == "title" else []) + ([s["footer"]] if s.get("footer") else []):
                if find(words, ln.get("at"), i) is None:
                    p(f"scene {k} line {ln.get('text')!r} at {ln.get('at')!r} not found")
            if s["type"] == "clip" and not re.fullmatch(r"clip\d*\.mp4", s["file"]):
                p(f"scene {k} clip file must be clip.mp4 / clip2.mp4 ...")
            prev = i
        n_files = {s["file"] for s in st["scenes"] if s["type"] == "clip"}
        if not n_files:
            p("no Pixabay clip scene")
        loc = st.get("upload", {}).get("localizations", {})
        miss = [c for c in LANGS if c not in loc]
        if miss:
            p(f"langs= needs a translated title + hook for: {', '.join(miss)} (all {len(LANGS)} in check_day.LANGS)")
        for c, v in loc.items():
            if not v["title"].strip() or len(v["title"]) > 100 or not v["description"].strip():
                p(f"langs[{c!r}]: title must be 1-85 characters and hook non-empty")
        clips_l = day["clips"].get(slug, [])
        ai = [q for q in clips_l if isinstance(q, dict) and "ai" in q]
        is_2d = st.get("look") == "2d"
        if is_2d:  # 2D illustrated + 2.5D parallax Short (the 12:30 standalone)
            if not str(st.get("characters", "")).strip():
                p("2D Short needs characters='...' (one fixed description of each character, reused in every picture)")
            if len(ai) != len(clips_l) or not 4 <= len(ai) <= 5:
                p(f"2D Short needs 4-5 clips and every one an AI picture with 'motion' (a ~6 s AI video each), has {len(ai)}/{len(clips_l)}")
            keys = sum(1 for q in ai if q.get("key"))
            if keys != 2:
                p(f"2D Short needs exactly 2 'key': True pictures (the hook = first clip, and the twist), has {keys}")
            if ai and not ai[0].get("key"):
                p("2D Short: the first picture is the hook, mark it 'key': True (best model)")
            if not all(str(q.get("motion", "")).strip() for q in ai):
                p("2D Short: every picture needs 'motion' (what moves) - each one becomes a 6 s AI animation")
            if len(n_files) < len(ai):
                p(f"2D Short: {len(ai)} pictures but only {len(n_files)} clip scenes - give every picture its own clip() scene")
        else:
            first = (clips_l or [None])[0]
            if not (isinstance(first, int) or (isinstance(first, str) and not first.lower().startswith("photo"))):
                p("the first clip must be real moving Pixabay footage (a query or pinned id), not a photo or AI entry: "
                  "the first 3 s decide whether viewers swipe")
            heroes = sum(1 for q in ai if q.get("motion"))
            if len(ai) != 2 or heroes != 1:
                p(f"needs exactly 2 AI entries in clips=[...] (1 hero with 'motion' + 1 still with 'move'), has "
                  f"{len(ai)} ({heroes} hero) - see 'AI clips' in the skill; fal falls back to Pixabay if unavailable")
        for q in ai:
            if not str(q.get("fallback", "")).strip():
                p(f"AI clip {q['ai'][:40]!r} needs a 'fallback' Pixabay query (used when fal is unavailable)")
        if len(day["clips"].get(slug, [])) < len(n_files):
            p(f"{len(n_files)} clip files but {len(day['clips'].get(slug, []))} search queries")
        for x in st["sfx"]:
            if find(words, x["at"], 0) is None:
                p(f"sfx anchor {x['at']!r} not found")
        for w in st.get("shake", []) + st.get("glitch", []) + [st["subscribe"]["at"]]:
            if find(words, w, 0) is None:
                p(f"shake/glitch/subscribe anchor {w!r} not found")
    return problems


if __name__ == "__main__":
    probs = check(sys.argv[1].rstrip("/"))
    print("OK" if not probs else "\n".join(probs))
    sys.exit(1 if probs else 0)
