#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds Version 6 of "SHURIYE JUNIOR — Grade 2 Explorer HQ (January 2027)":
- Real Nano Banana Pixar-style artwork for ALL 10 Term 2 images (mascot_boy.jpg, img_hero.jpg,
  8 Term 2 subjects) + 3 Term 1 subjects + 5 distinct multi-layered Term 1 topic SVGs
- Tall Portrait-Banner Mission Cards (3-column desktop grid) inside our original
  Midnight Navy + Electric Cyan + Solar Gold Explorer HQ theme
- Rich Visual Teaching Diagrams (`visualHtml`) inside ALL 52 Mini-Lessons (28 T2 + 24 T1)
- 5 Curriculum-Only Fun Games in 🎮 Arcade for BOTH Term 2 & Term 1:
    1. 🃏 Flashcards   2. 🧠 Memory Match   3. 🧩 Tap & Build
    4. ⚡ True or False Rocket Dash   5. 🎯 Speed Bucket Sort
- 100% Term 1 Parity (24 visual lessons, 8 soundboards, 5 games, 40 curated original PDFs)
- 5 Separated Tabs: 📖 Lessons & Audio | 🎮 Arcade (0/5) | 📝 Worksheets | 🏆 Exam Arena | 📂 Original PDFs
- ZERO Parent Answer Keys anywhere • 🇸🇴 Hints DEFAULT OFF • Young-Boy Neural Voices ONLY
"""

import json
import re
from pathlib import Path
from data_term1 import TERM1_DATE_SHEET, TERM1_NOTE_CLIPS, TERM1_SUBJECTS
from data_term2 import TERM2_DATE_SHEET, TERM2_SUBJECTS
from data_v4_lessons import BOY_VOICES, GLOBAL_BOY_CLIPS, V4_SUBJECT_EXTRAS
from data_v5_pdfs import (
    SYLLABUS_PDF_PATH,
    TERM1_DATESHEET_PDF,
    TERM1_ORIGINAL_PDFS,
    TERM1_SYLLABUS_PDF,
    TERM2_ORIGINAL_PDFS,
)
from data_v6_t2_visuals import T2_EXTRA_GAMES, T2_VISUALS
from data_v6_t1_data import T1_V6_EXTRAS

OUT_DIR = Path("/Users/mac/Xasharadii Ciyaalka /Interactive Study App")
INDEX_HTML = OUT_DIR / "index.html"
AUDIO_MANIFEST = Path(
    "/Users/mac/.gemini/antigravity/brain/d95fc7b7-30c8-49c9-8e59-8cb2ca5a3a65/scratch/audio_manifest.json"
)

TERM2_ORDER = ["arabic", "sst", "math", "french", "cs", "islamic", "english", "science"]
TERM1_ORDER = ["math", "arabic", "science", "cs", "english", "sst", "islamic", "french"]


def boy_spec(lang_code: str) -> dict:
    lc = (lang_code or "en").lower()
    if lc.startswith("ar"):
        return BOY_VOICES["ar"]
    if lc.startswith("fr"):
        return BOY_VOICES["fr"]
    return BOY_VOICES["en"]


def enrich_subjects() -> None:
    TERM2_SUBJECTS.sort(key=lambda s: TERM2_ORDER.index(s["id"]))
    for idx, s in enumerate(TERM2_SUBJECTS, 1):
        sid = s["id"]
        extra = V4_SUBJECT_EXTRAS[sid]
        subj_jpg = f"images/img_{sid}.jpg"
        s["examOrder"] = idx
        s["image"] = subj_jpg
        s["enTitle"] = extra["enTitle"]
        s["nativeSub"] = extra["nativeSub"]
        s["badge"] = extra["badge"]
        s["shortTitle"] = extra["shortTitle"]
        s["cardPreview"] = extra["cardPreview"]
        # Copy lessons so we attach visualHtml + real Nano Banana artwork
        lessons = []
        for l in extra["lessons"]:
            lc = dict(l)
            lc["image"] = subj_jpg
            lc["visualHtml"] = T2_VISUALS.get(lc["id"], "")
            lessons.append(lc)
        s["lessons"] = lessons
        s["soundboard"] = extra["soundboard"]
        s["trueFalse"] = T2_EXTRA_GAMES[sid]["trueFalse"]
        s["bucketSort"] = T2_EXTRA_GAMES[sid]["bucketSort"]
        s["originalPdfs"] = TERM2_ORIGINAL_PDFS.get(sid, [])
        s["notesHtml"] = ""

    TERM1_SUBJECTS.sort(key=lambda s: TERM1_ORDER.index(s["id"]) if s["id"] in TERM1_ORDER else 99)
    for idx, s in enumerate(TERM1_SUBJECTS, 1):
        sid = s["id"]
        ex = T1_V6_EXTRAS[sid]
        s["examOrder"] = idx
        s["enTitle"] = ex["enTitle"]
        s["nativeSub"] = ex["nativeSub"]
        s["badge"] = ex["badge"]
        s["shortTitle"] = ex["shortTitle"]
        s["image"] = ex["image"]
        s["sticker"] = ex["sticker"]
        s["cardPreview"] = ex["cardPreview"]
        s["lessons"] = ex["lessons"]
        s["soundboard"] = ex["soundboard"]
        s["memoryPairs"] = ex["memoryPairs"]
        s["builderItems"] = ex["builderItems"]
        s["trueFalse"] = ex["trueFalse"]
        s["bucketSort"] = ex["bucketSort"]
        s["originalPdfs"] = TERM1_ORIGINAL_PDFS.get(sid, [])
        s["notesHtml"] = ""


def strip_html(text: str) -> str:
    return re.sub(r"<[^>]+>", " ", text or "").replace("&nbsp;", " ").strip()


def build_audio_manifest() -> list:
    manifest_map = {}

    def add_clip(key: str, text: str, lang: str = "en") -> None:
        clean = re.sub(r"\s+", " ", strip_html(text)).strip()
        if not key or not clean:
            return
        spec = boy_spec(lang)
        manifest_map[key] = {
            "key": key, "voice": spec["voice"], "pitch": spec["pitch"], "rate": spec["rate"], "text": clean,
        }

    for c in GLOBAL_BOY_CLIPS:
        add_clip(c["key"], c["text"], c["lang"])

    for tkey, subjs in [("t2", TERM2_SUBJECTS), ("t1", TERM1_SUBJECTS)]:
        for s in subjs:
            sid = s["id"]
            slang = s.get("lang", "en-US")
            for l in s["lessons"]:
                add_clip(l["audioKey"], l["audioText"], l.get("audioLang", slang))
                for f in l["facts"]:
                    add_clip(f["audioKey"], f["audioText"], f.get("audioLang", slang))
            for g in s["soundboard"]["groups"]:
                for t in g["tiles"]:
                    add_clip(t["audioKey"], t["audioText"], t.get("audioLang", slang))
            for i, fc in enumerate(s["flashcards"]):
                key = f"sj_fc_{tkey}_{sid}_{i}"
                fc["audioKey"] = key
                add_clip(key, fc.get("speak") or fc["a"], slang)
            for i, q in enumerate(s["practice"]):
                key = f"sj_q_{tkey}_{sid}_{i}"
                q["audioKey"] = key
                q_text = re.sub(r"🇸🇴.*$", "", q["q"]).replace("___", "blank").replace("____", "blank")
                add_clip(key, q_text, slang)

    for clip in TERM1_NOTE_CLIPS:
        ov = clip.get("voice", "en-US")
        add_clip(clip["key"], clip["text"], "ar" if ov.startswith("ar") else ("fr" if ov.startswith("fr") else "en"))

    manifest = list(manifest_map.values())
    female = ("FatimaNeural", "JennyNeural", "DeniseNeural", "AriaNeural", "SalmaNeural")
    assert not [m for m in manifest if any(f in m["voice"] for f in female)], "Female voice leaked!"
    return manifest


TERMS_DATA = {
    "term2": {
        "label": "January 2027 Monthly Test",
        "short": "🎯 Jan 2027",
        "syllabusPdf": SYLLABUS_PDF_PATH,
        "dateSheetPdf": "",
        "dateSheetImg": "images/datesheet_jan2027.jpg",
        "dateSheet": TERM2_DATE_SHEET,
        "subjects": TERM2_SUBJECTS,
    },
    "term1": {
        "label": "Term 1 — Half-Yearly",
        "short": "📘 Term 1",
        "syllabusPdf": TERM1_SYLLABUS_PDF,
        "dateSheetPdf": TERM1_DATESHEET_PDF,
        "dateSheetImg": "",
        "dateSheet": TERM1_DATE_SHEET,
        "subjects": TERM1_SUBJECTS,
    },
}


def validate_data(manifest: list) -> None:
    keys = {m["key"] for m in manifest}
    assert [s["id"] for s in TERM2_SUBJECTS] == TERM2_ORDER
    assert [s["id"] for s in TERM1_SUBJECTS] == TERM1_ORDER
    for tk, td in TERMS_DATA.items():
        for s in td["subjects"]:
            sid = f"{tk}:{s['id']}"
            assert (OUT_DIR / s["image"]).exists(), f"{sid} missing image {s['image']}"
            assert len(s["lessons"]) >= 3
            assert len(s["trueFalse"]) >= 5 and len(s["bucketSort"]["items"]) >= 6
            for l in s["lessons"]:
                assert l.get("visualHtml"), f"{sid}/{l['id']} missing visualHtml"
                assert l["audioKey"] in keys
                for f in l["facts"]:
                    assert f["audioKey"] in keys
            for pdf in s["originalPdfs"]:
                p = OUT_DIR / pdf["path"]
                assert p.exists() and p.read_bytes()[:5] == b"%PDF-", f"Bad PDF: {p}"
                assert "correction" not in p.name.lower() and "answer" not in p.name.lower()


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><text y='26' font-size='26'>%F0%9F%9A%80</text></svg>">
<title>SHURIYE JUNIOR — Grade 2 Explorer HQ</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800&family=Noto+Naskh+Arabic:wght@500;600;700&family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
:root {
  --navy: #0F172A; --navy-2: #1E293B; --cyan: #38BDF8; --gold: #FACC15;
  --emerald: #10B981; --bg: #EEF6FF; --ink: #0F172A; --muted: #475569; --border: #CBD5E1;
  --font-head: 'Outfit', system-ui, -apple-system, sans-serif;
  --font-body: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  --font-ar-head: 'Cairo', 'Geeza Pro', Arial, sans-serif;
  --font-ar-read: 'Noto Naskh Arabic', 'Cairo', 'Geeza Pro', Arial, sans-serif;
  --shadow: 0 10px 26px rgba(15,23,42,0.08);
  --shadow-lg: 0 18px 42px rgba(15,23,42,0.14);
}
* { box-sizing: border-box; }
body {
  margin: 0; min-height: 100vh; color: var(--ink); font-family: var(--font-body); line-height: 1.5;
  background: var(--bg);
  background-image: radial-gradient(#CBD5E1 1px, transparent 1px), linear-gradient(180deg, #E0F2FE 0%, #EEF6FF 40%, #F8FAFC 100%);
  background-size: 26px 26px, 100% 100%;
}
button { font-family: inherit; cursor: pointer; border: none; background: none; color: inherit; }
a { color: inherit; } img { max-width: 100%; display: block; }
h1, h2, h3, .font-head { font-family: var(--font-head); }
.rtl { direction: rtl; font-family: var(--font-ar-read); }
.rtl h2, .rtl h3 { font-family: var(--font-ar-head); }

.so-hint { display: inline-block; direction: ltr; unicode-bidi: isolate; text-align: left; background: #FEF9C3; border: 1.5px solid #FACC15; color: #713F12; font-family: var(--font-body); font-size: 0.81rem; font-weight: 700; padding: 3px 10px; border-radius: 10px; margin-top: 5px; }
.junior-tip { display: flex; align-items: flex-start; gap: 12px; margin-top: 12px; padding: 11px 14px; border-radius: 15px; background: #ECFDF5; border: 2px solid #34D399; border-left-width: 6px; direction: ltr; unicode-bidi: isolate; text-align: left; }
.junior-tip img { width: 42px; height: 42px; border-radius: 50%; object-fit: cover; flex-shrink: 0; border: 2px solid #fff; }
.jt-lbl { font-family: var(--font-head); font-size: 0.72rem; letter-spacing: 0.06em; text-transform: uppercase; color: #065F46; font-weight: 800; }
.jt-txt { font-size: 0.9rem; font-weight: 700; color: #14532D; }
body.hide-somali .so-hint, body.hide-somali .junior-tip { display: none !important; }

.is-speaking { background: linear-gradient(135deg, #10B981, #059669) !important; border-color: #047857 !important; color: #FFFFFF !important; box-shadow: 0 0 0 4px rgba(16,185,129,0.28) !important; }
.is-speaking * { color: #FFFFFF !important; }
@keyframes pulseRing { 0%,100% { transform: scale(1); } 50% { transform: scale(1.06); } }
.mascot-speaking { animation: pulseRing 0.7s ease-in-out infinite; box-shadow: 0 0 0 6px rgba(56,189,248,0.45) !important; }

/* Command Bar */
.cmdbar { position: sticky; top: 0; z-index: 60; background: rgba(15,23,42,0.96); backdrop-filter: blur(12px); border-bottom: 3px solid var(--cyan); color: #F8FAFC; padding: 10px 18px; }
.cmdbar-in { max-width: 1200px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; }
.brand-grp { display: flex; align-items: center; gap: 10px; }
.brand-btn { display: flex; align-items: center; gap: 11px; text-align: left; }
.brand-ava { width: 44px; height: 44px; border-radius: 14px; object-fit: cover; border: 2.5px solid var(--cyan); }
.brand-name { font-family: var(--font-head); font-size: 1.08rem; font-weight: 800; letter-spacing: 0.04em; color: var(--gold); line-height: 1.1; }
.brand-tag { font-size: 0.74rem; color: #94A3B8; font-weight: 700; }
.cmd-actions { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
.cmd-btn { display: inline-flex; align-items: center; gap: 6px; padding: 7px 13px; border-radius: 10px; font-size: 0.82rem; font-weight: 800; background: #1E293B; border: 1.5px solid #334155; color: #E2E8F0; }
.cmd-btn:hover { background: #334155; border-color: var(--cyan); }
.cmd-btn.sched { background: #0284C7; border-color: var(--cyan); color: #fff; }
.cmd-btn.hints-on { background: #065F46; border-color: #34D399; color: #ECFDF5; }
.cmd-btn.muted { background: #7F1D1D; border-color: #F87171; color: #FEE2E2; }
.xp-pill { padding: 7px 13px; border-radius: 10px; background: linear-gradient(135deg, #FACC15, #F59E0B); color: #0F172A; font-family: var(--font-head); font-weight: 800; font-size: 0.88rem; }

.wrap { max-width: 1200px; margin: 0 auto; padding: 20px 16px 64px; }

/* Deep-Space Hero Deck + 8-Day Track */
.hq-hero { background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 55%, #0369A1 100%); border: 2px solid var(--cyan); border-radius: 26px; padding: 22px 24px 18px; color: #F8FAFC; box-shadow: var(--shadow-lg); overflow: hidden; }
.hq-top { display: grid; grid-template-columns: minmax(0,1.42fr) minmax(0,1fr); gap: 20px; align-items: center; }
@media (max-width: 880px) { .hq-top { grid-template-columns: minmax(0,1fr); } }
.hq-left { display: flex; gap: 18px; align-items: center; min-width: 0; }
@media (max-width: 560px) { .hq-left { flex-direction: column; text-align: center; } }
.mascot-btn { position: relative; flex-shrink: 0; border-radius: 24px; transition: transform 0.16s; }
.mascot-btn:hover { transform: scale(1.05); }
.mascot-btn img { width: 112px; height: 112px; border-radius: 24px; object-fit: cover; border: 3px solid var(--cyan); }
.mascot-cap { position: absolute; bottom: -8px; left: 50%; transform: translateX(-50%); background: var(--gold); color: #0F172A; font-size: 0.68rem; font-weight: 800; padding: 2px 10px; border-radius: 999px; white-space: nowrap; border: 2px solid #0F172A; }
.hq-eyebrow { display: inline-flex; align-items: center; gap: 6px; padding: 4px 11px; border-radius: 999px; background: rgba(56,189,248,0.18); border: 1px solid rgba(56,189,248,0.5); color: #BAE6FD; font-size: 0.75rem; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase; }
.hq-hero h1 { margin: 8px 0 6px; font-size: clamp(1.5rem, 3vw, 2.2rem); line-height: 1.12; }
.hq-sub { margin: 0 0 13px; font-size: 0.94rem; color: #DBEAFE; font-weight: 600; }
.hq-ctas { display: flex; flex-wrap: wrap; gap: 10px; }
@media (max-width: 560px) { .hq-ctas { justify-content: center; } }
.cta-gold { display: inline-flex; align-items: center; gap: 7px; padding: 10px 18px; border-radius: 13px; background: linear-gradient(180deg,#FDE047,#F59E0B); border-bottom: 4px solid #B45309; color: #0F172A; font-family: var(--font-head); font-weight: 800; font-size: 0.95rem; }
.cta-cyan { display: inline-flex; align-items: center; gap: 7px; padding: 10px 17px; border-radius: 13px; background: rgba(255,255,255,0.12); border: 1.5px solid var(--cyan); border-bottom-width: 4px; color: #fff; font-family: var(--font-head); font-weight: 700; font-size: 0.92rem; }
.hq-right { display: flex; flex-direction: column; gap: 10px; }
.hq-banner { border-radius: 16px; overflow: hidden; border: 2px solid rgba(56,189,248,0.6); }
.hq-banner img { width: 100%; height: 126px; object-fit: cover; }
.readiness { background: rgba(15,23,42,0.75); border: 1.5px solid rgba(148,163,184,0.35); border-radius: 15px; padding: 11px 14px; }
.rd-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
.rd-lbl { font-size: 0.72rem; letter-spacing: 0.08em; text-transform: uppercase; color: #94A3B8; font-weight: 800; }
.rd-pct { font-family: var(--font-head); font-size: 1.32rem; font-weight: 800; color: var(--gold); }
.rd-bar { height: 10px; background: #1E293B; border-radius: 999px; overflow: hidden; margin-bottom: 7px; }
.rd-fill { height: 100%; background: linear-gradient(90deg, var(--cyan), var(--emerald), var(--gold)); transition: width 0.35s; }
.rd-stats { display: flex; flex-wrap: wrap; gap: 6px; font-size: 0.75rem; font-weight: 700; color: #E2E8F0; }
.rd-stats span { background: rgba(255,255,255,0.09); padding: 2px 9px; border-radius: 999px; }

.track-wrap { margin-top: 18px; padding-top: 14px; border-top: 1px solid rgba(148,163,184,0.3); }
.track-title { font-size: 0.74rem; font-weight: 800; letter-spacing: 0.07em; text-transform: uppercase; color: #7DD3FC; margin-bottom: 9px; }
.mission-track { display: grid; grid-template-columns: repeat(8, minmax(0,1fr)); gap: 8px; }
@media (max-width: 980px) { .mission-track { grid-template-columns: repeat(4, minmax(0,1fr)); } }
@media (max-width: 520px) { .mission-track { grid-template-columns: repeat(2, minmax(0,1fr)); } }
.m-stop { min-width: 0; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 8px 5px; border-radius: 13px; background: rgba(15,23,42,0.58); border: 1.5px solid rgba(148,163,184,0.35); color: #E2E8F0; text-align: center; transition: transform 0.14s, border-color 0.15s; }
.m-stop:hover { transform: translateY(-2px); border-color: var(--cyan); }
.m-stop.won { background: rgba(250,204,21,0.2); border-color: var(--gold); color: #FEF08A; }
.m-day { font-size: 0.64rem; font-weight: 800; color: #7DD3FC; text-transform: uppercase; }
.m-ico { font-size: 1.3rem; }
.m-sub { font-size: 0.71rem; font-weight: 800; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%; }

/* Section Head */
.sec-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin: 24px 0 14px; }
.sec-head h2 { margin: 0; font-size: 1.34rem; color: #0F172A; }
.term-sw { display: inline-flex; gap: 4px; padding: 4px; border-radius: 12px; background: #0F172A; }
.term-btn { padding: 7px 14px; border-radius: 9px; font-size: 0.82rem; font-weight: 800; color: #94A3B8; }
.term-btn.active { background: var(--cyan); color: #0F172A; }

/* TALL PORTRAIT-BANNER MISSION CARDS (3-Column Desktop Grid — User's favorite shape!) */
.card-grid { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 18px; }
@media (max-width: 960px) { .card-grid { grid-template-columns: repeat(2, minmax(0,1fr)); } }
@media (max-width: 600px) { .card-grid { grid-template-columns: minmax(0,1fr); } }
.tcard {
  min-width: 0; overflow: hidden; display: flex; flex-direction: column;
  background: #FFFFFF; border: 2.5px solid var(--c, #0284C7); border-bottom-width: 6px;
  border-radius: 24px; box-shadow: var(--shadow); transition: transform 0.16s, box-shadow 0.16s;
}
.tcard:hover { transform: translateY(-4px); box-shadow: var(--shadow-lg); }
.tcard-art { position: relative; height: 176px; overflow: hidden; background: var(--soft, #0F172A); }
.tcard-art img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.35s; }
.tcard:hover .tcard-art img { transform: scale(1.04); }
.tcard-scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(15,23,42,0.08) 0%, rgba(15,23,42,0.42) 56%, rgba(15,23,42,0.88) 100%); }
.tcard-day { position: absolute; top: 11px; left: 11px; background: #0F172A; color: var(--gold); border: 1.5px solid var(--cyan); padding: 3px 10px; border-radius: 999px; font-family: var(--font-head); font-size: 0.72rem; font-weight: 800; }
.tcard-medal { position: absolute; top: 10px; right: 10px; width: 38px; height: 38px; border-radius: 50%; background: rgba(255,255,255,0.92); display: grid; place-items: center; font-size: 1.25rem; box-shadow: 0 4px 10px rgba(0,0,0,0.2); }
.tcard-medal.won { background: var(--gold); border: 2px solid #0F172A; }
.tcard-cap { position: absolute; left: 14px; right: 14px; bottom: 11px; color: #FFFFFF; }
.tcard-title { font-family: var(--font-head); font-size: 1.22rem; font-weight: 800; line-height: 1.15; text-shadow: 0 2px 6px rgba(0,0,0,0.45); }
.tcard-sub { font-size: 0.8rem; font-weight: 700; color: #E2E8F0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.tcard-body { padding: 14px 15px 15px; display: flex; flex-direction: column; gap: 9px; flex: 1; }
.tcard-meta { display: flex; justify-content: space-between; align-items: center; gap: 6px; flex-wrap: wrap; }
.tcard-badge { font-size: 0.72rem; font-weight: 800; padding: 3px 9px; border-radius: 999px; background: #0F172A; color: var(--gold); }
.tcard-stat { font-size: 0.76rem; font-weight: 800; color: #334155; }
.tcard-list { margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 5px; font-size: 0.84rem; font-weight: 700; color: #334155; }
.tcard-list li { display: flex; gap: 6px; align-items: flex-start; }
.tcard-actions { margin-top: auto; display: flex; flex-direction: column; gap: 8px; }
.btn-launch { width: 100%; padding: 11px; border-radius: 13px; background: var(--c, #0284C7); border-bottom: 4px solid rgba(15,23,42,0.28); color: #FFFFFF; font-family: var(--font-head); font-weight: 800; font-size: 0.95rem; }
.btn-launch:hover { filter: brightness(1.07); }
.tcard-row4 { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 6px; }
.btn-sm { padding: 7px 4px; border-radius: 10px; background: #F1F5F9; border: 1.5px solid #CBD5E1; color: #0F172A; font-weight: 800; font-size: 0.74rem; text-align: center; }
.btn-sm:hover { background: #E0F2FE; border-color: var(--cyan); }

/* Subject Header & 5-Tab Segmented Command Strip */
.subj-hdr { background: linear-gradient(135deg, #0F172A 0%, var(--c, #1E3A8A) 135%); border: 2px solid var(--cyan); border-radius: 22px; padding: 18px 20px; color: #fff; margin-bottom: 14px; box-shadow: var(--shadow); }
.subj-hdr-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px; }
.back-hq { padding: 6px 13px; border-radius: 10px; background: rgba(255,255,255,0.14); border: 1px solid rgba(255,255,255,0.3); color: #fff; font-weight: 800; font-size: 0.83rem; }
.subj-hdr-main { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.subj-ico { width: 56px; height: 56px; border-radius: 16px; background: rgba(255,255,255,0.16); border: 2px solid var(--cyan); display: grid; place-items: center; font-size: 1.9rem; }
.subj-hdr h1 { margin: 0; font-size: clamp(1.35rem, 2.5vw, 1.9rem); line-height: 1.15; }
.subj-hdr-sub { font-size: 0.94rem; color: #E2E8F0; font-weight: 700; }

.seg-tabs { display: grid; grid-template-columns: repeat(5, minmax(0,1fr)); gap: 8px; padding: 7px; background: #0F172A; border-radius: 18px; margin-bottom: 18px; box-shadow: var(--shadow); }
@media (max-width: 820px) { .seg-tabs { grid-template-columns: repeat(3, minmax(0,1fr)); } }
@media (max-width: 500px) { .seg-tabs { grid-template-columns: repeat(2, minmax(0,1fr)); } }
.seg-btn { display: flex; align-items: center; justify-content: center; gap: 5px; padding: 10px 7px; border-radius: 12px; color: #CBD5E1; font-weight: 800; font-size: 0.85rem; }
.seg-btn:hover { background: #1E293B; color: #fff; }
.seg-btn.active { background: var(--cyan); color: #0F172A; }
.seg-cnt { font-size: 0.72rem; padding: 1px 6px; border-radius: 999px; background: rgba(15,23,42,0.22); }

/* Mini-Lesson Card + Rich Visual Diagrams */
.chap-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 14px; }
.chap-pills { display: flex; flex-wrap: wrap; gap: 7px; }
.chap-pill { padding: 8px 14px; border-radius: 12px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.84rem; color: #334155; }
.chap-pill.active { background: #0F172A; border-color: var(--cyan); color: var(--gold); }
.chap-pill.done { border-color: var(--emerald); }
.view-btn { padding: 8px 13px; border-radius: 11px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.82rem; color: #0F172A; }

.lesson-split { background: #fff; border: 2px solid #CBD5E1; border-bottom: 5px solid var(--c,#0284C7); border-radius: 22px; overflow: hidden; box-shadow: var(--shadow); margin-bottom: 18px; }
.ls-top { display: grid; grid-template-columns: minmax(0,0.9fr) minmax(0,1.3fr); }
@media (max-width: 820px) { .ls-top { grid-template-columns: minmax(0,1fr); } }
.ls-art { position: relative; background: #0F172A; min-height: 220px; overflow: hidden; }
.ls-art img { width: 100%; height: 100%; object-fit: cover; min-height: 220px; }
.ls-ch { position: absolute; top: 10px; left: 10px; background: #0F172A; color: var(--gold); border: 1px solid var(--cyan); padding: 3px 10px; border-radius: 8px; font-size: 0.72rem; font-weight: 800; }
.ls-done { position: absolute; top: 10px; right: 10px; background: var(--emerald); color: #fff; padding: 3px 10px; border-radius: 8px; font-size: 0.72rem; font-weight: 800; }
.ls-copy { padding: 20px 22px; }
.ls-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 6px; }
.ls-title { margin: 0; font-size: 1.35rem; color: #0F172A; display: flex; align-items: center; gap: 8px; }
.listen-btn { display: inline-flex; align-items: center; gap: 6px; padding: 9px 16px; border-radius: 11px; background: linear-gradient(180deg,#FACC15,#F59E0B); border-bottom: 3px solid #B45309; color: #0F172A; font-weight: 800; font-size: 0.88rem; }
.ls-sum { font-size: 1.01rem; color: #334155; font-weight: 600; line-height: 1.65; margin: 8px 0 0; }
.lesson-split.rtl-card .ls-sum { font-family: var(--font-ar-read); font-size: 1.22rem; line-height: 1.9; }

/* VISUAL TEACHING DIAGRAMS (.vd-*) */
.vd-box { margin: 0; padding: 16px 20px; background: linear-gradient(135deg, #F0F9FF, #FFFBEB); border-top: 2px solid #BAE6FD; border-bottom: 2px solid #BAE6FD; }
.vd-title { font-family: var(--font-head); font-size: 0.98rem; font-weight: 800; color: #0F172A; margin-bottom: 11px; }
.vd-grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 10px; }
.vd-grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 10px; }
.vd-grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 10px; }
@media (max-width: 680px) { .vd-grid-4, .vd-grid-3 { grid-template-columns: repeat(2, minmax(0,1fr)); } .vd-grid-2 { grid-template-columns: minmax(0,1fr); } }
.vd-card { background: #FFFFFF; border: 2px solid var(--vc, #38BDF8); border-bottom-width: 4px; border-radius: 14px; padding: 10px 8px; text-align: center; }
.vd-ico { font-size: 1.55rem; line-height: 1.15; margin-bottom: 3px; }
.vd-k { font-size: 0.72rem; font-weight: 800; color: var(--vc, #0284C7); text-transform: uppercase; }
.vd-v { font-family: var(--font-head); font-size: 0.98rem; font-weight: 800; color: #0F172A; }
.vd-card small { font-size: 0.76rem; color: #475569; font-weight: 700; display: block; margin-top: 2px; }
.vd-col { background: #fff; border: 2px solid var(--vc,#0284C7); border-radius: 14px; padding: 12px; text-align: center; }
.vd-col-h { font-family: var(--font-head); font-weight: 800; font-size: 0.92rem; color: var(--vc,#0F172A); margin-bottom: 8px; }
.vd-eq { display: flex; justify-content: center; gap: 8px; align-items: center; font-weight: 800; font-size: 1.08rem; margin: 5px 0; }
.vd-hi { background: #DCFCE7; color: #166534; padding: 2px 10px; border-radius: 8px; }
.vd-eq-big { text-align: center; margin-top: 10px; font-size: 1.05rem; font-weight: 800; color: #1E3A8A; }
.vd-bag { background: #fff; border: 2px dashed #0284C7; border-radius: 14px; padding: 10px; text-align: center; font-size: 1.25rem; }
.vd-bag b { display: block; font-size: 0.78rem; color: #0369A1; } .vd-bag small { display: block; font-size: 0.74rem; color: #475569; font-weight: 800; }
.vd-pair-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 10px; }
.vd-badge { font-size: 0.84rem; font-weight: 800; padding: 5px 12px; border-radius: 999px; }
.vd-chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 6px; }
.vd-chips span { background: #F1F5F9; padding: 5px 10px; border-radius: 999px; font-weight: 800; font-size: 0.84rem; }
.vd-flow { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 8px; }
.vd-step { position: relative; background: #fff; border: 2px solid #0284C7; border-radius: 14px; padding: 10px 12px; text-align: center; min-width: 105px; }
.vd-step span { position: absolute; top: -9px; left: -9px; width: 22px; height: 22px; border-radius: 50%; background: #0F172A; color: var(--gold); font-size: 0.72rem; font-weight: 800; display: grid; place-items: center; }
.vd-step b { display: block; font-size: 1.25rem; } .vd-step small { font-size: 0.78rem; font-weight: 800; color: #334155; }
.vd-arr { font-size: 1.35rem; font-weight: 900; color: #0284C7; }
.vd-flag { display: grid; grid-template-columns: 110px 1fr; border-radius: 12px; overflow: hidden; border: 2px solid #0F172A; }
.fl-red { background: #DC2626; color: #fff; font-weight: 800; display: grid; place-items: center; text-align: center; padding: 10px; }
.fl-stripes div { padding: 8px 12px; font-weight: 800; font-size: 0.86rem; }
.vd-table { display: flex; flex-direction: column; gap: 6px; background: #fff; padding: 12px; border-radius: 12px; border: 1.5px solid #CBD5E1; font-weight: 800; font-size: 0.9rem; }
.vd-math-col { display: inline-grid; gap: 3px; background: #F8FAFC; border: 2px solid #CBD5E1; border-radius: 12px; padding: 10px 18px; font-family: monospace; font-size: 1.15rem; font-weight: 800; }
.vd-math-col > div { display: flex; justify-content: flex-end; gap: 16px; }
.vd-math-col .mc-hdr { font-size: 0.76rem; color: #0284C7; }
.vd-math-col .mc-carry { font-size: 0.78rem; color: #DC2626; }
.vd-math-col .mc-op { border-bottom: 3px solid #0F172A; padding-bottom: 3px; }
.vd-math-col .mc-ans { color: #059669; }
.vd-swatches { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; }
.vd-swatches span { padding: 8px 13px; border-radius: 12px; font-weight: 800; font-size: 0.88rem; }
.vd-tux { display: grid; grid-template-columns: 95px 1fr 95px; gap: 8px; }
.tx-bar { background: #1E293B; color: #fff; border-radius: 12px; padding: 10px 6px; text-align: center; font-size: 0.78rem; }
.tx-canvas { background: #fff; border: 2px dashed #0284C7; border-radius: 12px; display: grid; place-items: center; text-align: center; padding: 14px; font-size: 0.9rem; }
.tx-colors { display: flex; align-items: center; justify-content: center; gap: 6px; margin-top: 10px; }
.tx-colors span { width: 24px; height: 24px; border-radius: 6px; border: 1.5px solid #fff; box-shadow: 0 2px 5px rgba(0,0,0,0.2); }
.vd-tree { text-align: center; display: flex; flex-direction: column; gap: 6px; align-items: center; }
.tr-row { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; }
.vd-pyramid { display: flex; flex-direction: column; align-items: center; gap: 6px; }
.vd-pyramid div { text-align: center; font-weight: 800; border-radius: 10px; padding: 8px 14px; color: #fff; font-size: 0.88rem; }
.py-1 { background: #EF4444; width: 62%; min-width: 240px; } .py-2 { background: #2563EB; width: 80%; min-width: 270px; } .py-3 { background: #10B981; width: 96%; }

.ls-bottom { padding: 15px 20px 18px; background: #F8FAFC; }
.facts-lbl { font-size: 0.74rem; font-weight: 800; letter-spacing: 0.06em; text-transform: uppercase; color: #475569; margin-bottom: 8px; }
.facts-grid { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 9px; }
@media (max-width: 680px) { .facts-grid { grid-template-columns: minmax(0,1fr); } }
.fact-tile { min-width: 0; display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 10px 13px; border-radius: 12px; background: #fff; border: 2px solid #CBD5E1; border-bottom-width: 4px; text-align: left; }
.fact-tile:hover { border-color: #0284C7; background: #E0F2FE; }
.fact-tile.rtl-fact { direction: rtl; text-align: right; }
.fk { font-size: 0.72rem; font-weight: 800; color: #0369A1; text-transform: uppercase; }
.fv { font-size: 0.96rem; font-weight: 800; color: #0F172A; }
.fact-tile.rtl-fact .fv { font-family: var(--font-ar-head); font-size: 1.12rem; }
.ls-foot { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-top: 13px; }
.complete-btn { padding: 10px 18px; border-radius: 12px; background: linear-gradient(180deg,#10B981,#059669); border-bottom: 4px solid #047857; color: #fff; font-weight: 800; font-size: 0.92rem; }
.complete-btn.done { background: #DCFCE7; border-color: #16A34A; color: #166534; }

/* Panels, Soundboards, Labs, Games */
.panel { background: #fff; border: 2px solid #CBD5E1; border-bottom-width: 5px; border-radius: 22px; padding: 20px; box-shadow: var(--shadow); margin-bottom: 18px; }
.panel h2 { margin: 0 0 4px; font-size: 1.24rem; }
.panel-sub { margin: 0 0 12px; font-size: 0.92rem; color: #475569; font-weight: 600; }
.sb-grp { font-family: var(--font-head); font-size: 1rem; font-weight: 700; margin: 14px 0 8px; }
.sb-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(160px, 1fr)); gap: 10px; }
.sb-tile { position: relative; min-width: 0; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 4px; padding: 13px 10px; border-radius: 14px; background: #F8FAFC; border: 2px solid #CBD5E1; border-bottom-width: 4px; }
.sb-tile:hover { border-color: #0284C7; background: #E0F2FE; transform: translateY(-2px); }
.sb-sw { width: 38px; height: 38px; border-radius: 10px; border: 2px solid #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.18); }
.sb-bdg { position: absolute; top: 6px; right: 6px; font-size: 0.65rem; font-weight: 800; padding: 2px 6px; border-radius: 6px; background: #0F172A; color: var(--gold); }
.sb-main { font-weight: 800; font-size: 0.98rem; color: #0F172A; }
.sb-tile.rtl-tile .sb-main { font-family: var(--font-ar-head); font-size: 1.15rem; direction: rtl; }
.sb-sub { font-size: 0.75rem; color: #475569; font-weight: 600; }

.lab-box { background: linear-gradient(135deg,#0F172A,#1E3A8A); color: #F8FAFC; border: 2px solid var(--cyan); border-radius: 22px; padding: 18px 20px; margin-bottom: 18px; }
.lab-box h3 { margin: 0 0 6px; color: var(--gold); font-size: 1.14rem; }
.lab-sub { margin: 0 0 12px; color: #DBEAFE; font-size: 0.9rem; font-weight: 600; }
.lab-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
.lchip { padding: 8px 13px; border-radius: 10px; background: #fff; color: #0F172A; font-weight: 800; font-size: 0.86rem; border: 2px solid #CBD5E1; }
.lchip.sel { background: var(--cyan); border-color: #fff; }
.lchip.good { background: #DCFCE7; border-color: #16A34A; color: #166534; }
.lchip.bad { background: #FEE2E2; border-color: #DC2626; color: #991B1B; }
.lab-fb { margin-top: 10px; padding: 10px 14px; border-radius: 12px; background: rgba(255,255,255,0.96); color: #0F172A; font-weight: 800; font-size: 0.92rem; }
.sort-tray { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px; }
.sort-it { padding: 7px 11px; border-radius: 10px; background: #fff; color: #0F172A; font-weight: 800; font-size: 0.84rem; }
.sort-it.hi { background: #DCFCE7; border: 2px solid #10B981; } .sort-it.dim { opacity: 0.3; }
.nl-box { background: #fff; color: #0F172A; border-radius: 14px; padding: 10px; overflow-x: auto; }
.bal-stage { background: #fff; border-radius: 14px; padding: 14px; text-align: center; }
.beam { width: 220px; height: 10px; background: #334155; border-radius: 999px; margin: 10px auto 0; transition: transform 0.35s; }

/* 5-Game Arcade */
.sub-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.sub-btn { padding: 9px 14px; border-radius: 11px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.84rem; color: #334155; }
.sub-btn.active { background: #0F172A; border-color: var(--cyan); color: var(--gold); }
.fc-wrap { max-width: 660px; margin: 0 auto; text-align: center; }
.fc-card { min-height: 240px; background: #fff; border: 3px solid var(--cyan); border-bottom-width: 7px; border-radius: 24px; padding: 28px 22px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; cursor: pointer; box-shadow: var(--shadow); }
.fc-card.flipped { background: #ECFDF5; border-color: var(--emerald); }
.fc-txt { font-family: var(--font-head); font-size: clamp(1.25rem, 2.8vw, 1.85rem); font-weight: 800; }
.fc-card.rtl .fc-txt { font-family: var(--font-ar-head); }
.mem-grid { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 10px; }
@media (max-width: 640px) { .mem-grid { grid-template-columns: repeat(3, minmax(0,1fr)); } }
.mem-tile { min-height: 88px; padding: 10px; border-radius: 14px; background: linear-gradient(135deg,#0F172A,#1E3A8A); color: var(--gold); border: 2px solid var(--cyan); font-weight: 800; font-size: 0.96rem; display: grid; place-items: center; text-align: center; }
.mem-tile.open { background: #fff; color: #0F172A; border-color: #F59E0B; }
.mem-tile.matched { background: #DCFCE7; color: #166534; border-color: var(--emerald); }
.bld-tray { min-height: 56px; display: flex; flex-wrap: wrap; gap: 8px; padding: 12px; border-radius: 14px; background: #EFF6FF; border: 2px dashed #0284C7; margin: 10px 0; }
.bld-chip { padding: 8px 14px; border-radius: 10px; background: #fff; border: 2px solid #CBD5E1; border-bottom-width: 3px; font-weight: 800; }
.bld-chip.in { background: #0F172A; color: var(--gold); border-color: var(--cyan); }
.tf-stmt { background: #F0F9FF; border: 2px solid #7DD3FC; border-radius: 18px; padding: 22px; font-family: var(--font-head); font-size: 1.32rem; font-weight: 700; text-align: center; margin: 14px 0; }
.bucket-btns { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 12px; margin-top: 14px; }
.bucket-btn { padding: 18px 12px; border-radius: 18px; background: linear-gradient(135deg,#0F172A,#1E3A8A); color: var(--gold); border: 3px solid var(--cyan); font-family: var(--font-head); font-size: 1.08rem; font-weight: 800; }
.bucket-btn:hover { transform: translateY(-2px); background: #0284C7; color: #fff; }

/* Exam, Worksheets & Original PDFs */
.test-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; background: #0F172A; color: #fff; border-radius: 14px; padding: 12px 16px; margin-bottom: 12px; }
.q-nums { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
.qn { width: 38px; height: 38px; border-radius: 10px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; }
.qn.cur { background: #0F172A; border-color: var(--cyan); color: var(--gold); }
.qn.ans { background: #DBEAFE; border-color: #3B82F6; color: #1E3A8A; }
.qn.right { background: #DCFCE7; border-color: var(--emerald); color: #166534; }
.qn.wrong { background: #FEE2E2; border-color: #EF4444; color: #991B1B; }
.q-card { background: #fff; border: 2px solid #CBD5E1; border-bottom: 5px solid #0284C7; border-radius: 20px; padding: 20px; box-shadow: var(--shadow); }
.q-text { font-family: var(--font-head); font-size: 1.22rem; font-weight: 700; margin: 10px 0 14px; }
.q-card.rtl .q-text { font-family: var(--font-ar-head); font-size: 1.38rem; }
.opt-list { display: flex; flex-direction: column; gap: 9px; }
.opt-btn { display: flex; align-items: center; gap: 11px; width: 100%; text-align: left; padding: 12px 15px; border-radius: 12px; background: #F8FAFC; border: 2px solid #CBD5E1; border-bottom-width: 3px; font-weight: 800; }
.q-card.rtl .opt-btn { text-align: right; }
.opt-btn.picked { background: #DBEAFE; border-color: #0284C7; }
.opt-btn.correct { background: #DCFCE7; border-color: var(--emerald); color: #166534; }
.opt-btn.incorrect { background: #FEE2E2; border-color: #EF4444; color: #991B1B; }
.opt-l { width: 28px; height: 28px; border-radius: 8px; background: #0F172A; color: var(--gold); display: grid; place-items: center; font-size: 0.8rem; flex-shrink: 0; }
.ws-item { padding: 12px 0; border-bottom: 1.5px dashed #CBD5E1; } .ws-item:last-child { border-bottom: none; }
.ws-in, .ws-ta { width: 100%; max-width: 460px; padding: 9px 12px; border-radius: 10px; border: 2px solid #CBD5E1; font-family: inherit; font-weight: 700; margin-top: 6px; }
.ws-ta { max-width: 100%; min-height: 70px; }
.model-box { margin-top: 8px; padding: 10px 12px; border-radius: 10px; background: #DCFCE7; border: 1.5px solid #34D399; color: #14532D; font-weight: 700; font-size: 0.9rem; }
.pdf-cat { font-family: var(--font-head); font-size: 1.05rem; font-weight: 800; margin: 16px 0 9px; }
.pdf-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px,1fr)); gap: 12px; }
.pdf-card { background: #fff; border: 2px solid #CBD5E1; border-left: 5px solid #0284C7; border-radius: 15px; padding: 14px; display: flex; flex-direction: column; gap: 8px; }
.pdf-meta { display: flex; justify-content: space-between; font-size: 0.72rem; font-weight: 800; }
.pdf-type { background: #FEE2E2; color: #991B1B; padding: 2px 7px; border-radius: 6px; }
.pdf-title { margin: 0; font-size: 0.94rem; font-weight: 800; line-height: 1.32; }
.pdf-acts { margin-top: auto; display: flex; gap: 7px; }
.pdf-open { flex: 1; text-align: center; padding: 8px 10px; border-radius: 9px; background: #0F172A; color: var(--gold); font-weight: 800; font-size: 0.82rem; text-decoration: none; }
.pdf-dl { padding: 8px 11px; border-radius: 9px; background: #E0F2FE; color: #0369A1; font-weight: 800; font-size: 0.82rem; text-decoration: none; }
.win-banner { background: linear-gradient(135deg,#FACC15,#F59E0B); color: #0F172A; border-radius: 16px; padding: 14px 18px; margin-bottom: 14px; text-align: center; font-family: var(--font-head); font-size: 1.1rem; font-weight: 800; }
.modal-bg { position: fixed; inset: 0; z-index: 100; background: rgba(15,23,42,0.68); backdrop-filter: blur(4px); display: flex; align-items: center; justify-content: center; padding: 16px; }
.modal-box { background: #F8FAFC; border: 3px solid var(--cyan); border-radius: 24px; width: 100%; max-width: 840px; max-height: 90vh; overflow-y: auto; padding: 22px; }
.modal-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 14px; }
.close-x { width: 38px; height: 38px; border-radius: 10px; background: #0F172A; color: var(--gold); font-size: 1.25rem; font-weight: 900; }
.ds-table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 14px; overflow: hidden; margin-bottom: 14px; border: 1px solid #CBD5E1; }
.ds-table th, .ds-table td { padding: 10px 12px; border-bottom: 1px solid #E2E8F0; text-align: left; font-size: 0.88rem; }
.ds-table th { background: #0F172A; color: var(--gold); font-family: var(--font-head); }
.ds-jump { padding: 4px 10px; border-radius: 8px; background: #E0F2FE; color: #0369A1; font-weight: 800; font-size: 0.8rem; }
.play-btn { background: #E0F2FE; border: 1.5px solid var(--cyan); color: #0369A1; padding: 5px 11px; border-radius: 8px; font-weight: 800; font-size: 0.8rem; }
.foot-note { text-align: center; color: #64748B; font-size: 0.8rem; font-weight: 700; margin-top: 30px; }
</style>
</head>
<body class="hide-somali">
<div id="app"></div>
<script>
const TERMS = __TERMS_JSON__;
const STORAGE_KEY = "shuriye_jr_g2_v6";

let state = {
  term: "term2", view: "home", subjectId: null, tab: "learn", gameSub: "flash", examSub: "mcq",
  hintsOn: false, muted: false, stars: 0,
  learnedLessons: {}, gamesDone: {}, stickers: {}, flashKnown: {}, bestScores: {}, writtenDrafts: {},
};
try { const sv = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null"); if (sv && typeof sv === "object") state = { ...state, ...sv }; } catch (_) {}
function saveState() { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {} document.body.classList.toggle("hide-somali", !state.hintsOn); }
document.body.classList.toggle("hide-somali", !state.hintsOn);

let showDateModal = false, lessonIdx = 0, seeAllLessons = false;
let fcIdx = 0, fcFlipped = false;
let memCards = [], memOpen = [], memLock = false, memMatches = 0, memKey = "";
let bldIdx = 0, bldPicked = [], bldMsg = "";
let tfIdx = 0, tfScore = 0, tfStreak = 0, tfMsg = "", tfDone = false, tfKey = "";
let bsIdx = 0, bsScore = 0, bsMsg = "", bsDone = false, bsKey = "";
let mathJumps = 4, mathStep = 3, mathSortMode = "all", arMatchPick = 0, arMatchMsg = "", sstSortMsg = "", sstIdx = 0, sciPopped = false, csFindTarget = 0, csFindMsg = "";
let testMode = "practice", testShuffle = true, testOrder = [], testIdx = 0, testAnswers = {}, testSubmitted = false, testTimerSec = 900, testTimerId = null, testKey = "";
let wsDrafts = {}, wsResults = {}, showModel = {};

let currentAudio = null, currentEl = null;
function clearSpk() { if (currentEl) { currentEl.classList.remove("is-speaking","mascot-speaking"); currentEl = null; } }
function stopAudio() { if (currentAudio) { try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {} currentAudio = null; } clearSpk(); }
function speakKey(key, el = null) {
  if (state.muted || !key) return; stopAudio();
  const a = new Audio(`audio/${key}.mp3`); currentAudio = a;
  if (el) { currentEl = el; el.classList.add(el.classList.contains("mascot-btn") ? "mascot-speaking" : "is-speaking"); }
  const end = () => { if (currentAudio === a) { currentAudio = null; clearSpk(); } };
  a.addEventListener("ended", end); a.addEventListener("error", end); a.play().catch(end);
}
function playCheer() { if (!state.muted) speakKey(`sj_cheer_${1 + Math.floor(Math.random()*4)}`); }
function playTryAgain() { if (!state.muted) speakKey("sj_try_1"); }
function esc(s) { return String(s ?? "").replace(/[&<>"']/g, m => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[m])); }
function normStr(v) { return String(v||"").trim().toLowerCase().replace(/[\u064B-\u065F\u0670]/g,""); }
function curTerm() { return TERMS[state.term] || TERMS.term2; }
function getSubj(id) { return curTerm().subjects.find(s => s.id === id) || curTerm().subjects[0]; }
function addStars(n) { state.stars = (state.stars || 0) + n; saveState(); }
function gk(g) { return `${state.term}:${state.subjectId}:${g}`; }

function calcStats() {
  const t = curTerm().subjects;
  const totalL = t.reduce((a, s) => a + (s.lessons || []).length, 0);
  const doneL = t.reduce((a, s) => a + (s.lessons || []).filter(l => state.learnedLessons[l.id]).length, 0);
  const totalG = t.length * 5;
  const doneG = t.reduce((a, s) => a + ["flash","memory","builder","tf","sort"].filter(g => state.gamesDone[`${state.term}:${s.id}:${g}`]).length, 0);
  const wonM = t.filter(s => state.stickers[`${state.term}:${s.id}`]).length;
  const pct = Math.min(100, Math.round(((doneL + doneG + wonM * 2) / (totalL + totalG + t.length * 2)) * 100));
  return { totalL, doneL, totalG, doneG, wonM, pct };
}

function goHome() { stopAudio(); stopTimer(); state.view = "home"; saveState(); render(); window.scrollTo({ top:0, behavior:"smooth" }); }
function openSubj(id, tab = "learn") {
  stopAudio(); stopTimer(); state.view = "subject"; state.subjectId = id; state.tab = tab;
  lessonIdx = 0; seeAllLessons = false; fcIdx = 0; fcFlipped = false; bldIdx = 0; bldPicked = []; bldMsg = "";
  initMem(true); initTf(true); initBs(true); initTest(true);
  saveState(); render(); window.scrollTo({ top:0, behavior:"smooth" });
}
function setTab(t) { stopAudio(); if (t !== "exam") stopTimer(); state.tab = t; if (t === "games") { initMem(false); initTf(false); initBs(false); } if (t === "exam") initTest(false); saveState(); render(); }
function switchTerm(t) { stopAudio(); stopTimer(); state.term = t; state.view = "home"; saveState(); render(); }
function toggleHints() { state.hintsOn = !state.hintsOn; saveState(); render(); }
function toggleMute() { state.muted = !state.muted; if (state.muted) stopAudio(); saveState(); render(); }
function completeLesson(lid) { if (!state.learnedLessons[lid]) { state.learnedLessons[lid] = true; addStars(2); playCheer(); } render(); }

function initMem(force) {
  const s = getSubj(state.subjectId), k = `${state.term}:${s.id}`;
  if (!force && memKey === k && memCards.length) return;
  memKey = k; const deck = [];
  (s.memoryPairs || []).slice(0,6).forEach((p,i)=>{ deck.push({pid:i,text:p.a,side:"a"}); deck.push({pid:i,text:p.b,side:"b"}); });
  for (let i=deck.length-1;i>0;i--) { const j=Math.floor(Math.random()*(i+1)); [deck[i],deck[j]]=[deck[j],deck[i]]; }
  memCards = deck.map((d,idx)=>({...d,idx,matched:false})); memOpen=[]; memLock=false; memMatches=0;
}
function flipMem(idx) {
  if (memLock || !memCards[idx] || memCards[idx].matched || memOpen.includes(idx)) return;
  memOpen.push(idx); render();
  if (memOpen.length === 2) {
    memLock = true; const [a,b] = memOpen.map(i=>memCards[i]);
    if (a.pid === b.pid && a.side !== b.side) {
      setTimeout(()=>{ a.matched=b.matched=true; memOpen=[]; memLock=false; memMatches++; playCheer();
        if (memMatches===memCards.length/2 && !state.gamesDone[gk("memory")]) { state.gamesDone[gk("memory")]=true; addStars(3); } render(); }, 320);
    } else setTimeout(()=>{ memOpen=[]; memLock=false; render(); }, 620);
  }
}
function pickBldIdx(i) { const s=getSubj(state.subjectId), it=(s.builderItems||[])[bldIdx%(s.builderItems||[1]).length]; if (it&&it.tokens[i]!==undefined){ bldPicked.push(it.tokens[i]); bldMsg=""; render(); } }
function checkBld() {
  const s=getSubj(state.subjectId), it=(s.builderItems||[])[bldIdx%s.builderItems.length];
  if (bldPicked.length===it.answer.length && bldPicked.every((v,i)=>v===it.answer[i])) {
    bldMsg="✅ Awesome! Perfect order!"; playCheer();
    if (!state.gamesDone[gk("builder")] && bldIdx===s.builderItems.length-1) { state.gamesDone[gk("builder")]=true; addStars(3); }
  } else { bldMsg="❌ Try again! Check the order."; playTryAgain(); }
  render();
}
function initTf(force) { const k=`${state.term}:${state.subjectId}`; if (!force && tfKey===k) return; tfKey=k; tfIdx=0; tfScore=0; tfStreak=0; tfMsg=""; tfDone=false; }
function answerTf(choice) {
  const s=getSubj(state.subjectId), list=s.trueFalse||[], cur=list[tfIdx]; if (!cur || tfDone) return;
  if (choice===cur.ans) { tfScore++; tfStreak++; tfMsg=`✅ Correct! ${cur.why}`; playCheer(); }
  else { tfStreak=0; tfMsg=`❌ ${cur.why}`; playTryAgain(); }
  if (tfIdx+1 >= list.length) { tfDone=true; if (!state.gamesDone[gk("tf")]) { state.gamesDone[gk("tf")]=true; addStars(3); } }
  render();
}
function nextTf() { const s=getSubj(state.subjectId); if (tfIdx+1 < (s.trueFalse||[]).length) { tfIdx++; tfMsg=""; } render(); }
function initBs(force) { const k=`${state.term}:${state.subjectId}`; if (!force && bsKey===k) return; bsKey=k; bsIdx=0; bsScore=0; bsMsg=""; bsDone=false; }
function pickBucket(b) {
  const s=getSubj(state.subjectId), items=s.bucketSort.items, cur=items[bsIdx]; if (!cur || bsDone) return;
  if (cur.b===b) { bsScore++; bsMsg="✅ Spot on! Right bucket!"; playCheer(); }
  else { bsMsg=`❌ That belongs in ${cur.b==='A'?s.bucketSort.bucketA:s.bucketSort.bucketB}!`; playTryAgain(); }
  if (bsIdx+1 >= items.length) { bsDone=true; if (!state.gamesDone[gk("sort")]) { state.gamesDone[gk("sort")]=true; addStars(3); } }
  else bsIdx++;
  render();
}

function stopTimer() { if (testTimerId) { clearInterval(testTimerId); testTimerId=null; } }
function startTimer() {
  stopTimer(); testTimerSec=900;
  testTimerId=setInterval(()=>{
    if (testSubmitted||state.tab!=="exam"||testMode!=="timed") { stopTimer(); return; }
    testTimerSec--; const el=document.getElementById("timerDisp");
    if (el) el.textContent=`${Math.floor(testTimerSec/60)}:${String(testTimerSec%60).padStart(2,"0")}`;
    if (testTimerSec<=0) { stopTimer(); submitExam(); }
  }, 1000);
}
function initTest(force) {
  const s=getSubj(state.subjectId), k=`${state.term}:${s.id}`; if (!force && testKey===k && testOrder.length) return;
  testKey=k; testOrder=s.practice.map((_,i)=>i);
  if (testShuffle) { for (let i=testOrder.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [testOrder[i],testOrder[j]]=[testOrder[j],testOrder[i]]; } }
  testIdx=0; testAnswers={}; testSubmitted=false; stopTimer(); if (testMode==="timed") startTimer();
}
function pickOpt(ri,oi) { if (testSubmitted) return; const s=getSubj(state.subjectId); if (testMode==="practice"&&testAnswers[ri]!==undefined) return; testAnswers[ri]=oi; if (testMode==="practice"){ if(oi===s.practice[ri].ans) playCheer(); else playTryAgain(); } render(); }
function submitExam() {
  stopTimer(); testSubmitted=true; const s=getSubj(state.subjectId); let cor=0;
  s.practice.forEach((q,i)=>{ if (testAnswers[i]===q.ans) cor++; });
  const pct=Math.round((cor/s.practice.length)*100), sk=`${state.term}:${s.id}`;
  state.bestScores[sk]=Math.max(state.bestScores[sk]||0,pct);
  if (pct>=70) { const fresh=!state.stickers[sk]; state.stickers[sk]=true; addStars(fresh?5:2); speakKey(fresh?"sj_sticker_win":"sj_cheer_4"); } else playTryAgain();
  saveState(); render();
}
function checkWs(wk,wi,ii) { const s=getSubj(state.subjectId), it=s.worksheets[wi].items[ii]; const ok=(it.answers||[]).some(a=>normStr(a)===normStr(wsDrafts[wk]||"")); wsResults[wk]=ok?"ok":"no"; if(ok) playCheer(); else playTryAgain(); render(); }

function renderBar() {
  return `<header class="cmdbar"><div class="cmdbar-in">
    <div class="brand-grp">
      <button class="brand-btn" onclick="goHome()"><img class="brand-ava" src="images/mascot_boy.jpg" alt="Shuriye Junior"><div><div class="brand-name">SHURIYE JUNIOR</div><div class="brand-tag">Grade 2 Explorer HQ • ${state.term==='term2'?'Jan 2027':'Term 1'}</div></div></button>
      ${state.view==='subject'?`<button class="cmd-btn" onclick="goHome()">⌂ HQ</button>`:""}
    </div>
    <div class="cmd-actions">
      <button class="cmd-btn sched" onclick="showDateModal=true;render();">📅 Exam Schedule</button>
      <button class="cmd-btn ${state.hintsOn?'hints-on':''}" onclick="toggleHints()">${state.hintsOn?'🇸🇴 Hints ON':'🇸🇴 Hints'}</button>
      <button class="cmd-btn ${state.muted?'muted':''}" onclick="toggleMute()">${state.muted?'🔇 Muted':'🔊 Audio'}</button>
      <div class="xp-pill">⭐ ${state.stars} XP</div>
    </div>
  </div></header>`;
}

function renderModal() {
  if (!showDateModal) return "";
  const t = curTerm();
  const rows = t.dateSheet.map((r,i) => {
    const s = t.subjects.find(x => x.id === r.id) || {};
    return `<tr><td><strong>Day ${i+1} • ${esc(r.date)}</strong><br><span style="font-size:0.78rem;color:#64748B;">${esc(r.day)}</span></td><td><button class="ds-jump" onclick="showDateModal=false;openSubj('${esc(r.id)}')">${esc(s.sticker?s.sticker.icon:'📘')} ${esc(s.enTitle||r.subject)}</button></td><td style="font-weight:700;">${esc(r.topic||s.nativeSub||'')}</td></tr>`;
  }).join("");
  return `<div class="modal-bg" onclick="if(event.target===this){showDateModal=false;render();}"><div class="modal-box">
    <div class="modal-head"><div><h2 style="margin:0;">📅 Grade 2 Exam Schedule — ${esc(t.label)}</h2><div style="font-size:0.86rem;color:#475569;font-weight:700;">City Private School • Arabs Track A + French</div></div><button class="close-x" onclick="showDateModal=false;render();">×</button></div>
    <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px;">
      ${t.syllabusPdf?`<a class="pdf-open" style="flex:0;" href="${esc(t.syllabusPdf)}" target="_blank" rel="noopener">📄 Syllabus PDF ↗</a>`:""}
      ${t.dateSheetPdf?`<a class="pdf-dl" href="${esc(t.dateSheetPdf)}" target="_blank" rel="noopener">📅 Date Sheet PDF ↗</a>`:""}
    </div>
    <table class="ds-table"><thead><tr><th>Day &amp; Date</th><th>Subject</th><th>Topics</th></tr></thead><tbody>${rows}</tbody></table>
    ${t.dateSheetImg?`<div style="background:#fff;border:1.5px solid #CBD5E1;border-radius:14px;padding:10px;"><img src="${esc(t.dateSheetImg)}" alt="Official Date Sheet" style="width:100%;border-radius:8px;"></div>`:""}
  </div></div>`;
}

function renderHome() {
  const st = calcStats(), t = curTerm(), first = t.subjects[0];
  const trackHtml = t.subjects.map((s,i)=>{
    const won = !!state.stickers[`${state.term}:${s.id}`];
    return `<button class="m-stop ${won?'won':''}" onclick="openSubj('${s.id}','learn')"><span class="m-day">Day ${i+1} • ${esc(s.examDateShort||s.examDate)}</span><span class="m-ico">${won?'🏅':esc(s.sticker?s.sticker.icon:'📘')}</span><span class="m-sub">${esc(s.shortTitle||s.enTitle)}</span></button>`;
  }).join("");

  const cardsHtml = t.subjects.map((s,i)=>{
    const lTot = s.lessons.length, lDone = s.lessons.filter(l=>state.learnedLessons[l.id]).length;
    const gDone = ["flash","memory","builder","tf","sort"].filter(g=>state.gamesDone[`${state.term}:${s.id}:${g}`]).length;
    const pdfCnt = s.originalPdfs.length, won = !!state.stickers[`${state.term}:${s.id}`];
    return `<article class="tcard" style="--c:${s.color||'#0284C7'};--soft:${s.softBg||'#0F172A'};">
      <div class="tcard-art">
        <img src="${esc(s.image)}" alt="${esc(s.enTitle)}">
        <div class="tcard-scrim"></div>
        <span class="tcard-day">DAY ${i+1} • ${esc(s.examDateShort||s.examDate)}</span>
        <span class="tcard-medal ${won?'won':''}">${won?'🏅':esc(s.sticker?s.sticker.icon:'📘')}</span>
        <div class="tcard-cap"><div class="tcard-title">${esc(s.enTitle)}</div><div class="tcard-sub">${esc(s.nativeSub)}</div></div>
      </div>
      <div class="tcard-body">
        <div class="tcard-meta"><span class="tcard-badge">${esc(s.badge)}</span><span class="tcard-stat">📖 ${lDone}/${lTot} • 🎮 ${gDone}/5 • 📂 ${pdfCnt}</span></div>
        <ul class="tcard-list">${(s.cardPreview||[]).slice(0,2).map(p=>`<li><span>✨</span><span>${esc(p)}</span></li>`).join("")}</ul>
        <div class="tcard-actions">
          <button class="btn-launch" onclick="openSubj('${s.id}','learn')">▶ Open Mission</button>
          <div class="tcard-row4">
            <button class="btn-sm" onclick="openSubj('${s.id}','games')">🎮 5 Games</button>
            <button class="btn-sm" onclick="openSubj('${s.id}','worksheets')">📝 WS</button>
            <button class="btn-sm" onclick="openSubj('${s.id}','exam')">🏆 Exam</button>
            <button class="btn-sm" onclick="openSubj('${s.id}','pdfs')">📂 PDFs</button>
          </div>
        </div>
      </div>
    </article>`;
  }).join("");

  return `<section class="hq-hero">
    <div class="hq-top">
      <div class="hq-left">
        <button class="mascot-btn" onclick="speakKey('sj_mascot_welcome', this)"><img src="images/mascot_boy.jpg" alt="Junior Explorer"><span class="mascot-cap">🔊 Tap Junior!</span></button>
        <div>
          <span class="hq-eyebrow">🚀 Shuriye Junior • Grade 2 Explorer HQ</span>
          <h1>Ready for Launch, Shuriye Junior?</h1>
          <p class="hq-sub">Visual lessons, 5 curriculum-only arcade games, young-boy voices everywhere, and original school PDFs — for BOTH Term 2 and Term 1!</p>
          <div class="so-hint" style="margin-bottom:10px;">🇸🇴 Casharro sawirro leh, 5 ciyaarood oo casharrada ah, codadka wiilka yar, iyo PDF-yada iskuulka — Term 1 &amp; Term 2!</div>
          <div class="hq-ctas">
            <button class="cta-gold" onclick="openSubj('${first.id}','learn')">🚀 Start Day 1: ${esc(first.shortTitle)}</button>
            <button class="cta-cyan" onclick="speakKey('sj_mascot_welcome', this)">🔊 Hear Briefing</button>
          </div>
        </div>
      </div>
      <div class="hq-right">
        <div class="hq-banner"><img src="images/img_hero.jpg" alt="Space rocket adventure"></div>
        <div class="readiness">
          <div class="rd-head"><span class="rd-lbl">${esc(t.short)} Readiness</span><span class="rd-pct">${st.pct}%</span></div>
          <div class="rd-bar"><div class="rd-fill" style="width:${st.pct}%"></div></div>
          <div class="rd-stats"><span>📖 ${st.doneL}/${st.totalL} Lessons</span><span>🎮 ${st.doneG}/${st.totalG} Games</span><span>🏅 ${st.wonM}/8 Medals</span></div>
        </div>
      </div>
    </div>
    <div class="track-wrap"><div class="track-title">🛰️ Official Grade 2 Exam Order (${esc(t.label)})</div><div class="mission-track">${trackHtml}</div></div>
  </section>

  <div class="sec-head">
    <h2>🗂️ ${esc(t.label)} — 8 Subject Missions</h2>
    <div class="term-sw">
      <button class="term-btn ${state.term==='term2'?'active':''}" onclick="switchTerm('term2')">🎯 Jan 2027 (Term 2)</button>
      <button class="term-btn ${state.term==='term1'?'active':''}" onclick="switchTerm('term1')">📘 Term 1 (Full)</button>
    </div>
  </div>
  <section class="card-grid">${cardsHtml}</section>`;
}

function renderLesson(l, s) {
  const done = !!state.learnedLessons[l.id];
  return `<article class="lesson-split ${l.rtl?'rtl-card':''}" style="--c:${s.color||'#0284C7'};">
    <div class="ls-top">
      <div class="ls-art"><img src="${esc(l.image)}" alt="${esc(l.title)}"><span class="ls-ch">${esc(l.chapter)}</span>${done?`<span class="ls-done">✅ Done</span>`:""}</div>
      <div class="ls-copy">
        <div class="ls-head"><h3 class="ls-title ${l.rtl?'rtl':''}"><span>${esc(l.emoji)}</span><span>${esc(l.title)}</span></h3><button class="listen-btn" onclick="speakKey('${esc(l.audioKey)}', this)">🔊 Listen</button></div>
        ${l.somaliSubtitle?`<div class="so-hint">🇸🇴 ${esc(l.somaliSubtitle)}</div>`:""}
        <p class="ls-sum">${esc(l.summary)}</p>
        ${l.juniorExplains?`<div class="junior-tip"><img src="images/mascot_boy.jpg" alt="Junior"><div><div class="jt-lbl">Junior Tip (🇸🇴):</div><div class="jt-txt">${esc(l.juniorExplains)}</div></div></div>`:""}
      </div>
    </div>
    ${l.visualHtml || ""}
    <div class="ls-bottom">
      <div class="facts-lbl">🔊 Tap Any Key Fact to Hear It!</div>
      <div class="facts-grid">${l.facts.map(f=>`<button class="fact-tile ${l.rtl?'rtl-fact':''}" onclick="speakKey('${esc(f.audioKey)}', this)"><div><div class="fk">${esc(f.label)}</div><div class="fv">${esc(f.value)}</div></div><span>🔊</span></button>`).join("")}</div>
      <div class="ls-foot"><button class="complete-btn ${done?'done':''}" onclick="completeLesson('${esc(l.id)}')">${done?'Completed! ⭐':'✓ Complete Lesson (+2 ⭐)'}</button><span style="font-size:0.8rem;font-weight:700;color:#64748B;">Visual diagram + boy audio</span></div>
    </div>
  </article>`;
}

function renderSoundboard(s) {
  return `<section class="panel"><h2>${esc(s.soundboard.title)}</h2><p class="panel-sub">${esc(s.soundboard.subtitle)}</p>${s.soundboard.somaliHint?`<div class="so-hint" style="margin-bottom:8px;">🇸🇴 ${esc(s.soundboard.somaliHint)}</div>`:""}${s.soundboard.groups.map(g=>`<div class="sb-grp">${esc(g.title)}</div><div class="sb-grid">${g.tiles.map(t=>`<button class="sb-tile ${t.rtl?'rtl-tile':''}" style="${t.swatch?`border-color:${t.swatch};`:''}" onclick="speakKey('${esc(t.audioKey)}', this)">${t.badge?`<span class="sb-bdg">${esc(t.badge)}</span>`:""}${t.swatch?`<div class="sb-sw" style="background:${t.swatch};"></div>`:`<div style="font-size:1.55rem;">${esc(t.emoji)}</div>`}<div class="sb-main">${esc(t.main)}</div><div class="sb-sub">${esc(t.sub)}</div></button>`).join("")}</div>`).join("")}</section>`;
}

function renderLab(s) {
  if (state.term !== "term2") return "";
  if (s.id === "math") {
    const maxV=24, pts=[], ticks=[];
    for (let j=1;j<=mathJumps;j++){ const x1=24+(Math.min((j-1)*mathStep,maxV)/maxV)*552, x2=24+(Math.min(j*mathStep,maxV)/maxV)*552; pts.push(`<path d="M${x1},56 Q${(x1+x2)/2},10 ${x2},56" fill="none" stroke="#10B981" stroke-width="4"/><circle cx="${x2}" cy="56" r="6" fill="#059669"/>`); }
    for (let n=0;n<=maxV;n+=2){ const x=24+(n/maxV)*552; ticks.push(`<line x1="${x}" y1="50" x2="${x}" y2="62" stroke="#0F172A" stroke-width="2"/><text x="${x}" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">${n}</text>`); }
    const shapes=[{label:"🔴 Big Red Circle",c:"red",z:"big",s:"circle"},{label:"🔴 Small Red Circle",c:"red",z:"small",s:"circle"},{label:"🟥 Big Red Square",c:"red",z:"big",s:"square"},{label:"⭐ Big Blue Star",c:"blue",z:"big",s:"star"},{label:"⭐ Small Blue Star",c:"blue",z:"small",s:"star"},{label:"🟦 Big Blue Square",c:"blue",z:"big",s:"square"}];
    const fn=sh=>mathSortMode==="all"?true:mathSortMode==="red"?sh.c==="red":mathSortMode==="circle"?sh.s==="circle":mathSortMode==="red_big"?(sh.c==="red"&&sh.z==="big"):(sh.c==="blue"&&sh.s==="star");
    const cnt=shapes.filter(fn).length;
    return `<div class="lab-box"><h3>🐸 Interactive Frog Hopper &amp; Ch. 12 Data Sorter</h3><div class="lab-row">${[2,3,4,5].map(n=>`<button class="lchip ${mathJumps===n?'sel':''}" onclick="mathJumps=${n};render();">${n} jumps</button>`).join("")}<span style="align-self:center;font-weight:900;">×</span>${[2,3,4].map(n=>`<button class="lchip ${mathStep===n?'sel':''}" onclick="mathStep=${n};render();">step ${n}</button>`).join("")}</div><div class="nl-box"><svg viewBox="0 0 600 88" width="100%" style="min-width:460px;"><line x1="20" y1="56" x2="580" y2="56" stroke="#0F172A" stroke-width="4"/>${pts.join("")}${ticks.join("")}</svg><div style="text-align:center;font-weight:800;color:#1E3A8A;">🐸 ${mathJumps} jumps of ${mathStep} = ${mathJumps*mathStep}</div></div><div class="lab-row" style="margin-top:12px;"><button class="lchip ${mathSortMode==='all'?'sel':''}" onclick="mathSortMode='all';render();">Show All (6)</button><button class="lchip ${mathSortMode==='red'?'sel':''}" onclick="mathSortMode='red';playCheer();render();">1 Attr: Red</button><button class="lchip ${mathSortMode==='circle'?'sel':''}" onclick="mathSortMode='circle';playCheer();render();">1 Attr: Circle</button><button class="lchip ${mathSortMode==='red_big'?'sel':''}" onclick="mathSortMode='red_big';playCheer();render();">2 Attr: Big + Red</button><button class="lchip ${mathSortMode==='blue_star'?'sel':''}" onclick="mathSortMode='blue_star';playCheer();render();">2 Attr: Blue + Star</button></div><div class="sort-tray">${shapes.map(sh=>`<span class="sort-it ${fn(sh)?(mathSortMode==='all'?'':'hi'):'dim'}">${sh.label}</span>`).join("")}</div><div class="lab-fb">Matched items: <strong>${cnt}</strong> ${mathSortMode==='all'?'(Showing all shapes — tap a filter above!)':(mathSortMode==='red_big'||mathSortMode==='blue_star'?'(Sorting by MORE THAN 1 attribute!)':'(Sorting by 1 attribute)')}</div></div>`;
  }
  if (s.id === "science") {
    return `<div class="lab-box"><h3>🎈 Mini-Lab: Air Has Weight!</h3><div class="bal-stage"><div style="display:flex;justify-content:center;gap:120px;font-size:2.4rem;"><span>🎈</span><span>${sciPopped?'💥':'🎈'}</span></div><div class="beam" style="transform:rotate(${sciPopped?'-14deg':'0deg'});"></div></div><div class="lab-row" style="justify-content:center;margin-top:12px;"><button class="lchip sel" onclick="sciPopped=!sciPopped;playCheer();render();">${sciPopped?'🔄 Inflate Both':'💥 Pop Right Balloon!'}</button></div><div class="lab-fb">${sciPopped?'The full balloon goes DOWN — AIR HAS WEIGHT!':'Both balloons balance! Pop one to test air weight.'}</div></div>`;
  }
  return "";
}

function renderLearn(s) {
  if (lessonIdx >= s.lessons.length) lessonIdx = 0;
  const bar = `<div class="chap-bar"><div class="chap-pills">${s.lessons.map((l,i)=>`<button class="chap-pill ${i===lessonIdx&&!seeAllLessons?'active':''} ${state.learnedLessons[l.id]?'done':''}" onclick="seeAllLessons=false;lessonIdx=${i};render();">${i+1}. ${esc(l.emoji)} ${state.learnedLessons[l.id]?'✓':''}</button>`).join("")}</div><button class="view-btn" onclick="seeAllLessons=!seeAllLessons;render();">${seeAllLessons?'📘 One Card':'⊞ View All ('+s.lessons.length+')'}</button></div>`;
  return `${bar}${seeAllLessons?s.lessons.map(l=>renderLesson(l,s)).join(""):renderLesson(s.lessons[lessonIdx],s)}${renderSoundboard(s)}${renderLab(s)}`;
}

/* 5 CURRICULUM-ONLY ARCADE GAMES */
function renderGames(s) {
  const subs = `<div class="sub-row">
    <button class="sub-btn ${state.gameSub==='flash'?'active':''}" onclick="state.gameSub='flash';render();">🃏 Flashcards ${state.gamesDone[gk('flash')]?'✅':''}</button>
    <button class="sub-btn ${state.gameSub==='memory'?'active':''}" onclick="state.gameSub='memory';initMem(false);render();">🧠 Memory Match ${state.gamesDone[gk('memory')]?'✅':''}</button>
    <button class="sub-btn ${state.gameSub==='builder'?'active':''}" onclick="state.gameSub='builder';render();">🧩 Tap &amp; Build ${state.gamesDone[gk('builder')]?'✅':''}</button>
    <button class="sub-btn ${state.gameSub==='tf'?'active':''}" onclick="state.gameSub='tf';initTf(false);render();">⚡ True / False ${state.gamesDone[gk('tf')]?'✅':''}</button>
    <button class="sub-btn ${state.gameSub==='sort'?'active':''}" onclick="state.gameSub='sort';initBs(false);render();">🎯 Bucket Sort ${state.gamesDone[gk('sort')]?'✅':''}</button>
  </div>`;
  if (state.gameSub === "flash") {
    const fc=s.flashcards[fcIdx%s.flashcards.length], fk=`${state.term}:${s.id}:${fcIdx}`, kn=!!state.flashKnown[fk];
    return `${subs}<div class="fc-wrap"><div class="fc-card ${fcFlipped?'flipped':''} ${s.rtl?'rtl':''}" onclick="fcFlipped=!fcFlipped;render();"><span class="tcard-badge">${fcFlipped?'ANSWER (Tap to flip)':'CARD '+(fcIdx+1)+'/'+s.flashcards.length}</span><div class="fc-txt">${esc(fcFlipped?fc.a:fc.q)}</div>${fc.so?`<div class="so-hint">🇸🇴 ${esc(fc.so)}</div>`:""}</div><div class="lab-row" style="justify-content:center;margin-top:14px;"><button class="view-btn" onclick="fcIdx=(fcIdx-1+${s.flashcards.length})%${s.flashcards.length};fcFlipped=false;render();">← Prev</button><button class="listen-btn" onclick="speakKey('${esc(fc.audioKey)}', this)">🔊 Hear Boy Voice</button><button class="complete-btn ${kn?'done':''}" onclick="if(!state.flashKnown['${fk}']){state.flashKnown['${fk}']=true;if(!state.gamesDone[gk('flash')]){state.gamesDone[gk('flash')]=true;addStars(2);}else addStars(1);playCheer();render();}">${kn?'Known! ⭐':'✓ Know It!'}</button><button class="view-btn" onclick="fcIdx=(fcIdx+1)%${s.flashcards.length};fcFlipped=false;render();">Next →</button></div></div>`;
  }
  if (state.gameSub === "memory") {
    initMem(false); const won=memCards.length && memMatches===memCards.length/2;
    return `${subs}<div class="panel"><div class="chap-bar"><h2 style="margin:0;">🧠 Memory Pair Match (${memMatches}/${memCards.length/2})</h2><button class="view-btn" onclick="initMem(true);render();">🔄 Shuffle</button></div>${won?`<div class="win-banner">🎉 All pairs matched! +3 XP!</div>`:""}<div class="mem-grid">${memCards.map((c,i)=>`<button class="mem-tile ${c.matched?'matched':(memOpen.includes(i)?'open':'')} ${s.rtl?'rtl':''}" onclick="flipMem(${i})">${c.matched||memOpen.includes(i)?esc(c.text):'🚀'}</button>`).join("")}</div></div>`;
  }
  if (state.gameSub === "builder") {
    const items=s.builderItems||[], it=items[bldIdx%items.length];
    return `${subs}<div class="panel"><div class="chap-bar"><h2 style="margin:0;">🧩 Tap &amp; Build (${bldIdx+1}/${items.length})</h2><div style="display:flex;gap:8px;"><button class="view-btn" onclick="bldPicked=[];bldMsg='';render();">Reset</button><button class="view-btn" onclick="bldIdx=(bldIdx+1)%${items.length};bldPicked=[];bldMsg='';render();">Next →</button></div></div><p class="panel-sub ${s.rtl?'rtl':''}" style="color:#0F172A;">${esc(it.prompt)}</p><div class="bld-tray ${s.rtl?'rtl':''}">${bldPicked.length?bldPicked.map((t,i)=>`<button class="bld-chip in" onclick="bldPicked.splice(${i},1);bldMsg='';render();">${esc(t)}</button>`).join(""):`<span style="color:#475569;font-weight:700;">Tap chips below in the right order...</span>`}</div><div class="lab-row ${s.rtl?'rtl':''}">${it.tokens.map((t,i)=>`<button class="bld-chip" onclick="pickBldIdx(${i})">${esc(t)}</button>`).join("")}</div><button class="complete-btn" onclick="checkBld()">✓ Check Order</button>${bldMsg?`<div class="lab-fb">${bldMsg}</div>`:""}</div>`;
  }
  if (state.gameSub === "tf") {
    initTf(false); const list=s.trueFalse||[], cur=list[tfIdx];
    return `${subs}<div class="panel"><div class="chap-bar"><h2 style="margin:0;">⚡ True or False Rocket Dash (${tfIdx+1}/${list.length})</h2><div><span class="tcard-badge">Score: ${tfScore} • 🔥 Streak: ${tfStreak}</span> <button class="view-btn" onclick="initTf(true);render();">🔄 Restart</button></div></div>${tfDone?`<div class="win-banner">🚀 Finished! You scored ${tfScore}/${list.length}! (+3 XP)</div>`:""}<div class="tf-stmt ${s.rtl?'rtl':''}">${esc(cur.s)}</div><div class="bucket-btns"><button class="bucket-btn" style="background:linear-gradient(135deg,#059669,#10B981);color:#fff;border-color:#047857;" onclick="answerTf(true)">✔ TRUE</button><button class="bucket-btn" style="background:linear-gradient(135deg,#DC2626,#EF4444);color:#fff;border-color:#991B1B;" onclick="answerTf(false)">✖ FALSE</button></div>${tfMsg?`<div class="lab-fb ${s.rtl?'rtl':''}">${esc(tfMsg)} ${!tfDone?`<button class="play-btn" style="margin-inline-start:10px;" onclick="nextTf()">Next →</button>`:""}</div>`:""}</div>`;
  }
  initBs(false); const bs=s.bucketSort, items=bs.items, cur=items[bsIdx]||items[items.length-1];
  return `${subs}<div class="panel"><div class="chap-bar"><h2 style="margin:0;">🎯 Speed Bucket Sort (${bsDone?items.length:bsIdx+1}/${items.length})</h2><div><span class="tcard-badge">Score: ${bsScore}/${items.length}</span> <button class="view-btn" onclick="initBs(true);render();">🔄 Play Again</button></div></div><p class="panel-sub">${esc(bs.prompt)}</p>${bsDone?`<div class="win-banner">🎯 Awesome Sorting! ${bsScore}/${items.length} right! (+3 XP)</div>`:`<div class="tf-stmt ${s.rtl?'rtl':''}">${esc(cur.t)}</div><div class="bucket-btns"><button class="bucket-btn" onclick="pickBucket('A')">${esc(bs.bucketA)}</button><button class="bucket-btn" onclick="pickBucket('B')">${esc(bs.bucketB)}</button></div>`}${bsMsg?`<div class="lab-fb">${esc(bsMsg)}</div>`:""}</div>`;
}

function renderWorksheets(s) {
  return `<div style="margin-bottom:12px;"><h2 style="margin:0 0 3px;">📝 Interactive School Worksheets — ${esc(s.enTitle)}</h2><div style="font-size:0.88rem;color:#475569;font-weight:600;">Practice questions directly on screen. Official school files are in <strong>📂 Original PDFs</strong>!</div></div>` +
  (s.worksheets||[]).map((ws,wi)=>`<div class="panel ${s.rtl?'rtl':''}"><h3 style="margin:0 0 3px;">${esc(ws.title)}</h3><p class="panel-sub">${esc(ws.subtitle||"")}</p>${ws.items.map((it,ii)=>{
    const wk=`${state.term}:${s.id}:${wi}:${ii}`, res=wsResults[wk];
    if (it.type==="mcq") return `<div class="ws-item"><div style="font-weight:800;">${esc(it.q)}</div>${it.so?`<div class="so-hint">🇸🇴 ${esc(it.so)}</div>`:""}<div class="lab-row" style="margin-top:8px;">${it.opts.map((o,oi)=>`<button class="lchip ${res===oi?(oi===it.ans?'good':'bad'):''}" onclick="wsResults['${wk}']=${oi};if(${oi}===${it.ans})playCheer();else playTryAgain();render();">${esc(o)}</button>`).join("")}</div></div>`;
    if (it.type==="fill") return `<div class="ws-item"><div style="font-weight:800;">${esc(it.q)}</div>${it.so?`<div class="so-hint">🇸🇴 ${esc(it.so)}</div>`:""}<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;"><input class="ws-in" id="in_${wk}" value="${esc(wsDrafts[wk]||'')}" placeholder="Type answer..." oninput="wsDrafts['${wk}']=this.value;"><button class="play-btn" onclick="checkWs('${wk}',${wi},${ii})">Check</button></div>${res==='ok'?`<div class="model-box">✅ Correct!</div>`:(res==='no'?`<div class="model-box" style="background:#FEE2E2;border-color:#F87171;color:#991B1B;">Try again! Hint: ${esc(it.answers[0])}</div>`:"")}</div>`;
    return `<div class="ws-item"><div style="font-weight:800;">${esc(it.q)}</div>${it.so?`<div class="so-hint">🇸🇴 ${esc(it.so)}</div>`:""}<textarea class="ws-ta" id="ta_${wk}" placeholder="Write your answer..." oninput="wsDrafts['${wk}']=this.value;">${esc(wsDrafts[wk]||"")}</textarea><button class="play-btn" style="margin-top:6px;" onclick="showModel['${wk}']=!showModel['${wk}'];render();">${showModel['${wk}']?'Hide Sample Answer':'👀 Show Sample Answer'}</button>${showModel[wk]?`<div class="model-box">✅ ${esc(it.model)}</div>`:""}</div>`;
  }).join("")}</div>`).join("");
}

function renderExam(s) {
  const subs=`<div class="sub-row"><button class="sub-btn ${state.examSub==='mcq'?'active':''}" onclick="state.examSub='mcq';initTest(false);render();">🏆 MCQ Mock Exam (10Q)</button><button class="sub-btn ${state.examSub==='written'?'active':''}" onclick="stopTimer();state.examSub='written';render();">✍️ Written Exam (${s.writtenExam.totalMarks} Marks)</button></div>`;
  if (state.examSub==="written") {
    const we=s.writtenExam;
    return `${subs}<div class="panel"><h2>✍️ ${esc(we.title)} (${we.totalMarks} Marks)</h2>${we.sections.map((sec,si)=>`<h3 style="color:#0369A1;margin:14px 0 6px;">${esc(sec.name)}</h3>${sec.items.map((it,ii)=>{const dk=`${state.term}:${s.id}:${si}:${ii}`;return `<div class="ws-item ${s.rtl?'rtl':''}"><div style="font-weight:800;">${esc(it.q)} <span style="color:#64748B;font-size:0.78rem;">[${it.marks} m]</span></div><textarea class="ws-ta" id="we_${dk}" placeholder="Write your answer..." oninput="state.writtenDrafts['${dk}']=this.value;saveState();">${esc(state.writtenDrafts[dk]||"")}</textarea><button class="play-btn" style="margin-top:6px;" onclick="showModel['${dk}']=!showModel['${dk}'];render();">${showModel['${dk}']?'Hide':'👀 Sample Answer'}</button>${showModel[dk]?`<div class="model-box">✅ ${esc(it.model||"")}</div>`:""}</div>`;}).join("")}`).join("")}</div>`;
  }
  initTest(false); const ri=testOrder[testIdx], q=s.practice[ri], picked=testAnswers[ri], showR=testSubmitted||(testMode==="practice"&&picked!==undefined);
  let banner=""; if(testSubmitted){ let cor=0; s.practice.forEach((x,i)=>{if(testAnswers[i]===x.ans)cor++;}); const pct=Math.round((cor/s.practice.length)*100); banner=`<div class="win-banner">${pct>=70?`🏅 Mission Passed! ${pct}% (${cor}/${s.practice.length}) — Medal Unlocked!`:`Score: ${pct}% (${cor}/${s.practice.length}) — Reach 70%+ for the medal!`}</div>`; }
  return `${subs}${banner}<div class="test-bar"><div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;"><button class="cmd-btn ${testMode==='practice'?'sched':''}" onclick="testMode='practice';stopTimer();initTest(true);render();">🌿 Practice</button><button class="cmd-btn ${testMode==='timed'?'sched':''}" onclick="testMode='timed';initTest(true);render();">⏱️ Timed (15m)</button><label style="font-size:0.82rem;font-weight:800;"><input type="checkbox" ${testShuffle?'checked':''} onchange="testShuffle=this.checked;initTest(true);render();"> Shuffle</label></div><div style="display:flex;gap:10px;align-items:center;">${testMode==='timed'?`<span style="color:var(--gold);font-weight:800;">⏱️ <span id="timerDisp">${Math.floor(testTimerSec/60)}:${String(testTimerSec%60).padStart(2,'0')}</span></span>`:""}<button class="cmd-btn" onclick="initTest(true);render();">🔄 Restart</button></div></div><div class="q-nums">${testOrder.map((r,i)=>`<button class="qn ${i===testIdx?'cur':((testSubmitted||(testMode==='practice'&&testAnswers[r]!==undefined))?(testAnswers[r]===s.practice[r].ans?'right':'wrong'):(testAnswers[r]!==undefined?'ans':''))}" onclick="testIdx=${i};render();">${i+1}</button>`).join("")}</div><div class="q-card ${s.rtl?'rtl':''}"><div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;"><span class="tcard-badge">Question ${testIdx+1} of ${s.practice.length}</span><button class="listen-btn" onclick="speakKey('${esc(q.audioKey)}', this)">🔊 Read Question</button></div><div class="q-text">${esc(q.q)}</div><div class="opt-list">${q.opts.map((o,oi)=>`<button class="opt-btn ${showR?(oi===q.ans?'correct':(oi===picked?'incorrect':'')):(oi===picked?'picked':'')}" onclick="pickOpt(${ri},${oi})"><span class="opt-l">${String.fromCharCode(65+oi)}</span><span>${esc(o)}</span></button>`).join("")}</div>${showR?`<div class="lab-fb" style="margin-top:12px;">${picked===q.ans?'✅ Correct! ':'❌ Answer: '+esc(q.opts[q.ans])+' — '}${esc(q.exp)}</div>`:""}<div class="ls-foot"><button class="view-btn" ${testIdx===0?'disabled':''} onclick="testIdx=Math.max(0,testIdx-1);render();">← Prev</button>${!testSubmitted?`<button class="complete-btn" onclick="submitExam()">✓ Submit Exam</button>`:`<button class="cta-gold" onclick="initTest(true);render();">🔄 Retake</button>`}<button class="view-btn" ${testIdx===s.practice.length-1?'disabled':''} onclick="testIdx=Math.min(${s.practice.length-1},testIdx+1);render();">Next →</button></div></div>`;
}

function renderPdfs(s) {
  const list=s.originalPdfs||[], cats={}; list.forEach(p=>{(cats[p.category]=cats[p.category]||[]).push(p);});
  const ord=["Lesson Notes & Slides","School Worksheets","Activity / IBA"];
  const ico={"Lesson Notes & Slides":"📘","School Worksheets":"📝","Activity / IBA":"🧪"};
  return `<div class="panel"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;"><div><h2 style="margin:0 0 3px;">📂 Original School PDFs — ${esc(s.enTitle)} (${list.length})</h2><p class="panel-sub" style="margin:0;">Direct official files from City Private School's Grade 2 ${state.term==='term2'?'January 2027':'Term 1'} Study Materials.</p></div>${curTerm().syllabusPdf?`<a class="pdf-dl" href="${esc(curTerm().syllabusPdf)}" target="_blank" rel="noopener">📄 Syllabus PDF ↗</a>`:""}</div>${[...ord.filter(c=>cats[c]),...Object.keys(cats).filter(c=>!ord.includes(c))].map(c=>`<div class="pdf-cat">${ico[c]||'📄'} ${esc(c)} (${cats[c].length})</div><div class="pdf-grid">${cats[c].map(p=>`<div class="pdf-card"><div class="pdf-meta"><span class="pdf-type">PDF</span><span style="color:#64748B;">${esc(p.sizeLabel||'')}</span></div><h3 class="pdf-title">${esc(p.title)}</h3><div class="pdf-acts"><a class="pdf-open" href="${esc(p.path)}" target="_blank" rel="noopener">👁️ Open PDF</a><a class="pdf-dl" href="${esc(p.path)}" download>⬇️</a></div></div>`).join("")}</div>`).join("")}</div>`;
}

function renderSubj() {
  const s=getSubj(state.subjectId), gDone=["flash","memory","builder","tf","sort"].filter(g=>state.gamesDone[gk(g)]).length;
  const body = state.tab==="learn"?renderLearn(s):state.tab==="games"?renderGames(s):state.tab==="worksheets"?renderWorksheets(s):state.tab==="exam"?renderExam(s):renderPdfs(s);
  return `<section class="subj-hdr" style="--c:${s.color||'#1E3A8A'};"><div class="subj-hdr-top"><button class="back-hq" onclick="goHome()">← Back to Explorer HQ</button><span class="hq-eyebrow">DAY ${s.examOrder} • ${esc(s.examDate)}</span></div><div class="subj-hdr-main"><div class="subj-ico">${esc(s.sticker?s.sticker.icon:'📘')}</div><div><h1>${esc(s.enTitle)}</h1><div class="subj-hdr-sub">${esc(s.nativeSub)}</div></div></div></section>
  <nav class="seg-tabs">
    <button class="seg-btn ${state.tab==='learn'?'active':''}" onclick="setTab('learn')">📖 Lessons &amp; Audio</button>
    <button class="seg-btn ${state.tab==='games'?'active':''}" onclick="setTab('games')">🎮 Arcade <span class="seg-cnt">${gDone}/5</span></button>
    <button class="seg-btn ${state.tab==='worksheets'?'active':''}" onclick="setTab('worksheets')">📝 Worksheets <span class="seg-cnt">${(s.worksheets||[]).length}</span></button>
    <button class="seg-btn ${state.tab==='exam'?'active':''}" onclick="setTab('exam')">🏆 Exam Arena <span class="seg-cnt">10Q</span></button>
    <button class="seg-btn ${state.tab==='pdfs'?'active':''}" onclick="setTab('pdfs')">📂 Original PDFs <span class="seg-cnt">${(s.originalPdfs||[]).length}</span></button>
  </nav>${body}`;
}

function render() { document.getElementById("app").innerHTML = `${renderBar()}<main class="wrap">${state.view==='home'?renderHome():renderSubj()}<div class="foot-note">SHURIYE JUNIOR • Grade 2 Explorer HQ • Visual Lessons, 5 Curriculum Games &amp; Official School PDFs</div></main>${renderModal()}`; }
render();
</script>
</body>
</html>
"""


def main() -> None:
    enrich_subjects()
    manifest = build_audio_manifest()
    validate_data(manifest)
    AUDIO_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    AUDIO_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {AUDIO_MANIFEST} ({len(manifest)} young-boy audio clips)")
    html = HTML_TEMPLATE.replace("__TERMS_JSON__", json.dumps(TERMS_DATA, ensure_ascii=False))
    assert "parent answer key" not in html.lower() and "parent_answer_key" not in html.lower()
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {INDEX_HTML} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
