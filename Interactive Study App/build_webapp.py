#!/usr/bin/env python3
"""
Builds Version 2 of the Grade 2 Interactive Study Web App:
- Dual-Term Selector: Term 1 (Half-Yearly) & Term 2 (January 2027 Test)
- All Worksheets interactively fillable (fill, mcq, write)
- Interactive Written Exam (20 Marks: MCQ + Type-your-answer + Written textarea + Parent Marking)
- 161 Flashcards with Somali (Af-Soomaali) explanations & Neural Human MP3 audio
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
        "dateSheet": TERM1_DATE_SHEET,
        "subjects": TERM1_SUBJECTS,
    },
    "term2": {
        "label": "Term 2 — January 2027 Test",
        "short": "📗 Term 2",
        "dateSheet": TERM2_DATE_SHEET,
        "subjects": TERM2_SUBJECTS,
    },
}


def build_audio_manifest() -> list:
    manifest = list(TERM1_NOTE_CLIPS) + list(TERM2_NOTE_CLIPS)
    for term_key, tdata in TERMS_DATA.items():
        for s in tdata["subjects"]:
            for i, fc in enumerate(s["flashcards"]):
                key = f"fc_{s['id']}_{i}" if term_key == "term2" else f"fc_t1_{s['id']}_{i}"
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
                    else:
                        raise AssertionError(f"Unknown worksheet item type: {it['type']}")
            assert len(s["practice"]) == 10, f"{sid} needs 10 practice questions"
            for idx, q in enumerate(s["practice"]):
                assert 0 <= q["ans"] < len(q["opts"]), f"{sid} practice[{idx}] invalid ans"
                assert q["exp"].strip(), f"{sid} practice[{idx}] empty exp"
            we = s["writtenExam"]
            total_m = 0.0
            for si, sec in enumerate(we["sections"]):
                for ii, it in enumerate(sec["items"]):
                    total_m += float(it["marks"])
                    if it["type"] == "mcq":
                        assert 0 <= it["ans"] < len(it["opts"]), f"{sid} exam[{si}][{ii}] invalid ans"
                    elif it["type"] == "fill":
                        assert it.get("answers"), f"{sid} exam[{si}][{ii}] missing answers"
                    elif it["type"] == "write":
                        assert it.get("model", "").strip(), f"{sid} exam[{si}][{ii}] missing model"
            assert abs(total_m - we["totalMarks"]) < 0.01, f"{sid} exam marks sum {total_m} != {we['totalMarks']}"


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Grade 2 Exam Studio — Term 1 &amp; Term 2</title>
<style>
:root {
  --bg: #FDFBF7;
  --card: #FFFFFF;
  --text: #1E293B;
  --muted: #64748B;
  --border: #E2E8F0;
  --accent: #2563EB;
  --accent-soft: #EFF6FF;
  --good: #16A34A;
  --good-bg: #DCFCE7;
  --bad: #DC2626;
  --bad-bg: #FEE2E2;
  --font-ltr: ui-rounded, 'SF Pro Rounded', 'Helvetica Neue', Arial, sans-serif;
  --font-rtl: 'Geeza Pro', 'SF Arabic', 'Al Bayan', Arial, sans-serif;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-ltr);
  line-height: 1.5;
  min-height: 100vh;
}
button {
  font-family: inherit;
  cursor: pointer;
  border: none;
  background: none;
}
.so-hint {
  display: inline-block;
  direction: ltr;
  unicode-bidi: isolate;
  background: #FEF9C3;
  border: 1px solid #FDE047;
  color: #713F12;
  font-family: var(--font-ltr);
  font-size: 0.8em;
  font-weight: 700;
  padding: 1px 7px;
  border-radius: 8px;
  margin-inline-start: 4px;
  vertical-align: baseline;
  line-height: 1.35;
}
.so-card-box {
  margin-top: 12px;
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
  max-width: 95%;
  line-height: 1.4;
}
body.hide-somali .so-hint,
body.hide-somali .so-card-box {
  display: none !important;
}

/* Top Bar */
.topbar {
  position: sticky;
  top: 0;
  z-index: 30;
  background: rgba(255,255,255,0.96);
  backdrop-filter: blur(8px);
  border-bottom: 2px solid var(--border);
  padding: 10px 16px;
}
.topbar-inner {
  max-width: 1120px;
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
  gap: 10px;
  font-weight: 800;
  font-size: 1.12rem;
}
.brand-badge {
  background: #1E293B;
  color: #fff;
  padding: 4px 10px;
  border-radius: 10px;
  font-size: 0.85rem;
}
.top-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}
.chip-btn {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 6px 11px;
  border-radius: 12px;
  background: #F1F5F9;
  border: 1.5px solid #CBD5E1;
  border-bottom-width: 3px;
  font-weight: 700;
  font-size: 0.84rem;
  color: var(--text);
  text-decoration: none;
}
.chip-btn:active { transform: translateY(1px); }
.chip-btn.so-on {
  background: #FEF9C3;
  border-color: #EAB308;
  color: #713F12;
}
.star-pill {
  background: #FEF3C7;
  border-color: #F59E0B;
  color: #92400E;
}

.container {
  max-width: 1120px;
  margin: 0 auto;
  padding: 16px 16px 56px 16px;
}

/* Term Switcher Bar */
.term-switcher {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  margin-bottom: 16px;
}
.term-pill {
  padding: 12px 16px;
  border-radius: 16px;
  background: #fff;
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  font-weight: 800;
  font-size: 1rem;
  color: var(--muted);
  text-align: center;
  transition: all 0.15s ease;
}
.term-pill.active {
  background: #0F172A;
  border-color: #0F172A;
  color: #fff;
}

/* Hero & Filters */
.hero-card {
  background: var(--card);
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  border-radius: 18px;
  padding: 16px 20px;
  margin-bottom: 16px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}
.hero-title { margin: 0 0 4px 0; font-size: 1.3rem; font-weight: 800; }
.hero-sub { margin: 0; color: var(--muted); font-size: 0.94rem; }
.progress-wrap { min-width: 240px; flex: 0 1 320px; }
.progress-track { height: 14px; background: #E2E8F0; border-radius: 999px; overflow: hidden; margin-top: 6px; }
.progress-fill { height: 100%; background: linear-gradient(90deg, #F59E0B, #10B981); width: 0%; transition: width 0.35s ease; }

.filter-bar { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
.filter-pill {
  padding: 8px 14px;
  border-radius: 999px;
  background: #fff;
  border: 2px solid var(--border);
  font-weight: 700;
  font-size: 0.9rem;
  color: var(--muted);
}
.filter-pill.active { background: #1E293B; border-color: #1E293B; color: #fff; }

/* Subject Cards Grid */
.subjects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
  gap: 14px;
}
.subj-card {
  background: var(--card);
  border: 2px solid var(--border);
  border-bottom-width: 5px;
  border-radius: 18px;
  padding: 16px;
  text-align: left;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  transition: transform 0.14s ease, box-shadow 0.14s ease;
}
.subj-card:hover { transform: translateY(-2px); box-shadow: 0 8px 20px rgba(15,23,42,0.08); }
.subj-card.is-rtl { direction: rtl; text-align: right; font-family: var(--font-rtl); }
.subj-top { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.subj-date { font-size: 0.78rem; font-weight: 700; padding: 3px 9px; border-radius: 999px; }
.subj-name { font-size: 1.14rem; font-weight: 800; margin: 0; }
.subj-sub { font-size: 0.86rem; color: var(--muted); margin: 2px 0 0 0; }
.subj-foot { display: flex; align-items: center; justify-content: space-between; padding-top: 8px; border-top: 1px dashed var(--border); font-size: 0.84rem; font-weight: 700; }

/* Workspace */
.workspace.rtl { direction: rtl; text-align: right; font-family: var(--font-rtl); line-height: 1.75; }
.ws-header {
  background: var(--card);
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  border-radius: 18px;
  padding: 14px 18px;
  margin-bottom: 14px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.back-btn {
  padding: 9px 14px;
  border-radius: 12px;
  background: #F1F5F9;
  border: 1.5px solid #CBD5E1;
  border-bottom-width: 3px;
  font-weight: 800;
  font-size: 0.92rem;
}
.tabs-bar {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8px;
  margin-bottom: 16px;
}
@media (max-width: 820px) { .tabs-bar { grid-template-columns: repeat(2, 1fr); } }
.tab-btn {
  min-height: 48px;
  padding: 9px 10px;
  border-radius: 14px;
  background: #fff;
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  font-weight: 800;
  font-size: 0.9rem;
  color: var(--muted);
}
.tab-btn.active { background: var(--accent); border-color: var(--accent); color: #fff; }

/* Notes & Widgets */
.notes-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 14px; }
.note-card, .widget-box, .quran-card {
  background: var(--card);
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  border-radius: 16px;
  padding: 15px 18px;
}
.note-card h3, .widget-box h3 { margin: 0 0 8px 0; font-size: 1.08rem; border-bottom: 1.5px dashed var(--border); padding-bottom: 5px; }
.note-card ul, .note-card ol { margin: 4px 0 0 0; padding-inline-start: 20px; }
.note-card li { margin-bottom: 6px; }
.quran-card { background: #F0FDF4; border-color: #86EFAC; text-align: center; margin-bottom: 14px; line-height: 2.1; }
.widget-box { margin-top: 14px; }
.mini-table { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
.mini-table th, .mini-table td { border: 1px solid var(--border); padding: 5px 7px; text-align: left; }
.mini-table th { background: #F8FAFC; }
.mini-speak { background: #F1F5F9; border: 1px solid #CBD5E1; border-radius: 8px; padding: 2px 8px; font-size: 0.8rem; font-weight: 700; }
.times-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(76px, 1fr)); gap: 6px; margin-top: 8px; }
.times-btn { padding: 8px 4px; border-radius: 10px; border: 1.5px solid #BFDBFE; background: #EFF6FF; font-weight: 800; color: #1E3A8A; }
.times-btn.selected { background: #2563EB; color: #fff; border-color: #1D4ED8; }
.times-preview { margin-top: 10px; padding: 10px 14px; border-radius: 12px; background: #F8FAFC; border: 1.5px dashed #94A3B8; font-weight: 700; text-align: center; }

/* Interactive Worksheets & Written Exam */
.ws-selector {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}
.ws-pill {
  padding: 9px 14px;
  border-radius: 12px;
  background: #fff;
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  font-weight: 800;
  font-size: 0.9rem;
  color: var(--text);
}
.ws-pill.active {
  background: var(--accent-soft);
  border-color: var(--accent);
  color: var(--accent);
}
.sheet-card {
  background: #fff;
  border: 2px solid var(--border);
  border-bottom-width: 5px;
  border-radius: 20px;
  padding: 20px;
  margin-bottom: 16px;
}
.passage-box {
  background: #F8FAFC;
  border: 1.5px solid #CBD5E1;
  border-radius: 14px;
  padding: 12px 15px;
  margin-bottom: 14px;
  font-size: 1rem;
  line-height: 1.65;
}
.item-box {
  border: 1.5px solid var(--border);
  border-radius: 14px;
  padding: 12px 14px;
  margin-bottom: 12px;
  background: #FCFCFD;
}
.item-box.is-right { border-color: var(--good); background: #F0FDF4; }
.item-box.is-wrong { border-color: var(--bad); background: #FEF2F2; }
.item-q { font-weight: 800; font-size: 1.05rem; margin-bottom: 8px; }
.text-input {
  width: 100%;
  max-width: 440px;
  padding: 10px 14px;
  font-size: 1.05rem;
  font-weight: 700;
  font-family: inherit;
  border: 2px solid #94A3B8;
  border-radius: 12px;
  background: #fff;
  color: var(--text);
}
.text-input:focus, .text-area:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--accent-soft);
}
.text-area {
  width: 100%;
  min-height: 76px;
  padding: 10px 14px;
  font-size: 1rem;
  font-family: inherit;
  border: 2px solid #94A3B8;
  border-radius: 12px;
  background: #fff;
  color: var(--text);
  resize: vertical;
}
.inline-opts { display: flex; flex-wrap: wrap; gap: 8px; }
.inline-opt-btn {
  padding: 9px 15px;
  border-radius: 12px;
  border: 2px solid #CBD5E1;
  border-bottom-width: 4px;
  background: #fff;
  font-weight: 700;
  font-size: 0.96rem;
}
.inline-opt-btn.selected { border-color: var(--accent); background: var(--accent-soft); color: var(--accent); }
.inline-opt-btn.correct { border-color: var(--good); background: var(--good-bg); color: #14532D; }
.inline-opt-btn.wrong { border-color: var(--bad); background: var(--bad-bg); color: #7F1D1D; }

.model-box {
  margin-top: 8px;
  padding: 9px 12px;
  border-radius: 10px;
  background: #EFF6FF;
  border: 1px solid #BFDBFE;
  font-size: 0.94rem;
}
.pmark-row { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; align-items: center; }
.pmark-btn {
  padding: 5px 11px;
  border-radius: 8px;
  border: 1.5px solid #CBD5E1;
  background: #fff;
  font-weight: 700;
  font-size: 0.86rem;
}
.pmark-btn.active-full { background: #16A34A; border-color: #15803D; color: #fff; }
.pmark-btn.active-half { background: #F59E0B; border-color: #D97706; color: #fff; }
.pmark-btn.active-zero { background: #DC2626; border-color: #B91C1C; color: #fff; }

.exam-sec-head {
  background: var(--accent-soft);
  border-inline-start: 5px solid var(--accent);
  padding: 8px 12px;
  border-radius: 10px;
  font-weight: 800;
  font-size: 1.05rem;
  margin: 14px 0 10px 0;
}

/* Flashcards */
.fc-wrap { max-width: 660px; margin: 0 auto; }
.fc-status { display: flex; justify-content: space-between; align-items: center; font-weight: 700; margin-bottom: 10px; }
.fc-stage { perspective: 1000px; margin-bottom: 14px; }
.fc-card { position: relative; min-height: 260px; transform-style: preserve-3d; transition: transform 0.45s cubic-bezier(.2,.8,.2,1); cursor: pointer; }
.fc-card.flipped { transform: rotateY(180deg); }
.fc-face {
  position: absolute; inset: 0; backface-visibility: hidden; background: #fff;
  border: 2.5px solid var(--accent); border-bottom-width: 6px; border-radius: 20px; padding: 22px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
}
.fc-back { transform: rotateY(180deg); background: var(--accent-soft); }
.fc-label { font-size: 0.82rem; font-weight: 800; text-transform: uppercase; color: var(--muted); margin-bottom: 8px; }
.fc-text { font-size: 1.24rem; font-weight: 800; }
.fc-controls { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.action-btn {
  min-height: 46px; padding: 10px 16px; border-radius: 13px; font-weight: 800; font-size: 0.95rem;
  border: 2px solid var(--border); border-bottom-width: 4px; background: #fff; color: var(--text);
}
.action-btn.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.action-btn.good { background: #16A34A; border-color: #15803D; color: #fff; }

/* Quick Quiz */
.quiz-box { max-width: 720px; margin: 0 auto; background: #fff; border: 2px solid var(--border); border-bottom-width: 5px; border-radius: 20px; padding: 20px; }
.q-nav-dots { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 14px; }
.q-dot { width: 32px; height: 32px; border-radius: 10px; border: 1.5px solid #CBD5E1; font-weight: 800; background: #F8FAFC; }
.q-dot.current { border-color: var(--accent); background: var(--accent); color: #fff; }
.q-dot.right { background: var(--good-bg); border-color: var(--good); color: #166534; }
.q-dot.wrong { background: var(--bad-bg); border-color: var(--bad); color: #991B1B; }
.q-prompt { font-size: 1.2rem; font-weight: 800; margin-bottom: 14px; }
.opts-list { display: grid; gap: 10px; }
.opt-btn {
  min-height: 50px; padding: 12px 16px; border-radius: 14px; border: 2px solid #CBD5E1; border-bottom-width: 4px;
  background: #F8FAFC; font-size: 1.02rem; font-weight: 700; text-align: inherit; color: var(--text);
}
.opt-btn.correct { border-color: var(--good); background: var(--good-bg); color: #14532D; }
.opt-btn.wrong { border-color: var(--bad); background: var(--bad-bg); color: #7F1D1D; }
.feedback-banner { margin-top: 14px; padding: 12px 14px; border-radius: 14px; font-weight: 700; }
.feedback-banner.good { background: var(--good-bg); border: 1.5px solid var(--good); color: #14532D; }
.feedback-banner.bad { background: var(--bad-bg); border: 1.5px solid var(--bad); color: #7F1D1D; }
.quiz-footer { margin-top: 16px; display: flex; justify-content: space-between; align-items: center; gap: 10px; flex-wrap: wrap; }

/* Modal */
.modal-backdrop { position: fixed; inset: 0; background: rgba(15,23,42,0.5); z-index: 60; display: none; align-items: center; justify-content: center; padding: 16px; }
.modal-backdrop.open { display: flex; }
.modal-card { background: #fff; border-radius: 20px; border: 2px solid var(--border); max-width: 640px; width: 100%; max-height: 88vh; overflow-y: auto; padding: 20px; }
#confetti-canvas { position: fixed; inset: 0; pointer-events: none; z-index: 80; }

@media print {
  .topbar, .tabs-bar, .back-btn, .ws-selector, .pmark-row { display: none !important; }
  body { background: #fff; }
  .sheet-card { border: 1px solid #333; box-shadow: none; }
}
</style>
</head>
<body>

<canvas id="confetti-canvas"></canvas>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand" onclick="goHome()" style="cursor:pointer;">
      <span class="brand-badge">G2</span>
      <span>Grade 2 Exam Studio</span>
    </div>
    <div class="top-actions">
      <button class="chip-btn" onclick="editName()" id="name-chip">👤 Student</button>
      <span class="chip-btn star-pill" id="stars-badge">⭐ 0 / 32</span>
      <button class="chip-btn so-on" onclick="toggleSomali()" id="somali-btn">🇸🇴 Somali: ON</button>
      <button class="chip-btn" onclick="toggleSpeed()" id="speed-btn">🐇 1.0x</button>
      <button class="chip-btn" onclick="toggleSound()" id="sound-btn">🔊 Sound On</button>
      <button class="chip-btn" onclick="openSchedule()">📅 Date Sheet</button>
      <a class="chip-btn" href="../Exam%20Prep%20Book/Grade2_Term2_Exam_Prep_Workbook_Jan2027.pdf" target="_blank">📄 PDFs</a>
    </div>
  </div>
</header>

<main class="container" id="app-root"></main>

<div class="modal-backdrop" id="schedule-modal" onclick="if(event.target===this) closeSchedule()">
  <div class="modal-card">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
      <h2 style="margin:0;" id="schedule-modal-title">📅 Exam Date Sheet</h2>
      <button class="chip-btn" onclick="closeSchedule()">✕ Close</button>
    </div>
    <table class="mini-table">
      <thead><tr><th>Date &amp; Day</th><th>Grade 2 Subject</th><th>Action</th></tr></thead>
      <tbody id="schedule-tbody"></tbody>
    </table>
  </div>
</div>

<script>
const TERMS = __TERMS_JSON__;
const CLIP_TEXTS = __CLIP_TEXTS_JSON__;
const STORAGE_KEY = "g2_exam_studio_2027_v2";

const DEFAULT_STATE = {
  studentName: "Student",
  term: "term2",
  soundOn: true,
  somaliOn: true,
  slowSpeech: false,
  filter: "all",
  stars: {},       // { "term2:math": { ws:bool, fc:bool, pr:bool, ex:bool } }
  bestScores: {},  // { "term2:math": number }
  knownCards: {},  // { "term2:math": number[] }
  wsDone: {}       // { "term2:math": number[] }
};

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem("g2_exam_studio_2027_v1");
    if (!raw) return structuredClone(DEFAULT_STATE);
    const parsed = JSON.parse(raw);
    return { ...structuredClone(DEFAULT_STATE), ...parsed };
  } catch (e) {
    return structuredClone(DEFAULT_STATE);
  }
}

function saveState() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
}

let state = loadState();
let currentSubjectId = null;
let currentTab = "notes";
let activeWsIdx = 0;
let wsInputs = {};      // { [itemIdx]: value }
let wsChecked = false;
let wsWriteMarks = {};  // { [itemIdx]: "full"|"zero" }

let fcIndex = 0;
let fcFlipped = false;
let fcOrder = [];
let prIndex = 0;
let prSelected = null;
let prScore = 0;
let prAnswers = {};

let examAnswers = {};   // { ["s_i"]: value }
let examWriteMarks = {}; // { ["s_i"]: 1 | 0.5 | 0 }
let examSubmitted = false;
let examSeconds = 0;
let examTimer = null;

function subjKey(id) {
  return state.term + ":" + id;
}

function currentTermData() {
  return TERMS[state.term] || TERMS.term2;
}

// Human Neural Audio Player + Anti-Robotic Speech Fallback
let activeAudio = null;
let cachedVoices = [];
const ROBOTIC_VOICE_BLACKLIST = [
  "Albert", "Bad News", "Bahh", "Bells", "Boing", "Bubbles", "Cellos",
  "Eddy", "Flo", "Fred", "Good News", "Grandma", "Grandpa", "Jacques",
  "Jester", "Junior", "Kathy", "Organ", "Ralph", "Reed", "Rocko",
  "Sandy", "Shelley", "Superstar", "Trinoids", "Whisper", "Wobble", "Zarvox"
];

function refreshVoices() {
  try { if ("speechSynthesis" in window) cachedVoices = window.speechSynthesis.getVoices() || []; } catch (e) {}
}
if ("speechSynthesis" in window) {
  refreshVoices();
  window.speechSynthesis.onvoiceschanged = refreshVoices;
}

function pickBestVoice(lang) {
  if (!cachedVoices.length) refreshVoices();
  const base = (lang || "en").split("-")[0].toLowerCase();
  const clean = cachedVoices.filter(v => !ROBOTIC_VOICE_BLACKLIST.some(b => v.name.includes(b)));
  const matches = clean.filter(v => (v.lang || "").toLowerCase().startsWith(base));
  const prefs = {
    en: ["Google US English", "Google UK English Female", "Ava", "Zoe", "Siri", "Samantha", "Daniel"],
    fr: ["Google français", "Amélie", "Audrey", "Siri", "Thomas"],
    ar: ["Google", "Laila", "Mariam", "Fatima", "Siri", "Majed", "Maged", "Tarik"]
  }[base] || [];
  for (const p of prefs) {
    const found = matches.find(v => v.name.includes(p));
    if (found) return found;
  }
  return matches[0] || null;
}

function stopAllSpeech() {
  if (activeAudio) {
    try { activeAudio.pause(); activeAudio.currentTime = 0; } catch (e) {}
    activeAudio = null;
  }
  try { if ("speechSynthesis" in window) window.speechSynthesis.cancel(); } catch (e) {}
}

function speakFallback(text, lang) {
  try {
    if (!("speechSynthesis" in window) || !text) return;
    const u = new SpeechSynthesisUtterance(text);
    const v = pickBestVoice(lang);
    if (v) u.voice = v;
    u.lang = lang || "en-US";
    u.rate = state.slowSpeech ? 0.80 : 0.95;
    window.speechSynthesis.speak(u);
  } catch (e) {}
}

function playClip(audioKey, fallbackText, lang) {
  stopAllSpeech();
  const clipMeta = CLIP_TEXTS[audioKey];
  const fbText = fallbackText || (clipMeta ? clipMeta.text : "");
  const fbLang = lang || (clipMeta ? clipMeta.lang : "en-US");
  if (!audioKey) { speakFallback(fbText, fbLang); return; }
  try {
    const audio = new Audio("audio/" + audioKey + ".mp3");
    audio.playbackRate = state.slowSpeech ? 0.82 : 1.0;
    activeAudio = audio;
    audio.onerror = () => speakFallback(fbText, fbLang);
    const p = audio.play();
    if (p && typeof p.catch === "function") p.catch(() => speakFallback(fbText, fbLang));
  } catch (e) { speakFallback(fbText, fbLang); }
}

// Forgiving grade-2 text normalization (English, French accents, Arabic diacritics/hamza/digits)
function normalizeAnswer(str) {
  let s = String(str || "").trim().toLowerCase();
  const arDigits = "٠١٢٣٤٥٦٧٨٩";
  s = s.replace(/[٠-٩]/g, d => String(arDigits.indexOf(d)));
  s = s.replace(/[\u064B-\u065F\u0670\u0640]/g, ""); // strip tashkeel & tatweel
  s = s.replace(/[أإآ]/g, "ا").replace(/ى/g, "ي");
  s = s.normalize("NFD").replace(/[\u0300-\u036f]/g, ""); // accent-tolerant French
  s = s.replace(/^[.,!?;:'"«»]+|[.,!?;:'"«»]+$/g, "");
  s = s.replace(/\s+/g, " ");
  return s;
}

function isFillMatch(userVal, acceptedList) {
  const normUser = normalizeAnswer(userVal);
  if (!normUser) return false;
  return (acceptedList || []).some(ans => normalizeAnswer(ans) === normUser);
}

// Web Audio Chimes & Confetti
let audioCtx = null;
function playTone(isGood) {
  if (!state.soundOn) return;
  try {
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    if (!audioCtx) audioCtx = new Ctx();
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.connect(gain); gain.connect(audioCtx.destination);
    if (isGood) {
      osc.type = "sine";
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.14);
      gain.gain.setValueAtTime(0.14, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.28);
      osc.start(now); osc.stop(now + 0.28);
    } else {
      osc.type = "triangle";
      osc.frequency.setValueAtTime(240, now);
      osc.frequency.exponentialRampToValueAtTime(170, now + 0.18);
      gain.gain.setValueAtTime(0.12, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      osc.start(now); osc.stop(now + 0.22);
    }
  } catch (e) {}
}

function launchConfetti() {
  const canvas = document.getElementById("confetti-canvas");
  const ctx = canvas.getContext("2d");
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
  const colors = ["#2563EB", "#E11D48", "#10B981", "#F59E0B", "#7C3AED"];
  const pieces = Array.from({ length: 85 }, () => ({
    x: Math.random() * canvas.width, y: -20 - Math.random() * 140,
    vx: (Math.random() - 0.5) * 4, vy: 3 + Math.random() * 4,
    size: 6 + Math.random() * 6, color: colors[Math.floor(Math.random() * colors.length)],
    rot: Math.random() * 360
  }));
  let frames = 0;
  function tick() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (const p of pieces) {
      p.x += p.vx; p.y += p.vy; p.rot += 6;
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rot * Math.PI / 180);
      ctx.fillStyle = p.color; ctx.fillRect(-p.size/2, -p.size/2, p.size, p.size * 0.6);
      ctx.restore();
    }
    frames++;
    if (frames < 120) requestAnimationFrame(tick);
    else ctx.clearRect(0, 0, canvas.width, canvas.height);
  }
  tick();
}

function getTermStarsCount() {
  let total = 0;
  for (const s of currentTermData().subjects) {
    const st = state.stars[subjKey(s.id)] || {};
    if (st.ws) total++;
    if (st.fc) total++;
    if (st.pr) total++;
    if (st.ex) total++;
  }
  return total;
}

function awardStar(subjId, kind) {
  const k = subjKey(subjId);
  if (!state.stars[k]) state.stars[k] = {};
  state.stars[k][kind] = true;
  saveState();
  updateTopBar();
}

function updateTopBar() {
  document.getElementById("name-chip").textContent = "👤 " + (state.studentName || "Student");
  document.getElementById("stars-badge").textContent = "⭐ " + getTermStarsCount() + " / 32";
  document.getElementById("sound-btn").textContent = state.soundOn ? "🔊 Sound On" : "🔇 Muted";
  const soBtn = document.getElementById("somali-btn");
  soBtn.textContent = state.somaliOn ? "🇸🇴 Somali: ON" : "🇸🇴 Somali: OFF";
  soBtn.classList.toggle("so-on", !!state.somaliOn);
  document.body.classList.toggle("hide-somali", !state.somaliOn);
  document.getElementById("speed-btn").textContent = state.slowSpeech ? "🐢 0.8x" : "🐇 1.0x";
}

function editName() {
  const n = prompt("Enter student's name:", state.studentName || "Student");
  if (n !== null && n.trim()) { state.studentName = n.trim(); saveState(); updateTopBar(); render(); }
}
function toggleSomali() { state.somaliOn = !state.somaliOn; saveState(); updateTopBar(); }
function toggleSpeed() { state.slowSpeech = !state.slowSpeech; saveState(); updateTopBar(); }
function toggleSound() { state.soundOn = !state.soundOn; saveState(); updateTopBar(); }

function setTerm(t) {
  stopExamTimer();
  stopAllSpeech();
  state.term = t;
  currentSubjectId = null;
  saveState();
  render();
}

function openSchedule() {
  const td = currentTermData();
  document.getElementById("schedule-modal-title").textContent = "📅 " + td.label + " Date Sheet";
  document.getElementById("schedule-tbody").innerHTML = td.dateSheet.map(r => `
    <tr>
      <td><strong>${r.date}</strong><br><span style="color:#64748B;font-size:0.82rem;">${r.day}</span></td>
      <td><strong>${r.subject}</strong></td>
      <td><button class="chip-btn" onclick="closeSchedule(); openSubject('${r.id}')">Study &rarr;</button></td>
    </tr>
  `).join("");
  document.getElementById("schedule-modal").classList.add("open");
}
function closeSchedule() { document.getElementById("schedule-modal").classList.remove("open"); }
function setFilter(f) { state.filter = f; saveState(); render(); }

function goHome() {
  stopExamTimer();
  stopAllSpeech();
  currentSubjectId = null;
  render();
}

function openSubject(id) {
  stopExamTimer();
  stopAllSpeech();
  currentSubjectId = id;
  currentTab = "notes";
  resetSubjectSession(id);
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function resetSubjectSession(id) {
  const subj = currentTermData().subjects.find(s => s.id === id);
  activeWsIdx = 0; wsInputs = {}; wsChecked = false; wsWriteMarks = {};
  fcIndex = 0; fcFlipped = false; fcOrder = subj.flashcards.map((_, i) => i);
  prIndex = 0; prSelected = null; prScore = 0; prAnswers = {};
  examAnswers = {}; examWriteMarks = {}; examSubmitted = false; examSeconds = 0;
}

function switchTab(tab) {
  stopExamTimer();
  stopAllSpeech();
  currentTab = tab;
  if (tab === "exam" && !examSubmitted) startExamTimer();
  render();
}

function startExamTimer() {
  stopExamTimer();
  examTimer = setInterval(() => {
    examSeconds++;
    const el = document.getElementById("exam-timer-el");
    if (el) {
      const m = String(Math.floor(examSeconds / 60)).padStart(2, "0");
      const s = String(examSeconds % 60).padStart(2, "0");
      el.textContent = "⏱ " + m + ":" + s;
    }
  }, 1000);
}
function stopExamTimer() { if (examTimer) { clearInterval(examTimer); examTimer = null; } }

function renderHome() {
  const td = currentTermData();
  const totalStars = getTermStarsCount();
  const pct = Math.round((totalStars / 32) * 100);
  let list = [...td.subjects];
  if (state.filter === "en") list = list.filter(s => s.part === "en");
  else if (state.filter === "ar") list = list.filter(s => s.part === "ar");
  else if (state.filter === "exam") list.sort((a, b) => a.examOrder - b.examOrder);

  document.getElementById("app-root").innerHTML = `
    <div class="term-switcher">
      <button class="term-pill ${state.term==='term1'?'active':''}" onclick="setTerm('term1')">📘 Term 1 &mdash; Half-Yearly</button>
      <button class="term-pill ${state.term==='term2'?'active':''}" onclick="setTerm('term2')">📗 Term 2 &mdash; January 2027 Test</button>
    </div>

    <div class="hero-card">
      <div>
        <h1 class="hero-title">Marhaba, ${escapeHtml(state.studentName)}! (${td.label}) 🚀</h1>
        <p class="hero-sub">Every subject includes Quick Notes + Somali 🇸🇴 hints, <strong>All School Worksheets</strong>, Flashcards, Quiz &amp; a <strong>Written Exam</strong>!</p>
      </div>
      <div class="progress-wrap">
        <div style="display:flex; justify-content:space-between; font-weight:800; font-size:0.9rem;">
          <span>${td.short} Mastery</span>
          <span>${totalStars} / 32 ⭐ (${pct}%)</span>
        </div>
        <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
      </div>
    </div>

    <div class="filter-bar">
      <button class="filter-pill ${state.filter==='all'?'active':''}" onclick="setFilter('all')">All Subjects (8)</button>
      <button class="filter-pill ${state.filter==='en'?'active':''}" onclick="setFilter('en')">English &amp; French (5)</button>
      <button class="filter-pill ${state.filter==='ar'?'active':''}" onclick="setFilter('ar')">العربية — Track A (3)</button>
      <button class="filter-pill ${state.filter==='exam'?'active':''}" onclick="setFilter('exam')">📅 Exam Order</button>
    </div>

    <div class="subjects-grid">
      ${list.map(s => {
        const k = subjKey(s.id);
        const st = state.stars[k] || {};
        const best = state.bestScores[k];
        const starIcons = (st.ws ? "⭐" : "☆") + (st.fc ? "⭐" : "☆") + (st.pr ? "⭐" : "☆") + (st.ex ? "⭐" : "☆");
        const bestText = best !== undefined ? (s.rtl ? `الاختبار: ${best}/20` : `Exam: ${best}/20`) : (s.rtl ? "لم يُحل الاختبار" : "Exam: --/20");
        return `
          <button class="subj-card ${s.rtl ? 'is-rtl' : ''}" onclick="openSubject('${s.id}')" style="border-color:${s.border}; border-bottom-color:${s.color};">
            <div class="subj-top">
              <div>${s.iconSvg}</div>
              <span class="subj-date" style="background:${s.softBg}; color:${s.color}; border:1px solid ${s.border};">${s.examDate}</span>
            </div>
            <div>
              <h2 class="subj-name">${s.title}</h2>
              <p class="subj-sub">${s.subtitle}</p>
            </div>
            <div class="subj-foot">
              <span title="Worksheets / Flashcards / Quiz / Written Exam">${starIcons}</span>
              <span style="color:${s.color};">${bestText}</span>
            </div>
          </button>
        `;
      }).join("")}
    </div>
  `;
}

function labelsFor(subj) {
  if (subj.rtl) {
    return {
      back: "← كل المواد",
      tabs: {
        notes: "📖 المراجعة السريعة",
        worksheets: "📝 أوراق العمل الكاملة",
        flashcards: "🃏 بطاقات المراجعة",
        practice: "🎯 تدريب سريع",
        exam: "✍️ الاختبار الكتابي (20)"
      },
      typePlaceholder: "اكتب الإجابة هنا...",
      writePlaceholder: "اكتب إجابتك الكاملة هنا...",
      checkWs: "تصحيح ورقة العمل ✓",
      resetWs: "إعادة الورقة",
      flipHint: "اضغط على البطاقة لقلبها",
      qLabel: "السؤال", aLabel: "الإجابة", prev: "السابق", next: "التالي", flip: "اقلب البطاقة",
      listen: "🔊 استمع", know: "✓ أعرفها!", knownDone: "✓ محفوظة", shuffle: "🔀 خلط",
      correctMsg: "أحسنت! إجابة صحيحة 🌟", wrongMsg: "حاول تذكّر المعلومة! الإجابة الصحيحة:",
      finishPr: "إنهاء التدريب", prDoneTitle: "عمل رائع! أنهيت التدريب السريع! 🎉", retry: "إعادة المحاولة",
      submitExam: "تسليم الاختبار الكتابي ✓",
      examDoneTitle: "نتيجة الاختبار الكتابي",
      modelLabel: "الإجابة النموذجية:",
      parentCheck: "تصحيح ولي الأمر:",
      fullMark: "✓ كاملة", halfMark: "◐ نصف", zeroMark: "✗ صفر",
      printBtn: "🖨 طباعة النتيجة"
    };
  }
  return {
    back: "← All Subjects",
    tabs: {
      notes: "📖 Quick Notes",
      worksheets: "📝 All Worksheets",
      flashcards: "🃏 Flashcards",
      practice: "🎯 Quick Quiz",
      exam: "✍️ Written Exam (20)"
    },
    typePlaceholder: "Type your answer here...",
    writePlaceholder: "Write your full answer here...",
    checkWs: "Check Worksheet ✓",
    resetWs: "Reset Worksheet",
    flipHint: "Tap card or press Space to flip",
    qLabel: "Question", aLabel: "Answer", prev: "Previous", next: "Next", flip: "Flip Card",
    listen: "🔊 Listen", know: "✓ I Know It!", knownDone: "✓ Mastered", shuffle: "🔀 Shuffle",
    correctMsg: "Awesome! Correct answer 🌟", wrongMsg: "Good try! Correct answer:",
    finishPr: "Finish Quiz", prDoneTitle: "Great job! You completed the Quick Quiz! 🎉", retry: "Try Again",
    submitExam: "Submit Written Exam ✓",
    examDoneTitle: "Written Exam Result",
    modelLabel: "Model Answer:",
    parentCheck: "Parent / Self Check:",
    fullMark: "✓ Full", halfMark: "◐ Half", zeroMark: "✗ 0",
    printBtn: "🖨 Print Result"
  };
}

function renderSubjectWorkspace(subj) {
  const L = labelsFor(subj);
  document.documentElement.style.setProperty("--accent", subj.color);
  document.documentElement.style.setProperty("--accent-soft", subj.softBg);

  let bodyHtml = "";
  if (currentTab === "notes") bodyHtml = subj.notesHtml;
  else if (currentTab === "worksheets") bodyHtml = renderWorksheets(subj, L);
  else if (currentTab === "flashcards") bodyHtml = renderFlashcards(subj, L);
  else if (currentTab === "practice") bodyHtml = renderPractice(subj, L);
  else if (currentTab === "exam") bodyHtml = renderWrittenExam(subj, L);

  document.getElementById("app-root").innerHTML = `
    <div class="workspace ${subj.rtl ? 'rtl' : ''}" dir="${subj.rtl ? 'rtl' : 'ltr'}" lang="${subj.rtl ? 'ar' : 'en'}">
      <div class="ws-header" style="border-bottom-color:${subj.color};">
        <div style="display:flex; align-items:center; gap:12px;">
          ${subj.iconSvg}
          <div>
            <h1 style="margin:0; font-size:1.3rem;">${subj.title} <span style="font-size:0.85rem; color:#64748B;">(${currentTermData().short})</span></h1>
            <div style="color:#64748B; font-size:0.88rem; font-weight:700;">${subj.subtitle} &bull; ${subj.examDate}</div>
          </div>
        </div>
        <button class="back-btn" onclick="goHome()">${L.back}</button>
      </div>

      <div class="tabs-bar">
        ${Object.entries(L.tabs).map(([k, txt]) => `
          <button class="tab-btn ${currentTab===k?'active':''}" onclick="switchTab('${k}')">${txt}</button>
        `).join("")}
      </div>

      <div id="tab-content">${bodyHtml}</div>
    </div>
  `;

  if (currentTab === "notes" && subj.id === "math" && state.term === "term2") initTimesWidget();
}

// --- WORKSHEETS ENGINE ---
function renderWorksheets(subj, L) {
  const wss = subj.worksheets;
  const ws = wss[activeWsIdx] || wss[0];
  const doneList = state.wsDone[subjKey(subj.id)] || [];

  let autoRight = 0, autoTotal = 0;
  if (wsChecked) {
    ws.items.forEach((it, idx) => {
      if (it.type === "mcq") {
        autoTotal++;
        if (wsInputs[idx] === it.ans) autoRight++;
      } else if (it.type === "fill") {
        autoTotal++;
        if (isFillMatch(wsInputs[idx], it.answers)) autoRight++;
      } else if (it.type === "write") {
        autoTotal++;
        if (wsWriteMarks[idx] === "full") autoRight++;
      }
    });
  }

  return `
    <div class="ws-selector">
      ${wss.map((w, i) => `
        <button class="ws-pill ${i===activeWsIdx?'active':''}" onclick="selectWs(${i})">
          ${doneList.includes(i) ? "✓ " : ""}${escapeHtml(w.title)}
        </button>
      `).join("")}
    </div>

    <div class="sheet-card">
      <h2 style="margin:0 0 4px 0;">${escapeHtml(ws.title)}</h2>
      <p style="margin:0 0 12px 0; color:#64748B; font-weight:600;">${escapeHtml(ws.subtitle || "")}</p>
      ${ws.passage ? `<div class="passage-box">${escapeHtml(ws.passage)}</div>` : ""}

      ${ws.items.map((it, idx) => renderInteractiveItem(it, idx, wsInputs[idx], wsChecked, wsWriteMarks[idx], L, "ws")).join("")}

      <div class="quiz-footer">
        ${wsChecked ? `<div style="font-weight:800; font-size:1.1rem; color:${subj.color};">${subj.rtl ? `النتيجة: ${autoRight} / ${autoTotal}` : `Score: ${autoRight} / ${autoTotal}`}</div>` : `<div></div>`}
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="action-btn" onclick="resetWs()">${L.resetWs}</button>
          <button class="action-btn primary" onclick="checkWs()">${L.checkWs}</button>
        </div>
      </div>
    </div>
  `;
}

function renderInteractiveItem(it, key, val, checked, writeMark, L, mode) {
  let boxCls = "item-box";
  let feedbackHtml = "";

  if (checked) {
    if (it.type === "mcq") {
      const ok = val === it.ans;
      boxCls += ok ? " is-right" : " is-wrong";
      feedbackHtml = `<div style="margin-top:6px; font-weight:700; color:${ok?'#166534':'#991B1B'};">${ok ? L.correctMsg : L.wrongMsg + " " + escapeHtml(it.opts[it.ans])} — <span style="font-weight:500;">${escapeHtml(it.exp || "")}</span></div>`;
    } else if (it.type === "fill") {
      const ok = isFillMatch(val, it.answers);
      boxCls += ok ? " is-right" : " is-wrong";
      feedbackHtml = `<div style="margin-top:6px; font-weight:700; color:${ok?'#166534':'#991B1B'};">${ok ? L.correctMsg : L.wrongMsg + " " + escapeHtml(it.answers[0])} — <span style="font-weight:500;">${escapeHtml(it.exp || "")}</span></div>`;
    } else if (it.type === "write") {
      const markVal = writeMark;
      if (mode === "ws") {
        feedbackHtml = `
          <div class="model-box"><strong>${L.modelLabel}</strong> ${escapeHtml(it.model)}</div>
          <div class="pmark-row">
            <strong>${L.parentCheck}</strong>
            <button class="pmark-btn ${markVal==='full'?'active-full':''}" onclick="markWsWrite('${key}','full')">${L.fullMark}</button>
            <button class="pmark-btn ${markVal==='zero'?'active-zero':''}" onclick="markWsWrite('${key}','zero')">${L.zeroMark}</button>
          </div>
        `;
      } else {
        const m = it.marks || 2;
        feedbackHtml = `
          <div class="model-box"><strong>${L.modelLabel}</strong> ${escapeHtml(it.model)}</div>
          <div class="pmark-row">
            <strong>${L.parentCheck} (${m}m):</strong>
            <button class="pmark-btn ${markVal===1?'active-full':''}" onclick="markExamWrite('${key}', 1)">${L.fullMark} (${m})</button>
            <button class="pmark-btn ${markVal===0.5?'active-half':''}" onclick="markExamWrite('${key}', 0.5)">${L.halfMark} (${m/2})</button>
            <button class="pmark-btn ${markVal===0?'active-zero':''}" onclick="markExamWrite('${key}', 0)">${L.zeroMark}</button>
          </div>
        `;
      }
    }
  }

  let inputHtml = "";
  if (it.type === "mcq") {
    inputHtml = `<div class="inline-opts">
      ${it.opts.map((opt, oi) => {
        let cls = "inline-opt-btn";
        if (checked) {
          if (oi === it.ans) cls += " correct";
          else if (val === oi) cls += " wrong";
        } else if (val === oi) {
          cls += " selected";
        }
        const fn = mode === "ws" ? `pickWsMcq(${key}, ${oi})` : `pickExamVal('${key}', ${oi})`;
        return `<button class="${cls}" ${checked ? "disabled" : ""} onclick="${fn}">${escapeHtml(opt)}</button>`;
      }).join("")}
    </div>`;
  } else if (it.type === "fill") {
    const fn = mode === "ws" ? `setWsInput(${key}, this.value)` : `setExamInput('${key}', this.value)`;
    inputHtml = `<input type="text" class="text-input" placeholder="${L.typePlaceholder}" value="${escapeHtml(val || '')}" ${checked ? "readonly" : ""} oninput="${fn}">`;
  } else if (it.type === "write") {
    const fn = mode === "ws" ? `setWsInput(${key}, this.value)` : `setExamInput('${key}', this.value)`;
    inputHtml = `<textarea class="text-area" placeholder="${L.writePlaceholder}" ${checked ? "readonly" : ""} oninput="${fn}">${escapeHtml(val || '')}</textarea>`;
  }

  return `<div class="${boxCls}"><div class="item-q">${escapeHtml(it.q)}${it.marks ? ` <span style="color:#64748B; font-size:0.86rem;">(${it.marks}m)</span>` : ""}</div>${inputHtml}${feedbackHtml}</div>`;
}

function selectWs(i) { activeWsIdx = i; wsInputs = {}; wsChecked = false; wsWriteMarks = {}; render(); }
function pickWsMcq(idx, optIdx) { wsInputs[idx] = optIdx; render(); }
function setWsInput(idx, val) { wsInputs[idx] = val; }
function markWsWrite(idx, mark) { wsWriteMarks[idx] = mark; render(); }
function resetWs() { wsInputs = {}; wsChecked = false; wsWriteMarks = {}; render(); }
function checkWs() {
  wsChecked = true;
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  const k = subjKey(subj.id);
  if (!state.wsDone[k]) state.wsDone[k] = [];
  if (!state.wsDone[k].includes(activeWsIdx)) state.wsDone[k].push(activeWsIdx);
  if (state.wsDone[k].length >= subj.worksheets.length) {
    awardStar(subj.id, "ws");
    launchConfetti();
  }
  playTone(true);
  saveState();
  render();
}

// --- WRITTEN EXAM ENGINE ---
function computeExamScore(subj) {
  let earned = 0;
  subj.writtenExam.sections.forEach((sec, si) => {
    sec.items.forEach((it, ii) => {
      const key = si + "_" + ii;
      const m = Number(it.marks || 1);
      if (it.type === "mcq") {
        if (examAnswers[key] === it.ans) earned += m;
      } else if (it.type === "fill") {
        if (isFillMatch(examAnswers[key], it.answers)) earned += m;
      } else if (it.type === "write") {
        const wm = examWriteMarks[key];
        if (wm === 1) earned += m;
        else if (wm === 0.5) earned += m / 2;
      }
    });
  });
  return Math.round(earned * 10) / 10;
}

function renderWrittenExam(subj, L) {
  const we = subj.writtenExam;
  const m = String(Math.floor(examSeconds / 60)).padStart(2, "0");
  const s = String(examSeconds % 60).padStart(2, "0");
  const score = examSubmitted ? computeExamScore(subj) : 0;

  return `
    <div class="sheet-card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; border-bottom:2px dashed var(--border); padding-bottom:10px; margin-bottom:12px;">
        <div>
          <h2 style="margin:0;">${escapeHtml(we.title)}</h2>
          <div style="color:#64748B; font-weight:700; font-size:0.9rem;">Total Marks: ${we.totalMarks} &bull; Section A (Choice) + Section B (Type Answers) + Section C (Written)</div>
        </div>
        <div style="font-weight:800; font-size:1.05rem;" id="exam-timer-el">⏱ ${m}:${s}</div>
      </div>

      ${examSubmitted ? `
        <div style="background:${score>=14?'#F0FDF4':'#EFF6FF'}; border:2px solid ${score>=14?'#16A34A':subj.color}; border-radius:16px; padding:14px; text-align:center; margin-bottom:14px;">
          <div style="font-size:1.1rem; font-weight:800;">${L.examDoneTitle}</div>
          <div style="font-size:2.1rem; font-weight:900; color:${subj.color};">${score} / ${we.totalMarks}</div>
          <div style="font-size:0.92rem; font-weight:700; margin-top:4px;">${subj.rtl ? "تحقّق من القسم الثالث واضغط أزرار التقييم لتحديث الدرجة!" : "Use the Parent / Self Check buttons in Section C below to include your written answer marks!"}</div>
        </div>
      ` : ""}

      ${we.sections.map((sec, si) => `
        <div class="exam-sec-head">${escapeHtml(sec.heading)}</div>
        ${sec.items.map((it, ii) => {
          const key = si + "_" + ii;
          return renderInteractiveItem(it, key, examAnswers[key], examSubmitted, examWriteMarks[key], L, "exam");
        }).join("")}
      `).join("")}

      <div class="quiz-footer">
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="action-btn" onclick="resetWrittenExam()">${L.retry}</button>
          ${examSubmitted ? `<button class="action-btn" onclick="window.print()">${L.printBtn}</button>` : ""}
        </div>
        ${!examSubmitted ? `<button class="action-btn good" onclick="submitWrittenExam()">${L.submitExam}</button>` : ""}
      </div>
    </div>
  `;
}

function pickExamVal(key, val) { examAnswers[key] = val; playTone(true); render(); }
function setExamInput(key, val) { examAnswers[key] = val; }
function markExamWrite(key, mult) {
  examWriteMarks[key] = mult;
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  const sc = computeExamScore(subj);
  const k = subjKey(subj.id);
  if (sc >= (state.bestScores[k] || 0)) state.bestScores[k] = sc;
  if (sc >= 14) awardStar(subj.id, "ex");
  saveState();
  render();
}
function submitWrittenExam() {
  stopExamTimer();
  examSubmitted = true;
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  const sc = computeExamScore(subj);
  const k = subjKey(subj.id);
  if (sc >= (state.bestScores[k] || 0)) state.bestScores[k] = sc;
  if (sc >= 14) awardStar(subj.id, "ex");
  if (sc >= 16) launchConfetti();
  playTone(true);
  saveState();
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
}
function resetWrittenExam() {
  examAnswers = {}; examWriteMarks = {}; examSubmitted = false; examSeconds = 0;
  startExamTimer();
  render();
}

// --- TIMES WIDGET & TUX PAINT ---
function initTimesWidget() {
  const grid = document.getElementById("times-grid");
  if (!grid) return;
  const facts = [];
  for (let a = 2; a <= 9; a++) for (let b = 2; b <= 5; b++) facts.push([a, b]);
  grid.innerHTML = facts.map(([a, b]) => `<button class="times-btn" onclick="showTimesFact(${a}, ${b}, this)">${a} &times; ${b}</button>`).join("");
}
function showTimesFact(a, b, btn) {
  document.querySelectorAll(".times-btn").forEach(el => el.classList.remove("selected"));
  if (btn) btn.classList.add("selected");
  const prod = a * b;
  const rep = Array.from({ length: a }, () => b).join(" + ");
  document.getElementById("times-preview").innerHTML = `<span style="font-size:1.25rem; color:#1D4ED8;">${a} &times; ${b} = ${prod}</span><br><span>${a} groups of ${b} = ${rep} = ${prod}</span>`;
  playTone(true);
}
function selectTuxPart(num) {
  const info = {
    1: "1. Tools bar: Contains drawing tools like Paint, Stamp, Lines, Shapes, Text, and Magic.",
    2: "2. Drawing Area / Canvas: The large white space in the center where you create your artwork.",
    3: "3. Sub-toolbox: Shows extra choices (brush sizes, shapes, stamps) for the tool you picked.",
    4: "4. Up & Down Arrows: Scroll up or down through more sub-tools or stamps.",
    5: "5. Colours Palette: Pick colors for your brushes, shapes, and text.",
    6: "6. Help Area: Tux the Penguin shows helpful tips about the selected tool!"
  };
  const el = document.getElementById("tux-info");
  if (el) el.textContent = info[num] || "";
  playTone(true);
}

// --- FLASHCARDS ---
function renderFlashcards(subj, L) {
  const realIdx = fcOrder[fcIndex] ?? 0;
  const card = subj.flashcards[realIdx];
  const knownArr = state.knownCards[subjKey(subj.id)] || [];
  const isKnown = knownArr.includes(realIdx);
  const allKnown = knownArr.length >= subj.flashcards.length;

  return `
    <div class="fc-wrap">
      <div class="fc-status">
        <span>${fcIndex + 1} / ${subj.flashcards.length}</span>
        <span>${subj.rtl ? `تم حفظ: ${knownArr.length} / ${subj.flashcards.length}` : `Mastered: ${knownArr.length} / ${subj.flashcards.length}`} ${allKnown ? "⭐" : ""}</span>
      </div>
      <div class="fc-stage">
        <div class="fc-card ${fcFlipped ? 'flipped' : ''}" onclick="flipCard()">
          <div class="fc-face">
            <div class="fc-label">${L.qLabel}</div>
            <div class="fc-text">${escapeHtml(card.q)}</div>
            <div style="margin-top:14px; font-size:0.82rem; color:#64748B;">${L.flipHint}</div>
          </div>
          <div class="fc-face fc-back">
            <div class="fc-label">${L.aLabel}</div>
            <div class="fc-text">${escapeHtml(card.a)}</div>
            <div class="so-card-box">🇸🇴 ${escapeHtml(card.so)}</div>
          </div>
        </div>
      </div>
      <div class="fc-controls">
        <button class="action-btn" onclick="moveCard(-1)">${L.prev}</button>
        <button class="action-btn primary" onclick="flipCard()">${L.flip}</button>
        <button class="action-btn" onclick="speakCurrentCard()">${L.listen}</button>
        <button class="action-btn ${isKnown ? 'good' : ''}" onclick="markCardKnown(${realIdx})">${isKnown ? L.knownDone : L.know}</button>
        <button class="action-btn" onclick="shuffleCards()">${L.shuffle}</button>
        <button class="action-btn" onclick="moveCard(1)">${L.next}</button>
      </div>
    </div>
  `;
}
function flipCard() { fcFlipped = !fcFlipped; render(); }
function moveCard(delta) {
  stopAllSpeech();
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  fcIndex = (fcIndex + delta + subj.flashcards.length) % subj.flashcards.length;
  fcFlipped = false; render();
}
function speakCurrentCard() {
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  const card = subj.flashcards[fcOrder[fcIndex] ?? 0];
  playClip(card.audioKey, card.speak || card.a, subj.lang);
}
function markCardKnown(realIdx) {
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  const k = subjKey(subj.id);
  if (!state.knownCards[k]) state.knownCards[k] = [];
  const arr = state.knownCards[k];
  if (!arr.includes(realIdx)) {
    arr.push(realIdx); playTone(true);
    if (arr.length >= subj.flashcards.length) { awardStar(subj.id, "fc"); launchConfetti(); }
    saveState();
  }
  moveCard(1);
}
function shuffleCards() {
  stopAllSpeech();
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  fcOrder = subj.flashcards.map((_, i) => i).sort(() => Math.random() - 0.5);
  fcIndex = 0; fcFlipped = false; render();
}

// --- QUICK QUIZ ---
function renderPractice(subj, L) {
  const total = subj.practice.length;
  if (prIndex >= total) {
    return `
      <div class="quiz-box" style="text-align:center;">
        <h2>${L.prDoneTitle}</h2>
        <p style="font-size:1.35rem; font-weight:800;">${prScore} / ${total} ⭐</p>
        <button class="action-btn primary" onclick="restartPractice()">${L.retry}</button>
      </div>
    `;
  }
  const q = subj.practice[prIndex];
  const answered = prSelected !== null;
  const isRight = answered && prSelected === q.ans;
  return `
    <div class="quiz-box">
      <div class="q-nav-dots">
        ${subj.practice.map((_, i) => {
          let cls = "q-dot";
          if (i === prIndex) cls += " current";
          else if (prAnswers[i] !== undefined) cls += prAnswers[i] ? " right" : " wrong";
          return `<span class="${cls}" style="display:inline-flex;align-items:center;justify-content:center;">${i+1}</span>`;
        }).join("")}
      </div>
      <div class="q-prompt">${prIndex + 1}. ${escapeHtml(q.q)}</div>
      <div class="opts-list">
        ${q.opts.map((opt, i) => {
          let cls = "opt-btn";
          if (answered) {
            if (i === q.ans) cls += " correct";
            else if (i === prSelected) cls += " wrong";
          }
          return `<button class="${cls}" ${answered ? "disabled" : ""} onclick="answerPractice(${i})">${escapeHtml(opt)}</button>`;
        }).join("")}
      </div>
      ${answered ? `<div class="feedback-banner ${isRight ? 'good' : 'bad'}"><div>${isRight ? L.correctMsg : L.wrongMsg}</div><div style="font-weight:600; margin-top:4px;">${escapeHtml(q.exp)}</div></div>` : ""}
      <div class="quiz-footer">
        <span style="font-weight:700;">${subj.rtl ? `النقاط: ${prScore} / ${total}` : `Score: ${prScore} / ${total}`}</span>
        ${answered ? `<button class="action-btn primary" onclick="nextPractice()">${prIndex === total - 1 ? L.finishPr : L.next}</button>` : ""}
      </div>
    </div>
  `;
}
function answerPractice(idx) {
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  prSelected = idx;
  const ok = idx === subj.practice[prIndex].ans;
  prAnswers[prIndex] = ok;
  if (ok) prScore++;
  playTone(ok); render();
}
function nextPractice() {
  const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
  prIndex++; prSelected = null;
  if (prIndex >= subj.practice.length) { awardStar(subj.id, "pr"); launchConfetti(); }
  render();
}
function restartPractice() { prIndex = 0; prSelected = null; prScore = 0; prAnswers = {}; render(); }

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function render() {
  updateTopBar();
  if (!currentSubjectId) renderHome();
  else {
    const subj = currentTermData().subjects.find(s => s.id === currentSubjectId);
    if (subj) renderSubjectWorkspace(subj);
    else renderHome();
  }
}

document.addEventListener("keydown", e => {
  if (e.code === "Space" && currentSubjectId && currentTab === "flashcards") {
    e.preventDefault();
    flipCard();
  }
});

render();
</script>
</body>
</html>
"""


def main() -> None:
    manifest = build_audio_manifest()
    validate_data()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    AUDIO_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    AUDIO_MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    clip_texts = {
        c["key"]: {
            "text": c["text"],
            "lang": "fr-FR" if c["voice"].startswith("fr") else ("ar-AE" if c["voice"].startswith("ar") else "en-US"),
        }
        for c in (TERM1_NOTE_CLIPS + TERM2_NOTE_CLIPS)
    }

    html = (
        HTML_TEMPLATE
        .replace("__TERMS_JSON__", json.dumps(TERMS_DATA, ensure_ascii=False))
        .replace("__CLIP_TEXTS_JSON__", json.dumps(clip_texts, ensure_ascii=False))
    )
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {INDEX_HTML} ({INDEX_HTML.stat().st_size:,} bytes)")
    print(f"Wrote {AUDIO_MANIFEST} ({len(manifest)} total audio clips)")


if __name__ == "__main__":
    main()
