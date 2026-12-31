#!/usr/bin/env python3
"""Chaukas Kaka Shorts: a character series with talking clips, several voices and story-wise cuts.

Everything runs on GitHub Actions, started by pushing kaka/run.json, e.g. {"n": 4, "steps": [["voice","ep01"],["sfx","ep01"]]}.
Without ids, stills/clips/voice make only what is missing; name ids to redo them (this pays again).
    kaka.py cast <name> [n]        n candidate pictures  -> kaka/cast/options/<name>_<i>.jpg
    kaka.py stills <ep> [ids..]    one picture per shot  -> kaka/<ep>/stills/<id>.jpg (uses approved kaka/cast/<name>.jpg)
    kaka.py clips <ep> [ids..]     animate the pictures  -> kaka/<ep>/clips/<id>.mp4
    kaka.py cost <ep>              estimate, free
    kaka.py voice <ep> [ids..]     ElevenLabs lines      -> kaka/<ep>/voice/<id>.mp3 + .json
    kaka.py sfx <ep>               ElevenLabs sounds     -> kaka/<ep>/sfx/<name>.mp3
    kaka.py build <ep> [--draft]   edit                  -> kaka/<ep>/short.mp4 (--draft: free placeholders for what is missing)
    kaka.py sheet <ep>             frames of every clip  -> kaka/<ep>/check/clips_<id>.jpg
    kaka.py send <ep> [--draft]    finished video to the owner's Telegram
    kaka.py say <text>             short message to the owner's Telegram
Shot kinds: T talking on screen (MiniMax H3), M moving (Seedance), P picture with a slow camera move (free).
"""
import base64, json, math, os, subprocess, sys, time, urllib.error, urllib.request
import falgen

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kaka")
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Anton-Regular.ttf")
H3, H3_USD = "minimax/h3/image-to-video", 0.06   # 768P, per second, 5 s minimum
SEED, SEED_USD = falgen.FILL_VIDEO_MODEL, 0.022
IMG_USD = 0.037
W, H, FPS, LEAD, TAIL = 1080, 1920, 30, 0.3, 0.55  # voice starts LEAD after the cut; TAIL of air after each line


def load(p):
    return json.load(open(p))


def series():
    return load(f"{ROOT}/series.json")


def episode(ep):
    return load(f"{ROOT}/{ep}/episode.json")


def pick(ep, ids):
    shots = episode(ep)["shots"]
    bad = set(ids) - {s["id"] for s in shots}
    if bad:
        sys.exit(f"unknown shots {sorted(bad)}")
    return [s for s in shots if not ids or s["id"] in ids]


def todo(ep, ids, path):
    """Shots to make: the named ones, or every shot whose file does not exist yet (never pay twice by accident)."""
    return [s for s in pick(ep, ids) if ids or not os.path.exists(f"{ROOT}/{ep}/{path.format(s['id'])}")]


def clip_secs(s):
    return max(5, math.ceil(s["dur"])) if s["kind"] == "T" else max(3, math.ceil(s["dur"]))


def lead(s):
    """Off-screen lines may start later ("lead"); on-screen lines must match the animated mouth."""
    return LEAD if s["kind"] == "T" else s.get("lead", LEAD)


def shot_usd(s):
    return {"T": H3_USD, "M": SEED_USD, "P": 0}[s["kind"]] * clip_secs(s)


def uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def fal(model, payload, usd, what, out, get):
    falgen._reserve(usd, what)
    try:
        r = falgen._run(model, payload)
        falgen._download(get(r), out)
    except Exception as e:
        falgen._refund(usd, what)
        raise e if isinstance(e, falgen.Unavailable) else falgen.Unavailable(f"{what} failed: {e}")
    print("made", os.path.relpath(out, ROOT), f"${usd:.3f}", flush=True)


def picture(prompt, out, refs):
    payload = {"prompt": prompt, "image_size": {"width": 1088, "height": 1920}, "num_images": 1,
               "output_format": "jpeg", "enable_safety_checker": True}
    if refs:
        payload["image_urls"] = [uri(r, "image/jpeg") for r in refs]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fal(falgen.EDIT_IMAGE_MODEL if refs else falgen.IMAGE_MODEL, payload, IMG_USD + 0.012 * max(0, len(refs) - 1),
        "kaka image", out, lambda r: r["images"][0]["url"])


def cast(name, n=3):
    s = series()
    for i in range(1, n + 1):
        picture(f"Full-body portrait, facing the camera, standing. {s['cast'][name]['look']} {s['cast'][name].get('portrait', '')} "
                f"{s['style']}", f"{ROOT}/cast/options/{name}_{i}.jpg", [])


def stills(ep, ids):
    s = series()
    for sh in todo(ep, ids, "stills/{}.jpg"):
        refs = [f"{ROOT}/cast/{c}.jpg" for c in sh.get("cast", [])]
        for r in refs:
            if not os.path.exists(r):
                sys.exit(f"no approved picture {r}")
        who = " ".join(f"Reference image {i} is {c.upper()}: {s['cast'][c]['look']}" for i, c in enumerate(sh.get("cast", []), 1))
        keep = ("Keep each character exactly as in the reference image: same face, body, clothes and props. Draw a new scene, "
                "not a portrait. ") if refs else ""
        picture(f"{keep}{who} SCENE: {sh['image']} CAMERA: {sh['camera']}. PLACE: {s['place']} {s['style']}",
                f"{ROOT}/{ep}/stills/{sh['id']}.jpg", refs)


def clips(ep, ids):
    os.makedirs(f"{ROOT}/{ep}/clips", exist_ok=True)
    for sh in todo(ep, ids, "clips/{}.mp4"):
        if sh["kind"] == "P":
            continue
        img, out = uri(f"{ROOT}/{ep}/stills/{sh['id']}.jpg", "image/jpeg"), f"{ROOT}/{ep}/clips/{sh['id']}.mp4"
        real = f"CAMERA: {sh['camera']}. {sh.get('camera_move', 'Still camera')}. " + "Realistic live-action film, natural weight and small movements, same lighting and same character as the first frame."
        if sh["kind"] == "T":
            secs = clip_secs(sh)
            wav = f"/tmp/{ep}_{sh['id']}.mp3"  # the line at its place in the clip, padded with silence
            ff("-i", f"{ROOT}/{ep}/voice/{sh['id']}.mp3", "-af", f"adelay={int(LEAD*1000)}:all=1,apad", "-t", str(secs), wav)
            fal(H3, {"prompt": f"{sh['motion']} The character says the line in the audio with matching mouth movement, then stays "
                               f"quiet with a closed mouth. {real}", "image_url": img, "duration": secs, "resolution": "768P",
                     "target_audio_url": uri(wav, "audio/mpeg"), "prompt_expansion_mode": "disabled"},
                shot_usd(sh), f"kaka talk {sh['id']}", out, lambda r: r["video"]["url"])
        else:
            fal(SEED, {"prompt": f"{sh['motion']} {real}", "image_url": img, "duration": str(clip_secs(sh)),
                       "resolution": "720p", "aspect_ratio": "9:16"},
                shot_usd(sh), f"kaka move {sh['id']}", out, lambda r: r["video"]["url"])


def eleven(path, payload):
    import ssl
    try:
        import certifi
        ctx = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        ctx = None
    import tts
    req = urllib.request.Request("https://api.elevenlabs.io/v1/" + path, data=json.dumps(payload).encode(),
                                 headers={"xi-api-key": tts.api_key(), "Content-Type": "application/json"})
    try:
        return urllib.request.urlopen(req, timeout=180, context=ctx).read()
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}")


def voice(ep, ids):
    import tts
    os.makedirs(f"{ROOT}/{ep}/voice", exist_ok=True)
    for sh in todo(ep, ids, "voice/{}.mp3"):
        if not sh.get("line"):
            continue
        v = series()["cast"][sh["speaker"]]["voice"]
        r = json.loads(eleven(f"text-to-speech/{v}/with-timestamps?output_format=mp3_44100_128",
                              {"text": sh["line"], "model_id": "eleven_v3"}))
        open(f"{ROOT}/{ep}/voice/{sh['id']}.mp3", "wb").write(base64.b64decode(r["audio_base64"]))
        words = tts.words_from_alignment(r.get("alignment") or r["normalized_alignment"])
        json.dump(words, open(f"{ROOT}/{ep}/voice/{sh['id']}.json", "w"))
        end = words[-1]["end"]
        print(sh["id"], f"{end:.1f}s", "TOO LONG for the clip" if lead(sh) + end + TAIL > clip_secs(sh) else "")


def sfx(ep):
    os.makedirs(f"{ROOT}/{ep}/sfx", exist_ok=True)
    for name, s in episode(ep)["sounds"].items():
        out = f"{ROOT}/{ep}/sfx/{name}.mp3"
        if not os.path.exists(out):
            open(out, "wb").write(eleven("sound-generation", {"text": s["text"], "duration_seconds": s["secs"], "prompt_influence": 0.5}))
            print("made", name)


def ff(*a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], capture_output=True, text=True, timeout=1200)
    if r.returncode:
        sys.exit(f"ffmpeg: {r.stderr[-600:]}")


def words_of(ep, sh, draft):
    p = f"{ROOT}/{ep}/voice/{sh['id']}.json"
    if os.path.exists(p):
        return load(p)
    if not draft:
        sys.exit(f"no voice for {sh['id']}")
    import re
    ws = re.sub(r"\[.*?\]", "", sh["line"]).split()
    return [{"text": w, "start": i * 0.4, "end": i * 0.4 + 0.35} for i, w in enumerate(ws)]


def plan(ep, draft):
    """Shot lengths: the written length, or longer so a line always finishes with air after it."""
    t, out = 0.0, []
    for sh in episode(ep)["shots"]:
        ws = words_of(ep, sh, draft) if sh.get("line") else []
        d = max(sh["dur"], lead(sh) + ws[-1]["end"] + TAIL) if ws else sh["dur"]
        if sh["kind"] != "P" and d > clip_secs(sh) + 0.01:
            sys.exit(f"shot {sh['id']} needs {d:.1f}s but its clip is {clip_secs(sh)}s: raise dur or shorten the line")
        d = round(d * FPS) / FPS
        out.append((sh, t, d, ws))
        t += d
    return out, t


def text_png(path, text, size, y, colour="white"):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (W, H))
    dr, f = ImageDraw.Draw(im), ImageFont.truetype(FONT, size)
    while dr.textlength(text, font=f) > W - 140:
        size -= 4
        f = ImageFont.truetype(FONT, size)
    dr.text((W / 2, y), text, font=f, fill=colour, anchor="mm", stroke_width=7, stroke_fill="black")
    im.save(path)


def phrases(ws):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 4 or w["text"][-1] in ".?!,":
            out.append(cur)
            cur = []
    return out + ([cur] if cur else [])


def burn(src, dst, caps, total, tmp):
    """Draw the captions on the frames ourselves, then fade out. Newer ffmpeg's overlay dropped captions at random."""
    import numpy as np
    from PIL import Image
    layers = []
    for i, (txt, a, b, size, y, col) in enumerate(caps, 1):
        text_png(f"{tmp}/c{i}.png", txt, size, y, col)
        im = Image.open(f"{tmp}/c{i}.png").convert("RGBA")
        box = im.getbbox()
        px = np.asarray(im.crop(box), dtype=np.uint16)
        layers.append((round(a * FPS), round(b * FPS), box, px[..., :3] * px[..., 3:], 255 - px[..., 3:]))
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-vf", f"fade=t=out:st={total-0.5:.3f}:d=0.5,format=yuv420p", "-c:v", "libx264", "-crf", "18",
                            "-preset", "medium", dst], stdin=subprocess.PIPE)
    k = 0
    while len(raw := dec.stdout.read(W * H * 3)) == W * H * 3:
        on = [l for l in layers if l[0] <= k < l[1]]
        if on:
            frame = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
            for _, _, (x0, y0, x1, y1), ink, keep in on:
                part = frame[y0:y1, x0:x1]
                part[:] = (ink + part * keep + 127) // 255
            raw = frame.tobytes()
        enc.stdin.write(raw)
        k += 1
    enc.stdin.close()
    if dec.wait() or enc.wait() or not k:
        sys.exit("ffmpeg failed while drawing captions")


def build(ep, draft=False):
    e, d = episode(ep), f"{ROOT}/{ep}"
    tmp = f"{d}/work"
    os.makedirs(tmp, exist_ok=True)
    seq, total = plan(ep, draft)
    parts, caps = [], []
    colour = {c: v.get("caption", "white") for c, v in series()["cast"].items()}
    for sh, t, dur, ws in seq:
        out, still, clip = f"{tmp}/{sh['id']}.mp4", f"{d}/stills/{sh['id']}.jpg", f"{d}/clips/{sh['id']}.mp4"
        enc = ["-t", dur, "-r", FPS, "-an", "-c:v", "libx264", "-crf", 16, "-preset", "medium", "-pix_fmt", "yuv420p", out]
        fit = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1"
        if sh["kind"] != "P" and os.path.exists(clip):
            ff("-i", clip, "-vf", fit, *enc)
        else:
            if not os.path.exists(still):
                if not draft:
                    sys.exit(f"missing {still}")
                text_png(f"{tmp}/ph.png", f"SHOT {sh['id']} {sh['kind']}", 120, H / 2)
                still = f"{tmp}/ph.png"
            elif sh["kind"] != "P" and not draft:
                sys.exit(f"missing {clip}")
            n = round(dur * FPS)
            z = f"1.12-0.10*on/{n}" if sh.get("move") == "out" else f"1.02+0.10*on/{n}"
            ff("-i", still, "-vf", f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
               f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},setsar=1", *enc)
        parts.append(out)
        ph = phrases(ws)
        for i, p in enumerate(ph):
            a = t + lead(sh) + p[0]["start"]
            b = t + lead(sh) + (ph[i + 1][0]["start"] if i + 1 < len(ph) else p[-1]["end"] + 0.3)
            caps.append((" ".join(w["text"] for w in p).upper(), a, min(b, t + dur), 84, sh.get("caption_y", 1400), colour.get(sh.get("speaker"), "white")))
        for o in sh.get("overlay", []):  # readable words are always ours, never the AI's
            caps.append((o["text"], t + o["at"], t + dur, o.get("size", 90), o.get("y", 960), o.get("colour", "white")))
    open(f"{tmp}/list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    ff("-f", "concat", "-safe", 0, "-i", f"{tmp}/list.txt", "-c", "copy", f"{tmp}/cut.mp4")

    # picture and sound are made separately and then joined: newer ffmpeg hung when one command did both
    video = f"{tmp}/video.mp4"
    burn(f"{tmp}/cut.mp4", video, caps, total, tmp)
    args, chain, n, mix = [], [], -1, []
    starts = {sh["id"]: t for sh, t, _, _ in seq}

    def sound(path, at, vol, loop=False):
        nonlocal n
        n += 1
        # loop on the input with a time limit: every input must end, or newer ffmpeg never finishes
        args.extend((["-stream_loop", "-1", "-t", f"{total:.3f}"] if loop else []) + ["-i", path])
        mix.append(f"[a{n}]")
        chain.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,volume={vol},adelay={int(max(0, at)*1000)}:all=1[a{n}]")

    for sh, t, _, ws in seq:
        p = f"{d}/voice/{sh['id']}.mp3"
        if ws and os.path.exists(p):
            lv = f"{tmp}/v{sh['id']}.wav"  # levelled on its own: loudnorm inside the mix cut off the end of the soundtrack
            ff("-i", p, "-af", "loudnorm=I=-16:TP=-2", "-ar", 44100, lv)
            sound(lv, t + lead(sh), 1.0)
    for name, s in e["sounds"].items():
        p = f"{d}/sfx/{name}.mp3"
        if not os.path.exists(p):
            if draft:
                continue
            sys.exit(f"missing sound {name}")
        if s.get("bed"):  # rain, room and music run under every cut
            sound(p, 0, s["vol"], loop=True)
        else:
            for u in s["at"]:
                sound(p, starts[u[0]] + u[1], s["vol"])
    n += 1
    args += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
    mix.append(f"[{n}:a]")
    chain.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{total:.3f},"
                 f"alimiter=limit=0.9,afade=t=out:st={total-0.6:.3f}:d=0.6[a]")
    audio = f"{tmp}/audio.wav"
    ff(*args, "-filter_complex", ";".join(chain), "-map", "[a]", "-t", f"{total:.3f}", audio)
    out = f"{d}/{'draft' if draft else 'short'}.mp4"
    ff("-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
       "-t", f"{total:.3f}", "-movflags", "+faststart", out)
    print(f"{out}  {total:.1f}s", "" if 44.5 <= total <= 50.5 else "OUTSIDE 45-50 s")
    check(ep, draft, out)


def grid(src, times, out, cols):
    """One picture with the frames at these times, so the edit can be checked by eye."""
    from PIL import Image
    ims = []
    for i, t in enumerate(times):
        f = f"/tmp/grid_{i}.jpg"
        if os.path.exists(f):
            os.remove(f)
        ff("-ss", f"{max(0, t):.3f}", "-i", src, "-frames:v", 1, "-vf", "scale=270:480:force_original_aspect_ratio=decrease,pad=270:480", f)
        if os.path.exists(f):
            ims.append(Image.open(f).convert("RGB"))
    sheet_ = Image.new("RGB", (270 * cols, 480 * math.ceil(len(ims) / cols)))
    for i, im in enumerate(ims):
        sheet_.paste(im, (270 * (i % cols), 480 * (i // cols)))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sheet_.save(out, quality=88)
    print("made", os.path.relpath(out, ROOT))


def secs_of(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)


def sheet(ep):
    for sh in episode(ep)["shots"]:
        c = f"{ROOT}/{ep}/clips/{sh['id']}.mp4"
        if os.path.exists(c):
            d = secs_of(c)
            grid(c, [d * (i + 0.5) / 8 for i in range(8)], f"{ROOT}/{ep}/check/clips_{sh['id']}.jpg", 8)


def check(ep, draft, out):
    """Facts and pictures about the finished edit: the frames just before and after each cut, length and loudness."""
    seq, total = plan(ep, draft)
    grid(out, [x for _, t, _, _ in seq[1:] for x in (t - 0.1, t + 0.05)] + [total - 0.7], f"{ROOT}/{ep}/check/cuts.jpg", 6)
    grid(out, [t + d / 2 for _, t, d, _ in seq], f"{ROOT}/{ep}/check/shots.jpg", 6)

    def level(a, b):
        r = subprocess.run(["ffmpeg", "-ss", f"{a:.2f}", "-t", f"{b-a:.2f}", "-i", out, "-af", "volumedetect", "-vn", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        return float(r.split("mean_volume:")[1].split("dB")[0]) if "mean_volume:" in r else None

    rep = {"seconds": round(total, 1), "whole_mean_db": level(0, total), "shots": [
        {"id": sh["id"], "from": round(t, 2), "to": round(t + d, 2), "shot_db": level(t, t + d), "voice_db": level(t + lead(sh), t + lead(sh) + ws[-1]["end"]) if ws else None,
         "air_after_line": round(d - lead(sh) - ws[-1]["end"], 2) if ws else None} for sh, t, d, ws in seq]}
    json.dump(rep, open(f"{ROOT}/{ep}/check/report.json", "w"), indent=1)


def telegram(method, data, files=None):
    import requests
    for attempt in (1, 2, 3):
        for f in (files or {}).values():
            f.seek(0)
        try:
            r = requests.post(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/{method}",
                              data={"chat_id": os.environ["TELEGRAM_CHAT_ID"], **data}, files=files, timeout=600)
            break
        except requests.RequestException as e:  # never print the error text, it can hold the token
            print(f"Telegram {method} attempt {attempt} failed: {type(e).__name__}", flush=True)
            if attempt == 3:
                sys.exit(1)
            time.sleep(20)
    if not r.ok:
        sys.exit(f"Telegram {method} failed: {r.status_code} {r.text[:200]}")  # never print the URL, it holds the token
    print("sent to Telegram")


def send(ep, draft=False):
    v = f"{ROOT}/{ep}/{'draft' if draft else 'short'}.mp4"
    print(f"video is {os.path.getsize(v)/1e6:.1f} MB", flush=True)
    if os.path.getsize(v) > 20e6:  # bots may send 50 MB, and big uploads have timed out
        ff("-i", v, "-c:v", "libx264", "-b:v", "3M", "-maxrate", "4M", "-bufsize", "8M", "-c:a", "copy", "-movflags", "+faststart", "/tmp/tg.mp4")
        v = "/tmp/tg.mp4"
    cap = ("TEST ONLY: blank placeholders, made on GitHub without the Mac." if draft else
           f"Chaukas Kaka: {episode(ep)['title']}\nReady for you to check. NOT on YouTube yet. Reply to Claude to approve it or ask for changes.")
    with open(v, "rb") as f:
        telegram("sendVideo", {"caption": cap, "width": W, "height": H, "supports_streaming": "true"}, {"video": f})


def cost(ep):
    s = episode(ep)["shots"]
    im, vid = len(s) * IMG_USD, sum(map(shot_usd, s))
    two = sum(0.012 for x in s if len(x.get("cast", [])) > 1)
    print(f"{len(s)} pictures ${im+two:.2f} + clips ${vid:.2f} = ${im+two+vid:.2f} before retakes; written length {sum(x['dur'] for x in s):.1f}s")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, a, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == "cast":
        cast(a, int(rest[0]) if rest else 3)
    elif cmd == "build":
        build(a, "--draft" in rest)
    elif cmd == "send":
        send(a, "--draft" in rest)
    elif cmd == "say":
        telegram("sendMessage", {"text": " ".join([a, *rest])})
    elif cmd in ("cost", "sfx", "sheet"):
        globals()[cmd](a)
    elif cmd in ("stills", "clips", "voice"):
        globals()[cmd](a, rest)
    else:
        sys.exit(__doc__)
