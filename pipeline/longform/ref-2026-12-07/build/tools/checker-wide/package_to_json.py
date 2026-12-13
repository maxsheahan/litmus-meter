#!/usr/bin/env python3
"""Turn a Short's PACKAGE-<slug>-vN.md and SOCIAL-<slug>-vN.md into package.json and social.json.

Usage:
  package_to_json.py PACKAGE-x-vN.md [SOCIAL-x-vN.md] [--video PATH] --out DIR
  writes DIR/package.json and DIR/social.json (DIR is created if missing; --out-dir is accepted as an alias)

The markdown is the source Max approves; the JSON is what yt_publish.py and the Chrome routines read, so nothing
is retyped by hand. (On 2026-12-06 the v16 upload carried a 28th tag, "national security", that was not in the
package: typing from memory drifts.)

PACKAGE format read (as written since v12):
  # <heading> (file out/<name>.mp4; ...)
  Title (Max's pick): <title>            or  Title: <title>
  Thumbnail: <file.jpg|png> [anything after the filename is ignored]
  Related video: <id>. Playlist: <name>. Not made for kids. Visibility: <words>
  ## Description / ## Tags / ## Pinned comment   (sections; tags comma-separated)
SOCIAL format read:
  ## X (...)   and   ## Facebook / Instagram / TikTok   (one section may name several platforms)

Fails loudly (exit 1, every missing field named) rather than writing a partial file. A path given on the command line that does not
exist is exit 2 with one line naming it, never a traceback. Stdlib only.
"""
import argparse, json, os, re, sys

FIELDS_REQUIRED = ("title", "description", "tags", "playlist", "thumbnail", "pinned_comment", "video")


def sections(md):
    """Map lower-cased '## ' headings to their body text (stripped)."""
    out, cur, buf = {}, None, []
    for line in md.splitlines():
        if line.startswith("## "):
            if cur is not None:
                out[cur] = "\n".join(buf).strip()
            cur, buf = line[3:].strip().lower(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip()
    return out


def head_value(md, pattern):
    m = re.search(pattern, md, re.M)
    return m.group(1).strip() if m else None


def resolve(path, bases):
    if not path:
        return None
    if os.path.isabs(path):
        return path
    for b in bases:
        p = os.path.normpath(os.path.join(b, path))
        if os.path.exists(p):
            return p
    return None


def parse_package(md_path, video_override=None, ai_voice=None):
    md = open(md_path, encoding="utf-8").read()
    pkg_dir = os.path.dirname(os.path.abspath(md_path))
    head = md.split("\n## ", 1)[0]
    sec = sections(md)
    problems = []

    title = head_value(head, r"^Title(?:\s*\([^)]*\))?:\s*(.+)$")
    thumb_raw = head_value(head, r"^Thumbnail:\s*(\S+\.(?:jpe?g|png))")
    related = head_value(head, r"Related video:\s*([A-Za-z0-9_-]{11})")
    playlist = head_value(head, r"Playlist:\s*([^.\n]+(?:\.[^.\n]+)*?)\.\s*(?:Not made|Made for|Visibility|$)")
    if playlist is None:
        playlist = head_value(head, r"Playlist:\s*([^\n.]+)")
    kids = None
    if re.search(r"\bNot made for kids\b", head, re.I):
        kids = False
    elif re.search(r"\bMade for kids\b", head, re.I):
        kids = True
    visibility_note = head_value(head, r"Visibility:\s*(.+)$")
    file_raw = head_value(head, r"\(file\s+([^;)\s]+\.mp4)")

    slug_dir_guess = None
    m = re.search(r"PACKAGE-(.+?)-v\d+", os.path.basename(md_path))
    if m:
        slug_dir_guess = os.path.join(os.path.dirname(pkg_dir), m.group(1))
    video = video_override or resolve(file_raw, [b for b in (slug_dir_guess, pkg_dir, os.path.dirname(pkg_dir)) if b])
    thumbnail = resolve(thumb_raw, [pkg_dir, os.path.dirname(pkg_dir)])

    desc = sec.get("description")
    tags_raw = sec.get("tags")
    pinned = sec.get("pinned comment")
    tags = [t.strip() for t in re.split(r",\s*", tags_raw.replace("\n", " "))] if tags_raw else None
    tags = [t for t in tags if t] if tags else None

    data = dict(title=title, description=desc, tags=tags, playlist=playlist, thumbnail=thumbnail,
                pinned_comment=pinned, related_video=related, made_for_kids=False if kids is None else kids,
                visibility_first="private", visibility_note=visibility_note, video=video,
                category_id="25", contains_synthetic_media=ai_voice, source=os.path.abspath(md_path))
    if ai_voice is None:
        problems.append("contains_synthetic_media not decided: pass --ai-voice yes (AI narration) or no (AI music only)")
    for f in FIELDS_REQUIRED:
        if not data.get(f):
            extra = ""
            if f == "video":
                extra = f" (header said {file_raw!r}; pass --video)" if file_raw else " (no '(file out/x.mp4' in the heading; pass --video)"
            if f == "thumbnail":
                extra = f" (header said {thumb_raw!r}, not found next to the package)" if thumb_raw else ""
            problems.append(f"missing {f}{extra}")
    if kids is None:
        problems.append("missing made-for-kids line ('Not made for kids.')")
    if not related:
        data["related_video"] = None  # allowed: Shorts with no long-form (Duffy, Hassett jobs) had none
    return data, problems


def parse_social(md_path):
    md = open(md_path, encoding="utf-8").read()
    sec = sections(md)
    out, problems = {}, []
    for heading, body in sec.items():
        for plat in ("x", "facebook", "instagram", "tiktok"):
            names = re.split(r"\s*/\s*", re.sub(r"\(.*?\)", "", heading).strip())
            if plat in [n.strip() for n in names]:
                out[plat] = body
    for plat in ("x", "facebook", "tiktok"):
        if not out.get(plat):
            problems.append(f"social: missing section for {plat}")
    out["ai_label"] = bool(re.search(r"AI label ON", md, re.I))
    if not out["ai_label"]:
        problems.append("social: no 'AI label ON' line; narrated Shorts carry it (Max 2026-12-04)")
    out["source"] = os.path.abspath(md_path)
    return out, problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("package_md")
    ap.add_argument("social_md", nargs="?")
    ap.add_argument("--video")
    ap.add_argument("--ai-voice", choices=("yes", "no"), required=True,
                    help="sets YouTube's altered or synthetic content flag: yes when an AI voice narrates (Max 2026-12-07 \"Yes to ai voice\"); "
                         "no when the only AI element is music (Max 2026-12-07 \"No ai switch for music\"). Required, never defaulted.")
    ap.add_argument("--out", "--out-dir", dest="out", required=True, help="directory for package.json and social.json")
    a = ap.parse_args()
    for flag, path in (("package", a.package_md), ("social", a.social_md), ("--video", a.video)):
        if path is not None and not os.path.isfile(path):
            print(f"package_to_json: input error (exit 2): {flag} {path} does not exist (or is not a file)", file=sys.stderr)
            sys.exit(2)
    if os.path.exists(a.out) and not os.path.isdir(a.out):
        print(f"package_to_json: input error (exit 2): --out {a.out} exists and is not a directory", file=sys.stderr)
        sys.exit(2)
    out_dir = a.out
    pkg, problems = parse_package(a.package_md, a.video, a.ai_voice == "yes")
    social = None
    if a.social_md:
        social, sp = parse_social(a.social_md)
        problems += sp
    if problems:
        sys.exit("package_to_json: FAIL\n  " + "\n  ".join(problems))
    os.makedirs(out_dir, exist_ok=True)
    p_out = os.path.join(out_dir, "package.json")
    json.dump(pkg, open(p_out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(f"wrote {p_out}  ({len(pkg['tags'])} tags, description {len(pkg['description'])} chars)")
    if social:
        s_out = os.path.join(out_dir, "social.json")
        json.dump(social, open(s_out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        print(f"wrote {s_out}  (platforms: {', '.join(k for k in ('x', 'facebook', 'instagram', 'tiktok') if k in social)})")


if __name__ == "__main__":
    main()
