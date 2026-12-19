#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds Version 3 of the Grade 2 Interactive Study Web App:
  "Illustrated January 2027 Exam Adventure"
- Official January 2027 Syllabus & Date Sheet (14/01/27 -> 25/01/27)
- Illustrated Hero Banner + Collectible 8-Sticker Shelf + Visual Exam Roadmap
- 6 Interactive Tabs per Subject:
    1. 🎨 Story & Picture Lab (custom artwork + 8 tailored interactive Mini-Labs + audio notes)
    2. 🃏 Picture Flashcards (Somali hints + fresh Neural MP3 audio)
    3. 🎮 Fun Mini-Games (Memory Pair Match + Tap & Build Puzzle)
    4. 📝 School Worksheets (interactive MCQ + forgiving fill + write)
    5. 🏆 Quick Star Quiz (gamified with 🔥 Streak Flame combo)
    6. ✍️ Written Exam (20 marks + timer + Model Answers + Parent Marking)
"""

import json
from pathlib import Path
from data_term1 import TERM1_DATE_SHEET, TERM1_NOTE_CLIPS, TERM1_SUBJECTS
from data_term2 import TERM2_DATE_SHEET, TERM2_NOTE_CLIPS, TERM2_SUBJECTS

OUT_DIR = Path("/Users/mac/Xasharadii Ciyaalka /Interactive Study App")
INDEX_HTML = OUT_DIR / "index.html"
AUDIO_MANIFEST = Path("/Users/mac/.gemini/antigravity/brain/d95fc7b7-30c8-49c9-8e59-8cb2ca5a3a65/scratch/audio_manifest.json")

TERMS_DATA = {
    "term1": {
        "label": "Term 1 — Half-Yearly",
        "short": "📘 Term 1",
        "pdfHref": "../Exam%20Prep%20Book/Grade2_Term1_All_Worksheets_BW_A4.pdf",
        "dateSheet": TERM1_DATE_SHEET,
        "subjects": TERM1_SUBJECTS,
    },
    "term2": {
        "label": "January 2027 Monthly Test",
        "short": "🎯 Jan 2027 Exam",
        "pdfHref": "../Exam%20Prep%20Book/Grade2_Term2_All_Worksheets_BW_A4.pdf",
        "dateSheet": TERM2_DATE_SHEET,
        "subjects": TERM2_SUBJECTS,
    },
}


def build_audio_manifest() -> list:
    manifest = list(TERM1_NOTE_CLIPS) + list(TERM2_NOTE_CLIPS)
    for term_key, tdata in TERMS_DATA.items():
        for s in tdata["subjects"]:
            for i, fc in enumerate(s["flashcards"]):
                # Use fresh jan27_ keys for Term 2 so stale cached audio is never reused
                key = f"fc_jan27_{s['id']}_{i}" if term_key == "term2" else f"fc_t1_{s['id']}_{i}"
                fc["audioKey"] = key
                manifest.append({
                    "key": key,
                    "voice": s["voice"],
                    "text": fc.get("speak") or fc["a"],
                })
    return manifest


def validate_data() -> None:
    for term_key, tdata in TERMS_DATA.items():
        subjs = tdata["subjects"]
        assert len(subjs) == 8, f"{term_key} expected 8 subjects"
        for s in subjs:
            sid = f"{term_key}:{s['id']}"
            assert len(s["flashcards"]) >= 10, f"{sid} needs >=10 flashcards"
            for i, fc in enumerate(s["flashcards"]):
                assert fc.get("so", "").strip(), f"{sid} fc[{i}] missing so"
                assert fc.get("audioKey", "").strip(), f"{sid} fc[{i}] missing audioKey"
            assert len(s["worksheets"]) >= 2, f"{sid} needs >=2 worksheets"
            for wi, ws in enumerate(s["worksheets"]):
                assert len(ws["items"]) >= 4, f"{sid} ws[{wi}] too short"
                for ii, it in enumerate(ws["items"]):
                    if it["type"] == "mcq":
                        assert 0 <= it["ans"] < len(it["opts"]), f"{sid} ws[{wi}][{ii}] invalid ans"
                    elif it["type"] == "fill":
                        assert it.get("answers"), f"{sid} ws[{wi}][{ii}] missing answers"
                    elif it["type"] == "write":
                        assert it.get("model", "").strip(), f"{sid} ws[{wi}][{ii}] missing model"
            assert len(s["practice"]) == 10, f"{sid} needs 10 practice questions"
            for idx, q in enumerate(s["practice"]):
                assert 0 <= q["ans"] < len(q["opts"]), f"{sid} practice[{idx}] invalid ans"
                assert q["exp"].strip(), f"{sid} practice[{idx}] empty exp"
            we = s["writtenExam"]
            total_m = sum(float(it["marks"]) for sec in we["sections"] for it in sec["items"])
            assert abs(total_m - we["totalMarks"]) < 0.01, f"{sid} exam marks sum {total_m} != {we['totalMarks']}"
            if term_key == "term2":
                assert s.get("image") and (OUT_DIR / s["image"]).exists(), f"{sid} missing image {s.get('image')}"
                assert len(s.get("memoryPairs", [])) >= 6, f"{sid} needs >=6 memoryPairs"
                assert len(s.get("builderItems", [])) >= 4, f"{sid} needs >=4 builderItems"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><text y='26' font-size='26'>%F0%9F%9A%80</text></svg>">
<title>Grade 2 Exam Adventure — January 2027</title>
<style>
:root {
  --bg: #FFFDF7;
  --card: #FFFFFF;
  --text: #1E293B;
  --muted: #64748B;
  --border: #E2E8F0;
  --primary: #2563EB;
  --primary-soft: #EFF6FF;
  --sun: #F59E0B;
  --sun-soft: #FEF3C7;
  --good: #16A34A;
  --good-bg: #DCFCE7;
  --bad: #DC2626;
  --bad-bg: #FEE2E2;
  --font-ltr: ui-rounded, 'SF Pro Rounded', 'Nunito', 'Helvetica Neue', Arial, sans-serif;
  --font-rtl: 'Geeza Pro', 'SF Arabic', 'Al Bayan', Arial, sans-serif;
  --shadow: 0 8px 24px rgba(30, 41, 59, 0.07);
  --shadow-lg: 0 14px 32px rgba(30, 41, 59, 0.12);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  background-image: radial-gradient(#FDE68A 0.8px, transparent 0.8px);
  background-size: 28px 28px;
  color: var(--text);
  font-family: var(--font-ltr);
  line-height: 1.5;
  min-height: 100vh;
}
button { font-family: inherit; cursor: pointer; border: none; background: none; }
img { max-width: 100%; display: block; }

.so-hint {
  display: inline-block;
  direction: ltr;
  unicode-bidi: isolate;
  text-align: left;
  background: #FEF9C3;
  border: 1px solid #FDE047;
  color: #713F12;
  font-family: var(--font-ltr);
  font-size: 0.8em;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 10px;
  margin-inline-start: 4px;
  line-height: 1.35;
}
.so-card-box {
  margin-top: 10px;
  direction: ltr;
  unicode-bidi: isolate;
  background: #FEF9C3;
  border: 1.5px solid #FACC15;
  color: #713F12;
  font-family: var(--font-ltr);
  font-size: 0.94rem;
  font-weight: 700;
  padding: 8px 12px;
  border-radius: 12px;
  max-width: 96%;
  line-height: 1.4;
}
body.hide-somali .so-hint,
body.hide-somali .so-card-box { display: none !important; }

/* Top Bar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(255,253,247,0.96);
  backdrop-filter: blur(10px);
  border-bottom: 2px solid #F1E8D0;
  padding: 10px 16px;
}
.topbar-inner {
  max-width: 1140px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 1.15rem;
  font-weight: 900;
  color: #1E293B;
}
.brand-dot {
  width: 34px; height: 34px; border-radius: 12px;
  background: linear-gradient(135deg, #2563EB, #7C3AED);
  color: #fff; display: grid; place-items: center; font-size: 1.1rem;
  box-shadow: 0 4px 10px rgba(37,99,235,0.28);
}
.top-controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}
.term-switcher {
  display: inline-flex;
  background: #F1F5F9;
  border-radius: 999px;
  padding: 3px;
  border: 1.5px solid var(--border);
}
.term-pill {
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 0.84rem;
  font-weight: 800;
  color: #475569;
  transition: all 0.2s;
}
.term-pill.active {
  background: #2563EB;
  color: #fff;
  box-shadow: 0 2px 8px rgba(37,99,235,0.3);
}
.chip-btn {
  padding: 6px 11px;
  border-radius: 999px;
  background: #fff;
  border: 1.5px solid var(--border);
  font-size: 0.82rem;
  font-weight: 800;
  color: #334155;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  transition: transform 0.15s, border-color 0.15s;
}
.chip-btn:hover { transform: translateY(-1px); border-color: #93C5FD; }
.chip-btn.so-on { background: #FEF9C3; border-color: #FACC15; color: #713F12; }
.stars-pill {
  background: linear-gradient(135deg, #FEF08A, #FDE047);
  border: 1.5px solid #EAB308;
  color: #713F12;
  padding: 5px 12px;
  border-radius: 999px;
  font-weight: 900;
  font-size: 0.88rem;
}

.wrap { max-width: 1140px; margin: 0 auto; padding: 18px 16px 60px; }

/* Hero Banner */
.hero-card {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 18px;
  background: linear-gradient(135deg, #EFF6FF 0%, #FFFBEB 55%, #F0FDF4 100%);
  border: 2.5px solid #DBEAFE;
  border-radius: 26px;
  padding: 20px;
  box-shadow: var(--shadow);
  align-items: center;
  margin-bottom: 22px;
}
@media (max-width: 800px) { .hero-card { grid-template-columns: 1fr; } }
.hero-img-box {
  border-radius: 20px;
  overflow: hidden;
  border: 3px solid #fff;
  box-shadow: var(--shadow);
  background: #BAE6FD;
}
.hero-img-box img { width: 100%; height: auto; object-fit: cover; }
.hero-badge {
  display: inline-block;
  background: #DBEAFE;
  color: #1D4ED8;
  font-weight: 900;
  font-size: 0.8rem;
  padding: 4px 12px;
  border-radius: 999px;
  margin-bottom: 8px;
}
.hero-title {
  font-size: clamp(1.5rem, 3vw, 2.2rem);
  font-weight: 900;
  margin: 0 0 8px;
  line-height: 1.18;
  color: #0F172A;
}
.hero-sub { color: #475569; margin: 0 0 14px; font-weight: 600; font-size: 0.98rem; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
.primary-btn {
  background: linear-gradient(135deg, #2563EB, #4F46E5);
  color: #fff;
  font-weight: 900;
  font-size: 0.96rem;
  padding: 11px 20px;
  border-radius: 14px;
  box-shadow: 0 6px 16px rgba(37,99,235,0.3);
  transition: transform 0.15s;
}
.primary-btn:hover { transform: translateY(-2px); }
.secondary-btn {
  background: #fff;
  border: 2px solid var(--border);
  color: #334155;
  font-weight: 800;
  font-size: 0.92rem;
  padding: 10px 16px;
  border-radius: 14px;
  transition: transform 0.15s, border-color 0.15s;
}
.secondary-btn:hover { transform: translateY(-1px); border-color: #93C5FD; }

/* Collectible Sticker Shelf */
.sticker-shelf {
  margin-top: 14px;
  background: rgba(255,255,255,0.85);
  border: 2px dashed #FCD34D;
  border-radius: 16px;
  padding: 8px 12px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}
.sticker-label { font-size: 0.8rem; font-weight: 900; color: #92400E; margin-right: 4px; }
.sticker-slot {
  width: 36px; height: 36px;
  border-radius: 12px;
  background: #F1F5F9;
  border: 1.5px solid #CBD5E1;
  display: grid; place-items: center;
  font-size: 1.25rem;
  filter: grayscale(1) opacity(0.38);
  transition: transform 0.2s, filter 0.2s;
}
.sticker-slot.unlocked {
  filter: none;
  background: #FEF9C3;
  border-color: #FACC15;
  transform: scale(1.06);
  box-shadow: 0 3px 8px rgba(234,179,8,0.3);
}

/* Visual Exam Schedule Roadmap */
.section-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin: 22px 0 12px;
}
.section-head h2 { margin: 0; font-size: 1.28rem; font-weight: 900; }
.roadmap-row {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 24px;
}
@media (max-width: 900px) { .roadmap-row { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 500px) { .roadmap-row { grid-template-columns: minmax(0, 1fr); } }
.road-card {
  position: relative;
  min-width: 0;
  overflow: hidden;
  background: #fff;
  border: 2px solid var(--border);
  border-radius: 18px;
  padding: 12px;
  display: flex;
  align-items: center;
  gap: 10px;
  text-align: left;
  box-shadow: 0 4px 12px rgba(15,23,42,0.05);
  transition: transform 0.18s, box-shadow 0.18s, border-color 0.18s;
}
.road-card:hover { transform: translateY(-3px); box-shadow: var(--shadow); border-color: var(--c, #2563EB); }
.road-thumb {
  width: 56px; height: 56px; border-radius: 14px; overflow: hidden; flex-shrink: 0;
  border: 2px solid #fff; box-shadow: 0 2px 6px rgba(0,0,0,0.1); background: #F1F5F9;
  display: grid; place-items: center; font-size: 1.5rem;
}
.road-thumb img { width: 100%; height: 100%; object-fit: cover; }
.road-meta { flex: 1; min-width: 0; }
.road-date {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 900;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--soft, #EFF6FF);
  color: var(--c, #2563EB);
  margin-bottom: 3px;
}
.road-title { font-weight: 900; font-size: 0.94rem; color: #0F172A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.road-topic { font-size: 0.74rem; color: #64748B; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

/* Subject Cards Grid */
.filter-row { display: flex; flex-wrap: wrap; gap: 6px; }
.filter-pill {
  padding: 6px 13px; border-radius: 999px; font-weight: 800; font-size: 0.84rem;
  background: #fff; border: 1.5px solid var(--border); color: #475569;
}
.filter-pill.active { background: #1E293B; color: #fff; border-color: #1E293B; }

.subj-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 18px;
}
.subj-card {
  background: #fff;
  border: 2.5px solid var(--b, var(--border));
  border-radius: 22px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  text-align: left;
  box-shadow: var(--shadow);
  transition: transform 0.18s, box-shadow 0.18s;
}
.subj-card:hover { transform: translateY(-4px); box-shadow: var(--shadow-lg); }
.subj-art {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 10;
  overflow: hidden;
  background: var(--soft, #F1F5F9);
}
.subj-art img { width: 100%; height: 100%; object-fit: cover; }
.subj-date-badge {
  position: absolute;
  top: 10px; left: 10px;
  background: rgba(255,255,255,0.95);
  color: var(--c, #1E293B);
  font-weight: 900;
  font-size: 0.78rem;
  padding: 4px 10px;
  border-radius: 999px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.12);
}
.subj-body { padding: 14px; display: flex; flex-direction: column; flex: 1; }
.subj-title { font-size: 1.12rem; font-weight: 900; margin: 0 0 4px; color: #0F172A; }
.subj-sub { font-size: 0.84rem; color: #64748B; margin: 0 0 10px; }
.pill-list { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 12px; }
.topic-pill {
  font-size: 0.72rem; font-weight: 800; padding: 3px 8px; border-radius: 8px;
  background: var(--soft, #F1F5F9); color: var(--c, #334155); border: 1px solid var(--b, #E2E8F0);
}
.star-badges { margin-top: auto; display: flex; flex-wrap: wrap; gap: 4px; }
.sbadge {
  font-size: 0.72rem; font-weight: 800; padding: 3px 7px; border-radius: 8px;
  background: #F1F5F9; color: #64748B;
}
.sbadge.done { background: #DCFCE7; color: #166534; }

/* Inside Subject View */
.subj-hero {
  display: grid;
  grid-template-columns: 1fr 280px;
  gap: 16px;
  align-items: center;
  background: #fff;
  border: 2.5px solid var(--b, var(--border));
  border-radius: 24px;
  padding: 18px;
  box-shadow: var(--shadow);
  margin-bottom: 14px;
}
@media (max-width: 720px) { .subj-hero { grid-template-columns: 1fr; } }
.subj-hero-art { border-radius: 18px; overflow: hidden; aspect-ratio: 16 / 10; border: 2px solid #fff; box-shadow: 0 4px 12px rgba(0,0,0,0.08); }
.subj-hero-art img { width: 100%; height: 100%; object-fit: cover; }

.tabs-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-bottom: 16px;
}
.tab-btn {
  padding: 9px 14px;
  border-radius: 14px;
  background: #fff;
  border: 2px solid var(--border);
  font-weight: 800;
  font-size: 0.88rem;
  color: #334155;
  transition: all 0.15s;
}
.tab-btn.active {
  background: var(--c, #2563EB);
  border-color: var(--c, #2563EB);
  color: #fff;
  box-shadow: 0 4px 12px rgba(37,99,235,0.25);
}

.panel-card {
  background: #fff;
  border: 2px solid var(--border);
  border-radius: 22px;
  padding: 20px;
  box-shadow: var(--shadow);
}
.notes-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 14px; margin-bottom: 16px; }
.note-card {
  background: #FFFDF9;
  border: 2px solid var(--border);
  border-radius: 18px;
  padding: 15px;
}
.note-card h3 { margin: 0 0 8px; font-size: 1.05rem; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; }
.note-card ul, .note-card ol { margin: 0; padding-inline-start: 18px; }
.note-card li { margin-bottom: 6px; }
.rtl { direction: rtl; text-align: right; font-family: var(--font-rtl); }

.play-btn {
  background: #EFF6FF;
  border: 1.5px solid #93C5FD;
  color: #1D4ED8;
  font-size: 0.8rem;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 999px;
}

/* Interactive Mini-Lab Box */
.lab-box {
  background: linear-gradient(135deg, #F0F9FF, #FFFBEB);
  border: 2.5px dashed #60A5FA;
  border-radius: 22px;
  padding: 18px;
  margin-bottom: 18px;
}
.lab-title { margin: 0 0 4px; font-size: 1.12rem; font-weight: 900; color: #0F172A; }
.lab-sub { margin: 0 0 12px; font-size: 0.88rem; color: #475569; font-weight: 600; }
.lab-btn-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0; }
.lab-chip {
  padding: 8px 14px; border-radius: 12px; background: #fff; border: 2px solid #CBD5E1;
  font-weight: 800; font-size: 0.9rem; color: #1E293B; transition: all 0.15s;
}
.lab-chip:hover { border-color: #2563EB; transform: translateY(-1px); }
.lab-chip.selected { background: #2563EB; border-color: #2563EB; color: #fff; }
.lab-chip.good { background: #DCFCE7; border-color: #16A34A; color: #166534; }
.lab-chip.bad { background: #FEE2E2; border-color: #DC2626; color: #991B1B; }
.lab-feedback {
  background: #fff; border: 1.5px solid #CBD5E1; border-radius: 14px; padding: 10px 14px;
  font-weight: 800; color: #1E293B; margin-top: 8px;
}

/* Data Handling Shape Sorter */
.sort-tray {
  display: flex; flex-wrap: wrap; gap: 10px; background: #fff; padding: 12px;
  border-radius: 16px; border: 2px solid #E2E8F0; min-height: 64px;
}
.sort-item {
  padding: 8px 12px; border-radius: 12px; font-weight: 800; font-size: 0.9rem;
  border: 2px solid #E2E8F0; background: #F8FAFC; transition: all 0.2s;
}
.sort-item.highlight { background: #FEF9C3; border-color: #EAB308; transform: scale(1.08); box-shadow: 0 4px 10px rgba(234,179,8,0.28); }
.sort-item.dim { opacity: 0.25; }

/* Flashcards */
.fc-stage { perspective: 1000px; max-width: 560px; margin: 0 auto 14px; }
.fc-card {
  position: relative;
  width: 100%;
  min-height: 260px;
  border-radius: 24px;
  background: #fff;
  border: 3px solid var(--b, #BFDBFE);
  box-shadow: var(--shadow-lg);
  padding: 24px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  cursor: pointer;
  transition: transform 0.2s;
}
.fc-card:hover { transform: scale(1.015); }
.fc-side-tag { font-size: 0.78rem; font-weight: 900; color: #64748B; text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 10px; }
.fc-main { font-size: 1.45rem; font-weight: 900; color: #0F172A; }
.fc-nav { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 10px; }

/* Mini-Games */
.game-switch { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.mem-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  max-width: 720px;
  margin: 0 auto;
}
@media (max-width: 600px) { .mem-grid { grid-template-columns: repeat(3, 1fr); } }
.mem-card {
  min-height: 92px;
  border-radius: 16px;
  background: linear-gradient(135deg, #2563EB, #4F46E5);
  color: #fff;
  font-weight: 800;
  font-size: 0.88rem;
  padding: 10px;
  display: grid;
  place-items: center;
  text-align: center;
  box-shadow: 0 4px 10px rgba(37,99,235,0.2);
  transition: transform 0.15s, background 0.15s;
}
.mem-card:hover { transform: translateY(-2px); }
.mem-card.open { background: #FFFBEB; color: #0F172A; border: 2.5px solid #F59E0B; }
.mem-card.matched { background: #DCFCE7; color: #166534; border: 2.5px solid #16A34A; cursor: default; }

.build-slots {
  min-height: 62px;
  background: #F8FAFC;
  border: 2.5px dashed #60A5FA;
  border-radius: 16px;
  padding: 10px;
  display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
  margin: 12px 0;
}
.tile-pool {
  display: flex; flex-wrap: wrap; gap: 8px; margin: 12px 0;
}
.tile-btn {
  padding: 9px 14px; border-radius: 12px; font-weight: 900; font-size: 0.94rem;
  background: #EFF6FF; border: 2px solid #60A5FA; color: #1E3A8A;
  box-shadow: 0 3px 0 #93C5FD;
}
.tile-btn.placed { background: #FEF9C3; border-color: #EAB308; color: #713F12; box-shadow: 0 3px 0 #FDE047; }

/* Worksheets & Written Exam */
.ws-pills { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.q-box {
  background: #FFFDF9;
  border: 2px solid var(--border);
  border-radius: 16px;
  padding: 14px;
  margin-bottom: 12px;
}
.q-box.correct { background: var(--good-bg); border-color: var(--good); }
.q-box.wrong { background: var(--bad-bg); border-color: var(--bad); }
.q-label { font-weight: 800; font-size: 1rem; margin-bottom: 8px; color: #0F172A; }
.opts-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 6px; }
.opt-btn {
  padding: 8px 14px; border-radius: 12px; border: 2px solid var(--border);
  background: #fff; font-weight: 800; color: #334155; font-size: 0.92rem;
}
.opt-btn.picked { background: #DBEAFE; border-color: #2563EB; color: #1E3A8A; }
.opt-btn.right { background: var(--good-bg); border-color: var(--good); color: #166534; }
.opt-btn.wrong { background: var(--bad-bg); border-color: var(--bad); color: #991B1B; }
.fill-input, .write-area {
  width: 100%; font-family: inherit; font-size: 0.98rem; font-weight: 700;
  border: 2px solid #CBD5E1; border-radius: 12px; padding: 9px 12px; background: #fff;
}
.fill-input:focus, .write-area:focus { outline: none; border-color: #2563EB; }
.write-area { min-height: 76px; resize: vertical; }
.model-box {
  margin-top: 8px; background: #F0FDF4; border: 1.5px solid #86EFAC;
  border-radius: 12px; padding: 8px 12px; font-size: 0.9rem; color: #166534; font-weight: 700;
}
.streak-pill {
  background: #FFEDD5; border: 1.5px solid #FB923C; color: #9A3412;
  padding: 4px 12px; border-radius: 999px; font-weight: 900; font-size: 0.88rem;
}

/* Modal */
.modal-backdrop {
  position: fixed; inset: 0; background: rgba(15,23,42,0.52);
  display: none; align-items: center; justify-content: center; z-index: 60; padding: 16px;
}
.modal-backdrop.open { display: flex; }
.modal-card {
  background: #fff; border-radius: 22px; max-width: 680px; width: 100%;
  max-height: 86vh; overflow-y: auto; padding: 20px; box-shadow: var(--shadow-lg);
}
table.sched-table { width: 100%; border-collapse: collapse; margin-top: 10px; }
table.sched-table th, table.sched-table td { border-bottom: 1px solid #E2E8F0; padding: 9px 8px; text-align: left; }

#confetti-canvas { position: fixed; inset: 0; pointer-events: none; z-index: 100; }
@media print { .topbar, .tabs-bar, .no-print { display: none !important; } body { background: #fff; } .panel-card { box-shadow: none; border: 1px solid #ccc; } }
</style>
</head>
<body>
<canvas id="confetti-canvas"></canvas>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <div class="brand-dot">🚀</div>
      <span>Grade 2 Exam Adventure</span>
    </div>
    <div class="top-controls">
      <div class="term-switcher">
        <button class="term-pill" id="pill-term1" onclick="setTerm('term1')">📘 Term 1</button>
        <button class="term-pill" id="pill-term2" onclick="setTerm('term2')">🎯 Jan 2027 Exam</button>
      </div>
      <button class="chip-btn" onclick="openSchedule()">📅 Date Sheet</button>
      <a class="chip-btn" id="pdf-link" href="../Exam%20Prep%20Book/Grade2_Term2_All_Worksheets_BW_A4.pdf" target="_blank">📄 PDFs</a>
      <button class="chip-btn" id="somali-btn" onclick="toggleSomali()">🇸🇴 Somali: ON</button>
      <button class="chip-btn" id="sound-btn" onclick="toggleSound()">🔊 Sound</button>
      <button class="chip-btn" id="name-chip" onclick="editName()">👤 Student</button>
      <div class="stars-pill" id="stars-badge">⭐ 0 / 40</div>
    </div>
  </div>
</header>

<main class="wrap" id="app"></main>

<div class="modal-backdrop" id="schedule-modal" onclick="if(event.target===this)closeSchedule()">
  <div class="modal-card">
    <div style="display:flex;justify-content:space-between;align-items:center;">
      <h2 id="schedule-modal-title" style="margin:0;">📅 Exam Date Sheet</h2>
      <button class="chip-btn" onclick="closeSchedule()">✕ Close</button>
    </div>
    <table class="sched-table">
      <thead><tr><th>Date &amp; Day</th><th>Subject</th><th>Syllabus / Action</th></tr></thead>
      <tbody id="schedule-tbody"></tbody>
    </table>
  </div>
</div>

<script>
const TERMS = __TERMS_JSON__;
const STORAGE_KEY = "g2_exam_studio_2027_v3";

let state = {
  term: "term2",
  studentName: "Explorer",
  somaliOn: true,
  soundOn: true,
  filter: "all",
  stars: {},
  examScores: {}
};
try {
  const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
  if (saved) state = Object.assign(state, saved);
} catch (e) {}

function saveState() { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {} }
function currentTermData() { return TERMS[state.term] || TERMS.term2; }
function subjKey(id) { return state.term + "_" + id; }

let currentSubjectId = null;
let currentTab = "notes";
let activeWsIdx = 0, wsInputs = {}, wsChecked = false;
let fcIndex = 0, fcFlipped = false, fcOrder = [];
let prIndex = 0, prAnswers = {}, prScore = 0, prStreak = 0, prBestStreak = 0;
let examAnswers = {}, examWriteMarks = {}, examSubmitted = false, examSeconds = 0, examTimer = null;

// Mini-Game state
let gameMode = "memory"; // memory | builder
let memCards = [], memOpen = [], memMatched = 0, memMoves = 0, memLock = false;
let bldIdx = 0, bldPool = [], bldPlaced = [], bldChecked = null;

// Mini-Lab state
let mathJumps = 4, mathStep = 3, mathSortMode = "all";
let sciPopped = false, sciSelectedRock = "Diamond";
let tuxSelected = "Toolbar";
let arSelectedMub = 0, arFeedback = "";
let enTimePick = "at", enProcStep = 0;
let tasbihCount = [0, 0, 0];
let sstSortPicked = {};

let currentAudio = null;
function stopAllSpeech() {
  if (currentAudio) { try { currentAudio.pause(); currentAudio.currentTime = 0; } catch (e) {} currentAudio = null; }
}
function speakKey(key) {
  stopAllSpeech();
  const a = new Audio("audio/" + key + ".mp3");
  currentAudio = a;
  a.play().catch(() => {});
}

function normalizeAnswer(str) {
  let s = String(str || "").trim().toLowerCase();
  s = s.replace(/[\u064B-\u065F\u0670\u0640]/g, "");
  s = s.replace(/[٠-٩]/g, d => "٠١٢٣٤٥٦٧٨٩".indexOf(d));
  s = s.replace(/[أإآ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه");
  s = s.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  s = s.replace(/^[.,!?;:'"«»()]+|[.,!?;:'"«»()]+$/g, "");
  return s.replace(/\s+/g, " ");
}
function isFillMatch(u, arr) {
  const nu = normalizeAnswer(u);
  if (!nu) return false;
  return (arr || []).some(a => normalizeAnswer(a) === nu);
}
function esc(t) {
  return String(t || "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}

let audioCtx = null;
function playTone(isGood) {
  if (!state.soundOn) return;
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    if (!audioCtx) audioCtx = new Ctx();
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator(), g = audioCtx.createGain();
    osc.connect(g); g.connect(audioCtx.destination);
    if (isGood) {
      osc.type = "sine"; osc.frequency.setValueAtTime(523, now);
      osc.frequency.exponentialRampToValueAtTime(880, now + 0.14);
      g.gain.setValueAtTime(0.13, now); g.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
      osc.start(now); osc.stop(now + 0.25);
    } else {
      osc.type = "triangle"; osc.frequency.setValueAtTime(240, now);
      osc.frequency.exponentialRampToValueAtTime(160, now + 0.18);
      g.gain.setValueAtTime(0.11, now); g.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      osc.start(now); osc.stop(now + 0.22);
    }
  } catch (e) {}
}
function launchConfetti() {
  const c = document.getElementById("confetti-canvas");
  const ctx = c.getContext("2d");
  c.width = window.innerWidth; c.height = window.innerHeight;
  const cols = ["#2563EB","#EC4899","#16A34A","#F59E0B","#7C3AED","#0EA5E9"];
  const pts = Array.from({length: 80}, () => ({
    x: Math.random()*c.width, y: -20 - Math.random()*120,
    vx: (Math.random()-0.5)*4.5, vy: 3 + Math.random()*4,
    s: 6 + Math.random()*6, col: cols[Math.floor(Math.random()*cols.length)], r: Math.random()*360
  }));
  let f = 0;
  function tick() {
    ctx.clearRect(0, 0, c.width, c.height);
    for (const p of pts) {
      p.x += p.vx; p.y += p.vy; p.r += 7;
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r*Math.PI/180);
      ctx.fillStyle = p.col; ctx.fillRect(-p.s/2, -p.s/2, p.s, p.s*0.6); ctx.restore();
    }
    if (++f < 110) requestAnimationFrame(tick);
    else ctx.clearRect(0, 0, c.width, c.height);
  }
  tick();
}

function getSubjStars(id) {
  const st = state.stars[subjKey(id)] || {};
  return (st.nt?1:0)+(st.fc?1:0)+(st.gm?1:0)+(st.ws?1:0)+(st.pr?1:0)+(st.ex?1:0);
}
function getTermStarsCount() {
  let tot = 0;
  for (const s of currentTermData().subjects) {
    const st = state.stars[subjKey(s.id)] || {};
    if (st.fc) tot++; if (st.gm) tot++; if (st.ws) tot++; if (st.pr) tot++; if (st.ex) tot++;
  }
  return tot;
}
function awardStar(subjId, kind) {
  const k = subjKey(subjId);
  if (!state.stars[k]) state.stars[k] = {};
  if (!state.stars[k][kind]) { state.stars[k][kind] = true; saveState(); updateTopBar(); }
}

function updateTopBar() {
  const td = currentTermData();
  document.getElementById("pill-term1").classList.toggle("active", state.term === "term1");
  document.getElementById("pill-term2").classList.toggle("active", state.term === "term2");
  document.getElementById("pdf-link").href = td.pdfHref;
  document.getElementById("name-chip").textContent = "👤 " + (state.studentName || "Explorer");
  document.getElementById("stars-badge").textContent = "⭐ " + getTermStarsCount() + " / 40";
  document.getElementById("sound-btn").textContent = state.soundOn ? "🔊 Sound" : "🔇 Muted";
  const sb = document.getElementById("somali-btn");
  sb.textContent = state.somaliOn ? "🇸🇴 Somali: ON" : "🇸🇴 Somali: OFF";
  sb.classList.toggle("so-on", !!state.somaliOn);
  document.body.classList.toggle("hide-somali", !state.somaliOn);
}

function editName() {
  const n = prompt("Enter student's name:", state.studentName || "Explorer");
  if (n && n.trim()) { state.studentName = n.trim(); saveState(); updateTopBar(); render(); }
}
function toggleSomali() { state.somaliOn = !state.somaliOn; saveState(); updateTopBar(); }
function toggleSound() { state.soundOn = !state.soundOn; saveState(); updateTopBar(); }
function setTerm(t) { stopExamTimer(); stopAllSpeech(); state.term = t; currentSubjectId = null; saveState(); render(); }
function setFilter(f) { state.filter = f; saveState(); render(); }

function openSchedule() {
  const td = currentTermData();
  document.getElementById("schedule-modal-title").textContent = "📅 " + td.label + " Date Sheet";
  document.getElementById("schedule-tbody").innerHTML = td.dateSheet.map(r => `
    <tr>
      <td><strong>${esc(r.date)}</strong><br><span style="color:#64748B;font-size:0.82rem;">${esc(r.day)}</span></td>
      <td><strong>${esc(r.subject)}</strong></td>
      <td><div style="font-size:0.8rem;color:#475569;margin-bottom:4px;">${esc(r.topic || "")}</div>
      <button class="chip-btn" onclick="closeSchedule(); openSubject('${r.id}')">Study &rarr;</button></td>
    </tr>`).join("");
  document.getElementById("schedule-modal").classList.add("open");
}
function closeSchedule() { document.getElementById("schedule-modal").classList.remove("open"); }

function startNextMission() {
  const td = currentTermData();
  for (const s of td.subjects) {
    const st = state.stars[subjKey(s.id)] || {};
    if (!(st.fc && st.gm && st.ws && st.pr && st.ex)) { openSubject(s.id); return; }
  }
  openSubject(td.subjects[0].id);
}

function goHome() { stopExamTimer(); stopAllSpeech(); currentSubjectId = null; render(); window.scrollTo({top:0,behavior:"smooth"}); }
function openSubject(id) {
  stopExamTimer(); stopAllSpeech();
  currentSubjectId = id; currentTab = "notes";
  const s = currentTermData().subjects.find(x => x.id === id);
  activeWsIdx = 0; wsInputs = {}; wsChecked = false;
  fcIndex = 0; fcFlipped = false; fcOrder = s.flashcards.map((_, i) => i);
  prIndex = 0; prAnswers = {}; prScore = 0; prStreak = 0; prBestStreak = 0;
  examAnswers = {}; examWriteMarks = {}; examSubmitted = false; examSeconds = 0;
  initMemoryGame(s); initBuilderGame(s, 0);
  render(); window.scrollTo({top:0,behavior:"smooth"});
}

function switchTab(t) {
  stopExamTimer(); stopAllSpeech();
  currentTab = t;
  if (t === "exam" && !examSubmitted) startExamTimer();
  render();
}
function startExamTimer() {
  stopExamTimer();
  examTimer = setInterval(() => {
    examSeconds++;
    const el = document.getElementById("exam-clock");
    if (el) el.textContent = "⏱ " + String(Math.floor(examSeconds/60)).padStart(2,"0") + ":" + String(examSeconds%60).padStart(2,"0");
  }, 1000);
}
function stopExamTimer() { if (examTimer) { clearInterval(examTimer); examTimer = null; } }

// ==================== MINI-GAME HELPERS ====================
function getMemoryPairsFor(subj) {
  if (subj.memoryPairs && subj.memoryPairs.length >= 6) return subj.memoryPairs.slice(0, 6);
  return subj.flashcards.slice(0, 6).map(fc => ({a: fc.q, b: fc.a}));
}
function initMemoryGame(subj) {
  const pairs = getMemoryPairsFor(subj);
  const deck = [];
  pairs.forEach((p, idx) => {
    deck.push({pid: idx, text: p.a, side: "q"});
    deck.push({pid: idx, text: p.b, side: "a"});
  });
  for (let i = deck.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random()*(i+1));
    [deck[i], deck[j]] = [deck[j], deck[i]];
  }
  memCards = deck.map((c, i) => Object.assign(c, {id: i, open: false, matched: false}));
  memOpen = []; memMatched = 0; memMoves = 0; memLock = false;
}
function flipMemCard(idx) {
  if (memLock || memCards[idx].open || memCards[idx].matched) return;
  memCards[idx].open = true; memOpen.push(idx); render();
  if (memOpen.length === 2) {
    memMoves++;
    const [a, b] = memOpen;
    if (memCards[a].pid === memCards[b].pid && a !== b) {
      memCards[a].matched = memCards[b].matched = true;
      memOpen = []; memMatched++; playTone(true);
      if (memMatched === memCards.length / 2) {
        awardStar(currentSubjectId, "gm"); launchConfetti();
      }
      render();
    } else {
      memLock = true; playTone(false);
      setTimeout(() => {
        memCards[a].open = false; memCards[b].open = false;
        memOpen = []; memLock = false; render();
      }, 680);
    }
  }
}

function getBuilderItemsFor(subj) {
  if (subj.builderItems && subj.builderItems.length >= 1) return subj.builderItems;
  return subj.flashcards.slice(0, 4).map(fc => {
    const words = String(fc.a).split(/\s+/).filter(Boolean).slice(0, 6);
    return { prompt: fc.q, tokens: words.length > 1 ? words : [fc.a], answer: words.length > 1 ? words : [fc.a] };
  });
}
function initBuilderGame(subj, idx) {
  const items = getBuilderItemsFor(subj);
  bldIdx = idx % items.length;
  const arr = items[bldIdx].tokens.slice();
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random()*(i+1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  // Ensure scrambled if possible
  if (arr.length > 1 && arr.join("|") === items[bldIdx].answer.join("|")) arr.reverse();
  bldPool = arr.map((t, i) => ({id: i, text: t, used: false}));
  bldPlaced = []; bldChecked = null;
}
function pickBuilderTile(id) {
  const t = bldPool.find(x => x.id === id);
  if (!t || t.used) return;
  t.used = true; bldPlaced.push(t); bldChecked = null; render();
}
function removeBuilderTile(pos) {
  const t = bldPlaced.splice(pos, 1)[0];
  if (t) t.used = false;
  bldChecked = null; render();
}
function checkBuilderPuzzle() {
  const subj = currentTermData().subjects.find(x => x.id === currentSubjectId);
  const item = getBuilderItemsFor(subj)[bldIdx];
  const ok = bldPlaced.map(x => x.text).join("||") === item.answer.join("||");
  bldChecked = ok; playTone(ok);
  if (ok) { awardStar(currentSubjectId, "gm"); launchConfetti(); }
  render();
}

// ==================== MINI-LAB RENDERERS ====================
function renderMiniLab(subj) {
  const lt = subj.labType;
  if (!lt) return "";
  if (lt === "math_lab") {
    const maxVal = Math.max(20, mathJumps * mathStep);
    const width = 520, stepPx = width / maxVal;
    let ticks = "", arcs = "";
    for (let v = 0; v <= maxVal; v += (maxVal > 30 ? 5 : 1)) {
      const x = 25 + v * stepPx;
      ticks += `<line x1="${x}" y1="68" x2="${x}" y2="76" stroke="#334155" stroke-width="1.5"/>` +
               `<text x="${x}" y="90" text-anchor="middle" font-size="10" fill="#334155">${v}</text>`;
    }
    for (let j = 0; j < mathJumps; j++) {
      const x1 = 25 + j * mathStep * stepPx, x2 = 25 + (j+1) * mathStep * stepPx;
      const mx = (x1 + x2) / 2;
      arcs += `<path d="M${x1},68 Q${mx},20 ${x2},68" fill="none" stroke="#2563EB" stroke-width="2.5"/>` +
              `<text x="${mx}" y="38" text-anchor="middle" font-size="10" font-weight="bold" fill="#1D4ED8">+${mathStep}</text>`;
    }
    const frogX = 25 + mathJumps * mathStep * stepPx;
    const shapes = [
      {label: "🔴 Big Red Circle", color: "red", shape: "circle", size: "big"},
      {label: "🔴 Small Red Square", color: "red", shape: "square", size: "small"},
      {label: "🔵 Big Blue Star", color: "blue", shape: "star", size: "big"},
      {label: "🔵 Small Blue Circle", color: "blue", shape: "circle", size: "small"},
      {label: "🟡 Big Yellow Square", color: "yellow", shape: "square", size: "big"},
      {label: "🔴 Big Red Star", color: "red", shape: "star", size: "big"},
    ];
    const matchFn = s =>
      mathSortMode === "all" ? true :
      mathSortMode === "red" ? s.color === "red" :
      mathSortMode === "circle" ? s.shape === "circle" :
      mathSortMode === "red_big" ? (s.color === "red" && s.size === "big") :
      (s.color === "blue" && s.shape === "star");
    const mCount = shapes.filter(matchFn).length;
    return `
    <div class="lab-box">
      <h3 class="lab-title">🐸 Frog Number Line Hopper + 📊 Data Handling Sorter</h3>
      <p class="lab-sub">Pick jumps to watch the frog multiply on a number line! <span class="so-hint">🇸🇴 Dooro booddooyinka raha si aad u aragto isku-dhufashada</span></p>
      <div class="lab-btn-row">
        <span style="font-weight:900;font-size:0.86rem;">Jumps:</span>
        ${[2,3,4,5].map(n => `<button class="lab-chip ${mathJumps===n?'selected':''}" onclick="mathJumps=${n};playTone(true);render();">${n}</button>`).join("")}
        <span style="font-weight:900;font-size:0.86rem;margin-left:10px;">Jump Size:</span>
        ${[2,3,4,5,6].map(s => `<button class="lab-chip ${mathStep===s?'selected':''}" onclick="mathStep=${s};playTone(true);render();">${s}</button>`).join("")}
      </div>
      <div style="overflow-x:auto;background:#fff;border-radius:16px;padding:8px;border:1.5px solid #BFDBFE;">
        <svg viewBox="0 0 570 102" width="100%" style="max-width:570px;display:block;margin:0 auto;">
          <line x1="25" y1="68" x2="545" y2="68" stroke="#0F172A" stroke-width="2.5"/>
          ${arcs}${ticks}
          <text x="${frogX}" y="64" text-anchor="middle" font-size="22">🐸</text>
        </svg>
        <div style="text-align:center;font-weight:900;color:#1D4ED8;font-size:1.05rem;">
          ${mathJumps} jumps of ${mathStep} = ${mathJumps} &times; ${mathStep} = ${mathJumps * mathStep}!
        </div>
      </div>
      <hr style="border:none;border-top:1.5px dashed #93C5FD;margin:14px 0;">
      <p class="lab-sub" style="margin-bottom:6px;"><strong>Ch. 12 Data Handling Sorter:</strong> Compare 1 attribute vs 2 attributes! <span class="so-hint">🇸🇴 Hal sifo vs Laba sifo</span></p>
      <div class="lab-btn-row">
        <button class="lab-chip ${mathSortMode==='all'?'selected':''}" onclick="mathSortMode='all';render();">Show All (6)</button>
        <button class="lab-chip ${mathSortMode==='red'?'selected':''}" onclick="mathSortMode='red';playTone(true);render();">1 Attr: Red</button>
        <button class="lab-chip ${mathSortMode==='circle'?'selected':''}" onclick="mathSortMode='circle';playTone(true);render();">1 Attr: Circle</button>
        <button class="lab-chip ${mathSortMode==='red_big'?'selected':''}" onclick="mathSortMode='red_big';playTone(true);render();">2 Attr: Big + Red</button>
        <button class="lab-chip ${mathSortMode==='blue_star'?'selected':''}" onclick="mathSortMode='blue_star';playTone(true);render();">2 Attr: Blue + Star</button>
      </div>
      <div class="sort-tray">
        ${shapes.map(s => `<span class="sort-item ${matchFn(s)?(mathSortMode==='all'?'':'highlight'):'dim'}">${s.label}</span>`).join("")}
      </div>
      <div class="lab-feedback">Matched items: <strong>${mCount}</strong> ${mathSortMode==='all'?'(Showing all shapes — tap a filter above!)':(mathSortMode==='red_big'||mathSortMode==='blue_star'?'(Sorting by MORE THAN 1 attribute!)':'(Sorting by 1 attribute)')}</div>
    </div>`;
  }
  if (lt === "science_lab") {
    const rocks = {
      Diamond: "Hardest mineral! Cuts glass & makes shiny jewellery. 🇸🇴 Dheemanku waa macdanta ugu adag.",
      Marble: "Hard white rock used in Sheikh Zayed Grand Mosque! 🇸🇴 Marmar cad oo masjidka lagu qurxiyay.",
      Coal: "Soft black rock used as a fuel for energy. 🇸🇴 Dhuxul-dhagax jilicsan oo shidaal ah.",
      Graphite: "Soft mineral used inside pencil lead! 🇸🇴 Qaybta madow ee qalinka qoriga.",
      Silica: "Found in sand — used to make glass & mirrors. 🇸🇴 Dhalada iyo muraayadaha.",
      Talc: "Very soft mineral used to make talcum powder. 🇸🇴 Budada jidhka lagu mariyo."
    };
    return `
    <div class="lab-box">
      <h3 class="lab-title">🎈 Air Weight Balloon Popper &amp; 💎 Rock Explorer</h3>
      <p class="lab-sub">Click the button to pop one balloon and prove air has weight! <span class="so-hint">🇸🇴 Dillaaci hal buufin si aad u aragto miisaanka hawada</span></p>
      <div style="background:#fff;border-radius:16px;padding:12px;border:1.5px solid #86EFAC;text-align:center;">
        <svg viewBox="0 0 360 120" width="340" style="max-width:100%;margin:0 auto;display:block;">
          <polygon points="180,74 162,108 198,108" fill="#E2E8F0" stroke="#334155" stroke-width="2"/>
          <line x1="70" y1="${sciPopped?88:72}" x2="290" y2="${sciPopped?56:72}" stroke="#0F172A" stroke-width="5" stroke-linecap="round"/>
          <ellipse cx="82" cy="${sciPopped?56:40}" rx="22" ry="28" fill="#3B82F6"/>
          <text x="82" y="${sciPopped?60:44}" text-anchor="middle" font-size="10" fill="#fff" font-weight="bold">AIR</text>
          ${sciPopped
            ? `<text x="278" y="42" text-anchor="middle" font-size="28">💥</text>`
            : `<ellipse cx="278" cy="40" rx="22" ry="28" fill="#EF4444"/><text x="278" y="44" text-anchor="middle" font-size="10" fill="#fff" font-weight="bold">AIR</text>`}
        </svg>
        <div class="lab-btn-row" style="justify-content:center;">
          <button class="primary-btn" style="padding:8px 16px;font-size:0.88rem;" onclick="sciPopped=!sciPopped;playTone(true);render();">${sciPopped ? "🔄 Inflate Again" : "💥 Pop Red Balloon!"}</button>
        </div>
        <div class="lab-feedback">${sciPopped ? "🎉 The BLUE balloon side went DOWN because it still holds air! <strong>Air has weight!</strong>" : "Both balloons are full of air, so the stick is balanced!"}</div>
      </div>
      <div class="lab-btn-row" style="margin-top:12px;">
        ${Object.keys(rocks).map(r => `<button class="lab-chip ${sciSelectedRock===r?'selected':''}" onclick="sciSelectedRock='${r}';playTone(true);render();">💎 ${r}</button>`).join("")}
      </div>
      <div class="lab-feedback"><strong>${sciSelectedRock}:</strong> ${rocks[sciSelectedRock]}</div>
    </div>`;
  }
  if (lt === "tux_window") {
    const parts = {
      "Toolbar": "LEFT side: holds Paint, Stamp, Lines, Shapes (Rotation!), Text, Fill, Magic, Eraser, Undo & Quit. 🇸🇴 Dhinaca bidix ee qalabka.",
      "Drawing Canvas": "CENTER big blank area where you draw, stamp stickers, and paint rainbows! 🇸🇴 Meesha dhexe ee lagu sawiro.",
      "Selector": "RIGHT side: shows brush sizes, stamps, or Magic effects for your tool. 🇸🇴 Dhinaca midig ee burushyada.",
      "Colors Palette": "BOTTOM row: tap any color circle to change your brush color! 🇸🇴 Baarka midabbada.",
      "Help Area": "VERY BOTTOM: Tux the Penguin shows friendly tips! 🇸🇴 Tilmaamaha Tux ee hoose."
    };
    return `
    <div class="lab-box">
      <h3 class="lab-title">🐧 Clickable Tux Paint Window Explorer</h3>
      <p class="lab-sub">Tap any part of Tux Paint below to see what it does! <span class="so-hint">🇸🇴 Taabo qayb kasta oo Tux Paint ah</span></p>
      <div style="display:grid;grid-template-columns:100px 1fr 100px;gap:6px;background:#E2E8F0;padding:8px;border-radius:16px;">
        <button class="lab-chip ${tuxSelected==='Toolbar'?'selected':''}" style="min-height:110px;" onclick="tuxSelected='Toolbar';playTone(true);render();">🧰<br>Toolbar</button>
        <button class="lab-chip ${tuxSelected==='Drawing Canvas'?'selected':''}" style="min-height:110px;" onclick="tuxSelected='Drawing Canvas';playTone(true);render();">🎨<br>Drawing Canvas</button>
        <button class="lab-chip ${tuxSelected==='Selector'?'selected':''}" style="min-height:110px;" onclick="tuxSelected='Selector';playTone(true);render();">🖌<br>Selector</button>
        <button class="lab-chip ${tuxSelected==='Colors Palette'?'selected':''}" style="grid-column:1/4;" onclick="tuxSelected='Colors Palette';playTone(true);render();">🔴 🟡 🟢 🔵 🟣 Colors Palette</button>
        <button class="lab-chip ${tuxSelected==='Help Area'?'selected':''}" style="grid-column:1/4;" onclick="tuxSelected='Help Area';playTone(true);render();">🐧 Help Area (Tux Tips)</button>
      </div>
      <div class="lab-feedback"><strong>${tuxSelected}:</strong> ${parts[tuxSelected]}</div>
    </div>`;
  }
  if (lt === "french_colors") {
    const swatches = [
      ["#EF4444", "rouge / rouge", "Red"], ["#3B82F6", "bleu / bleue", "Blue"],
      ["#22C55E", "vert / verte", "Green"], ["#FFFFFF", "blanc / blanche", "White"],
      ["#0F172A", "noir / noire", "Black"], ["#FACC15", "jaune / jaune", "Yellow"],
      ["#EC4899", "rose / rose", "Pink"], ["#78350F", "marron / marron", "Brown (never changes!)"]
    ];
    return `
    <div class="lab-box">
      <h3 class="lab-title">🎨 French Color Swatches (Masculin / Féminin)</h3>
      <p class="lab-sub">Look how adjectives change for feminine nouns (une robe / une gomme)! <span class="so-hint">🇸🇴 Dheddiggu wuxuu qaataa (-e) sida vert → verte</span></p>
      <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;">
        ${swatches.map(([hex,fr,en]) => `
          <div style="background:#fff;border:2px solid #E2E8F0;border-radius:14px;padding:8px;text-align:center;">
            <div style="height:28px;border-radius:10px;background:${hex};border:1px solid #94A3B8;margin-bottom:6px;"></div>
            <div style="font-weight:900;font-size:0.86rem;">${fr}</div>
            <div style="font-size:0.75rem;color:#64748B;">${en}</div>
          </div>`).join("")}
      </div>
    </div>`;
  }
  if (lt === "arabic_mubtada") {
    const rows = [
      {m: "الوَلَدُ", good: "نَشِيطٌ", opts: ["نَشِيطٌ", "نَشِيطَةٌ", "نَشِيطُونَ"], tip: "مفرد مذكر → خبر مفرد مذكر!"},
      {m: "البِنْتُ", good: "مُجْتَهِدَةٌ", opts: ["مُجْتَهِدٌ", "مُجْتَهِدَةٌ", "مُجْتَهِدَانِ"], tip: "مفرد مؤنث → خبر ينتهي بتاء مربوطة (ة)!"},
      {m: "الطَّالِبَانِ", good: "ذَكِيَّانِ", opts: ["ذَكِيٌّ", "ذَكِيَّانِ", "ذَكِيَّاتٌ"], tip: "مثنى → خبر مثنى (-ان)!"},
      {m: "المُعَلِّمُونَ", good: "مُخْلِصُونَ", opts: ["مُخْلِصٌ", "مُخْلِصَةٌ", "مُخْلِصُونَ"], tip: "جمع مذكر → خبر جمع (-ون)!"},
    ];
    const cur = rows[arSelectedMub];
    return `
    <div class="lab-box rtl">
      <h3 class="lab-title">🎯 مُخْتَبَرُ مُطَابَقَةِ الخَبَرِ لِلْمُبْتَدَأِ</h3>
      <p class="lab-sub">اخْتَرِ المُبْتَدَأَ ثُمَّ اضْغَطْ عَلَى الخَبَرِ المُنَاسِبِ! <span class="so-hint">🇸🇴 Dooro khabarka la jaan-qaadaya mubtada-ha</span></p>
      <div class="lab-btn-row">
        ${rows.map((r,i) => `<button class="lab-chip ${arSelectedMub===i?'selected':''}" onclick="arSelectedMub=${i};arFeedback='';render();">${r.m}</button>`).join("")}
      </div>
      <div style="background:#fff;border-radius:16px;padding:12px;border:2px solid #DDD6FE;font-size:1.25rem;font-weight:900;">
        ${cur.m} + <span style="color:#7C3AED;">______</span>
        <div class="lab-btn-row" style="margin-top:8px;">
          ${cur.opts.map(o => `<button class="lab-chip" onclick="const ok=('${o}'==='${cur.good}');arFeedback=ok?'✔ أَحْسَنْتَ! ${cur.m} ${o} — ${cur.tip}':'✖ حَاوِلْ مَرَّةً أُخْرَى!';playTone(ok);render();">${o}</button>`).join("")}
        </div>
      </div>
      ${arFeedback ? `<div class="lab-feedback">${arFeedback}</div>` : ""}
    </div>`;
  }
  if (lt === "english_grammar") {
    const info = {
      at: "AT = exact clock time, noon, night (at 7:00, at night, at lunch time). 🇸🇴 Saacad sax ah ama habeen.",
      on: "ON = days & dates (on Monday, on Friday, on 14th January). 🇸🇴 Maalmaha iyo taariikhaha.",
      in: "IN = months, years, seasons & parts of day (in January, in 2027, in the morning). 🇸🇴 Bilaha, sannadka, iyo subaxa."
    };
    const steps = ["First, cut 2 slices of bread.", "Next, peel and slice a sweet banana.", "Then, put the slices inside the bread.", "Finally, eat your yummy sandwich!"];
    return `
    <div class="lab-box">
      <h3 class="lab-title">⏰ AT / ON / IN Time Explorer &amp; 🥪 Process Steps</h3>
      <div class="lab-btn-row">
        ${["at","on","in"].map(p => `<button class="lab-chip ${enTimePick===p?'selected':''}" onclick="enTimePick='${p}';playTone(true);render();">${p.toUpperCase()}</button>`).join("")}
      </div>
      <div class="lab-feedback">${info[enTimePick]}</div>
      <div style="margin-top:12px;">
        <strong>Describe a Process Step-by-Step:</strong>
        <div class="lab-btn-row">
          <button class="secondary-btn" onclick="enProcStep=(enProcStep+1)%4;playTone(true);render();">Next Step &rarr; (${enProcStep+1}/4)</button>
        </div>
        <div class="lab-feedback">Step ${enProcStep+1}: <strong>${steps[enProcStep]}</strong></div>
      </div>
    </div>`;
  }
  if (lt === "islamic_tasbih") {
    const labels = ["سُبْحَانَ اللهِ (33)", "الحَمْدُ لِلَّهِ (33)", "اللهُ أَكْبَرُ (34)"];
    const maxs = [33, 33, 34];
    const tot = tasbihCount[0] + tasbihCount[1] + tasbihCount[2];
    return `
    <div class="lab-box rtl">
      <h3 class="lab-title">📿 مِسْبَحَةُ السَّيِّدَةِ فَاطِمَةَ التَّفَاعُلِيَّةُ</h3>
      <p class="lab-sub">اضْغَطْ عَلَى كُلِّ ذِكْرٍ لِتُسَبِّحَ كَمَا عَلَّمَ النَّبِيُّ ﷺ! <span class="so-hint">🇸🇴 Riix badhanka si aad u tiriso tasbiixda 33 / 33 / 34</span></p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;">
        ${labels.map((lb,i) => `
          <button class="lab-chip ${tasbihCount[i]>=maxs[i]?'good':''}" style="padding:12px;" onclick="if(tasbihCount[${i}]<${maxs[i]}){tasbihCount[${i}]++;playTone(true);if(tasbihCount[0]+tasbihCount[1]+tasbihCount[2]===100)launchConfetti();render();}">
            <div style="font-size:1rem;">${lb}</div>
            <div style="font-size:1.3rem;margin-top:4px;">${tasbihCount[i]} / ${maxs[i]}</div>
          </button>`).join("")}
      </div>
      <div class="lab-feedback" style="text-align:center;">المَجْمُوعُ: <strong>${tot} / 100</strong> ${tot===100?"🎉 مَا شَاءَ اللهُ!":""}
        <button class="chip-btn" style="margin-inline-start:10px;" onclick="tasbihCount=[0,0,0];render();">↺ Reset</button>
      </div>
    </div>`;
  }
  if (lt === "sst_sorter") {
    const items = [
      {id:"bread", lbl:"🍞 الخُبْزُ وَالمَاءُ", good:"سلعة أساسية"},
      {id:"toy", lbl:"🎮 الأَلْعَابُ", good:"سلعة غير أساسية"},
      {id:"school", lbl:"🏫 المَدْرَسَةُ", good:"خدمة أساسية"},
      {id:"park", lbl:"🎡 المَدِينَةُ التَّرْفِيهِيَّةُ", good:"خدمة غير أساسية"},
    ];
    return `
    <div class="lab-box rtl">
      <h3 class="lab-title">🛒 مُخْتَبَرُ تَصْنِيفِ السِّلَعِ وَالخِدْمَاتِ</h3>
      <p class="lab-sub">صَنِّفْ كُلَّ عُنْصُرٍ! <span class="so-hint">🇸🇴 Kala saar: Alaab/Adeeg asaasi ah ama aan asaasi ahayn</span></p>
      <div style="display:grid;gap:8px;">
        ${items.map(it => `
          <div style="background:#fff;border-radius:14px;padding:10px;border:1.5px solid #99F6E4;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;">
            <strong>${it.lbl}</strong>
            <div style="display:flex;flex-wrap:wrap;gap:5px;">
              ${["سلعة أساسية","سلعة غير أساسية","خدمة أساسية","خدمة غير أساسية"].map(opt => {
                const picked = sstSortPicked[it.id] === opt;
                const cls = picked ? (opt === it.good ? "good" : "bad") : "";
                return `<button class="lab-chip ${cls}" style="padding:4px 9px;font-size:0.78rem;" onclick="sstSortPicked['${it.id}']='${opt}';playTone('${opt}'==='${it.good}');render();">${opt}</button>`;
              }).join("")}
            </div>
          </div>`).join("")}
      </div>
    </div>`;
  }
  return "";
}

// ==================== RENDERERS ====================
function renderHome() {
  const td = currentTermData();
  const isT2 = state.term === "term2";
  const heroArt = isT2 ? "images/img_hero.svg" : "images/img_hero.svg";
  const filtered = td.subjects.filter(s => state.filter === "all" || s.part === state.filter);

  const stickersHtml = td.subjects.map(s => {
    const st = state.stars[subjKey(s.id)] || {};
    const unlocked = !!(st.fc || st.gm || st.ws || st.pr || st.ex);
    const icon = (s.sticker && s.sticker.icon) || "⭐";
    const title = (s.sticker && s.sticker.title) || s.title;
    return `<div class="sticker-slot ${unlocked?'unlocked':''}" title="${esc(title)}">${icon}</div>`;
  }).join("");

  const roadmapHtml = td.dateSheet.map(r => {
    const s = td.subjects.find(x => x.id === r.id) || {};
    const art = r.image || s.image || "";
    const sc = getSubjStars(r.id);
    return `
      <button class="road-card" style="--c:${s.color||'#2563EB'};--soft:${s.softBg||'#EFF6FF'};" onclick="openSubject('${r.id}')">
        <div class="road-thumb">${art ? `<img src="${art}" alt="${esc(r.subject)}">` : (r.icon || "📘")}</div>
        <div class="road-meta">
          <div class="road-date">${esc(r.short || r.date)} • ${esc(r.day.slice(0,3))}</div>
          <div class="road-title">${esc(s.title || r.subject)}</div>
          <div class="road-topic">${esc(r.topic || (s.subtitle || ""))}</div>
        </div>
        <div style="font-weight:900;font-size:0.82rem;color:#B45309;">⭐${sc}</div>
      </button>`;
  }).join("");

  const cardsHtml = filtered.map(s => {
    const st = state.stars[subjKey(s.id)] || {};
    const pills = (s.syllabusPills || [s.subtitle]).slice(0, 3).map(p => `<span class="topic-pill">${esc(p)}</span>`).join("");
    const art = s.image || "images/img_hero.svg";
    const exScore = state.examScores[subjKey(s.id)];
    return `
      <button class="subj-card" style="--c:${s.color};--soft:${s.softBg};--b:${s.border};" onclick="openSubject('${s.id}')">
        <div class="subj-art">
          <img src="${art}" alt="${esc(s.title)}">
          <div class="subj-date-badge">${esc(s.examDay || s.examDate)}</div>
        </div>
        <div class="subj-body">
          <h3 class="subj-title">${esc(s.title)}</h3>
          <p class="subj-sub">${esc(s.subtitle)}</p>
          <div class="pill-list">${pills}</div>
          <div class="star-badges">
            <span class="sbadge ${st.fc?'done':''}">🃏 Cards</span>
            <span class="sbadge ${st.gm?'done':''}">🎮 Game</span>
            <span class="sbadge ${st.ws?'done':''}">📝 WS</span>
            <span class="sbadge ${st.pr?'done':''}">🏆 Quiz</span>
            <span class="sbadge ${st.ex?'done':''}">✍️ ${exScore!=null ? exScore+'/20' : 'Exam'}</span>
          </div>
        </div>
      </button>`;
  }).join("");

  return `
    <section class="hero-card">
      <div>
        <div class="hero-badge">${isT2 ? "🎯 Official Jan 2027 Syllabus • 14–25 Jan" : "📘 Term 1 Half-Yearly Review"}</div>
        <h1 class="hero-title">Hi ${esc(state.studentName)}! Ready for your Grade 2 Adventure? 🌟</h1>
        <p class="hero-sub">Play mini-games, explore interactive labs, listen to clear voices, and practice every worksheet with Somali hints! <span class="so-hint">🇸🇴 Ku baro ciyaar, sawirro &amp; codad!</span></p>
        <div class="hero-actions">
          <button class="primary-btn" onclick="startNextMission()">Next Exam Mission 🚀</button>
          <button class="secondary-btn" onclick="openSchedule()">📅 Full Date Sheet</button>
        </div>
        <div class="sticker-shelf">
          <span class="sticker-label">Sticker Trophy Shelf:</span>
          ${stickersHtml}
        </div>
      </div>
      <div class="hero-img-box">
        <img src="${heroArt}" alt="Grade 2 Exam Adventure Hero">
      </div>
    </section>

    <div class="section-head">
      <h2>🗺️ ${isT2 ? "January 2027 Exam Roadmap (14 Jan → 25 Jan)" : "Term 1 Exam Roadmap"}</h2>
      <span style="font-size:0.86rem;color:#64748B;font-weight:700;">Tap any exam day to start practicing!</span>
    </div>
    <div class="roadmap-row">${roadmapHtml}</div>

    <div class="section-head">
      <h2>📚 Choose a Subject (${filtered.length})</h2>
      <div class="filter-row">
        <button class="filter-pill ${state.filter==='all'?'active':''}" onclick="setFilter('all')">All (8)</button>
        <button class="filter-pill ${state.filter==='ar'?'active':''}" onclick="setFilter('ar')">Arabic Track</button>
        <button class="filter-pill ${state.filter==='en'?'active':''}" onclick="setFilter('en')">English / Math / Sci / CS / Fr</button>
      </div>
    </div>
    <div class="subj-grid">${cardsHtml}</div>
  `;
}

function renderSubject(subj) {
  const art = subj.image || "images/img_hero.svg";
  let body = "";

  if (currentTab === "notes") {
    body = `
      ${renderMiniLab(subj)}
      <div class="panel-card">${subj.notesHtml}</div>
    `;
  } else if (currentTab === "cards") {
    const fc = subj.flashcards[fcOrder[fcIndex] || 0];
    body = `
      <div class="panel-card">
        <div style="text-align:center;margin-bottom:10px;font-weight:800;color:#64748B;">
          Card ${fcIndex + 1} / ${subj.flashcards.length} — Tap card to flip!
        </div>
        <div class="fc-stage">
          <div class="fc-card ${subj.rtl?'rtl':''}" style="--b:${subj.border};" onclick="fcFlipped=!fcFlipped;if(fcFlipped){awardStar('${subj.id}','fc');playTone(true);}render();">
            <div class="fc-side-tag">${fcFlipped ? "✨ Answer" : "❓ Question"}</div>
            <div class="fc-main">${esc(fcFlipped ? fc.a : fc.q)}</div>
            <div class="so-card-box">🇸🇴 ${esc(fc.so)}</div>
          </div>
        </div>
        <div class="fc-nav">
          <button class="secondary-btn" onclick="fcIndex=(fcIndex-1+${subj.flashcards.length})%${subj.flashcards.length};fcFlipped=false;render();">&larr; Prev</button>
          <button class="primary-btn" onclick="speakKey('${fc.audioKey}')">🔊 Listen Audio</button>
          <button class="secondary-btn" onclick="fcOrder.sort(()=>Math.random()-0.5);fcIndex=0;fcFlipped=false;render();">🔀 Shuffle</button>
          <button class="secondary-btn" onclick="fcIndex=(fcIndex+1)%${subj.flashcards.length};fcFlipped=false;render();">Next &rarr;</button>
        </div>
      </div>
    `;
  } else if (currentTab === "games") {
    const wonMem = memMatched === memCards.length / 2 && memCards.length > 0;
    const bItems = getBuilderItemsFor(subj);
    const bi = bItems[bldIdx];
    body = `
      <div class="panel-card">
        <div class="game-switch">
          <button class="tab-btn ${gameMode==='memory'?'active':''}" style="--c:${subj.color};" onclick="gameMode='memory';render();">🧩 Memory Pair Match</button>
          <button class="tab-btn ${gameMode==='builder'?'active':''}" style="--c:${subj.color};" onclick="gameMode='builder';render();">🧱 Tap &amp; Build Puzzle</button>
        </div>
        ${gameMode === "memory" ? `
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <div style="font-weight:800;">Matches: <strong>${memMatched} / ${memCards.length/2}</strong> &bull; Moves: <strong>${memMoves}</strong></div>
            <button class="chip-btn" onclick="initMemoryGame(currentTermData().subjects.find(x=>x.id==='${subj.id}'));render();">↺ New Shuffle</button>
          </div>
          ${wonMem ? `<div class="lab-feedback" style="background:#DCFCE7;border-color:#16A34A;color:#166534;text-align:center;margin-bottom:12px;">🎉 Awesome Job! You matched all pairs and earned the 🎮 Game Star!</div>` : ""}
          <div class="mem-grid">
            ${memCards.map(c => `
              <button class="mem-card ${c.open?'open':''} ${c.matched?'matched':''}" onclick="flipMemCard(${c.id})">
                ${(c.open || c.matched) ? esc(c.text) : "❓"}
              </button>`).join("")}
          </div>
        ` : `
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;margin-bottom:10px;">
            <div style="font-weight:900;">Puzzle ${bldIdx+1} / ${bItems.length}</div>
            <button class="chip-btn" onclick="initBuilderGame(currentTermData().subjects.find(x=>x.id==='${subj.id}'), bldIdx+1);render();">Next Puzzle &rarr;</button>
          </div>
          <div class="q-label ${subj.rtl?'rtl':''}">${esc(bi.prompt)}</div>
          <div class="build-slots ${subj.rtl?'rtl':''}">
            ${bldPlaced.length ? bldPlaced.map((t,pos) => `<button class="tile-btn placed" onclick="removeBuilderTile(${pos})">${esc(t.text)} ✕</button>`).join("") : `<span style="color:#94A3B8;font-weight:700;">Tap tiles below to build your answer here...</span>`}
          </div>
          <div class="tile-pool ${subj.rtl?'rtl':''}">
            ${bldPool.filter(t => !t.used).map(t => `<button class="tile-btn" onclick="pickBuilderTile(${t.id})">${esc(t.text)}</button>`).join("")}
          </div>
          <div class="lab-btn-row">
            <button class="primary-btn" onclick="checkBuilderPuzzle()">Check Answer ✓</button>
            <button class="secondary-btn" onclick="initBuilderGame(currentTermData().subjects.find(x=>x.id==='${subj.id}'), bldIdx);render();">Reset Tiles</button>
          </div>
          ${bldChecked === true ? `<div class="lab-feedback" style="background:#DCFCE7;border-color:#16A34A;color:#166534;">🎉 Perfect! You built it right and earned the 🎮 Game Star!</div>` : ""}
          ${bldChecked === false ? `<div class="lab-feedback" style="background:#FEE2E2;border-color:#DC2626;color:#991B1B;">Almost! Try tapping tiles to reorder.</div>` : ""}
        `}
      </div>
    `;
  } else if (currentTab === "worksheets") {
    const ws = subj.worksheets[activeWsIdx] || subj.worksheets[0];
    let correctCnt = 0, gradableCnt = 0;
    const itemsHtml = ws.items.map((it, ii) => {
      const key = activeWsIdx + "_" + ii;
      const val = wsInputs[key];
      let cls = "", fb = "";
      if (it.type === "mcq") {
        gradableCnt++;
        if (wsChecked) {
          const ok = Number(val) === it.ans;
          if (ok) correctCnt++;
          cls = ok ? "correct" : "wrong";
          fb = ok ? `<div class="model-box">✅ Awesome! Correct answer 🌟</div>` : `<div class="model-box" style="background:#FEE2E2;border-color:#FCA5A5;color:#991B1B;">Answer: ${esc(it.opts[it.ans])}</div>`;
        }
        return `<div class="q-box ${cls} ${subj.rtl?'rtl':''}">
          <div class="q-label">${esc(it.q)} ${it.so?`<span class="so-hint">🇸🇴 ${esc(it.so)}</span>`:""}</div>
          <div class="opts-row">${it.opts.map((o,oi)=>`<button class="opt-btn ${Number(val)===oi?'picked':''}" onclick="wsInputs['${key}']=${oi};render();">${esc(o)}</button>`).join("")}</div>
          ${fb}
        </div>`;
      } else if (it.type === "fill") {
        gradableCnt++;
        if (wsChecked) {
          const ok = isFillMatch(val, it.answers);
          if (ok) correctCnt++;
          cls = ok ? "correct" : "wrong";
          fb = ok ? `<div class="model-box">✅ Correct! 🌟</div>` : `<div class="model-box" style="background:#FEE2E2;border-color:#FCA5A5;color:#991B1B;">Answer: ${esc(it.answers[0])}</div>`;
        }
        return `<div class="q-box ${cls} ${subj.rtl?'rtl':''}">
          <div class="q-label">${esc(it.q)} ${it.so?`<span class="so-hint">🇸🇴 ${esc(it.so)}</span>`:""}</div>
          <input class="fill-input" placeholder="Type your answer..." value="${esc(val||'')}" oninput="wsInputs['${key}']=this.value;">
          ${fb}
        </div>`;
      } else {
        if (wsChecked) fb = `<div class="model-box">Model Answer: ${esc(it.model)}</div>`;
        return `<div class="q-box ${subj.rtl?'rtl':''}">
          <div class="q-label">${esc(it.q)} ${it.so?`<span class="so-hint">🇸🇴 ${esc(it.so)}</span>`:""}</div>
          <textarea class="write-area" placeholder="Write your answer..." oninput="wsInputs['${key}']=this.value;">${esc(val||'')}</textarea>
          ${fb}
        </div>`;
      }
    }).join("");
    body = `
      <div class="panel-card">
        <div class="ws-pills">
          ${subj.worksheets.map((w,i)=>`<button class="tab-btn ${activeWsIdx===i?'active':''}" style="--c:${subj.color};" onclick="activeWsIdx=${i};wsChecked=false;render();">WS ${i+1}</button>`).join("")}
        </div>
        <h3 style="margin:0 0 4px;">${esc(ws.title)}</h3>
        <p style="margin:0 0 12px;color:#64748B;font-size:0.88rem;">${esc(ws.subtitle || "")}</p>
        ${itemsHtml}
        <div class="lab-btn-row">
          <button class="secondary-btn" onclick="wsInputs={};wsChecked=false;render();">↺ Reset Worksheet</button>
          <button class="primary-btn" onclick="wsChecked=true;awardStar('${subj.id}','ws');playTone(true);render();">Check Worksheet ✓</button>
          ${wsChecked ? `<div class="stars-pill">Score: ${correctCnt} / ${gradableCnt}</div>` : ""}
        </div>
      </div>
    `;
  } else if (currentTab === "practice") {
    const pq = subj.practice[prIndex];
    const picked = prAnswers[prIndex];
    const finished = Object.keys(prAnswers).length === subj.practice.length;
    body = `
      <div class="panel-card">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;margin-bottom:12px;">
          <div style="font-weight:900;">Question ${prIndex+1} / ${subj.practice.length} &bull; Score: ${prScore}</div>
          <div class="streak-pill">🔥 Streak: ${prStreak} (Best: ${prBestStreak})</div>
        </div>
        <div class="q-box ${subj.rtl?'rtl':''}">
          <div class="q-label" style="font-size:1.15rem;">${esc(pq.q)}</div>
          <div class="opts-row">
            ${pq.opts.map((o,oi)=>{
              let cls = "";
              if (picked != null) {
                if (oi === pq.ans) cls = "right";
                else if (oi === picked) cls = "wrong";
              }
              return `<button class="opt-btn ${cls}" ${picked!=null?'disabled':''} onclick="answerQuiz('${subj.id}',${prIndex},${oi},${pq.ans})">${esc(o)}</button>`;
            }).join("")}
          </div>
          ${picked != null ? `<div class="model-box">${picked===pq.ans?'✅ Correct! ':'💡 '}${esc(pq.exp)}</div>` : ""}
        </div>
        <div class="fc-nav">
          <button class="secondary-btn" onclick="prIndex=Math.max(0,prIndex-1);render();">&larr; Prev</button>
          <button class="primary-btn" onclick="if(prIndex<${subj.practice.length-1}){prIndex++;render();}">Next &rarr;</button>
          <button class="secondary-btn" onclick="prIndex=0;prAnswers={};prScore=0;prStreak=0;render();">↺ Restart Quiz</button>
        </div>
        ${finished ? `<div class="lab-feedback" style="text-align:center;margin-top:12px;background:#DCFCE7;border-color:#16A34A;color:#166534;">🏆 Quiz Complete! Final Score: ${prScore} / 10</div>` : ""}
      </div>
    `;
  } else if (currentTab === "exam") {
    const we = subj.writtenExam;
    let totalScore = 0;
    const secsHtml = we.sections.map((sec, si) => {
      const iHtml = sec.items.map((it, ii) => {
        const k = si + "_" + ii;
        const val = examAnswers[k];
        let fb = "";
        if (it.type === "mcq") {
          if (examSubmitted) {
            const ok = Number(val) === it.ans;
            if (ok) totalScore += Number(it.marks);
            fb = ok ? `<div class="model-box">✅ +${it.marks} / ${it.marks}</div>` : `<div class="model-box" style="background:#FEE2E2;color:#991B1B;border-color:#FCA5A5;">0 / ${it.marks} — Answer: ${esc(it.opts[it.ans])}</div>`;
          }
          return `<div class="q-box ${subj.rtl?'rtl':''}"><div class="q-label">${esc(it.q)} <span style="color:#64748B;font-size:0.82rem;">[${it.marks}m]</span></div>
            <div class="opts-row">${it.opts.map((o,oi)=>`<button class="opt-btn ${Number(val)===oi?'picked':''}" onclick="if(!examSubmitted){examAnswers['${k}']=${oi};render();}">${esc(o)}</button>`).join("")}</div>${fb}</div>`;
        } else if (it.type === "fill") {
          if (examSubmitted) {
            const ok = isFillMatch(val, it.answers);
            if (ok) totalScore += Number(it.marks);
            fb = ok ? `<div class="model-box">✅ +${it.marks} / ${it.marks}</div>` : `<div class="model-box" style="background:#FEE2E2;color:#991B1B;border-color:#FCA5A5;">0 / ${it.marks} — Answer: ${esc(it.answers[0])}</div>`;
          }
          return `<div class="q-box ${subj.rtl?'rtl':''}"><div class="q-label">${esc(it.q)} <span style="color:#64748B;font-size:0.82rem;">[${it.marks}m]</span></div>
            <input class="fill-input" ${examSubmitted?'disabled':''} placeholder="Type your answer..." value="${esc(val||'')}" oninput="examAnswers['${k}']=this.value;">${fb}</div>`;
        } else {
          const pm = examWriteMarks[k];
          if (examSubmitted) {
            if (pm != null) totalScore += Number(pm);
            fb = `<div class="model-box">Model Answer: ${esc(it.model)}<div class="lab-btn-row no-print" style="margin-top:6px;">
              <button class="lab-chip ${pm===it.marks?'good':''}" onclick="examWriteMarks['${k}']=${it.marks};updateExamTotal('${subj.id}');render();">✓ Full (${it.marks})</button>
              <button class="lab-chip ${pm===it.marks/2?'selected':''}" onclick="examWriteMarks['${k}']=${it.marks/2};updateExamTotal('${subj.id}');render();">◐ Half (${it.marks/2})</button>
              <button class="lab-chip ${pm===0?'bad':''}" onclick="examWriteMarks['${k}']=0;updateExamTotal('${subj.id}');render();">✗ 0</button>
            </div></div>`;
          }
          return `<div class="q-box ${subj.rtl?'rtl':''}"><div class="q-label">${esc(it.q)} <span style="color:#64748B;font-size:0.82rem;">[${it.marks}m]</span></div>
            <textarea class="write-area" ${examSubmitted?'disabled':''} placeholder="Write your complete answer..." oninput="examAnswers['${k}']=this.value;">${esc(val||'')}</textarea>${fb}</div>`;
        }
      }).join("");
      return `<h3 style="margin:14px 0 8px;">${esc(sec.title)}</h3>${iHtml}`;
    }).join("");
    if (examSubmitted) {
      state.examScores[subjKey(subj.id)] = totalScore;
      saveState();
    }
    body = `
      <div class="panel-card">
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;margin-bottom:10px;">
          <h2 style="margin:0;font-size:1.25rem;">${esc(we.title)}</h2>
          <div style="display:flex;gap:8px;align-items:center;">
            <span class="chip-btn" id="exam-clock">⏱ ${String(Math.floor(examSeconds/60)).padStart(2,"0")}:${String(examSeconds%60).padStart(2,"0")}</span>
            ${examSubmitted ? `<span class="stars-pill">Score: ${totalScore} / ${we.totalMarks}</span>` : ""}
            <button class="chip-btn no-print" onclick="window.print()">🖨 Print</button>
          </div>
        </div>
        ${secsHtml}
        <div class="lab-btn-row no-print">
          <button class="secondary-btn" onclick="examAnswers={};examWriteMarks={};examSubmitted=false;examSeconds=0;startExamTimer();render();">Try Again</button>
          ${!examSubmitted ? `<button class="primary-btn" onclick="stopExamTimer();examSubmitted=true;awardStar('${subj.id}','ex');playTone(true);launchConfetti();render();">Submit Written Exam ✓</button>` : ""}
        </div>
      </div>
    `;
  }

  return `
    <div style="margin-bottom:10px;">
      <button class="chip-btn" onclick="goHome()">&larr; Back to All Subjects</button>
    </div>
    <section class="subj-hero" style="--b:${subj.border};--c:${subj.color};">
      <div>
        <div class="hero-badge" style="background:${subj.softBg};color:${subj.color};">${esc(subj.examDay || subj.examDate)}</div>
        <h1 style="margin:0 0 6px;font-size:1.75rem;">${esc(subj.title)}</h1>
        <p style="margin:0 0 8px;color:#64748B;font-weight:700;">${esc(subj.subtitle)}</p>
        <div class="pill-list">${(subj.syllabusPills || []).map(p=>`<span class="topic-pill" style="--soft:${subj.softBg};--c:${subj.color};--b:${subj.border};">${esc(p)}</span>`).join("")}</div>
      </div>
      <div class="subj-hero-art"><img src="${art}" alt="${esc(subj.title)}"></div>
    </section>

    <nav class="tabs-bar" style="--c:${subj.color};">
      <button class="tab-btn ${currentTab==='notes'?'active':''}" onclick="switchTab('notes')">🎨 Story &amp; Picture Lab</button>
      <button class="tab-btn ${currentTab==='cards'?'active':''}" onclick="switchTab('cards')">🃏 Picture Flashcards</button>
      <button class="tab-btn ${currentTab==='games'?'active':''}" onclick="switchTab('games')">🎮 Fun Mini-Games</button>
      <button class="tab-btn ${currentTab==='worksheets'?'active':''}" onclick="switchTab('worksheets')">📝 School Worksheets</button>
      <button class="tab-btn ${currentTab==='practice'?'active':''}" onclick="switchTab('practice')">🏆 Quick Star Quiz</button>
      <button class="tab-btn ${currentTab==='exam'?'active':''}" onclick="switchTab('exam')">✍️ Written Exam (20)</button>
    </nav>
    ${body}
  `;
}

function answerQuiz(subjId, qi, oi, ans) {
  prAnswers[qi] = oi;
  if (oi === ans) { prScore++; prStreak++; if (prStreak > prBestStreak) prBestStreak = prStreak; playTone(true); }
  else { prStreak = 0; playTone(false); }
  if (Object.keys(prAnswers).length === 10) { awardStar(subjId, "pr"); if (prScore >= 7) launchConfetti(); }
  render();
}
function updateExamTotal(subjId) {
  const subj = currentTermData().subjects.find(s => s.id === subjId);
  let tot = 0;
  subj.writtenExam.sections.forEach((sec, si) => sec.items.forEach((it, ii) => {
    const k = si + "_" + ii;
    if (it.type === "mcq" && Number(examAnswers[k]) === it.ans) tot += Number(it.marks);
    else if (it.type === "fill" && isFillMatch(examAnswers[k], it.answers)) tot += Number(it.marks);
    else if (it.type === "write" && examWriteMarks[k] != null) tot += Number(examWriteMarks[k]);
  }));
  state.examScores[subjKey(subjId)] = tot; saveState();
}

function render() {
  updateTopBar();
  const root = document.getElementById("app");
  if (!currentSubjectId) root.innerHTML = renderHome();
  else {
    const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
    root.innerHTML = subj ? renderSubject(subj) : renderHome();
  }
}

render();
</script>
</body>
</html>
"""


def main() -> None:
    manifest = build_audio_manifest()
    validate_data()
    AUDIO_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    AUDIO_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    terms_json = json.dumps(TERMS_DATA, ensure_ascii=False)
    html_out = HTML_TEMPLATE.replace("__TERMS_JSON__", terms_json)
    INDEX_HTML.write_text(html_out, encoding="utf-8")
    print(f"Wrote {INDEX_HTML} ({INDEX_HTML.stat().st_size:,} bytes)")
    print(f"Wrote {AUDIO_MANIFEST} ({len(manifest)} total audio clips)")


if __name__ == "__main__":
    main()
