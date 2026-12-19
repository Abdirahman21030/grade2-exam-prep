#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds Version 4 of the Grade 2 Interactive Study Web App:
  "Shuriye Junior's Learning World — Grade 2 • January 2027"

Inspired by Aisha's Grade 1 Learning World architecture:
- English-Primary UI (<html lang="en">) + optional 🇸🇴 Hints toggle (DEFAULT OFF)
- Boy Mascot "Junior" (mascot_boy.svg) + Young Boy Neural Voices EVERYWHERE (pitch="+18Hz")
    en -> en-US-BrianNeural | ar -> ar-AE-HamdanNeural | fr -> fr-FR-YvesNeural
- 4 Uniform Clean Tabs per Subject:
    1. 📖 Learn & Story (2-Layer: Storybook Mini-Lessons + Tap-to-Hear Soundboards & Mini-Labs)
    2. 🎮 Fun Games (Tap-to-Hear Flashcards, Memory Pair Match, Tap & Build Puzzle)
    3. ☑️ Mock Test (Practice/Timed MCQ with 🔊 Read Question + Written Exam)
    4. 📄 School PDFs (Direct PDF links + Date Sheet image + On-Screen School Worksheets)
- 📅 Date Sheet Modal with full Jan 2027 schedule + original image viewer
"""

import json
import re
from pathlib import Path
from data_term1 import TERM1_DATE_SHEET, TERM1_NOTE_CLIPS, TERM1_SUBJECTS
from data_term2 import TERM2_DATE_SHEET, TERM2_SUBJECTS
from data_v4_lessons import BOY_VOICES, GLOBAL_BOY_CLIPS, V4_SUBJECT_EXTRAS

OUT_DIR = Path("/Users/mac/Xasharadii Ciyaalka /Interactive Study App")
INDEX_HTML = OUT_DIR / "index.html"
AUDIO_MANIFEST = Path(
    "/Users/mac/.gemini/antigravity/brain/d95fc7b7-30c8-49c9-8e59-8cb2ca5a3a65/scratch/audio_manifest.json"
)


def boy_spec(lang_code: str) -> dict:
    lc = (lang_code or "en").lower()
    if lc.startswith("ar"):
        return BOY_VOICES["ar"]
    if lc.startswith("fr"):
        return BOY_VOICES["fr"]
    return BOY_VOICES["en"]


def enrich_term2_subjects() -> None:
    """Attach Version 4 Mini-Lessons, Soundboards, and English-primary metadata onto Term 2."""
    for s in TERM2_SUBJECTS:
        sid = s["id"]
        extra = V4_SUBJECT_EXTRAS.get(sid)
        assert extra, f"Missing V4_SUBJECT_EXTRAS for {sid}"
        s["enTitle"] = extra["enTitle"]
        s["nativeSub"] = extra["nativeSub"]
        s["badge"] = extra["badge"]
        s["shortTitle"] = extra["shortTitle"]
        s["cardPreview"] = extra["cardPreview"]
        s["lessons"] = extra["lessons"]
        s["soundboard"] = extra["soundboard"]
        # V4 uses Step-by-Step Mini Lessons + Soundboards for Term 2 instead of legacy notesHtml
        s["notesHtml"] = ""


def strip_html_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", " ", text or "").replace("&nbsp;", " ").strip()


def build_audio_manifest() -> list:
    """Build unified, deduplicated audio manifest using ONLY young boy voices."""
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

    # 1. Global boy mascot & cheer clips
    for c in GLOBAL_BOY_CLIPS:
        add_clip(c["key"], c["text"], c["lang"])

    # 2. Term 2 (January 2027) — Mini-Lessons, Key Facts, Soundboards, Flashcards, Mock Test Qs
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
            # Read question cleanly (remove trailing Somali hint emoji text if any)
            q_text = re.sub(r"🇸🇴.*$", "", q["q"]).replace("___", "blank").replace("____", "blank")
            add_clip(key, q_text, slang)

    # 3. Term 1 — Keep note clips & flashcards converted to young boy voices!
    for clip in TERM1_NOTE_CLIPS:
        orig_voice = clip.get("voice", "en-US")
        lang = "ar" if orig_voice.startswith("ar") else ("fr" if orig_voice.startswith("fr") else "en")
        add_clip(clip["key"], clip["text"], lang)
    for s in TERM1_SUBJECTS:
        sid = s["id"]
        slang = s.get("lang", "en-US")
        s.setdefault("enTitle", s["title"])
        s.setdefault("nativeSub", s.get("subtitle", ""))
        s.setdefault("badge", "Term 1 • Half-Yearly")
        s.setdefault("shortTitle", s["title"].split(" ")[0])
        s.setdefault("cardPreview", [s.get("subtitle", "")])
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
    # Verify ZERO female voices exist
    female_markers = ("FatimaNeural", "JennyNeural", "DeniseNeural", "AriaNeural", "SalmaNeural")
    bad_voices = [m for m in manifest if any(fm in m["voice"] for fm in female_markers)]
    assert not bad_voices, f"Female voice leaked into manifest: {bad_voices[:3]}"
    return manifest


TERMS_DATA = {
    "term2": {
        "label": "January 2027 Monthly Test",
        "short": "🎯 Jan 2027 Exam",
        "pdfHref": "../Exam%20Prep%20Book/Grade2_Term2_All_Worksheets_BW_A4.pdf",
        "keyPdfHref": "../Exam%20Prep%20Book/Grade2_Term2_Parent_Answer_Key_BW_A4.pdf",
        "workbookPdfHref": "../Exam%20Prep%20Book/Grade2_Term2_Exam_Prep_Workbook_Jan2027.pdf",
        "dateSheetImg": "images/datesheet_jan2027.jpg",
        "dateSheet": TERM2_DATE_SHEET,
        "subjects": TERM2_SUBJECTS,
    },
    "term1": {
        "label": "Term 1 — Half-Yearly",
        "short": "📘 Term 1",
        "pdfHref": "../Exam%20Prep%20Book/Grade2_Term1_All_Worksheets_BW_A4.pdf",
        "keyPdfHref": "../Exam%20Prep%20Book/Grade2_Term1_Parent_Answer_Key_BW_A4.pdf",
        "workbookPdfHref": "../Exam%20Prep%20Book/Grade2_Term1_All_Worksheets_BW_A4.pdf",
        "dateSheetImg": "",
        "dateSheet": TERM1_DATE_SHEET,
        "subjects": TERM1_SUBJECTS,
    },
}


def validate_data(manifest: list) -> None:
    keys = {m["key"] for m in manifest}
    banned_t2 = ("Artificial Intelligence", "فضل تلاوة", "Owl and the Moon")
    for term_key, tdata in TERMS_DATA.items():
        subjs = tdata["subjects"]
        assert len(subjs) == 8, f"{term_key} expected 8 subjects"
        for s in subjs:
            sid = f"{term_key}:{s['id']}"
            assert len(s["flashcards"]) >= 10, f"{sid} needs >=10 flashcards"
            assert len(s["practice"]) == 10, f"{sid} needs 10 practice questions"
            for i, fc in enumerate(s["flashcards"]):
                assert fc["audioKey"] in keys, f"{sid} fc[{i}] missing key {fc['audioKey']}"
            for i, q in enumerate(s["practice"]):
                assert q["audioKey"] in keys, f"{sid} q[{i}] missing key {q['audioKey']}"
            if term_key == "term2":
                assert (OUT_DIR / s["image"]).exists(), f"{sid} missing image {s['image']}"
                assert len(s["lessons"]) >= 3, f"{sid} needs >=3 lessons"
                for l in s["lessons"]:
                    assert (OUT_DIR / l["image"]).exists(), f"{sid} lesson {l['id']} missing image {l['image']}"
                    assert l["audioKey"] in keys, f"{sid} lesson {l['id']} missing key"
                    for f in l["facts"]:
                        assert f["audioKey"] in keys, f"{sid} fact {f['audioKey']} missing key"
                    blob = json.dumps(l, ensure_ascii=False)
                    for b in banned_t2:
                        assert b.lower() not in blob.lower(), f"Off-syllabus term '{b}' found in {sid}/{l['id']}"
                for g in s["soundboard"]["groups"]:
                    for t in g["tiles"]:
                        assert t["audioKey"] in keys, f"{sid} tile {t['audioKey']} missing key"
                assert len(s.get("memoryPairs", [])) >= 6, f"{sid} needs >=6 memoryPairs"
                assert len(s.get("builderItems", [])) >= 4, f"{sid} needs >=4 builderItems"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><text y='26' font-size='26'>%F0%9F%9A%80</text></svg>">
<title>Shuriye Junior's Learning World — Grade 2 (January 2027)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800&family=Fredoka:wght@500;600;700&family=Noto+Naskh+Arabic:wght@500;600;700&family=Nunito:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
:root {
  --bg: #FFFBF2;
  --card: #FFFFFF;
  --ink: #1E293B;
  --muted: #64748B;
  --border: #E2E8F0;
  --primary: #2563EB;
  --primary-dark: #1D4ED8;
  --amber: #F59E0B;
  --amber-dark: #D97706;
  --amber-soft: #FEF3C7;
  --emerald: #10B981;
  --emerald-dark: #059669;
  --emerald-soft: #DCFCE7;
  --rose: #EF4444;
  --rose-soft: #FEE2E2;
  --font-head: 'Fredoka', ui-rounded, 'SF Pro Rounded', 'Nunito', sans-serif;
  --font-body: 'Nunito', ui-rounded, 'Helvetica Neue', Arial, sans-serif;
  --font-ar-head: 'Cairo', 'Geeza Pro', 'SF Arabic', Arial, sans-serif;
  --font-ar-read: 'Noto Naskh Arabic', 'Cairo', 'Geeza Pro', Arial, sans-serif;
  --shadow: 0 10px 26px rgba(30, 41, 59, 0.06);
  --shadow-lg: 0 16px 36px rgba(30, 41, 59, 0.11);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  min-height: 100vh;
  background-color: var(--bg);
  background-image:
    radial-gradient(circle at 8% 12%, rgba(254, 240, 138, 0.45) 0%, transparent 32%),
    radial-gradient(circle at 92% 18%, rgba(186, 230, 253, 0.48) 0%, transparent 35%),
    radial-gradient(circle at 80% 88%, rgba(167, 243, 208, 0.35) 0%, transparent 35%);
  color: var(--ink);
  font-family: var(--font-body);
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}
button { font-family: inherit; cursor: pointer; border: none; background: none; color: inherit; }
a { color: inherit; }
img { max-width: 100%; display: block; }
h1, h2, h3, .font-head { font-family: var(--font-head); }

/* Arabic helpers */
.rtl { direction: rtl; font-family: var(--font-ar-read); }
.rtl h2, .rtl h3, .rtl .ar-head { font-family: var(--font-ar-head); }

/* Somali Hints (DEFAULT OFF via body.hide-somali) */
.so-hint {
  display: inline-block;
  direction: ltr;
  unicode-bidi: isolate;
  text-align: left;
  background: #FEF9C3;
  border: 1.5px solid #FDE047;
  color: #713F12;
  font-family: var(--font-body);
  font-size: 0.82rem;
  font-weight: 800;
  padding: 2px 9px;
  border-radius: 10px;
  margin-top: 4px;
  line-height: 1.35;
}
.junior-explains {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  margin-top: 14px;
  padding: 12px 14px;
  border-radius: 18px;
  background: linear-gradient(135deg, #ECFDF5, #DCFCE7);
  border: 2px solid #86EFAC;
  border-bottom-width: 4px;
  direction: ltr;
  unicode-bidi: isolate;
  text-align: left;
  font-family: var(--font-body);
}
.junior-explains img {
  width: 46px; height: 46px; border-radius: 50%; flex-shrink: 0;
  border: 2px solid #fff; box-shadow: 0 3px 8px rgba(16,185,129,0.22);
}
.junior-explains .je-label {
  font-family: var(--font-head);
  font-size: 0.76rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: #065F46;
  text-transform: uppercase;
  margin-bottom: 2px;
}
.junior-explains .je-text {
  font-size: 0.94rem;
  font-weight: 700;
  color: #14532D;
  line-height: 1.42;
}
body.hide-somali .so-hint,
body.hide-somali .junior-explains,
body.hide-somali .so-only { display: none !important; }

/* Tactile speaking animation (Emerald Green like Aisha's app!) */
.is-speaking {
  background: linear-gradient(135deg, #10B981, #059669) !important;
  border-color: #047857 !important;
  color: #FFFFFF !important;
  box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.25), 0 8px 18px rgba(5, 150, 105, 0.28) !important;
  transform: scale(1.02);
}
.is-speaking * { color: #FFFFFF !important; }
@keyframes gentlePulse { 0%,100% { transform: scale(1); } 50% { transform: scale(1.05); } }
.mascot-speaking { animation: gentlePulse 0.7s ease-in-out infinite; box-shadow: 0 0 0 6px rgba(16, 185, 129, 0.35) !important; }

/* Top Sticky Bar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 50;
  background: rgba(255, 251, 242, 0.94);
  backdrop-filter: blur(12px);
  border-bottom: 2px solid #FDE68A;
  padding: 10px 16px;
}
.topbar-in {
  max-width: 1180px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.brand-row { display: flex; align-items: center; gap: 10px; min-width: 0; }
.brand-btn { display: flex; align-items: center; gap: 10px; text-align: left; }
.brand-avatar {
  width: 44px; height: 44px; border-radius: 50%;
  border: 2.5px solid #F59E0B;
  box-shadow: 0 3px 10px rgba(245, 158, 11, 0.25);
  transition: transform 0.15s;
}
.brand-btn:hover .brand-avatar { transform: scale(1.07); }
.brand-title { font-family: var(--font-head); font-size: 1.06rem; font-weight: 700; color: #0F172A; line-height: 1.15; }
.brand-sub { font-size: 0.76rem; color: #64748B; font-weight: 800; }

.top-actions { display: flex; align-items: center; flex-wrap: wrap; gap: 7px; }
.nav-pill {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 7px 12px; border-radius: 999px;
  font-size: 0.84rem; font-weight: 800;
  background: #FFFFFF; border: 2px solid var(--border); border-bottom-width: 3px;
  color: #334155; transition: transform 0.12s, background 0.15s;
}
.nav-pill:hover { transform: translateY(-1px); background: #F8FAFC; }
.nav-pill:active { transform: translateY(1px); }
.nav-pill.date-btn { background: #DBEAFE; border-color: #60A5FA; color: #1E40AF; }
.nav-pill.hints-on { background: #DCFCE7; border-color: #22C55E; color: #166534; }
.nav-pill.muted { background: #FEE2E2; border-color: #F87171; color: #991B1B; }
.star-pill {
  display: inline-flex; align-items: center; gap: 5px;
  padding: 7px 13px; border-radius: 999px;
  background: #FEF3C7; border: 2px solid #F59E0B; border-bottom-width: 3px;
  color: #92400E; font-weight: 900; font-size: 0.88rem;
}

/* Container */
.wrap { max-width: 1180px; margin: 0 auto; padding: 18px 16px 64px; }

/* HERO SECTION */
.hero {
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr);
  gap: 18px;
  background: linear-gradient(135deg, #FFFFFF 0%, #FFFBEB 60%, #E0F2FE 100%);
  border: 2.5px solid #FDE68A;
  border-bottom-width: 6px;
  border-radius: 28px;
  padding: 22px;
  box-shadow: var(--shadow-lg);
  overflow: hidden;
  align-items: center;
}
@media (max-width: 900px) { .hero { grid-template-columns: minmax(0, 1fr); padding: 18px; } }
.hero-left { display: flex; gap: 16px; align-items: flex-start; min-width: 0; }
@media (max-width: 560px) { .hero-left { flex-direction: column; align-items: center; text-align: center; } }
.mascot-btn {
  flex-shrink: 0; position: relative; border-radius: 50%;
  transition: transform 0.18s;
}
.mascot-btn:hover { transform: scale(1.06) rotate(-2deg); }
.mascot-btn img { width: 112px; height: 112px; border-radius: 50%; box-shadow: 0 10px 24px rgba(30, 58, 138, 0.15); }
.mascot-tap {
  position: absolute; bottom: -6px; left: 50%; transform: translateX(-50%);
  background: #2563EB; color: #fff; font-size: 0.68rem; font-weight: 900;
  padding: 2px 9px; border-radius: 999px; white-space: nowrap;
  border: 2px solid #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.15);
}
.hero-copy { min-width: 0; flex: 1; }
.hero-badge {
  display: inline-flex; align-items: center; gap: 6px;
  background: #EFF6FF; color: #1D4ED8; border: 1.5px solid #BFDBFE;
  padding: 4px 12px; border-radius: 999px; font-size: 0.78rem; font-weight: 800;
}
.hero h1 { margin: 10px 0 8px; font-size: clamp(1.55rem, 3vw, 2.25rem); line-height: 1.15; color: #0F172A; }
.hero-quote {
  margin: 0 0 14px;
  padding: 10px 14px;
  background: rgba(255,255,255,0.85);
  border-left: 4px solid #F59E0B;
  border-radius: 12px;
  font-size: 0.96rem;
  font-weight: 700;
  color: #334155;
}
.hero-ctas { display: flex; flex-wrap: wrap; gap: 10px; }
@media (max-width: 560px) { .hero-ctas { justify-content: center; } }

.cta-amber {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 11px 18px; border-radius: 16px;
  background: linear-gradient(180deg, #FBBF24, #F59E0B);
  border: 2px solid #D97706; border-bottom-width: 4px;
  color: #451A03; font-weight: 900; font-size: 0.95rem;
  transition: transform 0.12s;
}
.cta-amber:hover { transform: translateY(-2px); }
.cta-blue {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 11px 18px; border-radius: 16px;
  background: #2563EB; border: 2px solid #1E40AF; border-bottom-width: 4px;
  color: #FFFFFF; font-weight: 900; font-size: 0.95rem;
  transition: transform 0.12s;
}
.cta-blue:hover { transform: translateY(-2px); }

/* Right side hero card */
.hero-right { display: flex; flex-direction: column; gap: 12px; min-width: 0; }
.hero-art-box {
  border-radius: 20px; overflow: hidden; border: 2px solid #BAE6FD;
  box-shadow: 0 8px 18px rgba(30, 58, 138, 0.1);
}
.hero-art-box img { width: 100%; height: 132px; object-fit: cover; }
.prog-card {
  background: #FFFFFF; border: 2px solid #E2E8F0; border-bottom-width: 4px;
  border-radius: 20px; padding: 14px 16px;
}
.prog-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.prog-label { font-family: var(--font-head); font-size: 0.78rem; letter-spacing: 0.06em; color: #64748B; text-transform: uppercase; font-weight: 700; }
.prog-pct { font-family: var(--font-head); font-size: 1.45rem; font-weight: 700; color: #D97706; }
.prog-track { height: 13px; background: #F1F5F9; border-radius: 999px; overflow: hidden; margin-bottom: 9px; border: 1px solid #E2E8F0; }
.prog-fill { height: 100%; background: linear-gradient(90deg, #F59E0B, #10B981); border-radius: 999px; transition: width 0.35s ease; }
.prog-stats { display: flex; flex-wrap: wrap; gap: 8px; font-size: 0.8rem; font-weight: 800; color: #475569; }
.prog-stats span { background: #F8FAFC; padding: 3px 9px; border-radius: 999px; border: 1px solid #E2E8F0; }

/* STICKER SHELF */
.shelf {
  margin-top: 20px;
  background: #FFFFFF;
  border: 2px solid #FDE68A;
  border-bottom-width: 5px;
  border-radius: 24px;
  padding: 16px 18px;
  box-shadow: var(--shadow);
}
.shelf-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 12px; }
.shelf-head h2 { margin: 0; font-size: 1.16rem; color: #0F172A; }
.shelf-head p { margin: 0; font-size: 0.86rem; color: #64748B; font-weight: 700; }
.sticker-row {
  display: grid;
  grid-template-columns: repeat(8, minmax(0, 1fr));
  gap: 10px;
}
@media (max-width: 900px) { .sticker-row { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.stk {
  min-width: 0;
  display: flex; flex-direction: column; align-items: center; gap: 5px;
  padding: 10px 6px; border-radius: 18px;
  background: #F8FAFC; border: 2px dashed #CBD5E1;
  transition: transform 0.15s, border-color 0.2s, background 0.2s;
}
.stk:hover { transform: translateY(-2px); border-color: #F59E0B; }
.stk-icon {
  width: 46px; height: 46px; border-radius: 50%; display: grid; place-items: center;
  font-size: 1.55rem; background: #E2E8F0; filter: grayscale(1) opacity(0.55);
  transition: transform 0.25s, filter 0.25s;
}
.stk.earned { background: #FFFBEB; border: 2px solid #F59E0B; box-shadow: 0 6px 14px rgba(245,158,11,0.22); }
.stk.earned .stk-icon { background: linear-gradient(135deg, #FEF08A, #F59E0B); filter: none; transform: scale(1.06); }
.stk-lbl { font-size: 0.72rem; font-weight: 800; color: #475569; text-align: center; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%; }

/* Section Header */
.section-head {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 10px; margin: 26px 0 14px;
}
.section-head h2 { margin: 0; font-size: 1.35rem; color: #0F172A; }
.term-switch { display: inline-flex; gap: 5px; background: #fff; padding: 4px; border-radius: 999px; border: 2px solid var(--border); }
.term-btn { padding: 6px 13px; border-radius: 999px; font-weight: 800; font-size: 0.82rem; color: #475569; }
.term-btn.active { background: #0F172A; color: #fff; }

/* Subject Adventure Cards (3-column Aisha-inspired grid) */
.subj-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
}
@media (max-width: 980px) { .subj-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 620px) { .subj-grid { grid-template-columns: minmax(0, 1fr); } }
.scard {
  min-width: 0; overflow: hidden;
  display: flex; flex-direction: column;
  background: #FFFFFF;
  border: 2.5px solid var(--bd, var(--border));
  border-bottom-width: 6px;
  border-radius: 24px;
  box-shadow: var(--shadow);
  transition: transform 0.18s, box-shadow 0.18s;
}
.scard:hover { transform: translateY(-4px); box-shadow: var(--shadow-lg); }
.scard-banner {
  position: relative; height: 146px; overflow: hidden; background: var(--soft, #EFF6FF);
}
.scard-banner img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.35s; }
.scard:hover .scard-banner img { transform: scale(1.04); }
.scard-grad {
  position: absolute; inset: 0;
  background: linear-gradient(180deg, rgba(15,23,42,0.10) 0%, rgba(15,23,42,0.45) 55%, rgba(15,23,42,0.84) 100%);
}
.scard-date {
  position: absolute; top: 10px; left: 10px;
  background: rgba(255,255,255,0.95); color: #0F172A;
  padding: 3px 10px; border-radius: 999px; font-size: 0.74rem; font-weight: 900;
  box-shadow: 0 3px 8px rgba(0,0,0,0.12);
}
.scard-emoji {
  position: absolute; top: 10px; right: 10px;
  width: 38px; height: 38px; border-radius: 50%;
  background: rgba(255,255,255,0.92); display: grid; place-items: center; font-size: 1.25rem;
}
.scard-banner-txt { position: absolute; left: 14px; right: 14px; bottom: 10px; color: #FFFFFF; }
.scard-title { font-family: var(--font-head); font-size: 1.18rem; font-weight: 700; line-height: 1.15; text-shadow: 0 2px 6px rgba(0,0,0,0.35); }
.scard-sub { font-size: 0.82rem; font-weight: 700; opacity: 0.95; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.scard-body { padding: 14px; display: flex; flex-direction: column; gap: 10px; flex: 1; }
.scard-meta { display: flex; justify-content: space-between; align-items: center; gap: 6px; flex-wrap: wrap; }
.scard-pill { font-size: 0.74rem; font-weight: 900; padding: 3px 9px; border-radius: 999px; background: var(--soft, #EFF6FF); color: var(--c, #2563EB); }
.scard-prog { font-size: 0.76rem; font-weight: 800; color: #475569; }
.scard-list { margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 5px; font-size: 0.84rem; color: #334155; font-weight: 700; }
.scard-list li { display: flex; align-items: flex-start; gap: 6px; }
.scard-actions { margin-top: auto; display: flex; flex-direction: column; gap: 8px; }
.btn-learn-full {
  width: 100%; padding: 11px; border-radius: 14px;
  background: var(--c, #2563EB); border-bottom: 4px solid rgba(15,23,42,0.22);
  color: #FFFFFF; font-weight: 900; font-size: 0.95rem;
  transition: filter 0.15s, transform 0.12s;
}
.btn-learn-full:hover { filter: brightness(1.06); transform: translateY(-1px); }
.scard-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
.btn-mini {
  padding: 8px; border-radius: 12px; font-weight: 800; font-size: 0.83rem;
  background: #F8FAFC; border: 2px solid var(--border); border-bottom-width: 3px; color: #1E293B;
}
.btn-mini:hover { background: #F1F5F9; }
.btn-pdf-foot {
  width: 100%; padding: 7px; border-radius: 11px;
  font-size: 0.78rem; font-weight: 800; color: #475569;
  background: #FFFBEB; border: 1.5px solid #FDE68A;
}
.btn-pdf-foot:hover { background: #FEF3C7; }

/* SUBJECT VIEW HEADER & 4 UNIFORM TABS */
.subj-hero {
  background: #FFFFFF;
  border: 2.5px solid var(--bd, var(--border));
  border-bottom-width: 5px;
  border-radius: 26px;
  padding: 18px 20px;
  box-shadow: var(--shadow);
  margin-bottom: 16px;
}
.subj-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 10px; }
.back-btn {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 7px 14px; border-radius: 999px;
  background: #F1F5F9; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.85rem; color: #1E293B;
}
.back-btn:hover { background: #E2E8F0; }
.subj-head-row { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.subj-icon-big {
  width: 58px; height: 58px; border-radius: 18px; background: var(--soft, #EFF6FF);
  border: 2px solid var(--bd, #BFDBFE); display: grid; place-items: center; font-size: 2rem; flex-shrink: 0;
}
.subj-head-row h1 { margin: 0; font-size: clamp(1.35rem, 2.5vw, 1.9rem); color: #0F172A; line-height: 1.15; }
.subj-native { font-size: 0.96rem; color: #475569; font-weight: 800; }
.syll-pills { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
.syll-pill { font-size: 0.78rem; font-weight: 800; padding: 4px 11px; border-radius: 999px; background: var(--soft, #EFF6FF); color: var(--c, #1D4ED8); border: 1.5px solid var(--bd, #BFDBFE); }

.tabs-4 {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
  margin-bottom: 18px;
}
@media (max-width: 720px) { .tabs-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.tab-btn {
  display: flex; align-items: center; justify-content: center; gap: 7px;
  padding: 12px 10px; border-radius: 18px;
  background: #FFFFFF; border: 2px solid var(--border); border-bottom-width: 4px;
  font-weight: 900; font-size: 0.92rem; color: #334155;
  transition: transform 0.12s, background 0.15s;
}
.tab-btn:hover { transform: translateY(-1px); }
.tab-btn.active {
  background: var(--c, #2563EB); border-color: rgba(15,23,42,0.22); color: #FFFFFF;
}
.tab-cnt { font-size: 0.72rem; padding: 2px 7px; border-radius: 999px; background: rgba(15,23,42,0.08); }
.tab-btn.active .tab-cnt { background: rgba(255,255,255,0.25); color: #fff; }

/* LAYER 1: STEP-BY-STEP MINI LESSONS (Storybook Mode) */
.layer-head {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 10px; margin-bottom: 14px;
}
.layer-head h2 { margin: 0; font-size: 1.25rem; color: #0F172A; }
.toggle-view-btn {
  padding: 8px 14px; border-radius: 12px;
  background: #FFFFFF; border: 2px solid var(--border); border-bottom-width: 3px;
  font-weight: 800; font-size: 0.84rem; color: #1E293B;
}
.toggle-view-btn:hover { background: #F8FAFC; }

.lesson-card {
  background: #FFFFFF;
  border: 2.5px solid var(--bd, var(--border));
  border-bottom-width: 6px;
  border-radius: 26px;
  overflow: hidden;
  box-shadow: var(--shadow-lg);
  margin-bottom: 18px;
}
.lesson-art {
  position: relative; width: 100%; height: 248px; overflow: hidden; background: var(--soft, #F8FAFC);
  display: flex; align-items: center; justify-content: center;
}
@media (max-width: 600px) { .lesson-art { height: 190px; } }
.lesson-art img { width: 100%; height: 100%; object-fit: contain; }
.lesson-ch-pill {
  position: absolute; top: 14px; left: 14px;
  background: rgba(255,255,255,0.96); color: #0F172A;
  padding: 5px 13px; border-radius: 999px; font-size: 0.8rem; font-weight: 900;
  border: 2px solid var(--bd, #CBD5E1); box-shadow: 0 4px 10px rgba(0,0,0,0.1);
}
.lesson-learned-badge {
  position: absolute; top: 14px; right: 14px;
  background: #10B981; color: #fff; padding: 5px 12px; border-radius: 999px;
  font-size: 0.78rem; font-weight: 900; box-shadow: 0 4px 10px rgba(16,185,129,0.3);
}
.lesson-body { padding: 20px 22px; }
@media (max-width: 600px) { .lesson-body { padding: 16px; } }
.lesson-title-row {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 10px;
}
.lesson-title { margin: 0; font-size: clamp(1.22rem, 2.3vw, 1.55rem); color: #0F172A; display: flex; align-items: center; gap: 10px; }
.listen-btn {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 10px 18px; border-radius: 999px;
  background: linear-gradient(180deg, #FBBF24, #F59E0B);
  border: 2px solid #D97706; border-bottom-width: 4px;
  color: #451A03; font-weight: 900; font-size: 0.92rem;
  transition: transform 0.12s, background 0.15s;
}
.listen-btn:hover { transform: translateY(-1px); }
.lesson-summary { font-size: 1.05rem; color: #334155; font-weight: 600; margin: 8px 0 6px; line-height: 1.65; }
.lesson-card.rtl-card .lesson-summary { font-size: 1.24rem; line-height: 1.9; font-family: var(--font-ar-read); }

/* Clickable Key-Fact Pills */
.facts-label { font-size: 0.78rem; font-weight: 900; color: #64748B; text-transform: uppercase; letter-spacing: 0.05em; margin: 16px 0 8px; }
.facts-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}
@media (max-width: 680px) { .facts-grid { grid-template-columns: minmax(0, 1fr); } }
.fact-pill {
  min-width: 0;
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 11px 14px; border-radius: 16px;
  background: #FFFBEB; border: 2px solid #FDE68A; border-bottom-width: 4px;
  text-align: left; transition: transform 0.12s, border-color 0.15s, background 0.15s;
}
.fact-pill:hover { transform: translateY(-2px); border-color: #F59E0B; background: #FEF3C7; }
.fact-pill.rtl-fact { direction: rtl; text-align: right; }
.fact-k { font-size: 0.76rem; font-weight: 900; color: #92400E; text-transform: uppercase; }
.fact-v { font-size: 0.98rem; font-weight: 900; color: #0F172A; }
.fact-pill.rtl-fact .fact-v { font-family: var(--font-ar-head); font-size: 1.12rem; }
.fact-spk { font-size: 1.1rem; flex-shrink: 0; }

/* Lesson Footer Reward + Prev/Next */
.lesson-foot {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
  margin-top: 18px; padding-top: 16px; border-top: 2px dashed #E2E8F0;
}
.know-btn {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 11px 20px; border-radius: 16px;
  background: linear-gradient(180deg, #22C55E, #16A34A);
  border: 2px solid #15803D; border-bottom-width: 4px;
  color: #FFFFFF; font-weight: 900; font-size: 0.95rem;
}
.know-btn:hover { filter: brightness(1.05); transform: translateY(-1px); }
.know-btn.done { background: #DCFCE7; border-color: #16A34A; color: #166534; }

.story-nav {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px;
  margin: -4px 0 22px;
}
.snav-btn {
  padding: 10px 18px; border-radius: 14px;
  background: #FFFFFF; border: 2px solid #CBD5E1; border-bottom-width: 4px;
  font-weight: 900; font-size: 0.9rem; color: #1E293B;
}
.snav-btn:disabled { opacity: 0.42; cursor: not-allowed; }
.snav-dots { display: flex; align-items: center; gap: 8px; }
.sdot {
  height: 12px; width: 12px; border-radius: 999px; background: #CBD5E1; transition: width 0.2s, background 0.2s;
}
.sdot.active { width: 30px; background: var(--c, #2563EB); }
.sdot.done { background: #10B981; }

/* LAYER 2: TAP-TO-HEAR SOUNDBOARDS */
.sb-box {
  background: #FFFFFF;
  border: 2.5px solid var(--bd, var(--border));
  border-bottom-width: 6px;
  border-radius: 26px;
  padding: 20px;
  box-shadow: var(--shadow);
  margin-bottom: 20px;
}
.sb-box h2 { margin: 0 0 4px; font-size: 1.28rem; color: #0F172A; }
.sb-sub { margin: 0 0 12px; font-size: 0.94rem; color: #64748B; font-weight: 700; }
.sb-grp-title { font-family: var(--font-head); font-size: 1.04rem; font-weight: 700; color: #1E293B; margin: 16px 0 10px; }
.sb-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(168px, 1fr));
  gap: 11px;
}
.sb-tile {
  position: relative; min-width: 0;
  display: flex; flex-direction: column; align-items: center; text-align: center; gap: 4px;
  padding: 14px 10px; border-radius: 18px;
  background: #F8FAFC; border: 2px solid #E2E8F0; border-bottom-width: 4px;
  transition: transform 0.14s, border-color 0.15s, background 0.15s;
}
.sb-tile:hover { transform: translateY(-3px); border-color: var(--c, #2563EB); background: #FFFFFF; box-shadow: var(--shadow); }
.sb-tile.has-swatch { border-width: 3px; }
.sb-swatch { width: 42px; height: 42px; border-radius: 50%; border: 3px solid #FFFFFF; box-shadow: 0 3px 10px rgba(0,0,0,0.18); margin-bottom: 2px; }
.sb-badge {
  position: absolute; top: 7px; right: 7px;
  font-size: 0.68rem; font-weight: 900; padding: 2px 7px; border-radius: 999px;
  background: #FEF3C7; color: #92400E; border: 1px solid #FDE047;
}
.sb-emoji { font-size: 1.65rem; }
.sb-main { font-weight: 900; font-size: 1.02rem; color: #0F172A; line-height: 1.25; }
.sb-tile.rtl-tile .sb-main { font-family: var(--font-ar-head); font-size: 1.18rem; direction: rtl; }
.sb-tile-sub { font-size: 0.78rem; font-weight: 700; color: #64748B; }
.sb-tap { font-size: 0.72rem; font-weight: 800; color: #2563EB; margin-top: 2px; }

/* MINI-LABS */
.lab-card {
  background: linear-gradient(135deg, #F0F9FF, #FFFBEB);
  border: 2.5px solid #93C5FD; border-bottom-width: 6px;
  border-radius: 24px; padding: 18px 20px; margin-bottom: 18px;
}
.lab-card h3 { margin: 0 0 6px; font-size: 1.15rem; color: #1E3A8A; }
.lab-sub { margin: 0 0 12px; font-size: 0.92rem; color: #334155; font-weight: 700; }
.lab-btn-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 10px; }
.lab-chip {
  padding: 8px 14px; border-radius: 12px;
  background: #FFFFFF; border: 2px solid #93C5FD; border-bottom-width: 3px;
  font-weight: 800; font-size: 0.88rem; color: #1E3A8A;
}
.lab-chip.selected { background: #2563EB; border-color: #1D4ED8; color: #fff; }
.lab-chip.good { background: #DCFCE7; border-color: #16A34A; color: #166534; }
.lab-chip.bad { background: #FEE2E2; border-color: #DC2626; color: #991B1B; }
.lab-feedback { margin-top: 10px; padding: 10px 14px; border-radius: 14px; background: #FFFFFF; border: 2px solid #BFDBFE; font-weight: 800; font-size: 0.92rem; color: #0F172A; }
.sort-tray { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.sort-item { padding: 8px 12px; border-radius: 14px; background: #fff; border: 2px solid #CBD5E1; font-weight: 800; font-size: 0.88rem; transition: opacity 0.2s, transform 0.2s; }
.sort-item.highlight { border-color: #10B981; background: #DCFCE7; transform: scale(1.05); }
.sort-item.dim { opacity: 0.28; }
.numline-box { background: #fff; border: 2px solid #93C5FD; border-radius: 18px; padding: 12px; overflow-x: auto; }
.balloon-stage { display: flex; justify-content: center; gap: 28px; align-items: flex-end; min-height: 110px; background: #fff; border: 2px solid #93C5FD; border-radius: 18px; padding: 14px; }
.beam-wrap { text-align: center; }
.beam-bar { width: 220px; height: 10px; background: #475569; border-radius: 999px; margin: 12px auto 0; transition: transform 0.35s ease; }

/* Term 1 Legacy Notes styling */
.notes-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 14px; }
.note-card { background: #fff; border: 2px solid var(--border); border-bottom-width: 4px; border-radius: 20px; padding: 16px; }
.note-card h3 { margin: 0 0 10px; font-size: 1.06rem; display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; }
.note-card ul { margin: 0; padding-inline-start: 20px; display: flex; flex-direction: column; gap: 7px; font-size: 0.94rem; }
.play-btn { background: #FEF3C7; border: 1.5px solid #F59E0B; color: #92400E; padding: 5px 11px; border-radius: 999px; font-weight: 800; font-size: 0.8rem; }

/* SUB-TABS (Games & Mock Test) */
.sub-tabs { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
.sub-tab {
  padding: 9px 16px; border-radius: 999px;
  background: #FFFFFF; border: 2px solid var(--border); border-bottom-width: 3px;
  font-weight: 800; font-size: 0.88rem; color: #334155;
}
.sub-tab.active { background: #0F172A; border-color: #0F172A; color: #FFFFFF; }

/* FLASHCARDS */
.fc-wrap { max-width: 680px; margin: 0 auto; text-align: center; }
.fc-card {
  min-height: 250px; background: #FFFFFF;
  border: 3px solid var(--bd, #93C5FD); border-bottom-width: 7px;
  border-radius: 28px; padding: 28px 24px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px;
  box-shadow: var(--shadow-lg); cursor: pointer;
}
.fc-card.flipped { background: linear-gradient(135deg, #ECFDF5, #FFFFFF); border-color: #10B981; }
.fc-tag { font-size: 0.78rem; font-weight: 900; padding: 4px 12px; border-radius: 999px; background: var(--soft, #EFF6FF); color: var(--c, #2563EB); }
.fc-text { font-family: var(--font-head); font-size: clamp(1.25rem, 2.8vw, 1.85rem); font-weight: 700; color: #0F172A; }
.fc-card.rtl .fc-text { font-family: var(--font-ar-head); }
.fc-controls { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 14px; }

/* MEMORY MATCH & BUILDER */
.mem-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }
@media (max-width: 680px) { .mem-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 440px) { .mem-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.mem-tile {
  min-height: 92px; padding: 10px; border-radius: 18px;
  background: linear-gradient(135deg, #3B82F6, #2563EB); border: 2px solid #1D4ED8; border-bottom-width: 4px;
  color: #FFFFFF; font-weight: 900; font-size: 1rem; display: grid; place-items: center; text-align: center;
  transition: transform 0.14s, background 0.15s;
}
.mem-tile.open { background: #FFFFFF; color: #0F172A; border-color: #F59E0B; }
.mem-tile.matched { background: #DCFCE7; color: #166534; border-color: #16A34A; cursor: default; }

.bld-tray {
  min-height: 58px; display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
  padding: 12px; border-radius: 18px; background: #FFFBEB; border: 2px dashed #F59E0B; margin: 12px 0;
}
.bld-chip {
  padding: 9px 15px; border-radius: 14px;
  background: #FFFFFF; border: 2px solid #93C5FD; border-bottom-width: 4px;
  font-weight: 900; font-size: 1rem; color: #0F172A;
}
.bld-chip.in-tray { background: #DBEAFE; border-color: #2563EB; }

/* MOCK TEST */
.test-bar {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  background: #FFFFFF; border: 2px solid var(--border); border-radius: 18px; padding: 12px 16px; margin-bottom: 14px;
}
.q-nums { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 14px; }
.q-num {
  width: 38px; height: 38px; border-radius: 12px; font-weight: 900; font-size: 0.88rem;
  background: #FFFFFF; border: 2px solid var(--border); color: #475569;
}
.q-num.cur { background: #2563EB; border-color: #1D4ED8; color: #fff; }
.q-num.ans { background: #DBEAFE; border-color: #60A5FA; color: #1E40AF; }
.q-num.right { background: #DCFCE7; border-color: #16A34A; color: #166534; }
.q-num.wrong { background: #FEE2E2; border-color: #DC2626; color: #991B1B; }

.q-card {
  background: #FFFFFF; border: 2.5px solid var(--bd, var(--border)); border-bottom-width: 6px;
  border-radius: 24px; padding: 22px; box-shadow: var(--shadow);
}
.q-text { font-family: var(--font-head); font-size: 1.25rem; font-weight: 700; color: #0F172A; margin: 10px 0 14px; }
.q-card.rtl .q-text { font-family: var(--font-ar-head); font-size: 1.38rem; }
.opt-list { display: flex; flex-direction: column; gap: 10px; }
.opt-btn {
  display: flex; align-items: center; gap: 12px;
  width: 100%; text-align: left; padding: 13px 16px; border-radius: 16px;
  background: #F8FAFC; border: 2px solid #E2E8F0; border-bottom-width: 4px;
  font-weight: 800; font-size: 1rem; color: #0F172A;
}
.q-card.rtl .opt-btn { text-align: right; }
.opt-btn:hover:not(:disabled) { background: #EFF6FF; border-color: #60A5FA; }
.opt-btn.picked { background: #DBEAFE; border-color: #2563EB; }
.opt-btn.correct { background: #DCFCE7; border-color: #16A34A; color: #166534; }
.opt-btn.incorrect { background: #FEE2E2; border-color: #DC2626; color: #991B1B; }
.opt-ltr { width: 30px; height: 30px; border-radius: 10px; background: #E2E8F0; display: grid; place-items: center; font-weight: 900; font-size: 0.85rem; flex-shrink: 0; }

/* WORKSHEETS & PDFs */
.pdf-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 14px; margin-bottom: 22px; }
.pdf-card {
  background: #FFFFFF; border: 2px solid var(--border); border-bottom-width: 5px;
  border-radius: 20px; padding: 16px; display: flex; flex-direction: column; gap: 8px;
}
.pdf-card h3 { margin: 0; font-size: 1.02rem; }
.pdf-card p { margin: 0; font-size: 0.84rem; color: #64748B; font-weight: 700; }
.pdf-card a {
  margin-top: auto; display: inline-flex; justify-content: center; align-items: center; gap: 6px;
  padding: 9px 14px; border-radius: 12px; background: #2563EB; color: #fff; font-weight: 800; font-size: 0.86rem; text-decoration: none;
}
.ws-card { background: #FFFFFF; border: 2px solid var(--border); border-bottom-width: 5px; border-radius: 22px; padding: 18px; margin-bottom: 16px; }
.ws-item { padding: 12px 0; border-bottom: 1.5px dashed #E2E8F0; }
.ws-item:last-child { border-bottom: none; }
.ws-input, .we-textarea {
  width: 100%; max-width: 460px; padding: 10px 12px; border-radius: 12px;
  border: 2px solid #CBD5E1; font-family: inherit; font-size: 0.96rem; font-weight: 700; margin-top: 6px;
}
.we-textarea { max-width: 100%; min-height: 76px; resize: vertical; }
.model-box { margin-top: 8px; padding: 10px 12px; border-radius: 12px; background: #DCFCE7; border: 1.5px solid #86EFAC; color: #14532D; font-weight: 700; font-size: 0.9rem; }

/* DATE SHEET MODAL */
.modal-bg {
  position: fixed; inset: 0; z-index: 100;
  background: rgba(15, 23, 42, 0.55); backdrop-filter: blur(4px);
  display: flex; align-items: center; justify-content: center; padding: 16px;
}
.modal-box {
  background: #FFFBF2; border: 3px solid #FDE68A; border-radius: 26px;
  width: 100%; max-width: 820px; max-height: 90vh; overflow-y: auto;
  padding: 22px; box-shadow: 0 24px 60px rgba(0,0,0,0.28);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 14px; }
.modal-head h2 { margin: 0; font-size: 1.35rem; color: #0F172A; }
.close-x { width: 38px; height: 38px; border-radius: 50%; background: #FEE2E2; color: #991B1B; font-size: 1.2rem; font-weight: 900; }
.ds-table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 16px; overflow: hidden; margin-bottom: 16px; }
.ds-table th, .ds-table td { padding: 10px 12px; border-bottom: 1px solid #E2E8F0; text-align: left; font-size: 0.9rem; }
.ds-table th { background: #EFF6FF; color: #1E3A8A; font-family: var(--font-head); }
.ds-jump { padding: 4px 10px; border-radius: 999px; background: #DBEAFE; color: #1E40AF; font-weight: 800; font-size: 0.8rem; }
.ds-jump:hover { background: #BFDBFE; }

/* Confetti banner */
.win-banner {
  background: linear-gradient(135deg, #FEF08A, #FDE047);
  border: 2.5px solid #D97706; border-bottom-width: 5px;
  border-radius: 22px; padding: 16px 20px; margin-bottom: 16px; text-align: center;
  font-family: var(--font-head); font-size: 1.15rem; color: #78350F;
}
.foot-note { text-align: center; color: #64748B; font-size: 0.82rem; font-weight: 700; margin-top: 32px; }
</style>
</head>
<body class="hide-somali">
<div id="app"></div>
<script>
const TERMS = __TERMS_JSON__;
const STORAGE_KEY = "shuriye_jr_g2_v4";

// Persistent state (Somali Hints DEFAULT OFF, matching Aisha's app!)
let state = {
  term: "term2",
  view: "home", // home | subject
  subjectId: null,
  tab: "learn", // learn | games | test | pdfs
  gameSub: "flash", // flash | memory | builder
  testSub: "mcq", // mcq | written
  hintsOn: false,
  muted: false,
  stars: 0,
  learnedLessons: {}, // { lessonId: true }
  gamesDone: {},      // { "subjectId:game": true }
  stickers: {},       // { subjectId: true } (unlocked at >=70% mock test)
  flashKnown: {},     // { "term:sid:i": true }
  bestScores: {},     // { "term:sid": pct }
  writtenDrafts: {},  // { "term:sid:sec:i": text }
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

// Ephemeral UI state
let showDateModal = false;
let lessonIdx = 0;
let seeAllLessons = false;
let fcIdx = 0, fcFlipped = false;
let memCards = [], memOpen = [], memLock = false, memMatches = 0, memKey = "";
let bldIdx = 0, bldPicked = [], bldMsg = "";
// Interactive mini-lab states
let mathJumps = 4, mathStep = 3, mathSortMode = "all";
let arMatchPick = 0, arMatchMsg = "";
let sstSortMsg = "", sstIdx = 0;
let sciPopped = false;
let csFindTarget = 0, csFindMsg = "";
// Mock Test state
let testMode = "practice"; // practice | timed
let testShuffle = true;
let testOrder = [];
let testIdx = 0;
let testAnswers = {};
let testSubmitted = false;
let testTimerSec = 900;
let testTimerId = null;
let testKey = "";
// Worksheet state
let wsDrafts = {};
let wsResults = {};
let showModel = {};

// ---------------------------------------------------------------------------
// AUDIO ENGINE — Pre-generated Young Boy Neural MP3s + Emerald Highlight
// ---------------------------------------------------------------------------
let currentAudio = null;
let currentSpeakingEl = null;

function clearSpeakingUI() {
  if (currentSpeakingEl) {
    currentSpeakingEl.classList.remove("is-speaking", "mascot-speaking");
    currentSpeakingEl = null;
  }
}

function stopAudio() {
  if (currentAudio) {
    try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (_) {}
    currentAudio = null;
  }
  clearSpeakingUI();
}

function speakKey(key, btnEl = null) {
  if (state.muted || !key) return;
  stopAudio();
  const audio = new Audio(`audio/${key}.mp3`);
  currentAudio = audio;
  if (btnEl) {
    currentSpeakingEl = btnEl;
    btnEl.classList.add(btnEl.classList.contains("mascot-btn") ? "mascot-speaking" : "is-speaking");
  }
  const done = () => { if (currentAudio === audio) { currentAudio = null; clearSpeakingUI(); } };
  audio.addEventListener("ended", done);
  audio.addEventListener("error", done);
  audio.play().catch(done);
}

function playCheer() {
  if (state.muted) return;
  const n = 1 + Math.floor(Math.random() * 4);
  speakKey(`sj_cheer_${n}`);
}
function playTryAgain() {
  if (state.muted) return;
  speakKey("sj_try_1");
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, m => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function currentTerm() { return TERMS[state.term] || TERMS.term2; }
function getSubject(id) { return currentTerm().subjects.find(s => s.id === id) || currentTerm().subjects[0]; }

function calcOverall() {
  const t2 = TERMS.term2.subjects;
  const totalLessons = t2.reduce((a, s) => a + (s.lessons ? s.lessons.length : 0), 0);
  const doneLessons = t2.reduce((a, s) => a + (s.lessons || []).filter(l => state.learnedLessons[l.id]).length, 0);
  const totalGames = t2.length * 3;
  const doneGames = Object.keys(state.gamesDone).filter(k => state.gamesDone[k]).length;
  const doneStickers = t2.filter(s => state.stickers[s.id]).length;
  const pct = Math.min(100, Math.round(((doneLessons + doneGames + doneStickers * 2) / (totalLessons + totalGames + t2.length * 2)) * 100));
  return { totalLessons, doneLessons, totalGames, doneGames, doneStickers, pct };
}

function addStars(n) {
  state.stars = (state.stars || 0) + n;
  saveState();
}

// Navigation helpers
function goHome() {
  stopAudio();
  stopTestTimer();
  state.view = "home";
  saveState();
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function openSubject(id, tab = "learn") {
  stopAudio();
  stopTestTimer();
  state.view = "subject";
  state.subjectId = id;
  state.tab = tab;
  lessonIdx = 0;
  seeAllLessons = false;
  fcIdx = 0; fcFlipped = false;
  bldIdx = 0; bldPicked = []; bldMsg = "";
  initMemoryIfNeeded(true);
  initTestIfNeeded(true);
  saveState();
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function setTab(t) {
  stopAudio();
  if (t !== "test") stopTestTimer();
  state.tab = t;
  if (t === "games") initMemoryIfNeeded(false);
  if (t === "test") initTestIfNeeded(false);
  saveState();
  render();
}

function switchTerm(t) {
  stopAudio();
  stopTestTimer();
  state.term = t;
  state.view = "home";
  saveState();
  render();
}

function toggleHints() {
  state.hintsOn = !state.hintsOn;
  saveState();
  render();
}

function toggleMute() {
  state.muted = !state.muted;
  if (state.muted) stopAudio();
  saveState();
  render();
}

function markLessonLearned(lessonId) {
  if (!state.learnedLessons[lessonId]) {
    state.learnedLessons[lessonId] = true;
    addStars(2);
    playCheer();
  }
  render();
}

// Memory Match helpers
function initMemoryIfNeeded(force) {
  const s = getSubject(state.subjectId);
  const k = `${state.term}:${s.id}`;
  if (!force && memKey === k && memCards.length) return;
  memKey = k;
  const pairs = (s.memoryPairs || []).slice(0, 6);
  const deck = [];
  pairs.forEach((p, i) => {
    deck.push({ pid: i, text: p.a, side: "a" });
    deck.push({ pid: i, text: p.b, side: "b" });
  });
  for (let i = deck.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [deck[i], deck[j]] = [deck[j], deck[i]];
  }
  memCards = deck.map((d, idx) => ({ ...d, idx, matched: false }));
  memOpen = []; memLock = false; memMatches = 0;
}

function flipMemCard(idx) {
  if (memLock) return;
  const c = memCards[idx];
  if (!c || c.matched || memOpen.includes(idx)) return;
  memOpen.push(idx);
  render();
  if (memOpen.length === 2) {
    memLock = true;
    const [a, b] = memOpen.map(i => memCards[i]);
    if (a.pid === b.pid && a.side !== b.side) {
      setTimeout(() => {
        a.matched = true; b.matched = true; memOpen = []; memLock = false; memMatches++;
        playCheer();
        const s = getSubject(state.subjectId);
        if (memMatches === memCards.length / 2) {
          const gk = `${s.id}:memory`;
          if (!state.gamesDone[gk]) { state.gamesDone[gk] = true; addStars(3); }
        }
        render();
      }, 360);
    } else {
      setTimeout(() => { memOpen = []; memLock = false; render(); }, 700);
    }
  }
}

// Builder Puzzle helpers
function pickBldToken(tok) {
  bldPicked.push(tok);
  bldMsg = "";
  render();
}
function removeBldToken(i) { bldPicked.splice(i, 1); bldMsg = ""; render(); }
function checkBldAnswer() {
  const s = getSubject(state.subjectId);
  const item = (s.builderItems || [])[bldIdx];
  if (!item) return;
  const ok = bldPicked.length === item.answer.length && bldPicked.every((v, i) => v === item.answer[i]);
  if (ok) {
    bldMsg = "✅ Awesome! You built it perfectly!";
    playCheer();
    const gk = `${s.id}:builder`;
    if (!state.gamesDone[gk] && bldIdx === (s.builderItems.length - 1)) {
      state.gamesDone[gk] = true; addStars(3);
    }
  } else {
    bldMsg = "❌ Almost! Check the order and try again.";
    playTryAgain();
  }
  render();
}

// Mock Test helpers
function stopTestTimer() { if (testTimerId) { clearInterval(testTimerId); testTimerId = null; } }
function startTestTimer() {
  stopTestTimer();
  testTimerSec = 900;
  testTimerId = setInterval(() => {
    if (testSubmitted || state.tab !== "test" || testMode !== "timed") { stopTestTimer(); return; }
    testTimerSec--;
    const el = document.getElementById("timerDisp");
    if (el) {
      const m = Math.floor(testTimerSec / 60), sc = testTimerSec % 60;
      el.textContent = `${m}:${String(sc).padStart(2, "0")}`;
    }
    if (testTimerSec <= 0) { stopTestTimer(); submitMockTest(); }
  }, 1000);
}
function initTestIfNeeded(force) {
  const s = getSubject(state.subjectId);
  const k = `${state.term}:${s.id}`;
  if (!force && testKey === k && testOrder.length) return;
  testKey = k;
  testOrder = s.practice.map((_, i) => i);
  if (testShuffle) {
    for (let i = testOrder.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [testOrder[i], testOrder[j]] = [testOrder[j], testOrder[i]];
    }
  }
  testIdx = 0; testAnswers = {}; testSubmitted = false;
  stopTestTimer();
  if (testMode === "timed") startTestTimer();
}
function pickTestOpt(realIdx, optIdx) {
  if (testSubmitted) return;
  const s = getSubject(state.subjectId);
  if (testMode === "practice" && testAnswers[realIdx] !== undefined) return;
  testAnswers[realIdx] = optIdx;
  if (testMode === "practice") {
    if (optIdx === s.practice[realIdx].ans) playCheer();
    else playTryAgain();
  }
  render();
}
function submitMockTest() {
  stopTestTimer();
  testSubmitted = true;
  const s = getSubject(state.subjectId);
  let correct = 0;
  s.practice.forEach((q, i) => { if (testAnswers[i] === q.ans) correct++; });
  const pct = Math.round((correct / s.practice.length) * 100);
  const bk = `${state.term}:${s.id}`;
  state.bestScores[bk] = Math.max(state.bestScores[bk] || 0, pct);
  if (state.term === "term2" && pct >= 70) {
    const newlyUnlocked = !state.stickers[s.id];
    state.stickers[s.id] = true;
    addStars(newlyUnlocked ? 5 : 2);
    speakKey(newlyUnlocked ? "sj_sticker_win" : "sj_cheer_4");
  } else {
    playTryAgain();
  }
  saveState();
  render();
}

// ---------------------------------------------------------------------------
// TOP BAR & DATE SHEET MODAL
// ---------------------------------------------------------------------------
function renderTopbar() {
  return `
  <header class="topbar">
    <div class="topbar-in">
      <div class="brand-row">
        <button class="brand-btn" onclick="goHome()">
          <img class="brand-avatar" src="images/mascot_boy.svg" alt="Shuriye Junior mascot">
          <div>
            <div class="brand-title">Shuriye Junior's Learning World</div>
            <div class="brand-sub">Grade 2 • January 2027</div>
          </div>
        </button>
        ${state.view === "subject" ? `<button class="nav-pill" onclick="goHome()">🏠 Home</button>` : ""}
      </div>
      <div class="top-actions">
        <button class="nav-pill date-btn" onclick="showDateModal=true;render();">📅 Date Sheet</button>
        <button class="nav-pill ${state.hintsOn ? "hints-on" : ""}" onclick="toggleHints()">${state.hintsOn ? "🇸🇴 Hints ON" : "🇸🇴 Hints"}</button>
        <button class="nav-pill ${state.muted ? "muted" : ""}" onclick="toggleMute()">${state.muted ? "🔇 Muted" : "🔊 Sound"}</button>
        <div class="star-pill">⭐ ${state.stars}</div>
      </div>
    </div>
  </header>`;
}

function renderDateModal() {
  if (!showDateModal) return "";
  const t = currentTerm();
  const rows = t.dateSheet.map(r => {
    const s = t.subjects.find(x => x.id === r.id) || {};
    return `<tr>
      <td><strong>${esc(r.date)}</strong><br><span style="font-size:0.78rem;color:#64748B;">${esc(r.day)}</span></td>
      <td><button class="ds-jump" onclick="showDateModal=false;openSubject('${esc(r.id)}')">${esc(s.sticker ? s.sticker.icon : "📘")} ${esc(s.enTitle || r.title)}</button></td>
      <td style="font-weight:700;color:#334155;">${esc(r.topic)}</td>
    </tr>`;
  }).join("");
  return `
  <div class="modal-bg" onclick="if(event.target===this){showDateModal=false;render();}">
    <div class="modal-box">
      <div class="modal-head">
        <div>
          <h2>📅 Primary Monthly Test Date Sheet — ${esc(t.label)}</h2>
          <div style="font-size:0.86rem;font-weight:700;color:#64748B;">City Private School • Grade 2 (Arabs Track A + French)</div>
        </div>
        <button class="close-x" onclick="showDateModal=false;render();">×</button>
      </div>
      <div class="so-hint" style="margin-bottom:10px;">🇸🇴 Riix maaddo kasta si aad toos ugu furto casharkeeda!</div>
      <table class="ds-table">
        <thead><tr><th>Date &amp; Day</th><th>Subject</th><th>Syllabus Topics</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
      ${t.dateSheetImg ? `
      <div style="background:#fff;border:2px solid #E2E8F0;border-radius:16px;padding:12px;">
        <div style="font-weight:900;font-size:0.88rem;margin-bottom:8px;color:#1E293B;">🖼️ Official School Date Sheet Image</div>
        <img src="${esc(t.dateSheetImg)}" alt="Official January 2027 Date Sheet" style="width:100%;border-radius:10px;border:1px solid #CBD5E1;">
      </div>` : ""}
    </div>
  </div>`;
}

// ---------------------------------------------------------------------------
// HOME PAGE
// ---------------------------------------------------------------------------
function renderHome() {
  const ov = calcOverall();
  const t = currentTerm();
  const firstSubj = t.subjects[0];

  const stickersHtml = TERMS.term2.subjects.map(s => {
    const earned = !!state.stickers[s.id];
    return `
      <button class="stk ${earned ? "earned" : ""}" onclick="if(state.term!=='term2'){state.term='term2';}openSubject('${s.id}')" title="${esc(s.enTitle)}">
        <div class="stk-icon">${esc(s.sticker ? s.sticker.icon : "⭐")}</div>
        <div class="stk-lbl">${esc(s.shortTitle || s.enTitle)}</div>
      </button>`;
  }).join("");

  const cardsHtml = t.subjects.map((s, idx) => {
    const img = s.image || "images/img_hero.svg";
    const stkIcon = s.sticker ? s.sticker.icon : "📘";
    const lDone = (s.lessons || []).filter(l => state.learnedLessons[l.id]).length;
    const lTot = (s.lessons || []).length;
    const gDone = ["flash", "memory", "builder"].filter(g => state.gamesDone[`${s.id}:${g}`]).length;
    const preview = (s.cardPreview || []).slice(0, 2).map(p => `<li><span>✨</span><span>${esc(p)}</span></li>`).join("");
    return `
    <article class="scard" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};--bd:${s.border||'#BFDBFE'};">
      <div class="scard-banner">
        <img src="${esc(img)}" alt="${esc(s.enTitle)} illustration">
        <div class="scard-grad"></div>
        <span class="scard-date">#${idx+1} • ${esc(s.examDateShort || s.examDate)}</span>
        <span class="scard-emoji">${esc(stkIcon)}</span>
        <div class="scard-banner-txt">
          <div class="scard-title">${esc(s.enTitle)}</div>
          <div class="scard-sub">${esc(s.nativeSub)}</div>
        </div>
      </div>
      <div class="scard-body">
        <div class="scard-meta">
          <span class="scard-pill">${esc(s.badge || s.examDate)}</span>
          <span class="scard-prog">${lTot ? `📖 ${lDone}/${lTot}` : ""} • 🎮 ${gDone}/3</span>
        </div>
        <ul class="scard-list">${preview}</ul>
        <div class="scard-actions">
          <button class="btn-learn-full" onclick="openSubject('${s.id}','learn')">▶ Let's Learn!</button>
          <div class="scard-pair">
            <button class="btn-mini" onclick="openSubject('${s.id}','games')">🎮 Play</button>
            <button class="btn-mini" onclick="openSubject('${s.id}','test')">☑️ Test${state.stickers[s.id] ? " ⭐" : ""}</button>
          </div>
          <button class="btn-pdf-foot" onclick="openSubject('${s.id}','pdfs')">📄 School PDFs &amp; Worksheets</button>
        </div>
      </div>
    </article>`;
  }).join("");

  return `
  <section class="hero">
    <div class="hero-left">
      <button class="mascot-btn" onclick="speakKey('sj_mascot_welcome', this)" title="Tap to hear Junior!">
        <img src="images/mascot_boy.svg" alt="Junior boy explorer mascot">
        <span class="mascot-tap">🔊 Tap Junior!</span>
      </button>
      <div class="hero-copy">
        <span class="hero-badge">🚀 Shuriye Junior • City Private School • Grade 2</span>
        <h1>Salaam Shuriye Junior! Let’s learn &amp; play! 🚀</h1>
        <p class="hero-quote">“Tap any adventure card below! Listen to friendly boy voices, tap words &amp; pictures to hear them, play fun games, and collect all 8 golden stickers!”</p>
        <div class="so-hint" style="margin-bottom:12px;">🇸🇴 Riix maaddo kasta, dhegeyso codadka wiilka yar, ciyaar ciyaaraha, oo ururi 8-da istiikar ee dahabka ah!</div>
        <div class="hero-ctas">
          <button class="cta-amber" onclick="openSubject('${firstSubj.id}','learn')">▶ Start: ${esc(firstSubj.enTitle)}</button>
          <button class="cta-blue" onclick="speakKey('sj_mascot_welcome', this)">🔊 Hear Welcome!</button>
        </div>
      </div>
    </div>
    <div class="hero-right">
      <div class="hero-art-box"><img src="images/img_hero.svg" alt="Shuriye Junior space adventure"></div>
      <div class="prog-card">
        <div class="prog-head">
          <span class="prog-label">Your Adventure</span>
          <span class="prog-pct">${ov.pct}%</span>
        </div>
        <div class="prog-track"><div class="prog-fill" style="width:${ov.pct}%"></div></div>
        <div class="prog-stats">
          <span>📖 ${ov.doneLessons}/${ov.totalLessons} Lessons</span>
          <span>🎮 ${ov.doneGames}/${ov.totalGames} Games</span>
          <span>⭐ ${ov.doneStickers}/8 Stickers</span>
        </div>
      </div>
    </div>
  </section>

  <section class="shelf">
    <div class="shelf-head">
      <h2>⭐ Shuriye Junior’s Sticker Shelf (Collect All 8!)</h2>
      <p>Score 70%+ on a subject’s Mock Test to light up its golden sticker!</p>
    </div>
    <div class="sticker-row">${stickersHtml}</div>
  </section>

  <div class="section-head">
    <h2>🗺️ ${esc(t.label)} — 8 Subject Adventures</h2>
    <div class="term-switch">
      <button class="term-btn ${state.term==='term2'?'active':''}" onclick="switchTerm('term2')">🎯 Jan 2027 Exam</button>
      <button class="term-btn ${state.term==='term1'?'active':''}" onclick="switchTerm('term1')">📘 Term 1</button>
    </div>
  </div>
  <section class="subj-grid">${cardsHtml}</section>`;
}

// ---------------------------------------------------------------------------
// TAB 1: 📖 LEARN & STORY (2-LAYER SYSTEM)
// ---------------------------------------------------------------------------
function renderLessonCard(l, s) {
  const learned = !!state.learnedLessons[l.id];
  const factsHtml = l.facts.map(f => `
    <button class="fact-pill ${l.rtl ? "rtl-fact" : ""}" onclick="speakKey('${esc(f.audioKey)}', this)">
      <div>
        <div class="fact-k">${esc(f.label)}</div>
        <div class="fact-v">${esc(f.value)}</div>
      </div>
      <span class="fact-spk">🔊</span>
    </button>`).join("");

  return `
  <article class="lesson-card ${l.rtl ? "rtl-card" : ""}" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};--bd:${s.border||'#BFDBFE'};">
    <div class="lesson-art">
      <img src="${esc(l.image)}" alt="${esc(l.title)} illustration">
      <span class="lesson-ch-pill">${esc(l.chapter)}</span>
      ${learned ? `<span class="lesson-learned-badge">✅ Learned!</span>` : ""}
    </div>
    <div class="lesson-body">
      <div class="lesson-title-row">
        <h3 class="lesson-title ${l.rtl ? "rtl" : ""}"><span>${esc(l.emoji)}</span><span>${esc(l.title)}</span></h3>
        <button class="listen-btn" onclick="speakKey('${esc(l.audioKey)}', this)">🔊 Listen</button>
      </div>
      ${l.somaliSubtitle ? `<div class="so-hint">🇸🇴 ${esc(l.somaliSubtitle)}</div>` : ""}
      <p class="lesson-summary">${esc(l.summary)}</p>
      ${l.juniorExplains ? `
      <div class="junior-explains">
        <img src="images/mascot_boy.svg" alt="Junior explains">
        <div>
          <div class="je-label">Junior Explains (🇸🇴):</div>
          <div class="je-text">${esc(l.juniorExplains)}</div>
        </div>
      </div>` : ""}
      <div class="facts-label">🔊 Tap Any Fact to Hear It!</div>
      <div class="facts-grid">${factsHtml}</div>
      <div class="lesson-foot">
        <button class="know-btn ${learned ? "done" : ""}" onclick="markLessonLearned('${esc(l.id)}')">
          ${learned ? "I Learned This! ⭐" : "✓ Tap When You Know This (+2 ⭐)"}
        </button>
        <span style="font-size:0.82rem;font-weight:800;color:#64748B;">Tap the yellow facts above for boy audio!</span>
      </div>
    </div>
  </article>`;
}

function renderSoundboard(s) {
  const sb = s.soundboard;
  if (!sb) return "";
  const groupsHtml = sb.groups.map(g => `
    <div class="sb-grp-title">${esc(g.title)}</div>
    <div class="sb-grid">
      ${g.tiles.map(t => `
        <button class="sb-tile ${t.rtl ? "rtl-tile" : ""} ${t.swatch ? "has-swatch" : ""}"
          style="--c:${s.color||'#2563EB'};${t.swatch ? `border-color:${t.swatch};` : ""}"
          onclick="speakKey('${esc(t.audioKey)}', this)">
          ${t.badge ? `<span class="sb-badge">${esc(t.badge)}</span>` : ""}
          ${t.swatch ? `<div class="sb-swatch" style="background:${t.swatch};"></div>` : `<div class="sb-emoji">${esc(t.emoji)}</div>`}
          <div class="sb-main">${esc(t.main)}</div>
          <div class="sb-tile-sub">${esc(t.sub)}</div>
          <div class="sb-tap">🔊 Tap</div>
        </button>`).join("")}
    </div>`).join("");

  return `
  <section class="sb-box" style="--c:${s.color||'#2563EB'};--bd:${s.border||'#BFDBFE'};">
    <h2>${esc(sb.title)}</h2>
    <p class="sb-sub">${esc(sb.subtitle)}</p>
    ${sb.somaliHint ? `<div class="so-hint" style="margin-bottom:8px;">🇸🇴 ${esc(sb.somaliHint)}</div>` : ""}
    ${groupsHtml}
  </section>`;
}

function renderMiniLab(s) {
  const sid = s.id;
  if (state.term !== "term2") return "";

  if (sid === "math") {
    const maxVal = 24;
    const pts = [];
    for (let j = 1; j <= mathJumps; j++) {
      const start = (j - 1) * mathStep, end = j * mathStep;
      const x1 = 24 + (Math.min(start, maxVal) / maxVal) * 552;
      const x2 = 24 + (Math.min(end, maxVal) / maxVal) * 552;
      pts.push(`<path d="M${x1},56 Q${(x1+x2)/2},10 ${x2},56" fill="none" stroke="#10B981" stroke-width="4"/>`);
      pts.push(`<circle cx="${x2}" cy="56" r="6" fill="#059669"/>`);
    }
    const ticks = [];
    for (let n = 0; n <= maxVal; n += 2) {
      const x = 24 + (n / maxVal) * 552;
      ticks.push(`<line x1="${x}" y1="50" x2="${x}" y2="62" stroke="#1E3A8A" stroke-width="2"/><text x="${x}" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#1E3A8A">${n}</text>`);
    }
    const shapes = [
      { label: "🔴 Big Red Circle", color: "red", size: "big", shape: "circle" },
      { label: "🔴 Small Red Circle", color: "red", size: "small", shape: "circle" },
      { label: "🟥 Big Red Square", color: "red", size: "big", shape: "square" },
      { label: "⭐ Big Blue Star", color: "blue", size: "big", shape: "star" },
      { label: "⭐ Small Blue Star", color: "blue", size: "small", shape: "star" },
      { label: "🟦 Big Blue Square", color: "blue", size: "big", shape: "square" },
    ];
    const matchFn = sh =>
      mathSortMode === "all" ? true :
      mathSortMode === "red" ? sh.color === "red" :
      mathSortMode === "circle" ? sh.shape === "circle" :
      mathSortMode === "red_big" ? (sh.color === "red" && sh.size === "big") :
      (sh.color === "blue" && sh.shape === "star");
    const mCount = shapes.filter(matchFn).length;

    return `
    <div class="lab-card">
      <h3>🐸 Interactive Frog Number Line Hopper &amp; Data Sorter</h3>
      <p class="lab-sub">Jump the frog to practice Ch. 5 multiplication on the number line!</p>
      <div class="lab-btn-row">
        <button class="lab-chip ${mathJumps===2?'selected':''}" onclick="mathJumps=2;render();">2 jumps</button>
        <button class="lab-chip ${mathJumps===3?'selected':''}" onclick="mathJumps=3;render();">3 jumps</button>
        <button class="lab-chip ${mathJumps===4?'selected':''}" onclick="mathJumps=4;render();">4 jumps</button>
        <button class="lab-chip ${mathJumps===5?'selected':''}" onclick="mathJumps=5;render();">5 jumps</button>
        <span style="align-self:center;font-weight:900;">&times;</span>
        <button class="lab-chip ${mathStep===2?'selected':''}" onclick="mathStep=2;render();">step 2</button>
        <button class="lab-chip ${mathStep===3?'selected':''}" onclick="mathStep=3;render();">step 3</button>
        <button class="lab-chip ${mathStep===4?'selected':''}" onclick="mathStep=4;render();">step 4</button>
      </div>
      <div class="numline-box">
        <svg viewBox="0 0 600 88" width="100%" style="min-width:460px;">
          <line x1="20" y1="56" x2="580" y2="56" stroke="#1E3A8A" stroke-width="4"/>
          ${pts.join("")}${ticks.join("")}
        </svg>
        <div style="text-align:center;font-weight:900;color:#1D4ED8;font-size:1.08rem;">
          🐸 ${mathJumps} jumps of ${mathStep} = ${mathJumps} &times; ${mathStep} = ${mathJumps * mathStep}!
        </div>
      </div>
      <hr style="border:none;border-top:2px dashed #93C5FD;margin:16px 0;">
      <p class="lab-sub" style="margin-bottom:8px;"><strong>📊 Ch. 12 Data Handling Sorter:</strong> Compare 1 attribute vs 2 attributes!</p>
      <div class="lab-btn-row">
        <button class="lab-chip ${mathSortMode==='all'?'selected':''}" onclick="mathSortMode='all';render();">Show All (6)</button>
        <button class="lab-chip ${mathSortMode==='red'?'selected':''}" onclick="mathSortMode='red';playCheer();render();">1 Attr: Red</button>
        <button class="lab-chip ${mathSortMode==='circle'?'selected':''}" onclick="mathSortMode='circle';playCheer();render();">1 Attr: Circle</button>
        <button class="lab-chip ${mathSortMode==='red_big'?'selected':''}" onclick="mathSortMode='red_big';playCheer();render();">2 Attr: Big + Red</button>
        <button class="lab-chip ${mathSortMode==='blue_star'?'selected':''}" onclick="mathSortMode='blue_star';playCheer();render();">2 Attr: Blue + Star</button>
      </div>
      <div class="sort-tray">
        ${shapes.map(sh => `<span class="sort-item ${matchFn(sh)?(mathSortMode==='all'?'':'highlight'):'dim'}">${sh.label}</span>`).join("")}
      </div>
      <div class="lab-feedback">Matched items: <strong>${mCount}</strong> ${mathSortMode==='all'?'(Showing all shapes — tap a filter above!)':(mathSortMode==='red_big'||mathSortMode==='blue_star'?'(Sorting by MORE THAN 1 attribute!)':'(Sorting by 1 attribute)')}</div>
    </div>`;
  }

  if (sid === "arabic") {
    const qs = [
      { m: "الوَلَدُ ...", ans: "نَشِيطٌ", opts: ["نَشِيطٌ", "نَشِيطَةٌ", "نَشِيطُونَ"] },
      { m: "البِنْتُ ...", ans: "ذَكِيَّةٌ", opts: ["ذَكِيٌّ", "ذَكِيَّةٌ", "ذَكِيَّانِ"] },
      { m: "الطَّالِبَانِ ...", ans: "مُجْتَهِدَانِ", opts: ["مُجْتَهِدٌ", "مُجْتَهِدَةٌ", "مُجْتَهِدَانِ"] },
      { m: "المُعَلِّمُونَ ...", ans: "مُخْلِصُونَ", opts: ["مُخْلِصٌ", "مُخْلِصَانِ", "مُخْلِصُونَ"] },
    ];
    const cur = qs[arMatchPick % qs.length];
    return `
    <div class="lab-card">
      <h3>⚖️ Mini-Lab: Arabic Grammar Matcher (المبتدأ والخبر)</h3>
      <p class="lab-sub">Pick the matching predicate (الخبر) for the subject:</p>
      <div class="rtl" style="font-size:1.5rem;font-weight:800;text-align:center;background:#fff;border:2px solid #93C5FD;border-radius:16px;padding:12px;margin-bottom:10px;">${cur.m}</div>
      <div class="lab-btn-row" style="justify-content:center;">
        ${cur.opts.map(o => `<button class="lab-chip rtl" style="font-size:1.15rem;" onclick="if('${o}'==='${cur.ans}'){arMatchMsg='✅ أحسنت! ${cur.m.replace('...',o)}';playCheer();}else{arMatchMsg='❌ حاول مرة أخرى!';playTryAgain();}render();">${o}</button>`).join("")}
      </div>
      <div style="text-align:center;margin-top:8px;">
        <button class="lab-chip" onclick="arMatchPick=(arMatchPick+1)%${qs.length};arMatchMsg='';render();">Next Sentence →</button>
      </div>
      ${arMatchMsg ? `<div class="lab-feedback rtl" style="text-align:center;">${arMatchMsg}</div>` : ""}
    </div>`;
  }

  if (sid === "sst") {
    const items = [
      { label: "🍎 الطعام والفاكهة (Food)", kind: "good" },
      { label: "👨‍⚕️ الطبيب (Doctor)", kind: "service" },
      { label: "📚 الكتب (Books)", kind: "good" },
      { label: "👨‍🏫 المعلم (Teacher)", kind: "service" },
      { label: "👕 الملابس (Clothes)", kind: "good" },
      { label: "👮 الشرطي (Police)", kind: "service" },
    ];
    const cur = items[sstIdx % items.length];
    return `
    <div class="lab-card">
      <h3>🛍️ Mini-Lab: Goods vs Services Sorter (السلع والخدمات)</h3>
      <p class="lab-sub">Sort this item into the right basket!</p>
      <div class="rtl" style="font-size:1.35rem;font-weight:800;text-align:center;background:#fff;border:2px solid #93C5FD;border-radius:16px;padding:12px;margin-bottom:10px;">${cur.label}</div>
      <div class="lab-btn-row" style="justify-content:center;">
        <button class="lab-chip" onclick="if('${cur.kind}'==='good'){sstSortMsg='✅ Correct! It is a GOOD (سِلْعَة)!';playCheer();}else{sstSortMsg='❌ Try again! Think: is it a helper action?';playTryAgain();}render();">🛍️ Good (سِلْعَة)</button>
        <button class="lab-chip" onclick="if('${cur.kind}'==='service'){sstSortMsg='✅ Correct! It is a SERVICE (خِدْمَة)!';playCheer();}else{sstSortMsg='❌ Try again! Can you carry it home?';playTryAgain();}render();">🤝 Service (خِدْمَة)</button>
        <button class="lab-chip" onclick="sstIdx=(sstIdx+1)%${items.length};sstSortMsg='';render();">Next Item →</button>
      </div>
      ${sstSortMsg ? `<div class="lab-feedback" style="text-align:center;">${sstSortMsg}</div>` : ""}
    </div>`;
  }

  if (sid === "cs") {
    const tools = [
      { name: "Paint", clue: "Which tool draws freehand with brushes?" },
      { name: "Stamp", clue: "Which tool pastes cute ready-made stickers?" },
      { name: "Magic", clue: "Which tool adds rainbow, grass, and brick effects?" },
      { name: "Undo", clue: "Which button cancels your very last mistake?" },
      { name: "Save", clue: "Which button keeps your picture safe on the computer?" },
    ];
    const t = tools[csFindTarget % tools.length];
    return `
    <div class="lab-card">
      <h3>🎯 Play "Find the Tux Paint Tool!"</h3>
      <p class="lab-sub"><strong>Clue:</strong> ${t.clue}</p>
      <div class="lab-btn-row">
        ${tools.map(x => `<button class="lab-chip" onclick="if('${x.name}'==='${t.name}'){csFindMsg='✅ Spot on! ${x.name} is right!';playCheer();}else{csFindMsg='❌ Not ${x.name} — try another tool!';playTryAgain();}render();">${x.name}</button>`).join("")}
        <button class="lab-chip" onclick="csFindTarget=(csFindTarget+1)%${tools.length};csFindMsg='';render();">Next Clue →</button>
      </div>
      ${csFindMsg ? `<div class="lab-feedback">${csFindMsg}</div>` : ""}
    </div>`;
  }

  if (sid === "science") {
    return `
    <div class="lab-card">
      <h3>🎈 Mini-Lab: Air Has Weight! (Balloon Balance)</h3>
      <p class="lab-sub">Tap the button to pop one balloon and watch the balance tilt!</p>
      <div class="balloon-stage">
        <div class="beam-wrap">
          <div style="display:flex;justify-content:space-between;align-items:center;padding:0 18px;">
            <span style="font-size:2.4rem;">🎈</span>
            <span style="font-size:${sciPopped?'1.4rem':'2.4rem'};">${sciPopped?'💥':'🎈'}</span>
          </div>
          <div class="beam-bar" style="transform:rotate(${sciPopped?'-14deg':'0deg'});"></div>
        </div>
      </div>
      <div class="lab-btn-row" style="justify-content:center;margin-top:12px;">
        <button class="lab-chip selected" onclick="sciPopped=!sciPopped;playCheer();render();">${sciPopped?'🔄 Inflate Both Balloons':'💥 Pop the Right Balloon!'}</button>
      </div>
      <div class="lab-feedback">${sciPopped?'<strong>The full balloon goes DOWN!</strong> This proves AIR HAS WEIGHT!':'Both full balloons balance evenly! Pop one to test if air has weight.'}</div>
    </div>`;
  }
  return "";
}

function renderLearnTab(s) {
  if (state.term === "term2" && s.lessons && s.lessons.length) {
    const ls = s.lessons;
    const total = ls.length;
    if (lessonIdx >= total) lessonIdx = 0;
    const dots = ls.map((l, i) => `<button class="sdot ${i===lessonIdx?'active':''} ${state.learnedLessons[l.id]?'done':''}" style="--c:${s.color||'#2563EB'};" onclick="lessonIdx=${i};render();" aria-label="Lesson ${i+1}"></button>`).join("");
    return `
    <div class="layer-head">
      <h2>📖 Step-by-Step Mini Lessons (${seeAllLessons ? `All ${total}` : `Lesson ${lessonIdx+1} of ${total}`})</h2>
      <button class="toggle-view-btn" onclick="seeAllLessons=!seeAllLessons;render();">${seeAllLessons ? "📘 Storybook Mode" : "⊞ See All Cards"}</button>
    </div>
    ${seeAllLessons ? ls.map(l => renderLessonCard(l, s)).join("") : `
      ${renderLessonCard(ls[lessonIdx], s)}
      <div class="story-nav">
        <button class="snav-btn" ${lessonIdx===0?'disabled':''} onclick="lessonIdx=Math.max(0,lessonIdx-1);render();">← Back</button>
        <div class="snav-dots">${dots}</div>
        <button class="snav-btn" ${lessonIdx===total-1?'disabled':''} onclick="lessonIdx=Math.min(${total-1},lessonIdx+1);render();">Next Lesson →</button>
      </div>`}
    ${renderSoundboard(s)}
    ${renderMiniLab(s)}`;
  }
  // Term 1 fallback: original structured notes
  return `<div class="sb-box"><h2>📖 Revision Notes (${esc(s.enTitle)})</h2>${s.notesHtml || ""}</div>`;
}

// ---------------------------------------------------------------------------
// TAB 2: 🎮 FUN GAMES (Flashcards + Memory Pair Match + Tap & Build Puzzle)
// ---------------------------------------------------------------------------
function renderGamesTab(s) {
  const subTabs = `
  <div class="sub-tabs">
    <button class="sub-tab ${state.gameSub==='flash'?'active':''}" onclick="state.gameSub='flash';render();">🃏 Flashcards (${s.flashcards.length})</button>
    ${s.memoryPairs ? `<button class="sub-tab ${state.gameSub==='memory'?'active':''}" onclick="state.gameSub='memory';initMemoryIfNeeded(false);render();">🧠 Memory Match</button>` : ""}
    ${s.builderItems ? `<button class="sub-tab ${state.gameSub==='builder'?'active':''}" onclick="state.gameSub='builder';render();">🧩 Tap &amp; Build</button>` : ""}
  </div>`;

  if (state.gameSub === "flash" || (!s.memoryPairs && state.gameSub === "memory")) {
    const fc = s.flashcards[fcIdx % s.flashcards.length];
    const fk = `${state.term}:${s.id}:${fcIdx}`;
    const known = !!state.flashKnown[fk];
    return `${subTabs}
    <div class="fc-wrap">
      <div class="fc-card ${fcFlipped?'flipped':''} ${s.rtl?'rtl':''}" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};--bd:${s.border||'#BFDBFE'};" onclick="fcFlipped=!fcFlipped;render();">
        <span class="fc-tag">${fcFlipped ? "ANSWER (Tap to flip back)" : `CARD ${fcIdx+1} OF ${s.flashcards.length} — Tap to flip!`}</span>
        <div class="fc-text">${esc(fcFlipped ? fc.a : fc.q)}</div>
        ${fc.so ? `<div class="so-hint">🇸🇴 ${esc(fc.so)}</div>` : ""}
      </div>
      <div class="fc-controls">
        <button class="snav-btn" onclick="fcIdx=(fcIdx-1+${s.flashcards.length})%${s.flashcards.length};fcFlipped=false;render();">← Prev</button>
        <button class="listen-btn" onclick="speakKey('${esc(fc.audioKey)}', this)">🔊 Hear Boy Voice</button>
        <button class="know-btn ${known?'done':''}" onclick="if(!state.flashKnown['${fk}']){state.flashKnown['${fk}']=true;const gk='${s.id}:flash';if(!state.gamesDone[gk]){state.gamesDone[gk]=true;addStars(2);}else{addStars(1);}playCheer();render();}">${known?'Known! ⭐':'✓ Know It!'}</button>
        <button class="snav-btn" onclick="fcIdx=(fcIdx+1)%${s.flashcards.length};fcFlipped=false;render();">Next →</button>
      </div>
    </div>`;
  }

  if (state.gameSub === "memory") {
    initMemoryIfNeeded(false);
    const won = memCards.length && memMatches === memCards.length / 2;
    return `${subTabs}
    <div class="sb-box">
      <div class="layer-head">
        <h2>🧠 Memory Pair Match (${memMatches}/${memCards.length/2} Pairs)</h2>
        <button class="toggle-view-btn" onclick="initMemoryIfNeeded(true);render();">🔄 Shuffle Game</button>
      </div>
      ${won ? `<div class="win-banner">🎉 Woohoo! Shuriye Junior matched all pairs! (+3 ⭐)</div>` : ""}
      <div class="mem-grid">
        ${memCards.map((c, idx) => {
          const isOpen = memOpen.includes(idx);
          return `<button class="mem-tile ${c.matched?'matched':(isOpen?'open':'')} ${s.rtl?'rtl':''}" onclick="flipMemCard(${idx})">${c.matched || isOpen ? esc(c.text) : "⭐"}</button>`;
        }).join("")}
      </div>
    </div>`;
  }

  // Tap & Build Puzzle
  const items = s.builderItems || [];
  const item = items[bldIdx % items.length];
  return `${subTabs}
  <div class="sb-box">
    <div class="layer-head">
      <h2>🧩 Tap &amp; Build Puzzle (${bldIdx+1}/${items.length})</h2>
      <div style="display:flex;gap:8px;">
        <button class="toggle-view-btn" onclick="bldPicked=[];bldMsg='';render();">Reset</button>
        <button class="toggle-view-btn" onclick="bldIdx=(bldIdx+1)%${items.length};bldPicked=[];bldMsg='';render();">Next Puzzle →</button>
      </div>
    </div>
    <p class="sb-sub ${s.rtl?'rtl':''}" style="font-size:1.05rem;color:#0F172A;">${esc(item.prompt)}</p>
    <div class="bld-tray ${s.rtl?'rtl':''}">
      ${bldPicked.length ? bldPicked.map((t, i) => `<button class="bld-chip in-tray" onclick="removeBldToken(${i})">${esc(t)}</button>`).join("") : `<span style="color:#92400E;font-weight:700;">Tap the chips below in the right order...</span>`}
    </div>
    <div class="lab-btn-row ${s.rtl?'rtl':''}">
      ${item.tokens.map((t, ti) => `<button class="bld-chip" onclick="pickBldTokenByIdx(${ti})">${esc(t)}</button>`).join("")}
    </div>
    <button class="know-btn" style="margin-top:10px;" onclick="checkBldAnswer()">✓ Check Answer</button>
    ${bldMsg ? `<div class="lab-feedback">${bldMsg}</div>` : ""}
  </div>`;
}

// ---------------------------------------------------------------------------
// TAB 3: ☑️ MOCK TEST (Practice/Timed MCQ + Written Exam)
// ---------------------------------------------------------------------------
function renderTestTab(s) {
  const subTabs = `
  <div class="sub-tabs">
    <button class="sub-tab ${state.testSub==='mcq'?'active':''}" onclick="state.testSub='mcq';initTestIfNeeded(false);render();">☑️ Mock Test (10Q)</button>
    <button class="sub-tab ${state.testSub==='written'?'active':''}" onclick="stopTestTimer();state.testSub='written';render();">✍️ Written Exam (${s.writtenExam.totalMarks} Marks)</button>
  </div>`;

  if (state.testSub === "written") {
    const we = s.writtenExam;
    return `${subTabs}
    <div class="ws-card">
      <div class="layer-head">
        <h2>✍️ ${esc(we.title)} (${we.totalMarks} Marks)</h2>
      </div>
      ${we.sections.map((sec, si) => `
        <h3 style="margin:14px 0 8px;color:#1E3A8A;">${esc(sec.name)}</h3>
        ${sec.items.map((it, ii) => {
          const dk = `${state.term}:${s.id}:${si}:${ii}`;
          const draft = state.writtenDrafts[dk] || "";
          return `
          <div class="ws-item ${s.rtl?'rtl':''}">
            <div style="font-weight:800;">${esc(it.q)} <span style="font-size:0.78rem;color:#64748B;">[${it.marks} m]</span></div>
            <textarea class="we-textarea" placeholder="Type your answer here..." oninput="state.writtenDrafts['${dk}']=this.value;saveState();">${esc(draft)}</textarea>
            <button class="play-btn" style="margin-top:6px;" onclick="showModel['${dk}']=!showModel['${dk}'];render();">${showModel['${dk}']?'Hide Answer':'👀 Show Model Answer'}</button>
            ${showModel[dk] ? `<div class="model-box">✅ ${esc(it.model || "")}</div>` : ""}
          </div>`;
        }).join("")}`).join("")}
    </div>`;
  }

  // MCQ Mock Test
  initTestIfNeeded(false);
  const realIdx = testOrder[testIdx];
  const q = s.practice[realIdx];
  const picked = testAnswers[realIdx];
  const showResult = testSubmitted || (testMode === "practice" && picked !== undefined);

  let scoreHtml = "";
  if (testSubmitted) {
    let correct = 0;
    s.practice.forEach((x, i) => { if (testAnswers[i] === x.ans) correct++; });
    const pct = Math.round((correct / s.practice.length) * 100);
    scoreHtml = `<div class="win-banner">${pct >= 70 ? `🎉 Amazing ${pct}% (${correct}/${s.practice.length})! Golden Sticker Unlocked! ⭐` : `Score: ${pct}% (${correct}/${s.practice.length}) — Try again for 70%+ to unlock the sticker!`}</div>`;
  }

  const mins = Math.floor(testTimerSec / 60), secs = testTimerSec % 60;
  return `${subTabs}
  ${scoreHtml}
  <div class="test-bar">
    <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
      <button class="sub-tab ${testMode==='practice'?'active':''}" onclick="testMode='practice';stopTestTimer();initTestIfNeeded(true);render();">🌿 Practice Mode</button>
      <button class="sub-tab ${testMode==='timed'?'active':''}" onclick="testMode='timed';initTestIfNeeded(true);render();">⏱️ Timed (15 min)</button>
      <label style="font-size:0.84rem;font-weight:800;display:flex;align-items:center;gap:5px;">
        <input type="checkbox" ${testShuffle?'checked':''} onchange="testShuffle=this.checked;initTestIfNeeded(true);render();"> Shuffle
      </label>
    </div>
    <div style="display:flex;gap:8px;align-items:center;">
      ${testMode === "timed" ? `<span style="font-weight:900;color:#DC2626;">⏱️ <span id="timerDisp">${mins}:${String(secs).padStart(2,'0')}</span></span>` : ""}
      <button class="toggle-view-btn" onclick="initTestIfNeeded(true);render();">🔄 Restart</button>
    </div>
  </div>

  <div class="q-nums">
    ${testOrder.map((rIdx, i) => {
      let cls = "";
      if (i === testIdx) cls = "cur";
      else if (testSubmitted || (testMode === "practice" && testAnswers[rIdx] !== undefined)) {
        cls = testAnswers[rIdx] === s.practice[rIdx].ans ? "right" : "wrong";
      } else if (testAnswers[rIdx] !== undefined) cls = "ans";
      return `<button class="q-num ${cls}" onclick="testIdx=${i};render();">${i+1}</button>`;
    }).join("")}
  </div>

  <div class="q-card ${s.rtl?'rtl':''}" style="--bd:${s.border||'#BFDBFE'};">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
      <span class="scard-pill" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};">Question ${testIdx+1} of ${s.practice.length}</span>
      <button class="listen-btn" onclick="speakKey('${esc(q.audioKey)}', this)">🔊 Read Question</button>
    </div>
    <div class="q-text">${esc(q.q)}</div>
    <div class="opt-list">
      ${q.opts.map((opt, oi) => {
        let cls = "";
        if (showResult) {
          if (oi === q.ans) cls = "correct";
          else if (oi === picked) cls = "incorrect";
        } else if (oi === picked) cls = "picked";
        return `<button class="opt-btn ${cls}" onclick="pickTestOpt(${realIdx},${oi})"><span class="opt-ltr">${String.fromCharCode(65+oi)}</span><span>${esc(opt)}</span></button>`;
      }).join("")}
    </div>
    ${showResult ? `<div class="lab-feedback" style="margin-top:14px;">${picked === q.ans ? "✅ Correct! " : "❌ Answer: " + esc(q.opts[q.ans]) + " — "}${esc(q.exp)}</div>` : ""}
    <div class="lesson-foot">
      <button class="snav-btn" ${testIdx===0?'disabled':''} onclick="testIdx=Math.max(0,testIdx-1);render();">← Prev</button>
      ${!testSubmitted ? `<button class="know-btn" onclick="submitMockTest()">✓ Submit Mock Test</button>` : `<button class="cta-amber" onclick="initTestIfNeeded(true);render();">🔄 Retake Test</button>`}
      <button class="snav-btn" ${testIdx===s.practice.length-1?'disabled':''} onclick="testIdx=Math.min(${s.practice.length-1},testIdx+1);render();">Next →</button>
    </div>
  </div>`;
}

// ---------------------------------------------------------------------------
// TAB 4: 📄 SCHOOL PDFs & ON-SCREEN WORKSHEETS
// ---------------------------------------------------------------------------
function renderPdfsTab(s) {
  const t = currentTerm();
  const pdfCards = `
  <div class="pdf-grid">
    <div class="pdf-card">
      <h3>📘 All Worksheets (A4 B&amp;W)</h3>
      <p>Complete printable worksheets book for all 8 subjects — each starts on a fresh page.</p>
      <a href="${t.pdfHref}" target="_blank" rel="noopener">Open PDF ↗</a>
    </div>
    <div class="pdf-card">
      <h3>🗝️ Parent Answer Key (A4)</h3>
      <p>Clean English &amp; Arabic answer key matching every worksheet page.</p>
      <a href="${t.keyPdfHref}" target="_blank" rel="noopener">Open Key ↗</a>
    </div>
    <div class="pdf-card">
      <h3>🗓️ Official Date Sheet</h3>
      <p>Grade 2 Primary Monthly Test Date Sheet (January 2027).</p>
      <a href="${t.dateSheetImg || 'images/datesheet_jan2027.jpg'}" target="_blank" rel="noopener">View Image ↗</a>
    </div>
  </div>`;

  const wsHtml = (s.worksheets || []).map((ws, wi) => `
    <div class="ws-card ${s.rtl?'rtl':''}">
      <h3 style="margin:0 0 4px;">📝 ${esc(ws.title)}</h3>
      <p style="margin:0 0 12px;font-size:0.86rem;color:#64748B;font-weight:700;">${esc(ws.subtitle || "")}</p>
      ${ws.items.map((it, ii) => {
        const wk = `${state.term}:${s.id}:${wi}:${ii}`;
        const res = wsResults[wk];
        if (it.type === "mcq") {
          return `<div class="ws-item">
            <div style="font-weight:800;">${esc(it.q)}</div>
            ${it.so ? `<div class="so-hint">🇸🇴 ${esc(it.so)}</div>` : ""}
            <div class="lab-btn-row" style="margin-top:8px;">
              ${it.opts.map((o, oi) => `<button class="lab-chip ${res===oi?(oi===it.ans?'good':'bad'):''}" onclick="wsResults['${wk}']=${oi};if(${oi}===${it.ans})playCheer();else playTryAgain();render();">${esc(o)}</button>`).join("")}
            </div>
          </div>`;
        }
        if (it.type === "fill") {
          const val = wsDrafts[wk] || "";
          const norm = v => v.trim().toLowerCase().replace(/[\u064B-\u065F\u0670]/g, "");
          return `<div class="ws-item">
            <div style="font-weight:800;">${esc(it.q)}</div>
            ${it.so ? `<div class="so-hint">🇸🇴 ${esc(it.so)}</div>` : ""}
            <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
              <input class="ws-input" value="${esc(val)}" placeholder="Type answer..." oninput="wsDrafts['${wk}']=this.value;">
              <button class="play-btn" onclick="checkWsFill('${wk}',${wi},${ii})">Check</button>
            </div>
            ${res==='ok' ? `<div class="model-box">✅ Correct!</div>` : (res==='no' ? `<div class="model-box" style="background:#FEE2E2;border-color:#FCA5A5;color:#991B1B;">Try again! Answer: ${esc(it.answers[0])}</div>` : "")}
          </div>`;
        }
        return `<div class="ws-item">
          <div style="font-weight:800;">${esc(it.q)}</div>
          ${it.so ? `<div class="so-hint">🇸🇴 ${esc(it.so)}</div>` : ""}
          <textarea class="we-textarea" placeholder="Write your answer..." oninput="wsDrafts['${wk}']=this.value;">${esc(wsDrafts[wk]||"")}</textarea>
          <button class="play-btn" style="margin-top:6px;" onclick="showModel['${wk}']=!showModel['${wk}'];render();">👀 Show Answer</button>
          ${showModel[wk] ? `<div class="model-box">✅ ${esc(it.model)}</div>` : ""}
        </div>`;
      }).join("")}
    </div>`).join("");

  return `${pdfCards}<h2 style="font-family:var(--font-head);margin:14px 0 12px;">📝 On-Screen School Worksheets Practice</h2>${wsHtml}`;
}

function checkWsFill(wk, wi, ii) {
  const s = getSubject(state.subjectId);
  const it = s.worksheets[wi].items[ii];
  const val = wsDrafts[wk] || "";
  const ok = (it.answers || []).some(a => normStr(a) === normStr(val));
  wsResults[wk] = ok ? "ok" : "no";
  if (ok) playCheer(); else playTryAgain();
  render();
}
function pickBldTokenByIdx(i) {
  const s = getSubject(state.subjectId);
  const item = (s.builderItems || [])[bldIdx % s.builderItems.length];
  if (item && item.tokens[i] !== undefined) { bldPicked.push(item.tokens[i]); bldMsg = ""; render(); }
}

function normStr(v) {
  return String(v || "").trim().toLowerCase().replace(/[\u064B-\u065F\u0670]/g, "");
}

// ---------------------------------------------------------------------------
// SUBJECT VIEW & MAIN RENDER
// ---------------------------------------------------------------------------
function renderSubject() {
  const s = getSubject(state.subjectId);
  const stkIcon = s.sticker ? s.sticker.icon : "📘";
  const pills = (s.syllabusPills || []).map(p => `<span class="syll-pill">${esc(p)}</span>`).join("");
  const gDone = ["flash", "memory", "builder"].filter(g => state.gamesDone[`${s.id}:${g}`]).length;
  let body = "";
  if (state.tab === "learn") body = renderLearnTab(s);
  else if (state.tab === "games") body = renderGamesTab(s);
  else if (state.tab === "test") body = renderTestTab(s);
  else body = renderPdfsTab(s);

  return `
  <section class="subj-hero" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};--bd:${s.border||'#BFDBFE'};">
    <div class="subj-top">
      <button class="back-btn" onclick="goHome()">← All 8 Adventures</button>
      <span class="scard-pill" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};">🗓️ ${esc(s.examDate)}</span>
    </div>
    <div class="subj-head-row">
      <div class="subj-icon-big">${esc(stkIcon)}</div>
      <div>
        <h1>${esc(s.enTitle)}</h1>
        <div class="subj-native">${esc(s.nativeSub)}</div>
      </div>
    </div>
    ${pills ? `<div class="syll-pills">${pills}</div>` : ""}
  </section>

  <nav class="tabs-4" style="--c:${s.color||'#2563EB'};">
    <button class="tab-btn ${state.tab==='learn'?'active':''}" onclick="setTab('learn')">📖 Learn &amp; Story</button>
    <button class="tab-btn ${state.tab==='games'?'active':''}" onclick="setTab('games')">🎮 Fun Games <span class="tab-cnt">${gDone}/3</span></button>
    <button class="tab-btn ${state.tab==='test'?'active':''}" onclick="setTab('test')">☑️ Mock Test <span class="tab-cnt">10Q</span></button>
    <button class="tab-btn ${state.tab==='pdfs'?'active':''}" onclick="setTab('pdfs')">📄 School PDFs</button>
  </nav>
  ${body}`;
}

function render() {
  const root = document.getElementById("app");
  root.innerHTML = `${renderTopbar()}<main class="wrap">${state.view === "home" ? renderHome() : renderSubject()}<div class="foot-note">Shuriye Junior’s Learning World • Grade 2 (January 2027) • Made with ❤️ for joyful learning</div></main>${renderDateModal()}`;
}

render();
</script>
</body>
</html>
"""


def main() -> None:
    enrich_term2_subjects()
    manifest = build_audio_manifest()
    validate_data(manifest)

    AUDIO_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    AUDIO_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {AUDIO_MANIFEST} ({len(manifest)} young-boy audio clips)")

    terms_json = json.dumps(TERMS_DATA, ensure_ascii=False)
    html = HTML_TEMPLATE.replace("__TERMS_JSON__", terms_json)
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {INDEX_HTML} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
