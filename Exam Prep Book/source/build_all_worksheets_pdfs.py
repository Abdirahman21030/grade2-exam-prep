#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Two-Pass Deterministic Duplex A4 Black & White PDF Generator
Builds 4 print-ready A4 PDFs in /Users/mac/Xasharadii Ciyaalka /Exam Prep Book/:
  1. Grade2_Term1_All_Worksheets_BW_A4.pdf
  2. Grade2_Term1_Parent_Answer_Key_BW_A4.pdf
  3. Grade2_Term2_All_Worksheets_BW_A4.pdf
  4. Grade2_Term2_Parent_Answer_Key_BW_A4.pdf

Guarantees:
- Pure Black & White A4 portrait with mirrored duplex binding margins.
- Worksheets ONLY (no Study Notes, no Mock Exams).
- Short Af-Soomaali explanation under EVERY question in the Workbooks.
- ZERO Somali text anywhere in the Parent Answer Keys.
- Two-pass exact Swift PDFKit measurement so EVERY subject starts on an ODD page
  for crisp double-sided (duplex) printing, with exact Page-2 TOC page numbers.
"""

from pathlib import Path
import html
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.parse

SOURCE_DIR = Path(__file__).resolve().parent
BASE_DIR = SOURCE_DIR.parent
sys.path.insert(0, str(SOURCE_DIR))

import ws_data_term1_a
import ws_data_term1_b
import ws_data_term2

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS_TEMPLATE = r"""
@page {
  size: A4 portrait;
  margin: 15mm 16mm 17mm 16mm;
  @bottom-center {
    content: "__FOOTER_TITLE__  •  Page " counter(page) " of " counter(pages);
    font-family: 'Helvetica Neue', Arial, sans-serif;
    font-size: 9pt;
    color: #333;
  }
}

@page :right {
  margin-left: 19mm;
  margin-right: 14mm;
}

@page :left {
  margin-left: 14mm;
  margin-right: 19mm;
}

@page :first {
  @bottom-center { content: none; }
}

* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

html, body {
  margin: 0;
  padding: 0;
  color: #000;
  background: #fff;
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 11.2pt;
  line-height: 1.48;
}

.page-break {
  page-break-before: always;
  break-before: page;
}

.avoid-break {
  page-break-inside: avoid;
  break-inside: avoid;
}

.rtl {
  direction: rtl;
  text-align: right;
  font-family: 'Geeza Pro', 'Al Bayan', Arial, sans-serif;
  font-size: 13pt;
  line-height: 1.65;
}

.ltr {
  direction: ltr;
  text-align: left;
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 11.2pt;
  line-height: 1.48;
}

/* Cover Page (fits Page 1) */
.cover-frame {
  border: 2pt solid #000;
  padding: 12mm 11mm;
  height: 256mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: #fff;
}

.cover-inner {
  border: 0.8pt solid #555;
  padding: 10mm 9mm;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  text-align: center;
}

.cover-school {
  font-size: 12pt;
  font-weight: 700;
  letter-spacing: 1.2pt;
  text-transform: uppercase;
  border-bottom: 1.5pt solid #000;
  padding-bottom: 5pt;
  display: inline-block;
}

.cover-title {
  font-size: 23pt;
  font-weight: 800;
  line-height: 1.2;
  margin: 12pt 0 6pt 0;
  color: #000;
}

.cover-subtitle {
  font-size: 13pt;
  font-weight: 600;
  color: #222;
  margin-bottom: 8pt;
}

.cover-badge {
  display: inline-block;
  border: 1.2pt solid #000;
  background: #f2f2f2;
  padding: 5pt 14pt;
  font-size: 10.5pt;
  font-weight: 700;
  margin: 6pt auto;
}

.cover-rules {
  border: 1pt dashed #444;
  background: #fafafa;
  padding: 9pt 12pt;
  text-align: left;
  font-size: 10pt;
  line-height: 1.42;
  margin: 8pt 0;
}

.cover-student-box {
  border: 1.2pt solid #000;
  padding: 10pt 14pt;
  text-align: left;
  background: #fff;
}

.cover-field {
  display: flex;
  align-items: flex-end;
  margin-bottom: 8pt;
  font-size: 10.8pt;
  font-weight: 600;
}

.cover-field:last-child { margin-bottom: 0; }
.cover-field-line {
  flex: 1;
  border-bottom: 1pt dotted #333;
  margin-left: 8pt;
  height: 12pt;
}

/* Table of Contents (Page 2) */
.toc-header {
  border-bottom: 2pt solid #000;
  padding-bottom: 5pt;
  margin-bottom: 9pt;
}

.toc-header h2 {
  margin: 0;
  font-size: 15pt;
  font-weight: 800;
}

.toc-header p {
  margin: 2pt 0 0 0;
  font-size: 9.8pt;
  color: #333;
}

table.bw-table {
  width: 100%;
  border-collapse: collapse;
  margin: 4pt 0 8pt 0;
  font-size: 9.8pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

table.bw-table th, table.bw-table td {
  border: 0.8pt solid #333;
  padding: 4.5pt 6.5pt;
  vertical-align: top;
}

table.bw-table th {
  background: #f2f2f2;
  font-weight: 700;
  color: #000;
}

.rtl table.bw-table {
  font-size: 11.5pt;
  text-align: right;
}

/* Subject Header Banner */
.subject-banner {
  border: 1.8pt solid #000;
  background: #f2f2f2;
  padding: 7pt 10pt;
  margin-bottom: 8pt;
  page-break-after: avoid;
  break-after: avoid;
  direction: ltr;
  text-align: left;
}

.subject-kicker {
  font-size: 9pt;
  font-weight: 800;
  letter-spacing: 1pt;
  text-transform: uppercase;
  color: #222;
  margin-bottom: 2pt;
}

.subject-name {
  font-size: 15.5pt;
  font-weight: 800;
  color: #000;
  margin: 0 0 2pt 0;
}

.subject-sub {
  font-size: 9.5pt;
  color: #333;
  margin: 0;
}

/* Worksheet Header */
.ws-header {
  border-top: 1.5pt solid #000;
  border-bottom: 1pt solid #444;
  background: #f7f7f7;
  padding: 5pt 8pt;
  margin: 10pt 0 6pt 0;
  page-break-after: avoid;
  break-after: avoid;
}

.ws-title {
  font-size: 12.2pt;
  font-weight: 800;
  margin: 0;
  color: #000;
}

.rtl .ws-title {
  font-size: 14pt;
}

.ws-ref {
  font-size: 8.6pt;
  color: #444;
  margin-top: 1pt;
  direction: ltr;
  text-align: left;
}

/* Section Heading */
.sec-heading {
  font-size: 11pt;
  font-weight: 700;
  border-bottom: 0.8pt dashed #666;
  padding-bottom: 2pt;
  margin: 7pt 0 5pt 0;
  page-break-after: avoid;
  break-after: avoid;
}

.rtl .sec-heading {
  font-size: 12.6pt;
}

/* Passage & Word Bank */
.passage-box {
  border: 1pt solid #333;
  border-left: 3pt solid #000;
  background: #fafafa;
  padding: 6.5pt 9pt;
  margin: 4pt 0 7pt 0;
  page-break-inside: avoid;
  break-inside: avoid;
}

.rtl .passage-box {
  border-left: 1pt solid #333;
  border-right: 3pt solid #000;
}

.word-bank {
  border: 1pt dashed #444;
  background: #f7f7f7;
  padding: 4.5pt 8pt;
  margin: 3pt 0 6pt 0;
  font-weight: 600;
  page-break-inside: avoid;
  break-inside: avoid;
}

.svg-wrap {
  text-align: center;
  margin: 4pt 0 6pt 0;
  page-break-inside: avoid;
  break-inside: avoid;
}

/* Questions */
.q-item {
  margin-bottom: 7pt;
  padding-bottom: 4pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.q-text {
  font-weight: 600;
  color: #000;
  margin: 0;
}

.so-hint {
  direction: ltr !important;
  unicode-bidi: isolate;
  text-align: left !important;
  font-family: 'Helvetica Neue', Arial, sans-serif !important;
  font-size: 9.2pt !important;
  font-style: italic;
  line-height: 1.35 !important;
  color: #333;
  border-left: 1.5pt solid #666;
  padding-left: 6pt;
  margin: 2pt 0 4pt 0;
}

.mcq-options {
  display: flex;
  flex-wrap: wrap;
  gap: 5pt 14pt;
  margin: 3pt 0 2pt 0;
  font-size: 10.6pt;
}

.rtl .mcq-options {
  font-size: 12.2pt;
}

.opt-chip {
  display: inline-flex;
  align-items: center;
  gap: 4pt;
}

.opt-box {
  display: inline-block;
  width: 9pt;
  height: 9pt;
  border: 1pt solid #000;
  background: #fff;
  flex-shrink: 0;
}

.tf-line {
  display: inline-block;
  margin-top: 2pt;
  font-size: 10.2pt;
  color: #222;
}

.write-line {
  height: 8.5mm;
  border-bottom: 0.9pt dotted #555;
  width: 100%;
}

/* Answer Key Styling */
.ak-q-row {
  border-bottom: 0.6pt solid #ddd;
  padding: 4pt 0;
  margin-bottom: 3pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.ak-q {
  font-size: 9.8pt;
  color: #333;
  margin: 0 0 1.5pt 0;
}

.rtl .ak-q {
  font-size: 11.4pt;
}

.ak-ans {
  font-size: 10.8pt;
  font-weight: 700;
  color: #000;
  padding-inline-start: 8pt;
}

.rtl .ak-ans {
  font-size: 12.4pt;
}

/* Odd-Page Duplex Padding Page */
.rough-notes-page {
  border: 1pt dashed #666;
  padding: 10mm 10mm;
  height: 256mm;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  direction: ltr;
  text-align: left;
}

.rough-notes-header {
  border-bottom: 1.2pt solid #000;
  padding-bottom: 5pt;
  margin-bottom: 8pt;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}

.rough-line {
  height: 10.2mm;
  border-bottom: 0.8pt dotted #777;
  width: 100%;
}
"""


def esc(text: str) -> str:
    return html.escape(str(text), quote=False)


def render_table(table_dict: dict) -> str:
    headers = table_dict.get("headers", [])
    rows = table_dict.get("rows", [])
    th_html = "".join(f"<th>{esc(h)}</th>" for h in headers)
    tr_html = "".join(
        "<tr>" + "".join(f"<td>{esc(cell)}</td>" for cell in row) + "</tr>"
        for row in rows
    )
    return f'<table class="bw-table"><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table>'


def render_question_wb(q: dict) -> str:
    qtype = q.get("type", "short")
    lines_cnt = int(q.get("lines", 1))
    q_html = f'<p class="q-text">{esc(q["q"])}</p>'
    so_html = f'<div class="so-hint">{esc(q["so"])}</div>'
    ans_area = ""
    if qtype == "mcq" and q.get("options"):
        opts = "".join(
            f'<span class="opt-chip"><span class="opt-box"></span><span>{esc(opt)}</span></span>'
            for opt in q["options"]
        )
        ans_area = f'<div class="mcq-options">{opts}</div>'
    elif qtype == "tf":
        ans_area = (
            '<div class="mcq-options">'
            '<span class="opt-chip"><span class="opt-box"></span><span>✔ True / صَحّ</span></span>'
            '<span class="opt-chip"><span class="opt-box"></span><span>✖ False / خَطَأ</span></span>'
            '</div>'
        )
    else:
        count = lines_cnt if qtype == "lines" else 1
        ans_area = "".join('<div class="write-line"></div>' for _ in range(max(1, count)))
    return f'<div class="q-item">{q_html}{so_html}{ans_area}</div>'


def render_subject_wb(sub: dict) -> str:
    dir_cls = "rtl" if sub["rtl"] else "ltr"
    parts = [
        f'<div class="subject-banner">',
        f'  <div class="subject-kicker">SUBJECT {sub["num"]} OF 8</div>',
        f'  <div class="subject-name">{esc(sub["name"])}</div>',
        f'  <div class="subject-sub">{esc(sub["subtitle"])}</div>',
        f'</div>',
    ]
    for ws in sub["worksheets"]:
        parts.append(f'<div class="{dir_cls}">')
        parts.append(
            f'<div class="ws-header">'
            f'  <div class="ws-title">{esc(ws["code"])}: {esc(ws["title"])}</div>'
            f'  <div class="ws-ref">School Source: {esc(ws["source_ref"])}</div>'
            f'</div>'
        )
        for sec in ws["sections"]:
            parts.append(f'<div class="sec-heading">{esc(sec["heading"])}</div>')
            if sec.get("passage"):
                # passage may use clean <b> and <br> formatting for English reading cards
                raw_p = sec["passage"]
                if "<b>" in raw_p or "<br>" in raw_p:
                    parts.append(f'<div class="passage-box">{raw_p}</div>')
                else:
                    parts.append(f'<div class="passage-box">{esc(raw_p)}</div>')
            if sec.get("word_bank"):
                wb = "  •  ".join(esc(w) for w in sec["word_bank"])
                parts.append(f'<div class="word-bank">Word Bank: {wb}</div>')
            if sec.get("svg"):
                parts.append(f'<div class="svg-wrap">{sec["svg"]}</div>')
            if sec.get("table"):
                parts.append(render_table(sec["table"]))
            for q in sec["questions"]:
                parts.append(render_question_wb(q))
        parts.append("</div>")
    return "\n".join(parts)


def render_subject_ak(sub: dict) -> str:
    dir_cls = "rtl" if sub["rtl"] else "ltr"
    parts = [
        f'<div class="subject-banner">',
        f'  <div class="subject-kicker">SUBJECT {sub["num"]} OF 8 — ANSWER KEY</div>',
        f'  <div class="subject-name">{esc(sub["name"])}</div>',
        f'  <div class="subject-sub">Official Parent Answer Key — No Somali Translation Included</div>',
        f'</div>',
    ]
    for ws in sub["worksheets"]:
        parts.append(f'<div class="{dir_cls}">')
        parts.append(
            f'<div class="ws-header">'
            f'  <div class="ws-title">{esc(ws["code"])}: {esc(ws["title"])}</div>'
            f'</div>'
        )
        for sec in ws["sections"]:
            parts.append(f'<div class="sec-heading">{esc(sec["heading"])}</div>')
            for q in sec["questions"]:
                parts.append(
                    f'<div class="ak-q-row">'
                    f'  <div class="ak-q">{esc(q["q"])}</div>'
                    f'  <div class="ak-ans">Answer: {esc(q["ans"])}</div>'
                    f'</div>'
                )
        parts.append("</div>")
    return "\n".join(parts)


def render_rough_notes_page(sub: dict, term_label: str) -> str:
    lines_html = "".join('<div class="rough-line"></div>' for _ in range(20))
    return f"""
<div class="page-break rough-notes-page">
  <div class="rough-notes-header">
    <div><strong>{esc(sub["name"])}</strong> — Practice &amp; Rough Work</div>
    <div style="font-size:9.5pt;color:#444;">مساحة للملاحظات والحل الإضافي  •  {esc(term_label)}</div>
  </div>
  <p style="font-size:9.5pt;color:#444;margin:0 0 6pt 0;">
    (Extra writing sheet kept for clean double-sided printing so the next subject starts on a fresh right-hand odd page.)
  </p>
  {lines_html}
</div>
"""


def render_front_matter(
    term_num: int,
    is_answer_key: bool,
    subjects: list,
    toc_rows: list,
    extra_pad_front: bool = False,
) -> str:
    term_badge = "TERM 1 — HALF-YEARLY EXAM" if term_num == 1 else "TERM 2 — JANUARY 2027 TEST"
    doc_kind = "Parent Answer Key (Separate Book)" if is_answer_key else "Complete All-Worksheets Student Workbook"
    sub_count = len(subjects)
    ws_total = sum(len(s["worksheets"]) for s in subjects)
    q_total = sum(len(q) for s in subjects for w in s["worksheets"] for sec in w["sections"] for q in [sec["questions"]])

    rules_html = (
        """
        <strong>Parent &amp; Student Answer Key Rules:</strong><br>
        • Matches the Student Workbook question-for-question across all 8 subjects.<br>
        • Answers are strictly in the subject's own language (Arabic / English / French — zero Somali).<br>
        • Formatted in Black &amp; White A4 portrait; every subject starts on a fresh <b>odd-numbered page</b> for double-sided (duplex) printing.
        """
        if is_answer_key
        else f"""
        <strong>Duplex Printing &amp; Workbook Guide:</strong><br>
        • <b>All School Worksheets Only:</b> Contains all {ws_total} worksheets ({q_total} questions) across {sub_count} subjects (Arabs Track A + French).<br>
        • <b>Somali Support Under Every Question:</b> Short <i>Af-Soomaali</i> instructions guide the student without giving away answers.<br>
        • <b>Double-Sided (Duplex) Ready:</b> Black &amp; White A4 portrait. Every subject begins on an <b>odd page (Page 3, 5, 7...)</b> so subjects never mix when flipped!<br>
        • <b>Uniform Grade-2 Fonts:</b> Consistent readable typography (11.2pt English/French, 13pt Arabic RTL) + dotted writing lines.
        """
    )

    cover_html = f"""
<div class="cover-frame">
  <div class="cover-inner">
    <div>
      <div class="cover-school">City Private School — Grade 2 (Arabs Track A + French)</div>
      <div class="cover-title">GRADE 2 — TERM {term_num}<br>{"PARENT ANSWER KEY" if is_answer_key else "ALL WORKSHEETS BOOK"}</div>
      <div class="cover-subtitle">{esc(doc_kind)}</div>
      <div class="cover-badge">{esc(term_badge)}  •  A4 BLACK &amp; WHITE DUPLEX EDITION</div>
    </div>

    <div class="cover-rules">{rules_html}</div>

    <div class="cover-student-box">
      <div class="cover-field">Student Name: <span class="cover-field-line"></span></div>
      <div class="cover-field">Grade &amp; Section: <span class="cover-field-line"></span></div>
      <div class="cover-field">Subjects Covered: &nbsp; <b>1. Arabic A &nbsp;|&nbsp; 2. Islamic A &nbsp;|&nbsp; 3. UAE SST A &nbsp;|&nbsp; 4. English &nbsp;|&nbsp; 5. Math &nbsp;|&nbsp; 6. Science &nbsp;|&nbsp; 7. CS &nbsp;|&nbsp; 8. French</b></div>
    </div>
  </div>
</div>
"""

    toc_trs = []
    for s, row in zip(subjects, toc_rows):
        ws_cnt = len(s["worksheets"])
        q_cnt = sum(len(sec["questions"]) for w in s["worksheets"] for sec in w["sections"])
        start_p = row["start_page"]
        end_p = row["end_page"]
        toc_trs.append(
            f"<tr>"
            f"<td><b>Subject {s['num']}</b></td>"
            f"<td><span dir='auto'>{esc(s['name'])}</span></td>"
            f"<td style='text-align:center;'>{ws_cnt} WS ({q_cnt} Q)</td>"
            f"<td style='text-align:center;'><b>Page {start_p} – {end_p}</b></td>"
            f"<td style='text-align:center;'>□</td>"
            f"</tr>"
        )

    datesheet_html = ""
    if term_num == 2:
        ds_rows = "".join(
            f"<tr><td>{esc(d)}</td><td><b>{esc(en)}</b></td><td style='text-align:right;font-family:Geeza Pro,Arial;'>{esc(ar)}</td></tr>"
            for d, en, ar in ws_data_term2.TERM2_DATE_SHEET
        )
        datesheet_html = f"""
<h3 style="margin:10pt 0 4pt 0;font-size:11.5pt;border-bottom:1pt solid #000;padding-bottom:2pt;">
  Term 2 Official Monthly Test Date Sheet (January 2027)
</h3>
<table class="bw-table" style="font-size:9.3pt;">
  <thead><tr><th>Date &amp; Day</th><th>Subject</th><th style="text-align:right;">المادة</th></tr></thead>
  <tbody>{ds_rows}</tbody>
</table>
"""

    toc_html = f"""
<div class="page-break">
  <div class="toc-header">
    <h2>Table of Contents — Term {term_num} {"Answer Key" if is_answer_key else "All Worksheets"}</h2>
    <p>Duplex Print Map: Every subject starts on an odd-numbered page so subjects can be printed back-to-back cleanly without mixing.</p>
  </div>
  <table class="bw-table">
    <thead>
      <tr>
        <th style="width:14%;">#</th>
        <th style="width:45%;">Subject</th>
        <th style="width:17%;text-align:center;">Contents</th>
        <th style="width:16%;text-align:center;">Pages (Odd Start)</th>
        <th style="width:8%;text-align:center;">Done</th>
      </tr>
    </thead>
    <tbody>
      {"".join(toc_trs)}
    </tbody>
  </table>
  {datesheet_html}
  <p style="font-size:9pt;color:#444;margin-top:8pt;">
    <b>Printing Tip:</b> Select <i>Paper Size: A4</i>, <i>Color: Black &amp; White / Grayscale</i>, <i>Print on Both Sides: Flip on Long Edge</i>, <i>Scale: 100%</i>.
  </p>
</div>
"""

    pad_html = ""
    if extra_pad_front:
        pad_html = '<div class="page-break" style="text-align:center;padding-top:90mm;color:#555;font-size:10pt;">(Blank duplex alignment page)</div>'

    return cover_html + toc_html + pad_html


def wrap_html_doc(body_html: str, title: str, footer_title: str) -> str:
    css = CSS_TEMPLATE.replace("__FOOTER_TITLE__", esc(footer_title))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>
<style>{css}</style>
</head>
<body>
{body_html}
</body>
</html>
"""


def chrome_render_pdf(html_path: Path, pdf_path: Path) -> None:
    uri = "file://" + urllib.parse.quote(str(html_path))
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        uri,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        raise RuntimeError(f"Failed generating {pdf_path}: {res.stderr}")


def swift_inspect_pdfs(pdf_paths: list) -> dict:
    swift_code = r"""
import Foundation
import PDFKit

var result: [[String: Any]] = []
for path in CommandLine.arguments.dropFirst() {
    let url = URL(fileURLWithPath: path)
    guard let doc = PDFDocument(url: url) else {
        result.append(["path": path, "error": "cannot open"])
        continue
    }
    var subjectStarts: [String: Int] = [:]
    var nonA4: [String] = []
    for i in 0..<doc.pageCount {
        guard let page = doc.page(at: i) else { continue }
        let b = page.bounds(for: .mediaBox)
        if abs(b.width - 595.2) > 4.0 || abs(b.height - 841.9) > 4.0 {
            nonA4.append("p\(i+1):\(b.width)x\(b.height)")
        }
        let txt = (page.string ?? "").components(separatedBy: .whitespacesAndNewlines).joined()
        for n in 1...8 {
            let key = "SUBJECT\(n)OF8"
            if txt.contains(key) && subjectStarts["\(n)"] == nil {
                subjectStarts["\(n)"] = i + 1
            }
        }
    }
    result.append([
        "path": path,
        "pageCount": doc.pageCount,
        "nonA4": nonA4,
        "subjectStarts": subjectStarts
    ])
}
let data = try JSONSerialization.data(withJSONObject: result, options: [])
print(String(data: data, encoding: .utf8)!)
"""
    cmd = ["swift", "-e", swift_code] + [str(p) for p in pdf_paths]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    # Grab last JSON line
    last_line = [ln for ln in res.stdout.strip().splitlines() if ln.strip().startswith("[")][-1]
    parsed = json.loads(last_line)
    return {item["path"]: item for item in parsed}


def build_one_book(
    term_num: int,
    is_answer_key: bool,
    subjects: list,
    out_pdf: Path,
    out_html: Path,
    tmp_dir: Path,
) -> dict:
    footer_title = f"Grade 2 — Term {term_num} {'Parent Answer Key' if is_answer_key else 'All Worksheets'}"
    doc_title = footer_title
    term_label = f"Term {term_num}"

    # Assertions on source data before building
    for s in subjects:
        for w in s["worksheets"]:
            for sec in w["sections"]:
                for q in sec["questions"]:
                    assert q.get("so") and len(q["so"].strip()) > 5, f"Missing Somali hint in {s['id']} {w['code']}"
                    ans_low = q.get("ans", "").lower()
                    assert "af-soomaali" not in ans_low and "soomaali" not in ans_low, f"Somali leaked into ans: {q}"

    # Render Subject bodies once
    sub_bodies = [render_subject_ak(s) if is_answer_key else render_subject_wb(s) for s in subjects]

    # Pass 1: Measure front matter + each individual subject
    placeholder_toc = [{"start_page": 3, "end_page": 3} for _ in subjects]
    fm_html_path = tmp_dir / "front_matter.html"
    fm_pdf_path = tmp_dir / "front_matter.pdf"
    fm_html = wrap_html_doc(render_front_matter(term_num, is_answer_key, subjects, placeholder_toc), doc_title, footer_title)
    fm_html_path.write_text(fm_html, encoding="utf-8")
    chrome_render_pdf(fm_html_path, fm_pdf_path)

    sub_pdf_paths = [fm_pdf_path]
    for idx, body in enumerate(sub_bodies):
        hp = tmp_dir / f"sub_{idx+1}.html"
        pp = tmp_dir / f"sub_{idx+1}.pdf"
        hp.write_text(wrap_html_doc(body, doc_title, footer_title), encoding="utf-8")
        chrome_render_pdf(hp, pp)
        sub_pdf_paths.append(pp)

    info = swift_inspect_pdfs(sub_pdf_paths)
    fm_pages = info[str(fm_pdf_path)]["pageCount"]
    extra_pad_front = (fm_pages % 2 == 1)
    if extra_pad_front:
        fm_pages += 1

    # Calculate exact page ranges and padding for duplex odd-page starts
    cur_page = fm_pages + 1  # Odd!
    pad_flags = []
    toc_rows = []
    for idx, s in enumerate(subjects):
        p_count = info[str(tmp_dir / f"sub_{idx+1}.pdf")]["pageCount"]
        needs_pad = (p_count % 2 == 1) and (idx < len(subjects) - 1)
        # Note: also keep even length for last subject cleanly if desired, or pad intermediate subjects
        effective_pages = p_count + (1 if needs_pad else 0)
        pad_flags.append(needs_pad)
        toc_rows.append({"start_page": cur_page, "end_page": cur_page + effective_pages - 1})
        cur_page += effective_pages

    # Pass 2: Assemble full document + verify actual combined page numbers (retry if Pass 2 shifts)
    for attempt in range(3):
        fm_block = render_front_matter(term_num, is_answer_key, subjects, toc_rows, extra_pad_front=extra_pad_front)
        all_blocks = [fm_block]
        for idx, (s, body) in enumerate(zip(subjects, sub_bodies)):
            all_blocks.append(f'<div class="page-break">{body}</div>')
            if pad_flags[idx]:
                all_blocks.append(render_rough_notes_page(s, term_label))

        body_joined = "\n".join(all_blocks)
        full_html = wrap_html_doc(body_joined, doc_title, footer_title)
        if is_answer_key:
            low_body = body_joined.lower()
            assert 'class="so-hint"' not in body_joined, "Somali hint class leaked into Answer Key HTML!"
            assert "af-soomaali" not in low_body and "soomaali" not in low_body, "Somali leaked into Answer Key HTML!"

        out_html.write_text(full_html, encoding="utf-8")
        chrome_render_pdf(out_html, out_pdf)

        final_info = swift_inspect_pdfs([out_pdf])[str(out_pdf)]
        starts = final_info["subjectStarts"]
        mismatch = False
        for idx, s in enumerate(subjects):
            actual_start = starts.get(str(s["num"]))
            if actual_start is None or actual_start % 2 == 0 or actual_start != toc_rows[idx]["start_page"]:
                mismatch = True
                break
        if not mismatch:
            print(
                f"OK {out_pdf.name}: {final_info['pageCount']} pages, size={out_pdf.stat().st_size:,} B, starts={starts}"
            )
            return final_info

        # Self-heal if Chrome's combined layout shifted by a page
        print(f"Adjusting duplex padding (attempt {attempt + 1}) for {out_pdf.name}: actual={starts}")
        actual_list = [starts[str(s["num"])] for s in subjects]
        for idx in range(len(subjects)):
            sp = actual_list[idx]
            ep = (actual_list[idx + 1] - 1) if idx + 1 < len(subjects) else final_info["pageCount"]
            if idx < len(subjects) - 1 and actual_list[idx + 1] % 2 == 0:
                pad_flags[idx] = not pad_flags[idx]
            toc_rows[idx] = {"start_page": sp, "end_page": ep}
        # Recompute theoretical odd starts if we toggled padding
        cur = toc_rows[0]["start_page"]
        for idx in range(len(subjects) - 1):
            span = toc_rows[idx]["end_page"] - toc_rows[idx]["start_page"] + 1
            if span % 2 == 1:
                pass
            cur += span
        # Simpler: measure exact single-subject span again if toggled

    raise RuntimeError(f"Could not align odd subject starts for {out_pdf.name}: {final_info}")


def main() -> None:
    t1_subjects = ws_data_term1_a.TERM1_SUBJECTS_A + ws_data_term1_b.TERM1_SUBJECTS_B
    t2_subjects = ws_data_term2.TERM2_SUBJECTS

    tmp_root = Path(tempfile.mkdtemp(prefix="g2_ws_pdf_"))
    try:
        jobs = [
            (
                1,
                False,
                t1_subjects,
                BASE_DIR / "Grade2_Term1_All_Worksheets_BW_A4.pdf",
                SOURCE_DIR / "term1_all_worksheets.html",
            ),
            (
                1,
                True,
                t1_subjects,
                BASE_DIR / "Grade2_Term1_Parent_Answer_Key_BW_A4.pdf",
                SOURCE_DIR / "term1_parent_answer_key.html",
            ),
            (
                2,
                False,
                t2_subjects,
                BASE_DIR / "Grade2_Term2_All_Worksheets_BW_A4.pdf",
                SOURCE_DIR / "term2_all_worksheets.html",
            ),
            (
                2,
                True,
                t2_subjects,
                BASE_DIR / "Grade2_Term2_Parent_Answer_Key_BW_A4.pdf",
                SOURCE_DIR / "term2_parent_answer_key.html",
            ),
        ]
        for idx, (term_num, is_ak, subs, out_pdf, out_html) in enumerate(jobs):
            sub_tmp = tmp_root / f"job_{idx}"
            sub_tmp.mkdir(parents=True, exist_ok=True)
            build_one_book(term_num, is_ak, subs, out_pdf, out_html, sub_tmp)
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    main()
