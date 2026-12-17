#!/usr/bin/env python3
"""Meta-Stamp -> CapCut desktop: make a new CapCut project holding one licensed song.

It copies a blank project the user made once in CapCut ("Meta-Stamp Template"),
puts the song on an audio track at 0:00, names the project and the clip after the
receipt, and drops the receipt file inside the new project's folder.

It never opens, changes or deletes any other CapCut project. Standard library only.

Usage:
  python3 capcut_draft.py --drafts "<CapCut drafts folder>" --audio "<song file>" \
      --receipt "<title>.receipt.json" [--title "<title>"] [--template "Meta-Stamp Template"]

Exit codes: 0 made, 2 can't (nothing written; fall back to a plain import).
"""
import argparse, copy, json, os, re, shutil, subprocess, sys, time, uuid, wave

def fail(msg):
    print("Meta-Stamp: " + msg)
    sys.exit(2)

def safe(text, limit=60):
    """Creator text -> safe folder/clip name: letters, digits, spaces, hyphens, underscores."""
    out = re.sub(r"[^A-Za-z0-9 _-]+", "", str(text)).strip()
    return (out or "Untitled")[:limit]

def duration_us(path):
    """Song length in microseconds: ffprobe if present, else the WAV header."""
    if shutil.which("ffprobe"):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
        try:
            return int(round(float(r.stdout.strip()) * 1_000_000))
        except ValueError:
            pass
    if path.lower().endswith(".wav"):
        with wave.open(path, "rb") as w:
            return int(round(w.getnframes() / w.getframerate() * 1_000_000))
    fail("can't read the song's length (install FFmpeg, or use a WAV)")

def load_plain_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (ValueError, UnicodeDecodeError):
        fail("this CapCut version locks its project files, so a project can't be made. "
             "Import the song with the Import button instead.")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--drafts", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--receipt", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--template", default="Meta-Stamp Template")
    a = ap.parse_args()

    drafts = os.path.abspath(os.path.expanduser(a.drafts))
    audio = os.path.abspath(os.path.expanduser(a.audio))
    tdir = os.path.join(drafts, a.template)

    if not os.path.isdir(drafts):
        fail("CapCut's projects folder isn't here: " + drafts)
    if not os.path.isfile(audio):
        fail("the song file isn't here: " + audio)
    if not os.path.isdir(tdir):
        fail('make one empty project in CapCut named "%s", close it, then run this again' % a.template)
    if any(n.endswith(".locked") or n == ".locked" for n in os.listdir(tdir)):
        fail("the template project is open in CapCut; close it first")

    content_name = next((n for n in ("draft_content.json", "draft_info.json")
                         if os.path.isfile(os.path.join(tdir, n))), None)
    if not content_name:
        fail("the template project has no timeline file CapCut can be given")
    content = load_plain_json(os.path.join(tdir, content_name))
    if not isinstance(content, dict) or "tracks" not in content or "materials" not in content:
        fail("the template project's timeline isn't in a form this script knows")

    with open(a.receipt, "r", encoding="utf-8") as f:
        pull = json.load(f)
    rc = pull.get("receipt", pull)
    rid = safe(rc.get("receipt_id") or rc.get("id") or "receipt", 80)
    title = safe(a.title or (pull.get("pocket") or {}).get("title") or pull.get("title") or
                 os.path.splitext(os.path.basename(audio))[0])

    # New project folder: a copy of the blank template, never touching the original.
    name = safe("Meta-Stamp LICENSED - %s - %s" % (title, rid), 120)
    ndir = os.path.join(drafts, name)
    n = 2
    while os.path.exists(ndir):
        ndir = os.path.join(drafts, "%s %d" % (name, n)); n += 1
    shutil.copytree(tdir, ndir, ignore=shutil.ignore_patterns("*.locked", ".locked", "*.bak"))

    dur = duration_us(audio)
    mat_id, seg_id, trk_id, spd_id = (uuid.uuid4().hex for _ in range(4))
    clip_name = "LICENSED (AI use) %s %s" % (title, rid)

    c = copy.deepcopy(content)
    mats = c["materials"]
    mats.setdefault("audios", []).append({
        "app_id": 0, "category_id": "", "category_name": "local", "check_flag": 3,
        "copyright_limit_type": "none", "duration": dur, "effect_id": "", "formula_id": "",
        "id": mat_id, "local_material_id": mat_id, "music_id": mat_id,
        "name": clip_name, "path": audio, "source_platform": 0,
        "type": "extract_music", "wave_points": []})
    mats.setdefault("speeds", []).append({"curve_speed": None, "id": spd_id, "mode": 0,
                                         "speed": 1.0, "type": "speed"})
    render_index = max([0] + [s.get("render_index", 0) for t in c["tracks"]
                              for s in t.get("segments", [])]) + 1
    c["tracks"].append({
        "attribute": 0, "flag": 0, "id": trk_id, "is_default_name": False,
        "name": "Meta-Stamp Licensed", "type": "audio",
        "segments": [{
            "enable_adjust": True, "enable_color_correct_adjust": False,
            "enable_color_curves": True, "enable_color_match_adjust": False,
            "enable_color_wheels": True, "enable_lut": True, "enable_smart_color_adjust": False,
            "last_nonzero_volume": 1.0, "reverse": False, "track_attribute": 0,
            "track_render_index": 0, "visible": True, "id": seg_id, "material_id": mat_id,
            "target_timerange": {"start": 0, "duration": dur},
            "source_timerange": {"start": 0, "duration": dur},
            "speed": 1.0, "volume": 1.0, "extra_material_refs": [spd_id],
            "common_keyframes": [], "keyframe_refs": [], "clip": None, "hdr_settings": None,
            "render_index": render_index}]})
    c["duration"] = max(int(c.get("duration") or 0), dur)
    c["id"] = str(uuid.uuid4()).upper()
    c["name"] = name

    for fn in ("draft_content.json", "draft_info.json"):  # Mac builds may read either; keep both the same
        if os.path.isfile(os.path.join(tdir, fn)) or fn == content_name:
            with open(os.path.join(ndir, fn), "w", encoding="utf-8") as f:
                json.dump(c, f, ensure_ascii=False)

    meta_p = os.path.join(ndir, "draft_meta_info.json")
    if os.path.isfile(meta_p):
        meta = load_plain_json(meta_p)
        now = int(time.time() * 1_000_000)
        meta.update({"draft_id": str(uuid.uuid4()).upper(), "draft_name": name,
                     "draft_fold_path": ndir, "draft_root_path": drafts,
                     "tm_duration": c["duration"], "tm_draft_create": now, "tm_draft_modified": now})
        meta.pop("draft_cover", None)  # the template's cover picture isn't this project's
        with open(meta_p, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False)

    shutil.copy2(a.receipt, os.path.join(ndir, "Meta-Stamp receipt %s.json" % rid))
    print("Meta-Stamp: made the CapCut project \"%s\" with the song on an audio track at 0:00" % os.path.basename(ndir))

if __name__ == "__main__":
    main()
