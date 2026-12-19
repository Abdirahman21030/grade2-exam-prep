#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds Version 5 of the Grade 2 Interactive Study Web App:
  "SHURIYE JUNIOR — Grade 2 Explorer HQ (January 2027)"

Original "Space & Explorer Mission HQ" Design (distinct from Aisha's pastel cream layout):
- Deep Midnight Navy top command bar (#0F172A) + Cool Sky-Mist blueprint canvas (#EEF6FF)
- Outfit + Plus Jakarta Sans + Cairo + Noto Naskh Arabic fonts
- Unified Deep-Space Hero Deck with integrated 8-Day Grade 2 Exam Mission Track
- 2-Column Wide Horizontal Landscape Mission Cards (exact Jan 2027 Date Sheet order)
- 5 Separate Segmented Command Tabs per Subject:
    1. 📖 Lessons & Audio (numbered chapter strip + side-by-side split Lesson Card + Soundboards + Mini-Labs)
    2. 🎮 Arcade (Flashcards, Memory Match, Tap & Build Puzzle)
    3. 📝 Worksheets (interactive on-screen school worksheets practice)
    4. 🏆 Exam Arena (Practice/Timed MCQ Mock Test + Written Exam)
    5. 📂 Original PDFs (ONLY curated original school PDFs for that subject — ZERO Parent Answer Keys!)
- ZERO Parent Answer Key anywhere in UI, data, or root index.html!
- 592 Young Boy Neural MP3 voices (en-US-BrianNeural, ar-AE-HamdanNeural, fr-FR-YvesNeural, pitch="+18Hz")
- 🇸🇴 Hints toggle DEFAULT OFF
"""

import json
import re
from pathlib import Path
from data_term1 import TERM1_DATE_SHEET, TERM1_NOTE_CLIPS, TERM1_SUBJECTS
from data_term2 import TERM2_DATE_SHEET, TERM2_SUBJECTS
from data_v4_lessons import BOY_VOICES, GLOBAL_BOY_CLIPS, V4_SUBJECT_EXTRAS
from data_v5_pdfs import SYLLABUS_PDF_PATH, TERM2_ORIGINAL_PDFS

OUT_DIR = Path("/Users/mac/Xasharadii Ciyaalka /Interactive Study App")
INDEX_HTML = OUT_DIR / "index.html"
AUDIO_MANIFEST = Path(
    "/Users/mac/.gemini/antigravity/brain/d95fc7b7-30c8-49c9-8e59-8cb2ca5a3a65/scratch/audio_manifest.json"
)

# Exact chronological Grade 2 January 2027 exam order
TERM2_ORDER = ["arabic", "sst", "math", "french", "cs", "islamic", "english", "science"]
# Exact chronological Term 1 Half-Yearly order
TERM1_ORDER = ["math", "arabic", "science", "cs", "english", "sst", "islamic", "french"]


def boy_spec(lang_code: str) -> dict:
    lc = (lang_code or "en").lower()
    if lc.startswith("ar"):
        return BOY_VOICES["ar"]
    if lc.startswith("fr"):
        return BOY_VOICES["fr"]
    return BOY_VOICES["en"]


def enrich_subjects() -> None:
    # Sort Term 2 strictly by Grade 2 January 2027 Date Sheet
    TERM2_SUBJECTS.sort(key=lambda s: TERM2_ORDER.index(s["id"]))
    for idx, s in enumerate(TERM2_SUBJECTS, 1):
        sid = s["id"]
        extra = V4_SUBJECT_EXTRAS.get(sid)
        assert extra, f"Missing V4_SUBJECT_EXTRAS for {sid}"
        s["examOrder"] = idx
        s["enTitle"] = extra["enTitle"]
        s["nativeSub"] = extra["nativeSub"]
        s["badge"] = extra["badge"]
        s["shortTitle"] = extra["shortTitle"]
        s["cardPreview"] = extra["cardPreview"]
        s["lessons"] = extra["lessons"]
        s["soundboard"] = extra["soundboard"]
        s["originalPdfs"] = TERM2_ORIGINAL_PDFS.get(sid, [])
        s["notesHtml"] = ""

    # Sort Term 1 chronologically by Half-Yearly Date Sheet
    TERM1_SUBJECTS.sort(key=lambda s: TERM1_ORDER.index(s["id"]) if s["id"] in TERM1_ORDER else 99)
    for idx, s in enumerate(TERM1_SUBJECTS, 1):
        s["examOrder"] = idx
        s.setdefault("enTitle", s["title"])
        s.setdefault("nativeSub", s.get("subtitle", ""))
        s.setdefault("badge", "Term 1 • Half-Yearly")
        s.setdefault("shortTitle", s["title"].split(" ")[0])
        s.setdefault("cardPreview", [s.get("subtitle", "")])
        s["originalPdfs"] = [{
            "title": "Term 1 Student Worksheets Book (A4 B&W)",
            "category": "School Worksheets",
            "path": "../Exam%20Prep%20Book/Grade2_Term1_All_Worksheets_BW_A4.pdf",
            "sizeLabel": "1.7 MB",
        }]


def strip_html_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", " ", text or "").replace("&nbsp;", " ").strip()


def build_audio_manifest() -> list:
    manifest_map = {}

    def add_clip(key: str, text: str, lang: str = "en") -> None:
        clean_text = re.sub(r"\s+", " ", strip_html_tags(text)).strip()
        if not key or not clean_text:
            return
        spec = boy_spec(lang)
        manifest_map[key] = {
            "key": key,
            "voice": spec["voice"],
            "pitch": spec["pitch"],
            "rate": spec["rate"],
            "text": clean_text,
        }

    for c in GLOBAL_BOY_CLIPS:
        add_clip(c["key"], c["text"], c["lang"])

    for s in TERM2_SUBJECTS:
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
            key = f"sj_fc_t2_{sid}_{i}"
            fc["audioKey"] = key
            add_clip(key, fc.get("speak") or fc["a"], slang)
        for i, q in enumerate(s["practice"]):
            key = f"sj_q_t2_{sid}_{i}"
            q["audioKey"] = key
            q_text = re.sub(r"🇸🇴.*$", "", q["q"]).replace("___", "blank").replace("____", "blank")
            add_clip(key, q_text, slang)

    for clip in TERM1_NOTE_CLIPS:
        orig_voice = clip.get("voice", "en-US")
        lang = "ar" if orig_voice.startswith("ar") else ("fr" if orig_voice.startswith("fr") else "en")
        add_clip(clip["key"], clip["text"], lang)
    for s in TERM1_SUBJECTS:
        sid = s["id"]
        slang = s.get("lang", "en-US")
        for i, fc in enumerate(s["flashcards"]):
            key = f"sj_fc_t1_{sid}_{i}"
            fc["audioKey"] = key
            add_clip(key, fc.get("speak") or fc["a"], slang)
        for i, q in enumerate(s["practice"]):
            key = f"sj_q_t1_{sid}_{i}"
            q["audioKey"] = key
            q_text = re.sub(r"🇸🇴.*$", "", q["q"]).replace("___", "blank").replace("____", "blank")
            add_clip(key, q_text, slang)

    manifest = list(manifest_map.values())
    female_markers = ("FatimaNeural", "JennyNeural", "DeniseNeural", "AriaNeural", "SalmaNeural")
    bad_voices = [m for m in manifest if any(fm in m["voice"] for fm in female_markers)]
    assert not bad_voices, f"Female voice leaked into manifest: {bad_voices[:3]}"
    return manifest


TERMS_DATA = {
    "term2": {
        "label": "January 2027 Monthly Test",
        "short": "🎯 Jan 2027",
        "syllabusPdf": SYLLABUS_PDF_PATH,
        "dateSheetImg": "images/datesheet_jan2027.jpg",
        "dateSheet": TERM2_DATE_SHEET,
        "subjects": TERM2_SUBJECTS,
    },
    "term1": {
        "label": "Term 1 — Half-Yearly",
        "short": "📘 Term 1",
        "syllabusPdf": "",
        "dateSheetImg": "",
        "dateSheet": TERM1_DATE_SHEET,
        "subjects": TERM1_SUBJECTS,
    },
}


def validate_data(manifest: list) -> None:
    keys = {m["key"] for m in manifest}
    banned_t2 = ("Artificial Intelligence", "فضل تلاوة", "Owl and the Moon")
    assert [s["id"] for s in TERM2_SUBJECTS] == TERM2_ORDER, "Term 2 order mismatch!"
    assert (OUT_DIR / SYLLABUS_PDF_PATH).exists(), "Missing syllabus PDF!"
    for term_key, tdata in TERMS_DATA.items():
        subjs = tdata["subjects"]
        assert len(subjs) == 8, f"{term_key} expected 8 subjects"
        for s in subjs:
            sid = f"{term_key}:{s['id']}"
            assert len(s["flashcards"]) >= 10, f"{sid} needs >=10 flashcards"
            assert len(s["practice"]) == 10, f"{sid} needs 10 practice questions"
            assert len(s["originalPdfs"]) >= 1, f"{sid} missing originalPdfs"
            for i, fc in enumerate(s["flashcards"]):
                assert fc["audioKey"] in keys, f"{sid} fc[{i}] missing key"
            for i, q in enumerate(s["practice"]):
                assert q["audioKey"] in keys, f"{sid} q[{i}] missing key"
            if term_key == "term2":
                assert (OUT_DIR / s["image"]).exists(), f"{sid} missing image"
                for pdf in s["originalPdfs"]:
                    p = OUT_DIR / pdf["path"]
                    assert p.exists() and p.read_bytes()[:5] == b"%PDF-", f"Bad original PDF: {p}"
                    assert "correction" not in p.name.lower() and "answer" not in p.name.lower(), f"Answer key leaked: {p}"
                for l in s["lessons"]:
                    assert (OUT_DIR / l["image"]).exists(), f"{sid}/{l['id']} missing image"
                    assert l["audioKey"] in keys
                    for f in l["facts"]:
                        assert f["audioKey"] in keys
                    blob = json.dumps(l, ensure_ascii=False)
                    for b in banned_t2:
                        assert b.lower() not in blob.lower(), f"Off-syllabus '{b}' in {sid}/{l['id']}"
                for g in s["soundboard"]["groups"]:
                    for t in g["tiles"]:
                        assert t["audioKey"] in keys


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><text y='26' font-size='26'>%F0%9F%9A%80</text></svg>">
<title>SHURIYE JUNIOR — Grade 2 Explorer HQ (Jan 2027)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800&family=Noto+Naskh+Arabic:wght@500;600;700&family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
:root {
  --navy: #0F172A;
  --navy-2: #1E293B;
  --cobalt: #1E3A8A;
  --cyan: #38BDF8;
  --cyan-dark: #0284C7;
  --gold: #FACC15;
  --gold-dark: #CA8A04;
  --emerald: #10B981;
  --emerald-dark: #059669;
  --bg: #EEF6FF;
  --card: #FFFFFF;
  --ink: #0F172A;
  --muted: #475569;
  --border: #CBD5E1;
  --font-head: 'Outfit', system-ui, -apple-system, sans-serif;
  --font-body: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  --font-ar-head: 'Cairo', 'Geeza Pro', 'SF Arabic', Arial, sans-serif;
  --font-ar-read: 'Noto Naskh Arabic', 'Cairo', 'Geeza Pro', Arial, sans-serif;
  --shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 18px 42px rgba(15, 23, 42, 0.14);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  min-height: 100vh;
  background-color: var(--bg);
  background-image:
    radial-gradient(#CBD5E1 1px, transparent 1px),
    linear-gradient(180deg, #E0F2FE 0%, #EEF6FF 38%, #F8FAFC 100%);
  background-size: 26px 26px, 100% 100%;
  color: var(--ink);
  font-family: var(--font-body);
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}
button { font-family: inherit; cursor: pointer; border: none; background: none; color: inherit; }
a { color: inherit; }
img { max-width: 100%; display: block; }
h1, h2, h3, .font-head { font-family: var(--font-head); }

.rtl { direction: rtl; font-family: var(--font-ar-read); }
.rtl h2, .rtl h3 { font-family: var(--font-ar-head); }

/* Somali Hints (DEFAULT OFF via body.hide-somali) */
.so-hint {
  display: inline-block;
  direction: ltr;
  unicode-bidi: isolate;
  text-align: left;
  background: #FEF9C3;
  border: 1.5px solid #FACC15;
  color: #713F12;
  font-family: var(--font-body);
  font-size: 0.81rem;
  font-weight: 700;
  padding: 3px 10px;
  border-radius: 10px;
  margin-top: 5px;
  line-height: 1.38;
}
.junior-tip {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  margin-top: 14px;
  padding: 12px 15px;
  border-radius: 16px;
  background: #ECFDF5;
  border: 2px solid #34D399;
  border-left-width: 6px;
  direction: ltr;
  unicode-bidi: isolate;
  text-align: left;
}
.junior-tip img { width: 42px; height: 42px; border-radius: 50%; flex-shrink: 0; border: 2px solid #fff; box-shadow: 0 3px 8px rgba(16,185,129,0.25); }
.junior-tip .jt-lbl { font-family: var(--font-head); font-size: 0.74rem; letter-spacing: 0.06em; text-transform: uppercase; color: #065F46; font-weight: 800; }
.junior-tip .jt-txt { font-size: 0.92rem; font-weight: 700; color: #14532D; line-height: 1.42; }
body.hide-somali .so-hint,
body.hide-somali .junior-tip { display: none !important; }

/* Active Boy Audio State */
.is-speaking {
  background: linear-gradient(135deg, #10B981, #059669) !important;
  border-color: #047857 !important;
  color: #FFFFFF !important;
  box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.28) !important;
}
.is-speaking * { color: #FFFFFF !important; }
@keyframes pulseRing { 0%,100% { transform: scale(1); } 50% { transform: scale(1.06); } }
.mascot-speaking { animation: pulseRing 0.7s ease-in-out infinite; box-shadow: 0 0 0 6px rgba(56,189,248,0.45) !important; }

/* Midnight Navy Command Bar */
.cmdbar {
  position: sticky;
  top: 0;
  z-index: 60;
  background: rgba(15, 23, 42, 0.96);
  backdrop-filter: blur(12px);
  border-bottom: 3px solid #38BDF8;
  color: #F8FAFC;
  padding: 10px 18px;
}
.cmdbar-in {
  max-width: 1220px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.brand-grp { display: flex; align-items: center; gap: 10px; min-width: 0; }
.brand-btn { display: flex; align-items: center; gap: 11px; text-align: left; }
.brand-ava {
  width: 44px; height: 44px; border-radius: 14px;
  border: 2.5px solid #38BDF8; background: #1E293B;
  box-shadow: 0 0 14px rgba(56,189,248,0.3);
}
.brand-name { font-family: var(--font-head); font-size: 1.08rem; font-weight: 800; letter-spacing: 0.04em; color: #FACC15; line-height: 1.1; }
.brand-tag { font-size: 0.74rem; color: #94A3B8; font-weight: 700; letter-spacing: 0.02em; }
.cmd-actions { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
.cmd-btn {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 7px 13px; border-radius: 10px;
  font-size: 0.82rem; font-weight: 800;
  background: #1E293B; border: 1.5px solid #334155; color: #E2E8F0;
  transition: background 0.14s, border-color 0.14s, transform 0.12s;
}
.cmd-btn:hover { background: #334155; border-color: #38BDF8; transform: translateY(-1px); }
.cmd-btn.sched { background: #0284C7; border-color: #38BDF8; color: #FFFFFF; }
.cmd-btn.hints-on { background: #065F46; border-color: #34D399; color: #ECFDF5; }
.cmd-btn.muted { background: #7F1D1D; border-color: #F87171; color: #FEE2E2; }
.xp-pill {
  display: inline-flex; align-items: center; gap: 5px;
  padding: 7px 13px; border-radius: 10px;
  background: linear-gradient(135deg, #FACC15, #F59E0B); color: #0F172A;
  font-family: var(--font-head); font-weight: 800; font-size: 0.88rem;
  box-shadow: 0 3px 12px rgba(250, 204, 21, 0.35);
}

.wrap { max-width: 1220px; margin: 0 auto; padding: 20px 18px 64px; }

/* UNIFIED DEEP-SPACE HERO DECK + INTEGRATED 8-DAY TRACK */
.hq-hero {
  background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 55%, #0369A1 100%);
  border: 2px solid #38BDF8;
  border-radius: 26px;
  padding: 24px 24px 20px;
  color: #F8FAFC;
  box-shadow: var(--shadow-lg);
  overflow: hidden;
  position: relative;
}
.hq-top {
  display: grid;
  grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr);
  gap: 20px;
  align-items: center;
}
@media (max-width: 900px) { .hq-top { grid-template-columns: minmax(0, 1fr); } }
.hq-left { display: flex; gap: 18px; align-items: center; min-width: 0; }
@media (max-width: 560px) { .hq-left { flex-direction: column; text-align: center; } }
.mascot-btn { position: relative; flex-shrink: 0; border-radius: 26px; transition: transform 0.16s; }
.mascot-btn:hover { transform: scale(1.05); }
.mascot-btn img { width: 112px; height: 112px; border-radius: 26px; border: 3px solid #38BDF8; background: #1E293B; }
.mascot-cap {
  position: absolute; bottom: -8px; left: 50%; transform: translateX(-50%);
  background: #FACC15; color: #0F172A; font-size: 0.68rem; font-weight: 800;
  padding: 2px 10px; border-radius: 999px; white-space: nowrap; border: 2px solid #0F172A;
}
.hq-eyebrow {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 4px 11px; border-radius: 999px;
  background: rgba(56, 189, 248, 0.18); border: 1px solid rgba(56, 189, 248, 0.5);
  color: #BAE6FD; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase;
}
.hq-hero h1 { margin: 9px 0 8px; font-size: clamp(1.55rem, 3vw, 2.25rem); line-height: 1.12; color: #FFFFFF; }
.hq-sub { margin: 0 0 14px; font-size: 0.96rem; color: #DBEAFE; font-weight: 600; max-width: 540px; }
.hq-ctas { display: flex; flex-wrap: wrap; gap: 10px; }
@media (max-width: 560px) { .hq-ctas { justify-content: center; } }
.cta-gold {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 11px 19px; border-radius: 13px;
  background: linear-gradient(180deg, #FDE047, #F59E0B);
  border-bottom: 4px solid #B45309;
  color: #0F172A; font-family: var(--font-head); font-weight: 800; font-size: 0.96rem;
  transition: transform 0.12s;
}
.cta-gold:hover { transform: translateY(-2px); }
.cta-cyan {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 11px 18px; border-radius: 13px;
  background: rgba(255,255,255,0.12); border: 1.5px solid #38BDF8; border-bottom-width: 4px;
  color: #FFFFFF; font-family: var(--font-head); font-weight: 700; font-size: 0.94rem;
}
.cta-cyan:hover { background: rgba(56,189,248,0.22); }

.hq-right { display: flex; flex-direction: column; gap: 10px; min-width: 0; }
.hq-banner { border-radius: 16px; overflow: hidden; border: 2px solid rgba(56,189,248,0.55); }
.hq-banner img { width: 100%; height: 118px; object-fit: cover; }
.readiness {
  background: rgba(15, 23, 42, 0.72);
  border: 1.5px solid rgba(148, 163, 184, 0.35);
  border-radius: 16px;
  padding: 12px 15px;
}
.rd-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 7px; }
.rd-lbl { font-size: 0.74rem; letter-spacing: 0.08em; text-transform: uppercase; color: #94A3B8; font-weight: 800; }
.rd-pct { font-family: var(--font-head); font-size: 1.35rem; font-weight: 800; color: #FACC15; }
.rd-bar { height: 11px; background: #1E293B; border-radius: 999px; overflow: hidden; margin-bottom: 8px; }
.rd-fill { height: 100%; background: linear-gradient(90deg, #38BDF8, #10B981, #FACC15); transition: width 0.35s; }
.rd-stats { display: flex; flex-wrap: wrap; gap: 7px; font-size: 0.76rem; font-weight: 700; color: #E2E8F0; }
.rd-stats span { background: rgba(255,255,255,0.08); padding: 3px 9px; border-radius: 999px; }

/* Integrated 8-Day Mission Track */
.track-wrap {
  margin-top: 20px;
  padding-top: 16px;
  border-top: 1px solid rgba(148, 163, 184, 0.3);
}
.track-title { font-size: 0.76rem; font-weight: 800; letter-spacing: 0.07em; text-transform: uppercase; color: #7DD3FC; margin-bottom: 10px; }
.mission-track {
  display: grid;
  grid-template-columns: repeat(8, minmax(0, 1fr));
  gap: 8px;
}
@media (max-width: 980px) { .mission-track { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
@media (max-width: 520px) { .mission-track { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.m-stop {
  min-width: 0;
  display: flex; flex-direction: column; align-items: center; gap: 3px;
  padding: 9px 6px; border-radius: 14px;
  background: rgba(15, 23, 42, 0.58);
  border: 1.5px solid rgba(148, 163, 184, 0.35);
  color: #E2E8F0; text-align: center;
  transition: transform 0.14s, border-color 0.15s, background 0.15s;
}
.m-stop:hover { transform: translateY(-2px); border-color: #38BDF8; background: rgba(56,189,248,0.18); }
.m-stop.won { background: rgba(250, 204, 21, 0.18); border-color: #FACC15; color: #FEF08A; }
.m-day { font-size: 0.65rem; font-weight: 800; letter-spacing: 0.05em; color: #7DD3FC; text-transform: uppercase; }
.m-stop.won .m-day { color: #FDE047; }
.m-ico { font-size: 1.35rem; line-height: 1.1; }
.m-sub { font-size: 0.72rem; font-weight: 800; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%; }

/* Section Head */
.sec-head {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 10px; margin: 26px 0 14px;
}
.sec-head h2 { margin: 0; font-size: 1.36rem; color: #0F172A; }
.term-sw { display: inline-flex; gap: 4px; padding: 4px; border-radius: 12px; background: #0F172A; }
.term-btn { padding: 7px 14px; border-radius: 9px; font-size: 0.82rem; font-weight: 800; color: #94A3B8; }
.term-btn.active { background: #38BDF8; color: #0F172A; }

/* 2-COLUMN WIDE LANDSCAPE MISSION CARDS */
.mission-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}
@media (max-width: 900px) { .mission-grid { grid-template-columns: minmax(0, 1fr); } }
.mcard {
  min-width: 0; overflow: hidden;
  display: grid;
  grid-template-columns: 185px minmax(0, 1fr);
  background: #FFFFFF;
  border: 2px solid #CBD5E1;
  border-left: 6px solid var(--c, #0284C7);
  border-radius: 20px;
  box-shadow: var(--shadow);
  transition: transform 0.16s, box-shadow 0.16s, border-color 0.16s;
}
@media (max-width: 560px) { .mcard { grid-template-columns: minmax(0, 1fr); } }
.mcard:hover { transform: translateY(-3px); box-shadow: var(--shadow-lg); border-color: var(--c, #0284C7); }
.mcard-media {
  position: relative; min-height: 175px; background: var(--soft, #F1F5F9); overflow: hidden;
}
@media (max-width: 560px) { .mcard-media { min-height: 150px; } }
.mcard-media img { width: 100%; height: 100%; object-fit: cover; }
.mcard-day {
  position: absolute; top: 9px; left: 9px;
  background: #0F172A; color: #FACC15;
  padding: 3px 9px; border-radius: 8px;
  font-family: var(--font-head); font-size: 0.7rem; font-weight: 800; letter-spacing: 0.03em;
  border: 1.5px solid #38BDF8;
}
.mcard-medal {
  position: absolute; bottom: 9px; right: 9px;
  width: 34px; height: 34px; border-radius: 50%;
  background: rgba(15, 23, 42, 0.85); color: #fff;
  display: grid; place-items: center; font-size: 1.15rem; border: 2px solid rgba(255,255,255,0.8);
}
.mcard-medal.won { background: #FACC15; border-color: #0F172A; }

.mcard-body { padding: 14px 16px; display: flex; flex-direction: column; gap: 7px; min-width: 0; }
.mcard-title-row { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
.mcard-title { margin: 0; font-family: var(--font-head); font-size: 1.15rem; font-weight: 800; color: #0F172A; line-height: 1.15; }
.mcard-sub { font-size: 0.8rem; font-weight: 700; color: #475569; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mcard-pdf-chip {
  flex-shrink: 0; font-size: 0.7rem; font-weight: 800;
  padding: 3px 8px; border-radius: 8px;
  background: #E0F2FE; color: #0369A1; border: 1px solid #7DD3FC;
}
.mcard-topics { display: flex; flex-wrap: wrap; gap: 5px; }
.mcard-chip { font-size: 0.72rem; font-weight: 700; padding: 2px 8px; border-radius: 7px; background: #F1F5F9; color: #334155; }
.mcard-prog { height: 7px; background: #E2E8F0; border-radius: 999px; overflow: hidden; }
.mcard-prog-fill { height: 100%; background: var(--c, #0284C7); }
.mcard-actions { margin-top: auto; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.btn-open {
  padding: 8px 14px; border-radius: 10px;
  background: #0F172A; color: #FACC15; font-family: var(--font-head); font-weight: 800; font-size: 0.84rem;
  border-bottom: 3px solid #38BDF8;
}
.btn-open:hover { background: #1E293B; }
.btn-q {
  padding: 7px 10px; border-radius: 9px;
  background: #F1F5F9; border: 1.5px solid #CBD5E1; color: #0F172A; font-weight: 800; font-size: 0.78rem;
}
.btn-q:hover { background: #E0F2FE; border-color: #38BDF8; }

/* SUBJECT COMMAND HEADER & 5-TAB SEGMENTED STRIP */
.subj-hdr {
  background: linear-gradient(135deg, #0F172A 0%, var(--c, #1E3A8A) 130%);
  border: 2px solid #38BDF8; border-radius: 22px; padding: 18px 20px; color: #FFFFFF;
  margin-bottom: 14px; box-shadow: var(--shadow);
}
.subj-hdr-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 10px; }
.back-hq {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 6px 13px; border-radius: 10px;
  background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.3); color: #fff; font-weight: 800; font-size: 0.83rem;
}
.back-hq:hover { background: rgba(255,255,255,0.22); }
.subj-hdr-main { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.subj-ico { width: 56px; height: 56px; border-radius: 16px; background: rgba(255,255,255,0.16); border: 2px solid #38BDF8; display: grid; place-items: center; font-size: 1.9rem; flex-shrink: 0; }
.subj-hdr h1 { margin: 0; font-size: clamp(1.35rem, 2.5vw, 1.9rem); line-height: 1.15; }
.subj-hdr-sub { font-size: 0.94rem; color: #E2E8F0; font-weight: 700; }

.seg-tabs {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 8px;
  padding: 7px;
  background: #0F172A;
  border-radius: 18px;
  margin-bottom: 18px;
  box-shadow: var(--shadow);
}
@media (max-width: 820px) { .seg-tabs { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 500px) { .seg-tabs { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.seg-btn {
  display: flex; align-items: center; justify-content: center; gap: 6px;
  padding: 10px 8px; border-radius: 12px;
  color: #CBD5E1; font-weight: 800; font-size: 0.86rem;
  transition: background 0.14s, color 0.14s;
}
.seg-btn:hover { background: #1E293B; color: #FFFFFF; }
.seg-btn.active { background: #38BDF8; color: #0F172A; box-shadow: 0 3px 10px rgba(56,189,248,0.35); }
.seg-cnt { font-size: 0.72rem; padding: 1px 6px; border-radius: 999px; background: rgba(15,23,42,0.22); }

/* NUMBERED CHAPTER STRIP & SPLIT SIDE-BY-SIDE LESSON CARD */
.chap-bar {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 14px;
}
.chap-pills { display: flex; flex-wrap: wrap; gap: 7px; }
.chap-pill {
  padding: 8px 14px; border-radius: 12px;
  background: #FFFFFF; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.84rem; color: #334155;
}
.chap-pill.active { background: #0F172A; border-color: #38BDF8; color: #FACC15; }
.chap-pill.done { border-color: #10B981; }
.view-btn { padding: 8px 13px; border-radius: 11px; background: #FFFFFF; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.82rem; color: #0F172A; }

.lesson-split {
  background: #FFFFFF;
  border: 2px solid #CBD5E1; border-bottom: 5px solid var(--c, #0284C7);
  border-radius: 22px; overflow: hidden; box-shadow: var(--shadow); margin-bottom: 18px;
}
.ls-top {
  display: grid;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.28fr);
}
@media (max-width: 820px) { .ls-top { grid-template-columns: minmax(0, 1fr); } }
.ls-art {
  position: relative; background: var(--soft, #F1F5F9); min-height: 240px;
  display: flex; align-items: center; justify-content: center; padding: 12px;
  border-right: 2px solid #E2E8F0;
}
@media (max-width: 820px) { .ls-art { border-right: none; border-bottom: 2px solid #E2E8F0; min-height: 200px; } }
.ls-art img { max-height: 240px; width: 100%; object-fit: contain; border-radius: 12px; }
.ls-ch { position: absolute; top: 10px; left: 10px; background: #0F172A; color: #FACC15; padding: 3px 10px; border-radius: 8px; font-size: 0.72rem; font-weight: 800; }
.ls-done { position: absolute; top: 10px; right: 10px; background: #10B981; color: #fff; padding: 3px 10px; border-radius: 8px; font-size: 0.72rem; font-weight: 800; }

.ls-copy { padding: 20px 22px; }
.ls-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 8px; }
.ls-title { margin: 0; font-size: 1.38rem; color: #0F172A; display: flex; align-items: center; gap: 8px; }
.listen-btn {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 9px 16px; border-radius: 11px;
  background: linear-gradient(180deg, #FACC15, #F59E0B);
  border-bottom: 3px solid #B45309; color: #0F172A; font-weight: 800; font-size: 0.88rem;
}
.ls-sum { font-size: 1.02rem; color: #334155; font-weight: 600; line-height: 1.68; margin: 8px 0 0; }
.lesson-split.rtl-card .ls-sum { font-family: var(--font-ar-read); font-size: 1.24rem; line-height: 1.9; }

.ls-bottom { padding: 16px 22px 20px; border-top: 2px dashed #E2E8F0; background: #F8FAFC; }
.facts-lbl { font-size: 0.74rem; font-weight: 800; letter-spacing: 0.06em; text-transform: uppercase; color: #475569; margin-bottom: 9px; }
.facts-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9px; }
@media (max-width: 680px) { .facts-grid { grid-template-columns: minmax(0, 1fr); } }
.fact-tile {
  min-width: 0; display: flex; justify-content: space-between; align-items: center; gap: 10px;
  padding: 10px 13px; border-radius: 12px;
  background: #FFFFFF; border: 2px solid #CBD5E1; border-bottom-width: 4px; text-align: left;
}
.fact-tile:hover { border-color: #0284C7; background: #E0F2FE; }
.fact-tile.rtl-fact { direction: rtl; text-align: right; }
.fk { font-size: 0.72rem; font-weight: 800; color: #0369A1; text-transform: uppercase; }
.fv { font-size: 0.96rem; font-weight: 800; color: #0F172A; }
.fact-tile.rtl-fact .fv { font-family: var(--font-ar-head); font-size: 1.12rem; }
.ls-foot { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-top: 14px; }
.complete-btn {
  padding: 10px 18px; border-radius: 12px;
  background: linear-gradient(180deg, #10B981, #059669); border-bottom: 4px solid #047857;
  color: #FFFFFF; font-weight: 800; font-size: 0.92rem;
}
.complete-btn.done { background: #DCFCE7; border-color: #16A34A; color: #166534; }

/* SOUNDBOARDS & MINI-LABS */
.panel {
  background: #FFFFFF; border: 2px solid #CBD5E1; border-bottom-width: 5px;
  border-radius: 22px; padding: 20px; box-shadow: var(--shadow); margin-bottom: 18px;
}
.panel h2 { margin: 0 0 4px; font-size: 1.24rem; color: #0F172A; }
.panel-sub { margin: 0 0 12px; font-size: 0.92rem; color: #475569; font-weight: 600; }
.sb-grp { font-family: var(--font-head); font-size: 1rem; font-weight: 700; color: #0F172A; margin: 16px 0 9px; }
.sb-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(164px, 1fr)); gap: 10px; }
.sb-tile {
  position: relative; min-width: 0;
  display: flex; flex-direction: column; align-items: center; text-align: center; gap: 4px;
  padding: 13px 10px; border-radius: 14px;
  background: #F8FAFC; border: 2px solid #CBD5E1; border-bottom-width: 4px;
}
.sb-tile:hover { border-color: #0284C7; background: #E0F2FE; transform: translateY(-2px); }
.sb-sw { width: 38px; height: 38px; border-radius: 10px; border: 2px solid #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.18); }
.sb-bdg { position: absolute; top: 6px; right: 6px; font-size: 0.66rem; font-weight: 800; padding: 2px 6px; border-radius: 6px; background: #0F172A; color: #FACC15; }
.sb-main { font-weight: 800; font-size: 0.98rem; color: #0F172A; }
.sb-tile.rtl-tile .sb-main { font-family: var(--font-ar-head); font-size: 1.15rem; direction: rtl; }
.sb-sub { font-size: 0.76rem; color: #475569; font-weight: 600; }

.lab-box {
  background: linear-gradient(135deg, #0F172A, #1E3A8A);
  color: #F8FAFC; border: 2px solid #38BDF8; border-radius: 22px; padding: 18px 20px; margin-bottom: 18px;
}
.lab-box h3 { margin: 0 0 6px; color: #FACC15; font-size: 1.14rem; }
.lab-sub { margin: 0 0 12px; color: #DBEAFE; font-size: 0.9rem; font-weight: 600; }
.lab-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
.lchip { padding: 8px 13px; border-radius: 10px; background: #FFFFFF; color: #0F172A; font-weight: 800; font-size: 0.86rem; border: 2px solid #CBD5E1; }
.lchip.sel { background: #38BDF8; border-color: #FFFFFF; color: #0F172A; }
.lchip.good { background: #DCFCE7; border-color: #16A34A; color: #166534; }
.lchip.bad { background: #FEE2E2; border-color: #DC2626; color: #991B1B; }
.lab-fb { margin-top: 10px; padding: 10px 14px; border-radius: 12px; background: rgba(255,255,255,0.95); color: #0F172A; font-weight: 800; font-size: 0.9rem; }
.sort-tray { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px; }
.sort-it { padding: 7px 11px; border-radius: 10px; background: #fff; color: #0F172A; font-weight: 800; font-size: 0.84rem; }
.sort-it.hi { background: #DCFCE7; border: 2px solid #10B981; }
.sort-it.dim { opacity: 0.3; }
.nl-box { background: #fff; color: #0F172A; border-radius: 14px; padding: 10px; overflow-x: auto; }
.bal-stage { background: #fff; border-radius: 14px; padding: 14px; text-align: center; }
.beam { width: 220px; height: 10px; background: #334155; border-radius: 999px; margin: 10px auto 0; transition: transform 0.35s; }

/* SUB-TABS & GAMES */
.sub-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.sub-btn { padding: 8px 15px; border-radius: 10px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.86rem; color: #334155; }
.sub-btn.active { background: #0F172A; border-color: #38BDF8; color: #FACC15; }

.fc-wrap { max-width: 660px; margin: 0 auto; text-align: center; }
.fc-card {
  min-height: 240px; background: #fff; border: 3px solid #38BDF8; border-bottom-width: 7px;
  border-radius: 24px; padding: 28px 22px; display: flex; flex-direction: column;
  align-items: center; justify-content: center; gap: 10px; cursor: pointer; box-shadow: var(--shadow);
}
.fc-card.flipped { background: #ECFDF5; border-color: #10B981; }
.fc-txt { font-family: var(--font-head); font-size: clamp(1.25rem, 2.8vw, 1.85rem); font-weight: 800; color: #0F172A; }
.fc-card.rtl .fc-txt { font-family: var(--font-ar-head); }

.mem-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
@media (max-width: 640px) { .mem-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.mem-tile {
  min-height: 88px; padding: 10px; border-radius: 14px;
  background: linear-gradient(135deg, #0F172A, #1E3A8A); color: #FACC15; border: 2px solid #38BDF8;
  font-weight: 800; font-size: 0.96rem; display: grid; place-items: center; text-align: center;
}
.mem-tile.open { background: #FFFFFF; color: #0F172A; border-color: #F59E0B; }
.mem-tile.matched { background: #DCFCE7; color: #166534; border-color: #10B981; }

.bld-tray { min-height: 56px; display: flex; flex-wrap: wrap; gap: 8px; padding: 12px; border-radius: 14px; background: #EFF6FF; border: 2px dashed #0284C7; margin: 10px 0; }
.bld-chip { padding: 8px 14px; border-radius: 10px; background: #fff; border: 2px solid #CBD5E1; border-bottom-width: 3px; font-weight: 800; }
.bld-chip.in { background: #0F172A; color: #FACC15; border-color: #38BDF8; }

/* EXAM ARENA & WORKSHEETS */
.test-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; background: #0F172A; color: #fff; border-radius: 14px; padding: 12px 16px; margin-bottom: 12px; }
.q-nums { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
.qn { width: 38px; height: 38px; border-radius: 10px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; }
.qn.cur { background: #0F172A; border-color: #38BDF8; color: #FACC15; }
.qn.ans { background: #DBEAFE; border-color: #3B82F6; color: #1E3A8A; }
.qn.right { background: #DCFCE7; border-color: #10B981; color: #166534; }
.qn.wrong { background: #FEE2E2; border-color: #EF4444; color: #991B1B; }
.q-card { background: #fff; border: 2px solid #CBD5E1; border-bottom: 5px solid #0284C7; border-radius: 20px; padding: 20px; box-shadow: var(--shadow); }
.q-text { font-family: var(--font-head); font-size: 1.24rem; font-weight: 700; margin: 10px 0 14px; }
.q-card.rtl .q-text { font-family: var(--font-ar-head); font-size: 1.38rem; }
.opt-list { display: flex; flex-direction: column; gap: 9px; }
.opt-btn { display: flex; align-items: center; gap: 11px; width: 100%; text-align: left; padding: 12px 15px; border-radius: 12px; background: #F8FAFC; border: 2px solid #CBD5E1; border-bottom-width: 3px; font-weight: 800; }
.q-card.rtl .opt-btn { text-align: right; }
.opt-btn.picked { background: #DBEAFE; border-color: #0284C7; }
.opt-btn.correct { background: #DCFCE7; border-color: #10B981; color: #166534; }
.opt-btn.incorrect { background: #FEE2E2; border-color: #EF4444; color: #991B1B; }
.opt-l { width: 28px; height: 28px; border-radius: 8px; background: #0F172A; color: #FACC15; display: grid; place-items: center; font-size: 0.8rem; flex-shrink: 0; }

.ws-item { padding: 12px 0; border-bottom: 1.5px dashed #CBD5E1; }
.ws-item:last-child { border-bottom: none; }
.ws-in, .ws-ta { width: 100%; max-width: 460px; padding: 9px 12px; border-radius: 10px; border: 2px solid #CBD5E1; font-family: inherit; font-weight: 700; margin-top: 6px; }
.ws-ta { max-width: 100%; min-height: 70px; }
.model-box { margin-top: 8px; padding: 10px 12px; border-radius: 10px; background: #DCFCE7; border: 1.5px solid #34D399; color: #14532D; font-weight: 700; font-size: 0.9rem; }

/* PURE ORIGINAL SCHOOL PDFs TAB */
.pdf-cat { font-family: var(--font-head); font-size: 1.05rem; font-weight: 800; color: #0F172A; margin: 18px 0 10px; display: flex; align-items: center; gap: 7px; }
.pdf-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(265px, 1fr)); gap: 12px; }
.pdf-card {
  background: #FFFFFF; border: 2px solid #CBD5E1; border-left: 5px solid #0284C7;
  border-radius: 15px; padding: 14px 15px; display: flex; flex-direction: column; gap: 8px;
}
.pdf-meta { display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 0.72rem; font-weight: 800; }
.pdf-type { background: #FEE2E2; color: #991B1B; padding: 2px 7px; border-radius: 6px; }
.pdf-sz { color: #64748B; }
.pdf-title { margin: 0; font-size: 0.94rem; font-weight: 800; color: #0F172A; line-height: 1.32; }
.pdf-acts { margin-top: auto; display: flex; gap: 7px; }
.pdf-open { flex: 1; text-align: center; padding: 8px 10px; border-radius: 9px; background: #0F172A; color: #FACC15; font-weight: 800; font-size: 0.82rem; text-decoration: none; }
.pdf-dl { padding: 8px 11px; border-radius: 9px; background: #E0F2FE; color: #0369A1; font-weight: 800; font-size: 0.82rem; text-decoration: none; }

.win-banner { background: linear-gradient(135deg, #FACC15, #F59E0B); color: #0F172A; border-radius: 16px; padding: 14px 18px; margin-bottom: 14px; text-align: center; font-family: var(--font-head); font-size: 1.1rem; font-weight: 800; }
.modal-bg { position: fixed; inset: 0; z-index: 100; background: rgba(15,23,42,0.68); backdrop-filter: blur(4px); display: flex; align-items: center; justify-content: center; padding: 16px; }
.modal-box { background: #F8FAFC; border: 3px solid #38BDF8; border-radius: 24px; width: 100%; max-width: 840px; max-height: 90vh; overflow-y: auto; padding: 22px; box-shadow: 0 24px 60px rgba(0,0,0,0.4); }
.modal-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 14px; }
.close-x { width: 38px; height: 38px; border-radius: 10px; background: #0F172A; color: #FACC15; font-size: 1.25rem; font-weight: 900; }
.ds-table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 14px; overflow: hidden; margin-bottom: 14px; border: 1px solid #CBD5E1; }
.ds-table th, .ds-table td { padding: 10px 12px; border-bottom: 1px solid #E2E8F0; text-align: left; font-size: 0.88rem; }
.ds-table th { background: #0F172A; color: #FACC15; font-family: var(--font-head); }
.ds-jump { padding: 4px 10px; border-radius: 8px; background: #E0F2FE; color: #0369A1; font-weight: 800; font-size: 0.8rem; }
.notes-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; }
.note-card { background: #fff; border: 2px solid #CBD5E1; border-radius: 16px; padding: 14px; }
.play-btn { background: #E0F2FE; border: 1.5px solid #38BDF8; color: #0369A1; padding: 5px 11px; border-radius: 8px; font-weight: 800; font-size: 0.8rem; }
.foot-note { text-align: center; color: #64748B; font-size: 0.8rem; font-weight: 700; margin-top: 32px; }
</style>
</head>
<body class="hide-somali">
<div id="app"></div>
<script>
const TERMS = __TERMS_JSON__;
const STORAGE_KEY = "shuriye_jr_g2_v5";

let state = {
  term: "term2",
  view: "home",
  subjectId: null,
  tab: "learn", // learn | games | worksheets | exam | pdfs
  gameSub: "flash",
  examSub: "mcq",
  hintsOn: false,
  muted: false,
  stars: 0,
  learnedLessons: {},
  gamesDone: {},
  stickers: {},
  flashKnown: {},
  bestScores: {},
  writtenDrafts: {},
};
try {
  const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
  if (saved && typeof saved === "object") state = { ...state, ...saved };
} catch (_) {}
function saveState() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (_) {}
  document.body.classList.toggle("hide-somali", !state.hintsOn);
}
document.body.classList.toggle("hide-somali", !state.hintsOn);

let showDateModal = false, lessonIdx = 0, seeAllLessons = false;
let fcIdx = 0, fcFlipped = false;
let memCards = [], memOpen = [], memLock = false, memMatches = 0, memKey = "";
let bldIdx = 0, bldPicked = [], bldMsg = "";
let mathJumps = 4, mathStep = 3, mathSortMode = "all";
let arMatchPick = 0, arMatchMsg = "";
let sstSortMsg = "", sstIdx = 0;
let sciPopped = false, csFindTarget = 0, csFindMsg = "";
let testMode = "practice", testShuffle = true, testOrder = [], testIdx = 0, testAnswers = {}, testSubmitted = false, testTimerSec = 900, testTimerId = null, testKey = "";
let wsDrafts = {}, wsResults = {}, showModel = {};

let currentAudio = null, currentSpeakingEl = null;
function clearSpeakingUI() {
  if (currentSpeakingEl) { currentSpeakingEl.classList.remove("is-speaking", "mascot-speaking"); currentSpeakingEl = null; }
}
function stopAudio() {
  if (currentAudio) { try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {} currentAudio = null; }
  clearSpeakingUI();
}
function speakKey(key, el = null) {
  if (state.muted || !key) return;
  stopAudio();
  const a = new Audio(`audio/${key}.mp3`);
  currentAudio = a;
  if (el) { currentSpeakingEl = el; el.classList.add(el.classList.contains("mascot-btn") ? "mascot-speaking" : "is-speaking"); }
  const end = () => { if (currentAudio === a) { currentAudio = null; clearSpeakingUI(); } };
  a.addEventListener("ended", end);
  a.addEventListener("error", end);
  a.play().catch(end);
}
function playCheer() { if (!state.muted) speakKey(`sj_cheer_${1 + Math.floor(Math.random() * 4)}`); }
function playTryAgain() { if (!state.muted) speakKey("sj_try_1"); }
function esc(s) { return String(s ?? "").replace(/[&<>"']/g, m => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[m])); }
function normStr(v) { return String(v || "").trim().toLowerCase().replace(/[\u064B-\u065F\u0670]/g, ""); }
function curTerm() { return TERMS[state.term] || TERMS.term2; }
function getSubj(id) { return curTerm().subjects.find(s => s.id === id) || curTerm().subjects[0]; }
function addStars(n) { state.stars = (state.stars || 0) + n; saveState(); }

function calcStats() {
  const t2 = TERMS.term2.subjects;
  const totalL = t2.reduce((a, s) => a + (s.lessons || []).length, 0);
  const doneL = t2.reduce((a, s) => a + (s.lessons || []).filter(l => state.learnedLessons[l.id]).length, 0);
  const totalG = t2.length * 3;
  const doneG = Object.keys(state.gamesDone).filter(k => state.gamesDone[k]).length;
  const wonM = t2.filter(s => state.stickers[s.id]).length;
  const pct = Math.min(100, Math.round(((doneL + doneG + wonM * 2) / (totalL + totalG + t2.length * 2)) * 100));
  return { totalL, doneL, totalG, doneG, wonM, pct };
}

function goHome() { stopAudio(); stopTimer(); state.view = "home"; saveState(); render(); window.scrollTo({ top: 0, behavior: "smooth" }); }
function openSubj(id, tab = "learn") {
  stopAudio(); stopTimer();
  state.view = "subject"; state.subjectId = id; state.tab = tab;
  lessonIdx = 0; seeAllLessons = false; fcIdx = 0; fcFlipped = false; bldIdx = 0; bldPicked = []; bldMsg = "";
  initMem(true); initTest(true);
  saveState(); render(); window.scrollTo({ top: 0, behavior: "smooth" });
}
function setTab(t) {
  stopAudio(); if (t !== "exam") stopTimer();
  state.tab = t; if (t === "games") initMem(false); if (t === "exam") initTest(false);
  saveState(); render();
}
function switchTerm(t) { stopAudio(); stopTimer(); state.term = t; state.view = "home"; saveState(); render(); }
function toggleHints() { state.hintsOn = !state.hintsOn; saveState(); render(); }
function toggleMute() { state.muted = !state.muted; if (state.muted) stopAudio(); saveState(); render(); }
function completeLesson(lid) { if (!state.learnedLessons[lid]) { state.learnedLessons[lid] = true; addStars(2); playCheer(); } render(); }

function initMem(force) {
  const s = getSubj(state.subjectId);
  const k = `${state.term}:${s.id}`;
  if (!force && memKey === k && memCards.length) return;
  memKey = k;
  const deck = [];
  (s.memoryPairs || []).slice(0, 6).forEach((p, i) => { deck.push({ pid: i, text: p.a, side: "a" }); deck.push({ pid: i, text: p.b, side: "b" }); });
  for (let i = deck.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [deck[i], deck[j]] = [deck[j], deck[i]]; }
  memCards = deck.map((d, idx) => ({ ...d, idx, matched: false }));
  memOpen = []; memLock = false; memMatches = 0;
}
function flipMem(idx) {
  if (memLock || !memCards[idx] || memCards[idx].matched || memOpen.includes(idx)) return;
  memOpen.push(idx); render();
  if (memOpen.length === 2) {
    memLock = true;
    const [a, b] = memOpen.map(i => memCards[i]);
    if (a.pid === b.pid && a.side !== b.side) {
      setTimeout(() => {
        a.matched = b.matched = true; memOpen = []; memLock = false; memMatches++; playCheer();
        const s = getSubj(state.subjectId);
        if (memMatches === memCards.length / 2 && !state.gamesDone[`${s.id}:memory`]) { state.gamesDone[`${s.id}:memory`] = true; addStars(3); }
        render();
      }, 340);
    } else setTimeout(() => { memOpen = []; memLock = false; render(); }, 650);
  }
}
function pickBldIdx(i) {
  const s = getSubj(state.subjectId), it = (s.builderItems || [])[bldIdx % (s.builderItems || [1]).length];
  if (it && it.tokens[i] !== undefined) { bldPicked.push(it.tokens[i]); bldMsg = ""; render(); }
}
function checkBld() {
  const s = getSubj(state.subjectId), it = (s.builderItems || [])[bldIdx % s.builderItems.length];
  const ok = bldPicked.length === it.answer.length && bldPicked.every((v, i) => v === it.answer[i]);
  if (ok) {
    bldMsg = "✅ Mission Complete! Perfect order!"; playCheer();
    if (!state.gamesDone[`${s.id}:builder`] && bldIdx === s.builderItems.length - 1) { state.gamesDone[`${s.id}:builder`] = true; addStars(3); }
  } else { bldMsg = "❌ Close! Check the order and try again."; playTryAgain(); }
  render();
}
function stopTimer() { if (testTimerId) { clearInterval(testTimerId); testTimerId = null; } }
function startTimer() {
  stopTimer(); testTimerSec = 900;
  testTimerId = setInterval(() => {
    if (testSubmitted || state.tab !== "exam" || testMode !== "timed") { stopTimer(); return; }
    testTimerSec--;
    const el = document.getElementById("timerDisp");
    if (el) el.textContent = `${Math.floor(testTimerSec/60)}:${String(testTimerSec%60).padStart(2,"0")}`;
    if (testTimerSec <= 0) { stopTimer(); submitExam(); }
  }, 1000);
}
function initTest(force) {
  const s = getSubj(state.subjectId), k = `${state.term}:${s.id}`;
  if (!force && testKey === k && testOrder.length) return;
  testKey = k; testOrder = s.practice.map((_, i) => i);
  if (testShuffle) { for (let i = testOrder.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [testOrder[i], testOrder[j]] = [testOrder[j], testOrder[i]]; } }
  testIdx = 0; testAnswers = {}; testSubmitted = false; stopTimer(); if (testMode === "timed") startTimer();
}
function pickOpt(rIdx, oi) {
  if (testSubmitted) return;
  const s = getSubj(state.subjectId);
  if (testMode === "practice" && testAnswers[rIdx] !== undefined) return;
  testAnswers[rIdx] = oi;
  if (testMode === "practice") { if (oi === s.practice[rIdx].ans) playCheer(); else playTryAgain(); }
  render();
}
function submitExam() {
  stopTimer(); testSubmitted = true;
  const s = getSubj(state.subjectId);
  let cor = 0; s.practice.forEach((q, i) => { if (testAnswers[i] === q.ans) cor++; });
  const pct = Math.round((cor / s.practice.length) * 100);
  state.bestScores[`${state.term}:${s.id}`] = Math.max(state.bestScores[`${state.term}:${s.id}`] || 0, pct);
  if (state.term === "term2" && pct >= 70) {
    const fresh = !state.stickers[s.id]; state.stickers[s.id] = true; addStars(fresh ? 5 : 2);
    speakKey(fresh ? "sj_sticker_win" : "sj_cheer_4");
  } else playTryAgain();
  saveState(); render();
}
function checkWs(wk, wi, ii) {
  const s = getSubj(state.subjectId), it = s.worksheets[wi].items[ii];
  const ok = (it.answers || []).some(a => normStr(a) === normStr(wsDrafts[wk] || ""));
  wsResults[wk] = ok ? "ok" : "no";
  if (ok) playCheer(); else playTryAgain();
  render();
}

/* COMMAND BAR & EXAM SCHEDULE MODAL */
function renderBar() {
  return `
  <header class="cmdbar">
    <div class="cmdbar-in">
      <div class="brand-grp">
        <button class="brand-btn" onclick="goHome()">
          <img class="brand-ava" src="images/mascot_boy.svg" alt="Shuriye Junior">
          <div>
            <div class="brand-name">SHURIYE JUNIOR</div>
            <div class="brand-tag">Grade 2 Explorer HQ • Jan 2027</div>
          </div>
        </button>
        ${state.view === "subject" ? `<button class="cmd-btn" onclick="goHome()">⌂ HQ</button>` : ""}
      </div>
      <div class="cmd-actions">
        <button class="cmd-btn sched" onclick="showDateModal=true;render();">📅 Exam Schedule</button>
        <button class="cmd-btn ${state.hintsOn?'hints-on':''}" onclick="toggleHints()">${state.hintsOn?'🇸🇴 Hints ON':'🇸🇴 Hints'}</button>
        <button class="cmd-btn ${state.muted?'muted':''}" onclick="toggleMute()">${state.muted?'🔇 Muted':'🔊 Audio'}</button>
        <div class="xp-pill">⭐ ${state.stars} XP</div>
      </div>
    </div>
  </header>`;
}

function renderModal() {
  if (!showDateModal) return "";
  const t = curTerm();
  const rows = t.dateSheet.map((r, i) => {
    const s = t.subjects.find(x => x.id === r.id) || {};
    return `<tr>
      <td><strong>Day ${i+1} • ${esc(r.date)}</strong><br><span style="font-size:0.78rem;color:#64748B;">${esc(r.day)}</span></td>
      <td><button class="ds-jump" onclick="showDateModal=false;openSubj('${esc(r.id)}')">${esc(s.sticker ? s.sticker.icon : "📘")} ${esc(s.enTitle || r.subject)}</button></td>
      <td style="font-weight:700;color:#334155;">${esc(r.topic)}</td>
    </tr>`;
  }).join("");
  return `
  <div class="modal-bg" onclick="if(event.target===this){showDateModal=false;render();}">
    <div class="modal-box">
      <div class="modal-head">
        <div>
          <h2 style="margin:0;">📅 Grade 2 Exam Schedule — ${esc(t.label)}</h2>
          <div style="font-size:0.86rem;color:#475569;font-weight:700;">City Private School • Arabs Track A + French</div>
        </div>
        <button class="close-x" onclick="showDateModal=false;render();">×</button>
      </div>
      ${t.syllabusPdf ? `<div style="margin-bottom:12px;"><a class="pdf-open" style="display:inline-block;" href="${esc(t.syllabusPdf)}" target="_blank" rel="noopener">📄 Open Official January 2027 Syllabus PDF ↗</a></div>` : ""}
      <table class="ds-table">
        <thead><tr><th>Day &amp; Date</th><th>Subject</th><th>Official Topics</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
      ${t.dateSheetImg ? `<div style="background:#fff;border:1.5px solid #CBD5E1;border-radius:14px;padding:10px;"><img src="${esc(t.dateSheetImg)}" alt="Official January 2027 Date Sheet" style="width:100%;border-radius:8px;"></div>` : ""}
    </div>
  </div>`;
}

/* HOME PAGE — EXPLORER HQ */
function renderHome() {
  const st = calcStats(), t = curTerm(), first = t.subjects[0];
  const trackHtml = t.subjects.map((s, idx) => {
    const won = !!state.stickers[s.id];
    return `
      <button class="m-stop ${won?'won':''}" onclick="openSubj('${s.id}','learn')" title="Day ${idx+1}: ${esc(s.enTitle)}">
        <span class="m-day">Day ${idx+1} • ${esc(s.examDateShort || s.examDate)}</span>
        <span class="m-ico">${won ? "🏅" : esc(s.sticker ? s.sticker.icon : "📘")}</span>
        <span class="m-sub">${esc(s.shortTitle || s.enTitle)}</span>
      </button>`;
  }).join("");

  const cardsHtml = t.subjects.map((s, idx) => {
    const lTot = (s.lessons || []).length;
    const lDone = (s.lessons || []).filter(l => state.learnedLessons[l.id]).length;
    const gDone = ["flash","memory","builder"].filter(g => state.gamesDone[`${s.id}:${g}`]).length;
    const pdfCnt = (s.originalPdfs || []).length;
    const pct = lTot ? Math.round(((lDone + gDone + (state.stickers[s.id]?2:0)) / (lTot + 5)) * 100) : 0;
    const chips = (s.syllabusPills || [s.badge]).slice(0, 2).map(p => `<span class="mcard-chip">${esc(p)}</span>`).join("");
    return `
    <article class="mcard" style="--c:${s.color||'#0284C7'};--soft:${s.softBg||'#EFF6FF'};">
      <div class="mcard-media">
        <img src="${esc(s.image || 'images/img_hero.svg')}" alt="${esc(s.enTitle)}">
        <span class="mcard-day">DAY ${idx+1} • ${esc(s.examDateShort || s.examDate)}</span>
        <span class="mcard-medal ${state.stickers[s.id]?'won':''}">${state.stickers[s.id]?'🏅':esc(s.sticker?s.sticker.icon:'📘')}</span>
      </div>
      <div class="mcard-body">
        <div class="mcard-title-row">
          <div style="min-width:0;">
            <h3 class="mcard-title">${esc(s.enTitle)}</h3>
            <div class="mcard-sub">${esc(s.nativeSub)}</div>
          </div>
          <span class="mcard-pdf-chip">📂 ${pdfCnt} PDFs</span>
        </div>
        <div class="mcard-topics">${chips}</div>
        <div class="mcard-prog"><div class="mcard-prog-fill" style="width:${pct}%"></div></div>
        <div style="font-size:0.74rem;font-weight:700;color:#475569;">${lTot ? `📖 ${lDone}/${lTot} lessons • ` : ""}🎮 ${gDone}/3 arcade${state.stickers[s.id] ? " • 🏅 Medal!" : ""}</div>
        <div class="mcard-actions">
          <button class="btn-open" onclick="openSubj('${s.id}','learn')">▶ Open Mission</button>
          <button class="btn-q" onclick="openSubj('${s.id}','games')" title="Arcade">🎮</button>
          <button class="btn-q" onclick="openSubj('${s.id}','worksheets')" title="Worksheets">📝</button>
          <button class="btn-q" onclick="openSubj('${s.id}','exam')" title="Exam Arena">🏆</button>
          <button class="btn-q" onclick="openSubj('${s.id}','pdfs')" title="Original PDFs">📂</button>
        </div>
      </div>
    </article>`;
  }).join("");

  return `
  <section class="hq-hero">
    <div class="hq-top">
      <div class="hq-left">
        <button class="mascot-btn" onclick="speakKey('sj_mascot_welcome', this)" title="Tap Junior!">
          <img src="images/mascot_boy.svg" alt="Junior Explorer">
          <span class="mascot-cap">🔊 Tap Junior!</span>
        </button>
        <div>
          <span class="hq-eyebrow">🚀 Shuriye Junior • Grade 2 Explorer HQ</span>
          <h1>Ready for Launch, Shuriye Junior?</h1>
          <p class="hq-sub">Complete all 8 exam missions in official Grade 2 order! Tap words for clear young-boy audio, practice original school PDFs, and earn 8 mission medals.</p>
          <div class="so-hint" style="margin-bottom:12px;">🇸🇴 Dhammee 8-da maaddo sida jadwalka imtixaanka! Riix ereyada codka wiilka yar oo hel biladaha dahabka ah!</div>
          <div class="hq-ctas">
            <button class="cta-gold" onclick="openSubj('${first.id}','learn')">🚀 Start Day 1: ${esc(first.shortTitle || first.enTitle)}</button>
            <button class="cta-cyan" onclick="speakKey('sj_mascot_welcome', this)">🔊 Hear Briefing</button>
          </div>
        </div>
      </div>
      <div class="hq-right">
        <div class="hq-banner"><img src="images/img_hero.svg" alt="Space explorer mission"></div>
        <div class="readiness">
          <div class="rd-head"><span class="rd-lbl">Mission Readiness</span><span class="rd-pct">${st.pct}%</span></div>
          <div class="rd-bar"><div class="rd-fill" style="width:${st.pct}%"></div></div>
          <div class="rd-stats">
            <span>📖 ${st.doneL}/${st.totalL} Lessons</span>
            <span>🎮 ${st.doneG}/${st.totalG} Arcade</span>
            <span>🏅 ${st.wonM}/8 Medals</span>
          </div>
        </div>
      </div>
    </div>
    <div class="track-wrap">
      <div class="track-title">🛰️ Official Grade 2 Exam Order (${esc(t.label)}) — Click Any Day!</div>
      <div class="mission-track">${trackHtml}</div>
    </div>
  </section>

  <div class="sec-head">
    <h2>🗂️ ${esc(t.label)} — Mission Cards (Day 1 → Day 8)</h2>
    <div class="term-sw">
      <button class="term-btn ${state.term==='term2'?'active':''}" onclick="switchTerm('term2')">🎯 Jan 2027</button>
      <button class="term-btn ${state.term==='term1'?'active':''}" onclick="switchTerm('term1')">📘 Term 1</button>
    </div>
  </div>
  <section class="mission-grid">${cardsHtml}</section>`;
}

/* TAB 1: 📖 LESSONS & AUDIO (SPLIT SIDE-BY-SIDE CARD) */
function renderLesson(l, s) {
  const done = !!state.learnedLessons[l.id];
  return `
  <article class="lesson-split ${l.rtl?'rtl-card':''}" style="--c:${s.color||'#0284C7'};--soft:${s.softBg||'#EFF6FF'};">
    <div class="ls-top">
      <div class="ls-art">
        <img src="${esc(l.image)}" alt="${esc(l.title)}">
        <span class="ls-ch">${esc(l.chapter)}</span>
        ${done ? `<span class="ls-done">✅ Done</span>` : ""}
      </div>
      <div class="ls-copy">
        <div class="ls-head">
          <h3 class="ls-title ${l.rtl?'rtl':''}"><span>${esc(l.emoji)}</span><span>${esc(l.title)}</span></h3>
          <button class="listen-btn" onclick="speakKey('${esc(l.audioKey)}', this)">🔊 Listen</button>
        </div>
        ${l.somaliSubtitle ? `<div class="so-hint">🇸🇴 ${esc(l.somaliSubtitle)}</div>` : ""}
        <p class="ls-sum">${esc(l.summary)}</p>
        ${l.juniorExplains ? `<div class="junior-tip"><img src="images/mascot_boy.svg" alt="Junior"><div><div class="jt-lbl">Junior Tip (🇸🇴):</div><div class="jt-txt">${esc(l.juniorExplains)}</div></div></div>` : ""}
      </div>
    </div>
    <div class="ls-bottom">
      <div class="facts-lbl">🔊 Tap Any Key Fact to Hear It!</div>
      <div class="facts-grid">
        ${l.facts.map(f => `<button class="fact-tile ${l.rtl?'rtl-fact':''}" onclick="speakKey('${esc(f.audioKey)}', this)"><div><div class="fk">${esc(f.label)}</div><div class="fv">${esc(f.value)}</div></div><span>🔊</span></button>`).join("")}
      </div>
      <div class="ls-foot">
        <button class="complete-btn ${done?'done':''}" onclick="completeLesson('${esc(l.id)}')">${done?'Completed! ⭐':'✓ Complete Lesson (+2 ⭐)'}</button>
        <span style="font-size:0.8rem;font-weight:700;color:#64748B;">Young-boy audio • Tap any box above</span>
      </div>
    </div>
  </article>`;
}

function renderSoundboard(s) {
  if (!s.soundboard) return "";
  return `
  <section class="panel">
    <h2>${esc(s.soundboard.title)}</h2>
    <p class="panel-sub">${esc(s.soundboard.subtitle)}</p>
    ${s.soundboard.somaliHint ? `<div class="so-hint" style="margin-bottom:8px;">🇸🇴 ${esc(s.soundboard.somaliHint)}</div>` : ""}
    ${s.soundboard.groups.map(g => `
      <div class="sb-grp">${esc(g.title)}</div>
      <div class="sb-grid">
        ${g.tiles.map(t => `
          <button class="sb-tile ${t.rtl?'rtl-tile':''}" style="${t.swatch?`border-color:${t.swatch};`:''}" onclick="speakKey('${esc(t.audioKey)}', this)">
            ${t.badge?`<span class="sb-bdg">${esc(t.badge)}</span>`:""}
            ${t.swatch?`<div class="sb-sw" style="background:${t.swatch};"></div>`:`<div style="font-size:1.55rem;">${esc(t.emoji)}</div>`}
            <div class="sb-main">${esc(t.main)}</div>
            <div class="sb-sub">${esc(t.sub)}</div>
          </button>`).join("")}
      </div>`).join("")}
  </section>`;
}

function renderLab(s) {
  if (state.term !== "term2") return "";
  if (s.id === "math") {
    const maxV = 24, pts = [], ticks = [];
    for (let j = 1; j <= mathJumps; j++) {
      const x1 = 24 + (Math.min((j-1)*mathStep, maxV)/maxV)*552, x2 = 24 + (Math.min(j*mathStep, maxV)/maxV)*552;
      pts.push(`<path d="M${x1},56 Q${(x1+x2)/2},10 ${x2},56" fill="none" stroke="#10B981" stroke-width="4"/><circle cx="${x2}" cy="56" r="6" fill="#059669"/>`);
    }
    for (let n = 0; n <= maxV; n += 2) {
      const x = 24 + (n/maxV)*552;
      ticks.push(`<line x1="${x}" y1="50" x2="${x}" y2="62" stroke="#0F172A" stroke-width="2"/><text x="${x}" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">${n}</text>`);
    }
    const shapes = [
      { label:"🔴 Big Red Circle", color:"red", size:"big", shape:"circle" },
      { label:"🔴 Small Red Circle", color:"red", size:"small", shape:"circle" },
      { label:"🟥 Big Red Square", color:"red", size:"big", shape:"square" },
      { label:"⭐ Big Blue Star", color:"blue", size:"big", shape:"star" },
      { label:"⭐ Small Blue Star", color:"blue", size:"small", shape:"star" },
      { label:"🟦 Big Blue Square", color:"blue", size:"big", shape:"square" },
    ];
    const fn = sh => mathSortMode==="all"?true:mathSortMode==="red"?sh.color==="red":mathSortMode==="circle"?sh.shape==="circle":mathSortMode==="red_big"?(sh.color==="red"&&sh.size==="big"):(sh.color==="blue"&&sh.shape==="star");
    const cnt = shapes.filter(fn).length;
    return `
    <div class="lab-box">
      <h3>🐸 Interactive Frog Hopper &amp; Ch. 12 Data Sorter</h3>
      <div class="lab-row">
        ${[2,3,4,5].map(n => `<button class="lchip ${mathJumps===n?'sel':''}" onclick="mathJumps=${n};render();">${n} jumps</button>`).join("")}
        <span style="align-self:center;font-weight:900;">×</span>
        ${[2,3,4].map(n => `<button class="lchip ${mathStep===n?'sel':''}" onclick="mathStep=${n};render();">step ${n}</button>`).join("")}
      </div>
      <div class="nl-box">
        <svg viewBox="0 0 600 88" width="100%" style="min-width:460px;"><line x1="20" y1="56" x2="580" y2="56" stroke="#0F172A" stroke-width="4"/>${pts.join("")}${ticks.join("")}</svg>
        <div style="text-align:center;font-weight:800;color:#1E3A8A;">🐸 ${mathJumps} jumps of ${mathStep} = ${mathJumps*mathStep}</div>
      </div>
      <div class="lab-row" style="margin-top:14px;">
        <button class="lchip ${mathSortMode==='all'?'sel':''}" onclick="mathSortMode='all';render();">Show All (6)</button>
        <button class="lchip ${mathSortMode==='red'?'sel':''}" onclick="mathSortMode='red';playCheer();render();">1 Attr: Red</button>
        <button class="lchip ${mathSortMode==='circle'?'sel':''}" onclick="mathSortMode='circle';playCheer();render();">1 Attr: Circle</button>
        <button class="lchip ${mathSortMode==='red_big'?'sel':''}" onclick="mathSortMode='red_big';playCheer();render();">2 Attr: Big + Red</button>
        <button class="lchip ${mathSortMode==='blue_star'?'sel':''}" onclick="mathSortMode='blue_star';playCheer();render();">2 Attr: Blue + Star</button>
      </div>
      <div class="sort-tray">${shapes.map(sh => `<span class="sort-it ${fn(sh)?(mathSortMode==='all'?'':'hi'):'dim'}">${sh.label}</span>`).join("")}</div>
      <div class="lab-fb">Matched items: <strong>${cnt}</strong> ${mathSortMode==='all'?'(Showing all shapes — tap a filter above!)':(mathSortMode==='red_big'||mathSortMode==='blue_star'?'(Sorting by MORE THAN 1 attribute!)':'(Sorting by 1 attribute)')}</div>
    </div>`;
  }
  if (s.id === "arabic") {
    const qs = [
      { m:"الوَلَدُ ...", ans:"نَشِيطٌ", opts:["نَشِيطٌ","نَشِيطَةٌ","نَشِيطُونَ"] },
      { m:"البِنْتُ ...", ans:"ذَكِيَّةٌ", opts:["ذَكِيٌّ","ذَكِيَّةٌ","ذَكِيَّانِ"] },
      { m:"الطَّالِبَانِ ...", ans:"مُجْتَهِدَانِ", opts:["مُجْتَهِدٌ","مُجْتَهِدَةٌ","مُجْتَهِدَانِ"] },
      { m:"المُعَلِّمُونَ ...", ans:"مُخْلِصُونَ", opts:["مُخْلِصٌ","مُخْلِصَانِ","مُخْلِصُونَ"] },
    ];
    const c = qs[arMatchPick % qs.length];
    return `
    <div class="lab-box">
      <h3>⚖️ Grammar Matcher: المبتدأ والخبر</h3>
      <div class="rtl" style="font-size:1.5rem;font-weight:800;text-align:center;background:#fff;color:#0F172A;border-radius:12px;padding:12px;margin-bottom:10px;">${c.m}</div>
      <div class="lab-row" style="justify-content:center;">
        ${c.opts.map(o => `<button class="lchip rtl" style="font-size:1.12rem;" onclick="if('${o}'==='${c.ans}'){arMatchMsg='✅ أحسنت! ${c.m.replace('...',o)}';playCheer();}else{arMatchMsg='❌ حاول مرة أخرى!';playTryAgain();}render();">${o}</button>`).join("")}
      </div>
      <div style="text-align:center;"><button class="lchip sel" onclick="arMatchPick=(arMatchPick+1)%${qs.length};arMatchMsg='';render();">Next Sentence →</button></div>
      ${arMatchMsg ? `<div class="lab-fb rtl" style="text-align:center;">${arMatchMsg}</div>` : ""}
    </div>`;
  }
  if (s.id === "sst") {
    const items = [
      { label:"🍎 الطعام والفاكهة (Food)", kind:"good" }, { label:"👨‍⚕️ الطبيب (Doctor)", kind:"service" },
      { label:"📚 الكتب (Books)", kind:"good" }, { label:"👨‍🏫 المعلم (Teacher)", kind:"service" },
      { label:"👕 الملابس (Clothes)", kind:"good" }, { label:"👮 الشرطي (Police)", kind:"service" },
    ];
    const c = items[sstIdx % items.length];
    return `
    <div class="lab-box">
      <h3>🛍️ Goods vs Services Sorter (السلع والخدمات)</h3>
      <div class="rtl" style="font-size:1.3rem;font-weight:800;text-align:center;background:#fff;color:#0F172A;border-radius:12px;padding:12px;margin-bottom:10px;">${c.label}</div>
      <div class="lab-row" style="justify-content:center;">
        <button class="lchip" onclick="if('${c.kind}'==='good'){sstSortMsg='✅ Correct! It is a GOOD (سِلْعَة)!';playCheer();}else{sstSortMsg='❌ Try again — that is a helper action!';playTryAgain();}render();">🛍️ Good (سِلْعَة)</button>
        <button class="lchip" onclick="if('${c.kind}'==='service'){sstSortMsg='✅ Correct! It is a SERVICE (خِدْمَة)!';playCheer();}else{sstSortMsg='❌ Try again — you can hold & carry it!';playTryAgain();}render();">🤝 Service (خِدْمَة)</button>
        <button class="lchip sel" onclick="sstIdx=(sstIdx+1)%${items.length};sstSortMsg='';render();">Next →</button>
      </div>
      ${sstSortMsg ? `<div class="lab-fb" style="text-align:center;">${sstSortMsg}</div>` : ""}
    </div>`;
  }
  if (s.id === "cs") {
    const tools = [
      { name:"Paint", clue:"Which tool draws freehand with brushes?" },
      { name:"Stamp", clue:"Which tool pastes ready-made stickers?" },
      { name:"Magic", clue:"Which tool adds rainbow, grass, and brick effects?" },
      { name:"Undo", clue:"Which button cancels your very last mistake?" },
      { name:"Save", clue:"Which button keeps your picture safe?" },
    ];
    const t = tools[csFindTarget % tools.length];
    return `
    <div class="lab-box">
      <h3>🎯 Find the Tux Paint Tool!</h3>
      <p class="lab-sub"><strong>Clue:</strong> ${t.clue}</p>
      <div class="lab-row">
        ${tools.map(x => `<button class="lchip" onclick="if('${x.name}'==='${t.name}'){csFindMsg='✅ Spot on! ${x.name} is correct!';playCheer();}else{csFindMsg='❌ Not ${x.name} — try again!';playTryAgain();}render();">${x.name}</button>`).join("")}
        <button class="lchip sel" onclick="csFindTarget=(csFindTarget+1)%${tools.length};csFindMsg='';render();">Next Clue →</button>
      </div>
      ${csFindMsg ? `<div class="lab-fb">${csFindMsg}</div>` : ""}
    </div>`;
  }
  if (s.id === "science") {
    return `
    <div class="lab-box">
      <h3>🎈 Mini-Lab: Air Has Weight!</h3>
      <div class="bal-stage">
        <div style="display:flex;justify-content:center;gap:120px;font-size:2.4rem;"><span>🎈</span><span>${sciPopped?'💥':'🎈'}</span></div>
        <div class="beam" style="transform:rotate(${sciPopped?'-14deg':'0deg'});"></div>
      </div>
      <div class="lab-row" style="justify-content:center;margin-top:12px;">
        <button class="lchip sel" onclick="sciPopped=!sciPopped;playCheer();render();">${sciPopped?'🔄 Inflate Both':'💥 Pop Right Balloon!'}</button>
      </div>
      <div class="lab-fb">${sciPopped?'The full balloon goes DOWN — AIR HAS WEIGHT!':'Both balloons balance! Pop one to test air weight.'}</div>
    </div>`;
  }
  return "";
}

function renderLearn(s) {
  if (state.term === "term2" && s.lessons && s.lessons.length) {
    if (lessonIdx >= s.lessons.length) lessonIdx = 0;
    const bar = `
    <div class="chap-bar">
      <div class="chap-pills">
        ${s.lessons.map((l, i) => `<button class="chap-pill ${i===lessonIdx&&!seeAllLessons?'active':''} ${state.learnedLessons[l.id]?'done':''}" onclick="seeAllLessons=false;lessonIdx=${i};render();">${i+1}. ${esc(l.emoji)} ${state.learnedLessons[l.id]?'✓':''}</button>`).join("")}
      </div>
      <button class="view-btn" onclick="seeAllLessons=!seeAllLessons;render();">${seeAllLessons?'📘 One Card View':'⊞ View All ('+s.lessons.length+')'}</button>
    </div>`;
    return `${bar}${seeAllLessons ? s.lessons.map(l => renderLesson(l, s)).join("") : renderLesson(s.lessons[lessonIdx], s)}${renderSoundboard(s)}${renderLab(s)}`;
  }
  return `<div class="panel"><h2>📖 Revision Notes (${esc(s.enTitle)})</h2>${s.notesHtml || ""}</div>`;
}

/* TAB 2: 🎮 ARCADE */
function renderGames(s) {
  const subs = `<div class="sub-row">
    <button class="sub-btn ${state.gameSub==='flash'?'active':''}" onclick="state.gameSub='flash';render();">🃏 Flashcards (${s.flashcards.length})</button>
    ${s.memoryPairs?`<button class="sub-btn ${state.gameSub==='memory'?'active':''}" onclick="state.gameSub='memory';initMem(false);render();">🧠 Memory Match</button>`:""}
    ${s.builderItems?`<button class="sub-btn ${state.gameSub==='builder'?'active':''}" onclick="state.gameSub='builder';render();">🧩 Tap &amp; Build</button>`:""}
  </div>`;
  if (state.gameSub === "flash" || (!s.memoryPairs && state.gameSub === "memory")) {
    const fc = s.flashcards[fcIdx % s.flashcards.length], fk = `${state.term}:${s.id}:${fcIdx}`, kn = !!state.flashKnown[fk];
    return `${subs}<div class="fc-wrap">
      <div class="fc-card ${fcFlipped?'flipped':''} ${s.rtl?'rtl':''}" onclick="fcFlipped=!fcFlipped;render();">
        <span class="mcard-pdf-chip">${fcFlipped?'ANSWER (Tap to flip)':'CARD '+(fcIdx+1)+'/'+s.flashcards.length+' — Tap to flip!'}</span>
        <div class="fc-txt">${esc(fcFlipped?fc.a:fc.q)}</div>
        ${fc.so?`<div class="so-hint">🇸🇴 ${esc(fc.so)}</div>`:""}
      </div>
      <div class="lab-row" style="justify-content:center;margin-top:14px;">
        <button class="view-btn" onclick="fcIdx=(fcIdx-1+${s.flashcards.length})%${s.flashcards.length};fcFlipped=false;render();">← Prev</button>
        <button class="listen-btn" onclick="speakKey('${esc(fc.audioKey)}', this)">🔊 Hear Boy Voice</button>
        <button class="complete-btn ${kn?'done':''}" onclick="if(!state.flashKnown['${fk}']){state.flashKnown['${fk}']=true;if(!state.gamesDone['${s.id}:flash']){state.gamesDone['${s.id}:flash']=true;addStars(2);}else addStars(1);playCheer();render();}">${kn?'Known! ⭐':'✓ Know It!'}</button>
        <button class="view-btn" onclick="fcIdx=(fcIdx+1)%${s.flashcards.length};fcFlipped=false;render();">Next →</button>
      </div>
    </div>`;
  }
  if (state.gameSub === "memory") {
    initMem(false);
    const won = memCards.length && memMatches === memCards.length / 2;
    return `${subs}<div class="panel">
      <div class="chap-bar"><h2 style="margin:0;">🧠 Memory Match (${memMatches}/${memCards.length/2})</h2><button class="view-btn" onclick="initMem(true);render();">🔄 Shuffle</button></div>
      ${won?`<div class="win-banner">🎉 All pairs matched! +3 XP!</div>`:""}
      <div class="mem-grid">${memCards.map((c, i) => `<button class="mem-tile ${c.matched?'matched':(memOpen.includes(i)?'open':'')} ${s.rtl?'rtl':''}" onclick="flipMem(${i})">${c.matched||memOpen.includes(i)?esc(c.text):'🚀'}</button>`).join("")}</div>
    </div>`;
  }
  const items = s.builderItems || [], it = items[bldIdx % items.length];
  return `${subs}<div class="panel">
    <div class="chap-bar"><h2 style="margin:0;">🧩 Tap &amp; Build (${bldIdx+1}/${items.length})</h2><div style="display:flex;gap:8px;"><button class="view-btn" onclick="bldPicked=[];bldMsg='';render();">Reset</button><button class="view-btn" onclick="bldIdx=(bldIdx+1)%${items.length};bldPicked=[];bldMsg='';render();">Next →</button></div></div>
    <p class="panel-sub ${s.rtl?'rtl':''}" style="color:#0F172A;font-size:1.02rem;">${esc(it.prompt)}</p>
    <div class="bld-tray ${s.rtl?'rtl':''}">${bldPicked.length?bldPicked.map((t,i)=>`<button class="bld-chip in" onclick="bldPicked.splice(${i},1);bldMsg='';render();">${esc(t)}</button>`).join(""):`<span style="color:#475569;font-weight:700;">Tap chips below in the right order...</span>`}</div>
    <div class="lab-row ${s.rtl?'rtl':''}">${it.tokens.map((t,i)=>`<button class="bld-chip" onclick="pickBldIdx(${i})">${esc(t)}</button>`).join("")}</div>
    <button class="complete-btn" onclick="checkBld()">✓ Check Order</button>
    ${bldMsg?`<div class="lab-fb">${bldMsg}</div>`:""}
  </div>`;
}

/* TAB 3: 📝 WORKSHEETS (SEPARATED FROM PDFS & EXAM) */
function renderWorksheets(s) {
  return `<div style="margin-bottom:12px;"><h2 style="margin:0 0 3px;">📝 Interactive School Worksheets — ${esc(s.enTitle)}</h2><div style="font-size:0.88rem;color:#475569;font-weight:600;">Practice questions directly on screen. Looking for the original school PDFs? Open the <strong>📂 Original PDFs</strong> tab!</div></div>` +
  (s.worksheets || []).map((ws, wi) => `
    <div class="panel ${s.rtl?'rtl':''}">
      <h3 style="margin:0 0 3px;">${esc(ws.title)}</h3>
      <p class="panel-sub">${esc(ws.subtitle || "")}</p>
      ${ws.items.map((it, ii) => {
        const wk = `${state.term}:${s.id}:${wi}:${ii}`, res = wsResults[wk];
        if (it.type === "mcq") return `<div class="ws-item"><div style="font-weight:800;">${esc(it.q)}</div>${it.so?`<div class="so-hint">🇸🇴 ${esc(it.so)}</div>`:""}<div class="lab-row" style="margin-top:8px;">${it.opts.map((o,oi)=>`<button class="lchip ${res===oi?(oi===it.ans?'good':'bad'):''}" onclick="wsResults['${wk}']=${oi};if(${oi}===${it.ans})playCheer();else playTryAgain();render();">${esc(o)}</button>`).join("")}</div></div>`;
        if (it.type === "fill") return `<div class="ws-item"><div style="font-weight:800;">${esc(it.q)}</div>${it.so?`<div class="so-hint">🇸🇴 ${esc(it.so)}</div>`:""}<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;"><input class="ws-in" id="in_${wk}" value="${esc(wsDrafts[wk]||'')}" placeholder="Type answer..." oninput="wsDrafts['${wk}']=this.value;"><button class="play-btn" onclick="checkWs('${wk}',${wi},${ii})">Check</button></div>${res==='ok'?`<div class="model-box">✅ Correct!</div>`:(res==='no'?`<div class="model-box" style="background:#FEE2E2;border-color:#F87171;color:#991B1B;">Try again! Hint: ${esc(it.answers[0])}</div>`:"")}</div>`;
        return `<div class="ws-item"><div style="font-weight:800;">${esc(it.q)}</div>${it.so?`<div class="so-hint">🇸🇴 ${esc(it.so)}</div>`:""}<textarea class="ws-ta" id="ta_${wk}" placeholder="Write your answer..." oninput="wsDrafts['${wk}']=this.value;">${esc(wsDrafts[wk]||"")}</textarea><button class="play-btn" style="margin-top:6px;" onclick="showModel['${wk}']=!showModel['${wk}'];render();">${showModel['${wk}']?'Hide Sample Answer':'👀 Show Sample Answer'}</button>${showModel[wk]?`<div class="model-box">✅ ${esc(it.model)}</div>`:""}</div>`;
      }).join("")}
    </div>`).join("");
}

/* TAB 4: 🏆 EXAM ARENA (SEPARATED FROM WORKSHEETS & PDFS) */
function renderExam(s) {
  const subs = `<div class="sub-row">
    <button class="sub-btn ${state.examSub==='mcq'?'active':''}" onclick="state.examSub='mcq';initTest(false);render();">🏆 MCQ Mock Exam (10Q)</button>
    <button class="sub-btn ${state.examSub==='written'?'active':''}" onclick="stopTimer();state.examSub='written';render();">✍️ Written Exam (${s.writtenExam.totalMarks} Marks)</button>
  </div>`;
  if (state.examSub === "written") {
    const we = s.writtenExam;
    return `${subs}<div class="panel">
      <h2 style="margin-bottom:10px;">✍️ ${esc(we.title)} (${we.totalMarks} Marks)</h2>
      ${we.sections.map((sec, si) => `<h3 style="color:#0369A1;margin:14px 0 6px;">${esc(sec.name)}</h3>${sec.items.map((it, ii) => {
        const dk = `${state.term}:${s.id}:${si}:${ii}`;
        return `<div class="ws-item ${s.rtl?'rtl':''}"><div style="font-weight:800;">${esc(it.q)} <span style="color:#64748B;font-size:0.78rem;">[${it.marks} m]</span></div><textarea class="ws-ta" id="we_${dk}" placeholder="Write your answer..." oninput="state.writtenDrafts['${dk}']=this.value;saveState();">${esc(state.writtenDrafts[dk]||"")}</textarea><button class="play-btn" style="margin-top:6px;" onclick="showModel['${dk}']=!showModel['${dk}'];render();">${showModel['${dk}']?'Hide':'👀 Check Sample Answer'}</button>${showModel[dk]?`<div class="model-box">✅ ${esc(it.model||"")}</div>`:""}</div>`;
      }).join("")}`).join("")}
    </div>`;
  }
  initTest(false);
  const rIdx = testOrder[testIdx], q = s.practice[rIdx], picked = testAnswers[rIdx];
  const showR = testSubmitted || (testMode === "practice" && picked !== undefined);
  let banner = "";
  if (testSubmitted) {
    let cor = 0; s.practice.forEach((x, i) => { if (testAnswers[i] === x.ans) cor++; });
    const pct = Math.round((cor / s.practice.length) * 100);
    banner = `<div class="win-banner">${pct>=70?`🏅 Mission Passed! ${pct}% (${cor}/${s.practice.length}) — Golden Medal Unlocked!`:`Score: ${pct}% (${cor}/${s.practice.length}) — Reach 70%+ to unlock the medal!`}</div>`;
  }
  return `${subs}${banner}
  <div class="test-bar">
    <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
      <button class="cmd-btn ${testMode==='practice'?'sched':''}" onclick="testMode='practice';stopTimer();initTest(true);render();">🌿 Practice</button>
      <button class="cmd-btn ${testMode==='timed'?'sched':''}" onclick="testMode='timed';initTest(true);render();">⏱️ Timed (15m)</button>
      <label style="font-size:0.82rem;font-weight:800;display:flex;gap:5px;align-items:center;"><input type="checkbox" ${testShuffle?'checked':''} onchange="testShuffle=this.checked;initTest(true);render();"> Shuffle</label>
    </div>
    <div style="display:flex;gap:10px;align-items:center;">
      ${testMode==='timed'?`<span style="color:#FACC15;font-weight:800;">⏱️ <span id="timerDisp">${Math.floor(testTimerSec/60)}:${String(testTimerSec%60).padStart(2,'0')}</span></span>`:""}
      <button class="cmd-btn" onclick="initTest(true);render();">🔄 Restart</button>
    </div>
  </div>
  <div class="q-nums">${testOrder.map((ri, i) => `<button class="qn ${i===testIdx?'cur':((testSubmitted||(testMode==='practice'&&testAnswers[ri]!==undefined))?(testAnswers[ri]===s.practice[ri].ans?'right':'wrong'):(testAnswers[ri]!==undefined?'ans':''))}" onclick="testIdx=${i};render();">${i+1}</button>`).join("")}</div>
  <div class="q-card ${s.rtl?'rtl':''}">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
      <span class="mcard-pdf-chip">Question ${testIdx+1} of ${s.practice.length}</span>
      <button class="listen-btn" onclick="speakKey('${esc(q.audioKey)}', this)">🔊 Read Question</button>
    </div>
    <div class="q-text">${esc(q.q)}</div>
    <div class="opt-list">${q.opts.map((o,oi)=>`<button class="opt-btn ${showR?(oi===q.ans?'correct':(oi===picked?'incorrect':'')):(oi===picked?'picked':'')}" onclick="pickOpt(${rIdx},${oi})"><span class="opt-l">${String.fromCharCode(65+oi)}</span><span>${esc(o)}</span></button>`).join("")}</div>
    ${showR?`<div class="lab-fb" style="margin-top:12px;">${picked===q.ans?'✅ Correct! ':'❌ Answer: '+esc(q.opts[q.ans])+' — '}${esc(q.exp)}</div>`:""}
    <div class="ls-foot">
      <button class="view-btn" ${testIdx===0?'disabled':''} onclick="testIdx=Math.max(0,testIdx-1);render();">← Prev</button>
      ${!testSubmitted?`<button class="complete-btn" onclick="submitExam()">✓ Submit Exam</button>`:`<button class="cta-gold" onclick="initTest(true);render();">🔄 Retake Exam</button>`}
      <button class="view-btn" ${testIdx===s.practice.length-1?'disabled':''} onclick="testIdx=Math.min(${s.practice.length-1},testIdx+1);render();">Next →</button>
    </div>
  </div>`;
}

/* TAB 5: 📂 ORIGINAL PDFS (ONLY ORIGINAL SCHOOL MATERIALS — ZERO PARENT KEYS!) */
function renderPdfs(s) {
  const list = s.originalPdfs || [];
  const cats = {};
  list.forEach(p => { (cats[p.category] = cats[p.category] || []).push(p); });
  const catOrder = ["Lesson Notes & Slides", "School Worksheets", "Activity / IBA"];
  const catIcon = { "Lesson Notes & Slides": "📘", "School Worksheets": "📝", "Activity / IBA": "🧪" };
  const orderedCats = [...catOrder.filter(c => cats[c]), ...Object.keys(cats).filter(c => !catOrder.includes(c))];
  return `
  <div class="panel">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:10px;">
      <div>
        <h2 style="margin:0 0 4px;">📂 Original School PDFs — ${esc(s.enTitle)} (${list.length})</h2>
        <p class="panel-sub" style="margin:0;">Direct official files from City Private School's Grade 2 Study Materials matching the January 2027 syllabus.</p>
      </div>
      ${curTerm().syllabusPdf?`<a class="pdf-dl" href="${esc(curTerm().syllabusPdf)}" target="_blank" rel="noopener">📄 Jan 2027 Syllabus PDF ↗</a>`:""}
    </div>
    <div class="so-hint" style="margin-top:8px;">🇸🇴 Kuwani waa PDF-yadii rasmiga ahaa ee iskuulka ee maaddadan oo keliya (Lesson Notes &amp; Worksheets).</div>
    ${orderedCats.map(cat => `
      <div class="pdf-cat">${catIcon[cat] || "📄"} ${esc(cat)} (${cats[cat].length})</div>
      <div class="pdf-grid">
        ${cats[cat].map(p => `
          <div class="pdf-card">
            <div class="pdf-meta"><span class="pdf-type">PDF</span><span class="pdf-sz">${esc(p.sizeLabel || "")}</span></div>
            <h3 class="pdf-title">${esc(p.title)}</h3>
            <div class="pdf-acts">
              <a class="pdf-open" href="${esc(p.path)}" target="_blank" rel="noopener">👁️ Open PDF</a>
              <a class="pdf-dl" href="${esc(p.path)}" download>⬇️</a>
            </div>
          </div>`).join("")}
      </div>`).join("")}
  </div>`;
}

function renderSubj() {
  const s = getSubj(state.subjectId);
  const gDone = ["flash","memory","builder"].filter(g => state.gamesDone[`${s.id}:${g}`]).length;
  const pdfCnt = (s.originalPdfs || []).length;
  const wsCnt = (s.worksheets || []).length;
  let body = "";
  if (state.tab === "learn") body = renderLearn(s);
  else if (state.tab === "games") body = renderGames(s);
  else if (state.tab === "worksheets") body = renderWorksheets(s);
  else if (state.tab === "exam") body = renderExam(s);
  else body = renderPdfs(s);

  return `
  <section class="subj-hdr" style="--c:${s.color||'#1E3A8A'};">
    <div class="subj-hdr-top">
      <button class="back-hq" onclick="goHome()">← Back to Explorer HQ</button>
      <span class="hq-eyebrow">DAY ${s.examOrder || ""} • ${esc(s.examDate)}</span>
    </div>
    <div class="subj-hdr-main">
      <div class="subj-ico">${esc(s.sticker ? s.sticker.icon : "📘")}</div>
      <div>
        <h1>${esc(s.enTitle)}</h1>
        <div class="subj-hdr-sub">${esc(s.nativeSub)}</div>
      </div>
    </div>
  </section>

  <nav class="seg-tabs">
    <button class="seg-btn ${state.tab==='learn'?'active':''}" onclick="setTab('learn')">📖 Lessons &amp; Audio</button>
    <button class="seg-btn ${state.tab==='games'?'active':''}" onclick="setTab('games')">🎮 Arcade <span class="seg-cnt">${gDone}/3</span></button>
    <button class="seg-btn ${state.tab==='worksheets'?'active':''}" onclick="setTab('worksheets')">📝 Worksheets <span class="seg-cnt">${wsCnt}</span></button>
    <button class="seg-btn ${state.tab==='exam'?'active':''}" onclick="setTab('exam')">🏆 Exam Arena <span class="seg-cnt">10Q</span></button>
    <button class="seg-btn ${state.tab==='pdfs'?'active':''}" onclick="setTab('pdfs')">📂 Original PDFs <span class="seg-cnt">${pdfCnt}</span></button>
  </nav>
  ${body}`;
}

function render() {
  document.getElementById("app").innerHTML = `${renderBar()}<main class="wrap">${state.view==='home'?renderHome():renderSubj()}<div class="foot-note">SHURIYE JUNIOR • Grade 2 Explorer HQ (January 2027) • Official School Materials &amp; Young-Boy Audio</div></main>${renderModal()}`;
}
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
    assert "parent answer key" not in html.lower() and "parent_answer_key" not in html.lower(), "Parent Answer Key leaked!"
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {INDEX_HTML} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
