"""Post the channel's own first comment (the Short's question) on every Short once it is public.
Shorts are scheduled (private until publishAt), so this runs a few minutes after each slot (12:30 / 18:00 / 19:30 IST)
and is idempotent: a Short that already has a comment from the channel is skipped.

Usage: python3 pipeline/seed_comment.py [--dry]
"""
import datetime as dt
import glob
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OPENERS = ["Be honest… ", "Okay, real question: ", "No judging… ", "Tell me the truth… ", ""]


def question(ep_dir):
    st = json.load(open(os.path.join(ep_dir, "story.json")))
    q = st.get("question")
    if not q:  # older stories: 3rd description line "<question> Tell me in the comments 👇"
        lines = st.get("upload", {}).get("description", "").split("\n")
        q = lines[2].split(" Tell me")[0].strip() if len(lines) > 2 else ""
    return q if q.endswith("?") else ""


def main(dry=False):
    from googleapiclient.discovery import build
    from youtube_upload import credentials
    yt = build("youtube", "v3", credentials=credentials())
    me = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    eps = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "daily", "*", "*", "uploaded.json")))[-24:]:
        vid = json.load(open(f)).get("id")
        if vid:
            eps[vid] = os.path.dirname(f)
    if not eps:
        return
    now = dt.datetime.now(dt.timezone.utc)
    items = yt.videos().list(part="status,snippet", id=",".join(eps)).execute().get("items", [])
    for it in items:
        vid = it["id"]
        pub = dt.datetime.fromisoformat(it["snippet"]["publishedAt"].replace("Z", "+00:00"))
        if it["status"]["privacyStatus"] != "public" or now - pub > dt.timedelta(days=2):
            continue
        q = question(eps[vid])
        if not q:
            continue
        th = yt.commentThreads().list(part="snippet", videoId=vid, maxResults=100).execute().get("items", [])
        if any(t["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == me for t in th):
            continue
        op = random.choice(OPENERS)
        text = f"{op}{q[0].lower() + q[1:] if op and q[:2] != 'I ' else q} 👇"
        print(f"{vid}: {text}")
        if not dry:
            yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid, "topLevelComment": {
                "snippet": {"textOriginal": text}}}}).execute()


if __name__ == "__main__":
    main(dry="--dry" in sys.argv)
