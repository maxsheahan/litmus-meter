#!/usr/bin/env python3
"""Put a red "OLD VERSION" cover on the YouTube copies a new upload replaced, so nobody mistakes the wrong one for old.

Max, 2026-12-23: two replaced Israel copies sat on the channel under the current one's title and cover, and the only
Red Cross video was deleted as "an older version". The cloud token can upload and set covers but cannot retitle, hide or
delete, so the cover is the mark. upload_youtube.py calls mark_replaced() after every upload whose package "supersedes"
an earlier video; nothing has to be remembered.

A wrong mark would cause the very mistake this prevents, so a copy is marked only when all of these hold:
  - the video that replaced it is on the channel right now, read back from YouTube
  - it is not public (viewers never see this cover; a public copy waits in the ledger and the next upload tries again)
  - it carries the new video's title, or the ledger has the same clip key for both; otherwise it is reported, not touched

Usage, for one copy by hand (it changes Max's channel: only on Max's word for that video):
  mark_old.py <old_id> --replaced-by <new_id>      the title check is skipped, since a person named both
Env as upload_youtube.py. Prints JSON {"<old_id>": "marked" | "gone" | "waiting: ..." | "NOT MARKED: ..."}; exit 1 on
NOT MARKED. Stdlib only. The cover is pipeline/cards/old-version.jpg.
"""
import argparse, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CARD = os.path.join(HERE, "..", "cards", "old-version.jpg")


def read_videos(ids, tok):
    """{id: {"privacy", "title"}} for the ids that exist on YouTube; a deleted video is simply absent."""
    r = urllib.request.Request(f"https://www.googleapis.com/youtube/v3/videos?part=status,snippet&id={','.join(ids)}",
                               headers={"Authorization": f"Bearer {tok}"})
    with urllib.request.urlopen(r, timeout=60) as resp:
        items = json.load(resp).get("items", [])
    return {i["id"]: {"privacy": i["status"]["privacyStatus"], "title": i["snippet"]["title"]} for i in items}


def decide(old, new, live, keys, named_by_hand=False):
    """What to do with one replaced copy: "mark", or the reason it is left alone."""
    if old == new:
        return "NOT MARKED: a video cannot replace itself"
    if new not in live:
        return f"NOT MARKED: its replacement {new} is not on YouTube, so this may be the only copy"
    if old not in live:
        return "gone"
    if live[old]["privacy"] not in ("unlisted", "private"):
        return "waiting: still public"
    same = live[old]["title"] == live[new]["title"] or (keys.get(old) and keys.get(old) == keys.get(new))
    if not same and not named_by_hand:
        return (f"NOT MARKED: {live[old]['title']!r} does not look like an earlier copy of {live[new]['title']!r}; "
                f"if it is, run mark_old.py {old} --replaced-by {new}")
    return "mark"


def mark_replaced(led, new, read=None, set_cover=None, only=None):
    """Mark every copy `new` replaced, plus copies left waiting by an earlier upload. Updates the ledger entries it knows
    (old_cover: "marked" or {"waiting_for": id}) and returns {old_id: outcome}. `only` limits it to one id named by hand."""
    from videos_page import replaced_ids
    by_id = {e["youtube_id"]: e for e in led["entries"] if e.get("youtube_id")}
    if only:
        pairs = {only: new}
    else:
        pairs = {i: e["old_cover"]["waiting_for"] for i, e in by_id.items() if isinstance(e.get("old_cover"), dict)}
        first = (by_id.get(new) or {}).get("supersedes")
        pairs.update({i: new for i in replaced_ids(led, first) if (by_id.get(i) or {}).get("old_cover") != "marked"})
    if not pairs:
        return {}
    if read is None or set_cover is None:
        from upload_youtube import access_token, set_thumb
        tok = access_token()
        read = read or (lambda ids: read_videos(ids, tok))
        set_cover = set_cover or (lambda vid: set_thumb(vid, CARD, tok))
    live = read(sorted(set(pairs) | set(pairs.values())))
    keys = {i: e.get("key") for i, e in by_id.items()}
    out = {}
    for old, newer in sorted(pairs.items()):
        what = decide(old, newer, live, keys, named_by_hand=bool(only))
        if what == "mark":
            state = set_cover(old)
            what = "marked" if state == "set" else f"NOT MARKED: YouTube refused the cover ({state})"
        out[old] = what
        if old in by_id:
            if what == "marked":
                by_id[old]["old_cover"] = "marked"
            elif what.startswith("waiting"):
                by_id[old]["old_cover"] = {"waiting_for": newer}
            elif what == "gone":
                by_id[old].pop("old_cover", None)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old_id")
    ap.add_argument("--replaced-by", required=True)
    a = ap.parse_args(argv)
    import videos_page
    with videos_page.locked():
        led = videos_page.load()
        out = mark_replaced(led, a.replaced_by, only=a.old_id)
        videos_page.save(led)
    print(json.dumps(out))
    return 1 if any(v.startswith("NOT MARKED") for v in out.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
