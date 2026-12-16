#!/usr/bin/env python3
"""
Generates the Grade 2 Term-2 Exam Preparation Workbook (January 2027 Monthly Test)
and the separate Parent Answer Key as clean, Black & White, print-ready A4 PDFs.
"""

from pathlib import Path
import subprocess
import urllib.parse

BASE_DIR = Path("/Users/mac/Xasharadii Ciyaalka /Exam Prep Book")
SOURCE_DIR = BASE_DIR / "source"
WORKBOOK_HTML = SOURCE_DIR / "workbook.html"
ANSWER_KEY_HTML = SOURCE_DIR / "answer_key.html"
WORKBOOK_PDF = BASE_DIR / "Grade2_Term2_Exam_Prep_Workbook_Jan2027.pdf"
ANSWER_KEY_PDF = BASE_DIR / "Grade2_Term2_Parent_Answer_Key_Jan2027.pdf"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS_COMMON = r"""
@page {
  size: A4 portrait;
  margin: 15mm 18mm 17mm 18mm;
  @bottom-center {
    content: "Grade 2 Exam Prep (Jan 2027)  •  Page " counter(page) " of " counter(pages);
    font-family: 'Helvetica Neue', Arial, sans-serif;
    font-size: 9pt;
    color: #555;
  }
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
  color: #111;
  background: #fff;
  font-family: 'Helvetica Neue', Arial, sans-serif;
  font-size: 11.2pt;
  line-height: 1.5;
}

.ltr {
  direction: ltr;
  text-align: left;
  font-family: 'Helvetica Neue', Arial, sans-serif;
}

.rtl {
  direction: rtl;
  text-align: right;
  font-family: 'Geeza Pro', 'Al Bayan', 'Arial', sans-serif;
  font-size: 12pt;
  line-height: 1.68;
}

.page-break {
  page-break-before: always;
  break-before: page;
}

.avoid-break {
  page-break-inside: avoid;
  break-inside: avoid;
}

h1, h2, h3, h4 {
  margin: 0 0 6pt 0;
  page-break-after: avoid;
  break-after: avoid;
}

p {
  margin: 0 0 6pt 0;
}

ul, ol {
  margin: 4pt 0 8pt 0;
  padding-inline-start: 18pt;
}

li {
  margin-bottom: 3pt;
}

/* Cover Page */
.cover-frame {
  border: 2.5pt solid #111;
  padding: 18mm 14mm;
  min-height: 258mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}

.cover-inner-border {
  border: 0.8pt solid #555;
  padding: 12mm 10mm;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  text-align: center;
}

.cover-school {
  font-size: 13pt;
  font-weight: 700;
  letter-spacing: 1.5pt;
  text-transform: uppercase;
  border-bottom: 1.5pt solid #111;
  padding-bottom: 6pt;
  display: inline-block;
}

.cover-title {
  font-size: 26pt;
  font-weight: 800;
  line-height: 1.2;
  margin: 14pt 0 8pt 0;
}

.cover-subtitle {
  font-size: 14pt;
  font-weight: 600;
  color: #222;
  margin-bottom: 10pt;
}

.cover-badge {
  display: inline-block;
  border: 1.5pt solid #111;
  background: #f3f3f3;
  padding: 6pt 16pt;
  font-size: 11.5pt;
  font-weight: 700;
  margin: 8pt auto;
}

.cover-student-box {
  border: 1.5pt solid #111;
  padding: 12pt 16pt;
  text-align: left;
  margin-top: 14pt;
  background: #fafafa;
}

.cover-field {
  display: flex;
  align-items: flex-end;
  margin-bottom: 10pt;
  font-size: 11.5pt;
  font-weight: 600;
}

.cover-field:last-child {
  margin-bottom: 0;
}

.cover-field-line {
  flex: 1;
  border-bottom: 1pt solid #222;
  margin-left: 8pt;
  height: 14pt;
}

.cover-footer-note {
  font-size: 10pt;
  color: #333;
  border-top: 1pt solid #bbb;
  padding-top: 8pt;
  margin-top: 12pt;
}

/* Section & Subject Banners */
.part-banner {
  border: 2pt solid #111;
  background: #f2f2f2;
  padding: 10pt 14pt;
  margin-bottom: 12pt;
  text-align: center;
}

.part-banner h2 {
  font-size: 15pt;
  margin: 0 0 3pt 0;
}

.part-banner p {
  margin: 0;
  font-size: 10.5pt;
  color: #333;
}

.subject-header {
  border: 2pt solid #111;
  padding: 10pt 12pt;
  margin-bottom: 10pt;
  background: #f5f5f5;
  page-break-inside: avoid;
  break-inside: avoid;
}

.subject-header-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8pt;
  border-bottom: 1pt solid #444;
  padding-bottom: 5pt;
  margin-bottom: 6pt;
}

.subject-title {
  font-size: 16pt;
  font-weight: 800;
  margin: 0;
}

.exam-pill {
  border: 1.2pt solid #111;
  background: #fff;
  padding: 2pt 8pt;
  font-size: 9.5pt;
  font-weight: 700;
  white-space: nowrap;
}

.subject-meta {
  font-size: 10pt;
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 6pt;
}

.section-bar {
  border-bottom: 1.8pt solid #111;
  background: #efefef;
  padding: 4pt 8pt;
  font-size: 12pt;
  font-weight: 700;
  margin: 12pt 0 8pt 0;
  page-break-after: avoid;
  break-after: avoid;
}

.mock-header {
  border: 1.8pt solid #111;
  padding: 8pt 10pt;
  margin-bottom: 10pt;
  background: #f6f6f6;
  page-break-inside: avoid;
  break-inside: avoid;
}

.mock-header-title {
  font-size: 13pt;
  font-weight: 800;
  text-align: center;
  margin-bottom: 6pt;
  border-bottom: 1pt solid #777;
  padding-bottom: 4pt;
}

.mock-meta-row {
  display: flex;
  justify-content: space-between;
  gap: 10pt;
  font-size: 10pt;
  font-weight: 600;
}

/* Boxes & Tables */
.note-box {
  border: 1pt solid #333;
  padding: 8pt 10pt;
  margin-bottom: 9pt;
  background: #fff;
  page-break-inside: avoid;
  break-inside: avoid;
}

.note-box-gray {
  border: 1pt solid #222;
  background: #f7f7f7;
  padding: 8pt 10pt;
  margin-bottom: 9pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.box-title {
  font-weight: 700;
  font-size: 11pt;
  margin-bottom: 4pt;
  border-bottom: 0.8pt dashed #666;
  padding-bottom: 2pt;
}

.hint-box {
  border: 1.2pt dashed #222;
  background: #f9f9f9;
  padding: 5pt 8pt;
  margin: 5pt 0 8pt 0;
  font-size: 10.5pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 6pt 0 10pt 0;
  font-size: 10.5pt;
}

th, td {
  border: 0.9pt solid #222;
  padding: 5pt 7pt;
  vertical-align: top;
}

th {
  background: #ececec;
  font-weight: 700;
}

.q-block {
  margin-bottom: 10pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.q-title {
  font-weight: 700;
  margin-bottom: 4pt;
}

.w-line {
  border-bottom: 1pt solid #555;
  height: 22pt;
  margin-bottom: 3pt;
  width: 100%;
}

.blank {
  display: inline-block;
  border-bottom: 1pt solid #222;
  min-width: 70pt;
  height: 13pt;
  vertical-align: baseline;
}

.blank-xs {
  display: inline-block;
  border-bottom: 1pt solid #222;
  min-width: 18pt;
  height: 13pt;
  vertical-align: baseline;
}

.blank-sm {
  display: inline-block;
  border-bottom: 1pt solid #222;
  min-width: 34pt;
  height: 13pt;
  vertical-align: baseline;
}

.blank-lg {
  display: inline-block;
  border-bottom: 1pt solid #222;
  min-width: 150pt;
  height: 13pt;
  vertical-align: baseline;
}

.two-col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10pt;
}

.three-col {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 8pt;
}

.mcq-opts {
  display: flex;
  flex-wrap: wrap;
  gap: 14pt;
  margin-top: 2pt;
  margin-bottom: 4pt;
  padding-inline-start: 12pt;
}

.pill-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 6pt;
  margin: 6pt 0;
}

.word-chip {
  border: 1pt solid #222;
  padding: 3pt 9pt;
  border-radius: 3pt;
  font-weight: 600;
  background: #fff;
}

/* Math H T O Grid */
.math-grid-wrap {
  display: flex;
  gap: 14pt;
  flex-wrap: wrap;
  margin: 6pt 0;
}

.math-card {
  border: 1pt solid #333;
  padding: 6pt 8pt;
  min-width: 105pt;
  page-break-inside: avoid;
  break-inside: avoid;
}

.hto-table {
  width: auto;
  margin: 4pt auto 0 auto;
  font-family: 'Courier New', monospace;
  font-size: 12pt;
  font-weight: 700;
}

.hto-table th, .hto-table td {
  width: 24pt;
  height: 22pt;
  text-align: center;
  padding: 2pt;
}

.hto-table tr.carry-row td {
  font-size: 9pt;
  height: 16pt;
  color: #555;
  border-style: dashed;
}

.hto-table tr.ans-row td {
  height: 26pt;
  border-top: 1.8pt solid #111;
  border-bottom: 1.8pt solid #111;
}

/* Arabic specific adjustments */
.rtl .box-title {
  font-size: 12.2pt;
}

.rtl .subject-title {
  font-size: 17pt;
}

.rtl .section-bar {
  font-size: 13pt;
}

.rtl table {
  font-size: 11.5pt;
}

.quran-box {
  border: 1.5pt solid #111;
  background: #f9f9f9;
  padding: 10pt 14pt;
  text-align: center;
  font-size: 14.5pt;
  line-height: 2.1;
  margin: 8pt 0;
  page-break-inside: avoid;
  break-inside: avoid;
}

.hadith-box {
  border: 1.3pt solid #222;
  background: #f9f9f9;
  padding: 8pt 12pt;
  font-size: 13pt;
  line-height: 1.95;
  margin: 6pt 0;
  page-break-inside: avoid;
  break-inside: avoid;
}

.drawing-box {
  border: 1.4pt solid #111;
  height: 120pt;
  margin: 6pt 0;
  padding: 6pt;
  background: #fff;
}

.small-muted {
  font-size: 9.2pt;
  color: #444;
}
"""


def svg_cover_art() -> str:
    return """
<svg width="260" height="72" viewBox="0 0 260 72" xmlns="http://www.w3.org/2000/svg" style="margin: 10pt auto; display:block;">
  <!-- Open Book -->
  <path d="M70 18 Q100 10 130 22 Q160 10 190 18 L190 58 Q160 50 130 60 Q100 50 70 58 Z" fill="#fff" stroke="#111" stroke-width="2"/>
  <line x1="130" y1="22" x2="130" y2="60" stroke="#111" stroke-width="2"/>
  <line x1="80" y1="28" x2="118" y2="30" stroke="#444" stroke-width="1.3"/>
  <line x1="80" y1="36" x2="118" y2="38" stroke="#444" stroke-width="1.3"/>
  <line x1="80" y1="44" x2="118" y2="46" stroke="#444" stroke-width="1.3"/>
  <line x1="142" y1="30" x2="180" y2="28" stroke="#444" stroke-width="1.3"/>
  <line x1="142" y1="38" x2="180" y2="36" stroke="#444" stroke-width="1.3"/>
  <line x1="142" y1="46" x2="180" y2="44" stroke="#444" stroke-width="1.3"/>
  <!-- Stars -->
  <polygon points="34,18 37,26 46,26 39,31 41,39 34,34 27,39 29,31 22,26 31,26" fill="none" stroke="#111" stroke-width="1.6"/>
  <polygon points="226,18 229,26 238,26 231,31 233,39 226,34 219,39 221,31 214,26 223,26" fill="none" stroke="#111" stroke-width="1.6"/>
</svg>
"""


def svg_math_poles() -> str:
    # 4 poles, each with 3 bulbs (B&W)
    poles = []
    for i in range(4):
        x = 22 + i * 70
        poles.append(f"""
        <g transform="translate({x},6)">
          <line x1="20" y1="10" x2="20" y2="54" stroke="#111" stroke-width="2.5"/>
          <line x1="6" y1="16" x2="34" y2="16" stroke="#111" stroke-width="1.8"/>
          <circle cx="8" cy="10" r="5" fill="#fff" stroke="#111" stroke-width="1.5"/>
          <circle cx="20" cy="6" r="5" fill="#fff" stroke="#111" stroke-width="1.5"/>
          <circle cx="32" cy="10" r="5" fill="#fff" stroke="#111" stroke-width="1.5"/>
          <line x1="12" y1="54" x2="28" y2="54" stroke="#111" stroke-width="2"/>
        </g>""")
    return f'<svg width="300" height="68" viewBox="0 0 300 68" xmlns="http://www.w3.org/2000/svg">{"".join(poles)}</svg>'


def svg_math_flowers() -> str:
    # 4 flowers, each with 4 petals
    flowers = []
    for i in range(4):
        x = 26 + i * 70
        flowers.append(f"""
        <g transform="translate({x},6)">
          <line x1="20" y1="26" x2="20" y2="58" stroke="#111" stroke-width="2"/>
          <circle cx="20" cy="12" r="5" fill="#fff" stroke="#111" stroke-width="1.4"/>
          <circle cx="20" cy="28" r="5" fill="#fff" stroke="#111" stroke-width="1.4"/>
          <circle cx="12" cy="20" r="5" fill="#fff" stroke="#111" stroke-width="1.4"/>
          <circle cx="28" cy="20" r="5" fill="#fff" stroke="#111" stroke-width="1.4"/>
          <circle cx="20" cy="20" r="4" fill="#ddd" stroke="#111" stroke-width="1.4"/>
        </g>""")
    return f'<svg width="300" height="68" viewBox="0 0 300 68" xmlns="http://www.w3.org/2000/svg">{"".join(flowers)}</svg>'


def svg_tuxpaint_window() -> str:
    return """
<svg width="100%" viewBox="0 0 540 200" xmlns="http://www.w3.org/2000/svg" style="display:block; margin: 4pt auto; background:#fff;">
  <rect x="1" y="1" width="538" height="198" fill="#fff" stroke="#111" stroke-width="1.8"/>
  <!-- Top Title Bar -->
  <rect x="0" y="0" width="540" height="22" fill="#e6e6e6" stroke="#111" stroke-width="1"/>
  <text x="10" y="15" font-size="11" font-weight="bold" font-family="Arial">Tux Paint</text>

  <!-- Left: 1. Tools bar -->
  <rect x="6" y="28" width="84" height="118" fill="#f7f7f7" stroke="#111" stroke-width="1.2"/>
  <text x="48" y="42" font-size="9" text-anchor="middle" font-weight="bold">Tools</text>
  <rect x="12" y="48" width="32" height="20" fill="#fff" stroke="#111"/><text x="28" y="61" font-size="8" text-anchor="middle">Paint</text>
  <rect x="50" y="48" width="32" height="20" fill="#fff" stroke="#111"/><text x="66" y="61" font-size="8" text-anchor="middle">Stamp</text>
  <rect x="12" y="72" width="32" height="20" fill="#fff" stroke="#111"/><text x="28" y="85" font-size="8" text-anchor="middle">Lines</text>
  <rect x="50" y="72" width="32" height="20" fill="#fff" stroke="#111"/><text x="66" y="85" font-size="8" text-anchor="middle">Shapes</text>
  <rect x="12" y="96" width="32" height="20" fill="#fff" stroke="#111"/><text x="28" y="109" font-size="8" text-anchor="middle">Text</text>
  <rect x="50" y="96" width="32" height="20" fill="#fff" stroke="#111"/><text x="66" y="109" font-size="8" text-anchor="middle">Magic</text>
  <!-- Callout 1 -->
  <circle cx="48" cy="132" r="10" fill="#fff" stroke="#111" stroke-width="1.5"/>
  <text x="48" y="136" font-size="11" text-anchor="middle" font-weight="bold">1</text>

  <!-- Center: 2. Drawing Area / Canvas -->
  <rect x="96" y="28" width="346" height="118" fill="#fff" stroke="#111" stroke-width="1.4"/>
  <!-- Cute simple house sketch inside canvas -->
  <polygon points="240,84 270,58 300,84" fill="none" stroke="#888" stroke-width="1.3"/>
  <rect x="246" y="84" width="48" height="36" fill="none" stroke="#888" stroke-width="1.3"/>
  <!-- Callout 2 -->
  <circle cx="130" cy="60" r="11" fill="#fff" stroke="#111" stroke-width="1.5"/>
  <text x="130" y="64" font-size="11" text-anchor="middle" font-weight="bold">2</text>

  <!-- Right: 3. Sub-toolbox & 4. Up/Down arrows -->
  <rect x="448" y="28" width="86" height="118" fill="#f7f7f7" stroke="#111" stroke-width="1.2"/>
  <text x="491" y="42" font-size="9" text-anchor="middle" font-weight="bold">Sub-tools</text>
  <circle cx="468" cy="60" r="6" fill="#111"/>
  <circle cx="491" cy="60" r="4" fill="#111"/>
  <circle cx="514" cy="60" r="8" fill="#111"/>
  <!-- Callout 3 -->
  <circle cx="491" cy="86" r="10" fill="#fff" stroke="#111" stroke-width="1.5"/>
  <text x="491" y="90" font-size="11" text-anchor="middle" font-weight="bold">3</text>
  <!-- Up/Down arrows -->
  <rect x="456" y="116" width="30" height="22" fill="#fff" stroke="#111"/>
  <text x="471" y="131" font-size="12" text-anchor="middle" font-weight="bold">▲</text>
  <rect x="496" y="116" width="30" height="22" fill="#fff" stroke="#111"/>
  <text x="511" y="131" font-size="12" text-anchor="middle" font-weight="bold">▼</text>
  <!-- Callout 4 -->
  <circle cx="491" cy="107" r="9" fill="#fff" stroke="#111" stroke-width="1.5"/>
  <text x="491" y="111" font-size="10" text-anchor="middle" font-weight="bold">4</text>

  <!-- Bottom: 5. Colours palette -->
  <rect x="6" y="152" width="528" height="22" fill="#f0f0f0" stroke="#111" stroke-width="1.2"/>
  <rect x="14" y="156" width="16" height="14" fill="#111" stroke="#111"/>
  <rect x="34" y="156" width="16" height="14" fill="#555" stroke="#111"/>
  <rect x="54" y="156" width="16" height="14" fill="#999" stroke="#111"/>
  <rect x="74" y="156" width="16" height="14" fill="#ccc" stroke="#111"/>
  <rect x="94" y="156" width="16" height="14" fill="#fff" stroke="#111"/>
  <circle cx="270" cy="163" r="9" fill="#fff" stroke="#111" stroke-width="1.5"/>
  <text x="270" y="167" font-size="10" text-anchor="middle" font-weight="bold">5</text>

  <!-- Very Bottom: 6. Help area -->
  <rect x="6" y="178" width="528" height="18" fill="#fafafa" stroke="#111" stroke-width="1"/>
  <text x="16" y="190" font-size="9" font-family="Arial">Tux Penguin Helper: Pick a tool and draw!</text>
  <circle cx="270" cy="187" r="8" fill="#fff" stroke="#111" stroke-width="1.5"/>
  <text x="270" y="191" font-size="10" text-anchor="middle" font-weight="bold">6</text>
</svg>
"""


def hto_card(label: str, top: str, bottom: str, show_hundreds: bool = True) -> str:
    t_digits = list(top.rjust(3 if show_hundreds else 2))
    b_digits = list(bottom.rjust(3 if show_hundreds else 2))
    cols = ["H", "T", "O"] if show_hundreds else ["T", "O"]
    th_cells = "".join(f"<th>{c}</th>" for c in cols)
    carry_cells = "".join("<td></td>" for _ in cols)
    top_cells = "".join(f"<td>{d.strip()}</td>" for d in t_digits)
    bot_cells = "".join(f"<td>{d.strip()}</td>" for d in b_digits)
    ans_cells = "".join("<td></td>" for _ in cols)
    return f"""
<div class="math-card">
  <div style="font-weight:700; font-size:10pt; margin-bottom:2pt;">{label}</div>
  <table class="hto-table">
    <tr><th></th>{th_cells}</tr>
    <tr class="carry-row"><td></td>{carry_cells}</tr>
    <tr><td></td>{top_cells}</tr>
    <tr><td>&times;</td>{bot_cells}</tr>
    <tr class="ans-row"><td></td>{ans_cells}</tr>
  </table>
</div>
"""


def subject_header(title: str, exam_date: str, topics: str, rtl: bool = False) -> str:
    if rtl:
        return f"""
<div class="subject-header rtl">
  <div class="subject-header-top">
    <h2 class="subject-title">{title}</h2>
    <span class="exam-pill">موعد الامتحان: {exam_date}</span>
  </div>
  <div class="subject-meta">
    <div><strong>الدروس المشمولة:</strong> {topics}</div>
    <div>☐ الملخص &nbsp; ☐ أوراق العمل &nbsp; ☐ الاختبار التجريبي</div>
  </div>
</div>
"""
    return f"""
<div class="subject-header ltr">
  <div class="subject-header-top">
    <h2 class="subject-title">{title}</h2>
    <span class="exam-pill">Exam: {exam_date}</span>
  </div>
  <div class="subject-meta">
    <div><strong>Topics:</strong> {topics}</div>
    <div>☐ Revision &nbsp; ☐ Worksheets &nbsp; ☐ Mock Test</div>
  </div>
</div>
"""


def mock_header(title: str, rtl: bool = False) -> str:
    if rtl:
        return f"""
<div class="mock-header rtl">
  <div class="mock-header-title">{title} — الدرجة الكلية: 20 درجة</div>
  <div class="mock-meta-row">
    <span>الاسم: ______________________</span>
    <span>التاريخ: ____________</span>
    <span>الدرجة: _____ / 20</span>
    <span>توقيع ولي الأمر: __________</span>
  </div>
</div>
"""
    return f"""
<div class="mock-header ltr">
  <div class="mock-header-title">{title} — Total Marks: 20</div>
  <div class="mock-meta-row">
    <span>Name: _____________________</span>
    <span>Date: ___________</span>
    <span>Score: _____ / 20</span>
    <span>Parent Sign: __________</span>
  </div>
</div>
"""


def build_cover_and_tracker() -> str:
    return f"""
<!-- PAGE 1: COVER PAGE -->
<div class="cover-frame ltr">
  <div class="cover-inner-border">
    <div>
      <div class="cover-school">City Private School &bull; Academic Year 2026&ndash;2027</div>
      {svg_cover_art()}
      <h1 class="cover-title">GRADE 2<br>EXAM PREPARATION WORKBOOK</h1>
      <div class="cover-subtitle">Primary Monthly Test &mdash; January 2027 (Term 2)</div>
      <div class="cover-badge">Arabs Track (A) &amp; French (Second Language)</div>
      <p style="font-size:11pt; color:#333; max-width:410pt; margin:12pt auto 0 auto;">
        One complete, printer-friendly study &amp; practice book covering all 8 subjects.<br>
        Each subject includes: <strong>Quick Revision</strong> &bull; <strong>Practice Worksheets</strong> &bull; <strong>Mini Mock Test (20 Marks)</strong>.
      </p>
    </div>

    <div class="cover-student-box">
      <div class="cover-field"><span>Student Name:</span><span class="cover-field-line"></span></div>
      <div class="cover-field"><span>Grade &amp; Section:</span><span class="cover-field-line" style="max-width:140pt;"></span><span style="margin-left:16pt;">Roll No.:</span><span class="cover-field-line"></span></div>
      <div class="cover-field"><span>Parent Signature:</span><span class="cover-field-line"></span></div>
    </div>

    <div class="cover-footer-note">
      <strong>Book Organization:</strong><br>
      Part 1 (Left-to-Right): Mathematics &bull; French &bull; Computer Science &bull; English &bull; Science<br>
      Part 2 (Right-to-Left / بالعربية): اللغة العربية (A) &bull; الدراسات الاجتماعية (A) &bull; التربية الإسلامية (A)<br>
      <em>Note: All answers are in the separate Parent Answer Key PDF.</em>
    </div>
  </div>
</div>

<!-- PAGE 2: DATE SHEET & PROGRESS TRACKER -->
<div class="page-break ltr">
  <div class="part-banner">
    <h2>January 2027 Exam Date Sheet &amp; Study Progress Tracker</h2>
    <p>Follow the schedule below and tick each box as you finish revising and practicing!</p>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width:19%;">Date &amp; Day</th>
        <th style="width:27%;">Subject</th>
        <th style="width:14%;">Book Part</th>
        <th style="width:24%;">Study Checklist</th>
        <th style="width:16%;">Mock Score</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>14/01/27</strong><br><span class="small-muted">Thursday</span></td>
        <td><strong>Arabic (A)</strong><br><span class="small-muted">اللغة العربية</span></td>
        <td>Part 2 (RTL)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>15/01/27</strong><br><span class="small-muted">Friday</span></td>
        <td><strong>UAE SST (A)</strong><br><span class="small-muted">الدراسات الاجتماعية</span></td>
        <td>Part 2 (RTL)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>18/01/27</strong><br><span class="small-muted">Monday</span></td>
        <td><strong>Mathematics</strong></td>
        <td>Part 1 (LTR)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>19/01/27</strong><br><span class="small-muted">Tuesday</span></td>
        <td><strong>French</strong><br><span class="small-muted">Second Language</span></td>
        <td>Part 1 (LTR)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>20/01/27</strong><br><span class="small-muted">Wednesday</span></td>
        <td><strong>Computer Science</strong></td>
        <td>Part 1 (LTR)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>21/01/27</strong><br><span class="small-muted">Thursday</span></td>
        <td><strong>Islamic Education (A)</strong><br><span class="small-muted">التربية الإسلامية</span></td>
        <td>Part 2 (RTL)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>22/01/27</strong><br><span class="small-muted">Friday</span></td>
        <td><strong>English</strong></td>
        <td>Part 1 (LTR)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
      <tr>
        <td><strong>25/01/27</strong><br><span class="small-muted">Monday</span></td>
        <td><strong>Science</strong></td>
        <td>Part 1 (LTR)</td>
        <td>☐ Notes &nbsp; ☐ Sheet &nbsp; ☐ Test</td>
        <td>_____ / 20</td>
      </tr>
    </tbody>
  </table>

  <div class="note-box-gray">
    <div class="box-title">How to Use This Workbook (Parents &amp; Students)</div>
    <ol style="margin-bottom:0;">
      <li><strong>Step 1 &mdash; Read Quick Revision:</strong> Spend 10 minutes reading the summary notes and key words together.</li>
      <li><strong>Step 2 &mdash; Solve Practice Worksheets:</strong> Let your child write neatly with a pencil on the lines and grids provided.</li>
      <li><strong>Step 3 &mdash; Take the Mini Mock Test:</strong> Try the 20-mark test without looking at notes, then check with the <em>Parent Answer Key PDF</em>.</li>
      <li><strong>Binding Tip:</strong> Part 1 holds all English &amp; French subjects (left-to-right), and Part 2 holds all Arabic subjects (right-to-left) so nothing clashes when bound.</li>
    </ol>
  </div>

  <div class="note-box" style="margin-top:10pt;">
    <div class="box-title">Contents at a Glance</div>
    <div class="two-col" style="font-size:10.5pt;">
      <div>
        <strong>PART 1: English &amp; French (LTR)</strong>
        <ul style="margin-bottom:0;">
          <li>1. Mathematics &mdash; Ch. 5 Multiplication</li>
          <li>2. French &mdash; Avoir, Sentiments, Couleurs, Maison</li>
          <li>3. Computer Science &mdash; AI &amp; Tux Paint</li>
          <li>4. English &mdash; Bumoni, The Sun, Owl &amp; Moon</li>
          <li>5. Science &mdash; Air &amp; Rocks of the Earth</li>
        </ul>
      </div>
      <div>
        <strong>PART 2: Arabic Track A (RTL)</strong>
        <ul style="margin-bottom:0;">
          <li>6. اللغة العربية &mdash; التاء والهاء، الدجاج لا يرى، الاستفهام</li>
          <li>7. الدراسات الاجتماعية &mdash; هويتي، الألعاب، الضيف، السلع، الخدمات</li>
          <li>8. التربية الإسلامية &mdash; سورة القدر، السيدة فاطمة، فضل تلاوة القرآن</li>
        </ul>
      </div>
    </div>
  </div>
</div>
"""


def build_math() -> str:
    return f"""
<div class="page-break ltr">
  <div class="part-banner">
    <h2>PART 1 &mdash; ENGLISH &amp; FRENCH SUBJECTS (LTR)</h2>
    <p>Mathematics &bull; French &bull; Computer Science &bull; English &bull; Science</p>
  </div>

  {subject_header("1. MATHEMATICS", "Monday 18/01/2027", "Chapter 5: Multiplication (Repeated Addition, Properties, 2-Digit × 1-Digit, Word Problems)")}

  <div class="section-bar">Section A: Quick Revision Notes</div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">1. Key Math Vocabulary</div>
      <ul style="margin-bottom:0;">
        <li><strong>Multiplication (&times;):</strong> Repeated addition of equal groups.<br>Example: <code>3 &times; 4 = 12</code> means 3 groups of 4, or <code>4 + 4 + 4 = 12</code>.</li>
        <li><strong>Factors:</strong> The numbers being multiplied (<code>3</code> and <code>4</code>).</li>
        <li><strong>Product:</strong> The answer of multiplication (<code>12</code>).</li>
      </ul>
    </div>
    <div class="note-box">
      <div class="box-title">2. Three Properties of Multiplication</div>
      <ol style="margin-bottom:0;">
        <li><strong>Order Property:</strong> Changing the order gives the same product.<br><code>4 &times; 2 = 8</code> and <code>2 &times; 4 = 8</code></li>
        <li><strong>Zero Property:</strong> Any number &times; <code>0</code> = <code>0</code>.<br>Example: <code>4 &times; 0 = 0</code></li>
        <li><strong>Property of 1:</strong> Any number &times; <code>1</code> = that same number.<br>Example: <code>4 &times; 1 = 4</code></li>
      </ol>
    </div>
  </div>

  <div class="two-col">
    <div class="note-box-gray">
      <div class="box-title">3. Column Multiplication (With Regrouping)</div>
      <p><strong>Example:</strong> Multiply <code>24 &times; 7</code></p>
      <ol style="margin-bottom:0;">
        <li>Multiply Ones: <code>4 &times; 7 = 28</code>. Write <code>8</code> in Ones, carry <code>2</code> to Tens.</li>
        <li>Multiply Tens: <code>2 &times; 7 = 14</code>. Add carried <code>2</code>: <code>14 + 2 = 16</code>.</li>
        <li>Write <code>16</code> &rarr; Answer is <strong>168</strong>!</li>
      </ol>
    </div>
    <div class="note-box-gray">
      <div class="box-title">4. Mind Grind &amp; Quick Facts</div>
      <ul style="margin-bottom:0;">
        <li><strong>1 dozen</strong> = <code>12</code> items &nbsp;|&nbsp; <strong>2 dozen</strong> = <code>24</code> items.</li>
        <li><strong>Place Value Product:</strong> Find the product of place values of <code>1</code>s in <code>2141</code>:<br>Place values of <code>1</code>s = <code>100</code> and <code>1</code> &rarr; <code>100 &times; 1 = 100</code>.</li>
      </ul>
    </div>
  </div>

  <div class="note-box">
    <div class="box-title">Quick Times Tables Reference (2 to 10)</div>
    <table style="font-size:9.3pt; text-align:center; margin:2pt 0 0 0;">
      <tr>
        <th>&times;2</th><th>&times;3</th><th>&times;4</th><th>&times;5</th><th>&times;6</th><th>&times;7</th><th>&times;8</th><th>&times;9</th>
      </tr>
      <tr>
        <td>2,4,6,8,10<br>12,14,16,18,20</td>
        <td>3,6,9,12,15<br>18,21,24,27,30</td>
        <td>4,8,12,16,20<br>24,28,32,36,40</td>
        <td>5,10,15,20,25<br>30,35,40,45,50</td>
        <td>6,12,18,24,30<br>36,42,48,54,60</td>
        <td>7,14,21,28,35<br>42,49,56,63,70</td>
        <td>8,16,24,32,40<br>48,56,64,72,80</td>
        <td>9,18,27,36,45<br>54,63,72,81,90</td>
      </tr>
    </table>
  </div>

  <div class="section-bar page-break">Section B: Practice Worksheets</div>

  <div class="q-block">
    <div class="q-title">1. Fill in the blanks using repeated addition and multiplication:</div>
    <div class="two-col">
      <div class="note-box">
        <strong>A) Each pole has 3 lights (4 poles):</strong><br>
        {svg_math_poles()}
        <div><span class="blank-sm"></span> + <span class="blank-sm"></span> + <span class="blank-sm"></span> + <span class="blank-sm"></span> = <span class="blank-sm"></span> lights</div>
        <div style="margin-top:4pt;"><span class="blank-sm"></span> &times; <span class="blank-sm"></span> = <span class="blank-sm"></span> lights</div>
      </div>
      <div class="note-box">
        <strong>B) Each flower has 4 petals (4 flowers):</strong><br>
        {svg_math_flowers()}
        <div><span class="blank-sm"></span> + <span class="blank-sm"></span> + <span class="blank-sm"></span> + <span class="blank-sm"></span> = <span class="blank-sm"></span> petals</div>
        <div style="margin-top:4pt;"><span class="blank-sm"></span> &times; <span class="blank-sm"></span> = <span class="blank-sm"></span> petals</div>
      </div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">2. Properties &amp; Vocabulary &mdash; Fill in the blanks and write True (T) or False (F):</div>
    <div class="two-col">
      <div>
        a) Any number multiplied by <span class="blank-sm"></span> equals the number itself.<br>
        b) Any number multiplied by 0 is always <span class="blank-sm"></span>.<br>
        c) In <code>6 &times; 5 = 30</code>, 30 is called the <span class="blank"></span>.
      </div>
      <div>
        d) <code>3 &times; 6 = 6 &times; 3</code> &nbsp; [ &nbsp;&nbsp; ]<br>
        e) <code>4 &times; 0 = 4</code> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [ &nbsp;&nbsp; ]<br>
        f) <code>7 &times; 1 = 7</code> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [ &nbsp;&nbsp; ]
      </div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">3. Quick Multiplication Drills:</div>
    <div class="three-col">
      <div>a) <code>7 &times; 4 =</code> <span class="blank-sm"></span></div>
      <div>b) <code>9 &times; 3 =</code> <span class="blank-sm"></span></div>
      <div>c) <code>8 &times;</code> <span class="blank-sm"></span> <code>= 64</code></div>
      <div>d) <span class="blank-sm"></span> <code>&times;</code> <span class="blank-sm"></span> <code>= 25</code></div>
      <div>e) <code>6 &times; 7 =</code> <span class="blank-sm"></span></div>
      <div>f) 2 dozen eggs = <span class="blank-sm"></span> eggs</div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">4. Who solved it correctly?</div>
    <div class="note-box-gray">
      Student A wrote: <code>24 &times; 3 = 62</code> &nbsp;&nbsp;|&nbsp;&nbsp; Student B wrote: <code>24 &times; 3 = 72</code><br>
      Who is correct? <span class="blank"></span><br>
      What mistake did the other student make? <span class="blank-lg" style="min-width:250pt;"></span>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">5. Column Multiplication (Use the H T O grids):</div>
    <div class="math-grid-wrap">
      {hto_card("a) 32 × 3", "32", "3", show_hundreds=False)}
      {hto_card("b) 46 × 2", "46", "2", show_hundreds=False)}
      {hto_card("c) 18 × 4", "18", "4", show_hundreds=False)}
      {hto_card("d) 24 × 7", "24", "7", show_hundreds=True)}
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">6. Word Problems &amp; Challenge (Show your working):</div>
    <p>a) A school arranges <strong>4 rows</strong> of chairs. There are <strong>18 chairs</strong> in each row. How many chairs altogether?</p>
    <div class="w-line"></div>
    <p>b) Mary is <strong>12 years old</strong>. Her grandmother is <strong>6 times</strong> her age. How old is her grandmother?</p>
    <div class="w-line"></div>
    <p>c) Create two different multiplication facts that have the product <strong>48</strong>: &nbsp; <span class="blank-sm"></span> &times; <span class="blank-sm"></span> = 48 &nbsp; and &nbsp; <span class="blank-sm"></span> &times; <span class="blank-sm"></span> = 48</p>
    <p>d) <em>Mind Grind:</em> Find the product of the place values of the two <strong>3</strong>s in <strong>303</strong>: <span class="blank-lg"></span></p>
  </div>

  <div class="section-bar page-break">Section C: Mathematics Mini Mock Test</div>
  {mock_header("MATHEMATICS MINI MOCK TEST")}

  <div class="q-block">
    <div class="q-title">Part I: Fill in the blanks (6 Marks)</div>
    <p>1. <code>5 + 5 + 5 + 5 =</code> <span class="blank-sm"></span> &times; <span class="blank-sm"></span> = <span class="blank-sm"></span> &nbsp;&nbsp;(2m)</p>
    <p>2. <code>9 &times; 0 =</code> <span class="blank-sm"></span> &nbsp;&nbsp;|&nbsp;&nbsp; <code>15 &times; 1 =</code> <span class="blank-sm"></span> &nbsp;&nbsp;(2m)</p>
    <p>3. <code>6 &times; 8 = 8 &times;</code> <span class="blank-sm"></span> = <span class="blank-sm"></span> &nbsp;&nbsp;(2m)</p>
  </div>

  <div class="q-block">
    <div class="q-title">Part II: Write True (T) or False (F) (4 Marks)</div>
    <p>1. The product of <code>7 &times; 5</code> is 35. [ &nbsp;&nbsp; ] &nbsp;&nbsp;&nbsp;&nbsp; 2. <code>1 &times; 0 = 1</code> [ &nbsp;&nbsp; ]</p>
    <p>3. In <code>4 &times; 9 = 36</code>, 4 and 9 are factors. [ &nbsp;&nbsp; ] &nbsp;&nbsp;&nbsp;&nbsp; 4. <code>8 &times; 4 = 32</code> [ &nbsp;&nbsp; ]</p>
  </div>

  <div class="q-block">
    <div class="q-title">Part III: Multiply vertically (6 Marks — 2 marks each)</div>
    <div class="math-grid-wrap">
      {hto_card("1) 23 × 3", "23", "3", show_hundreds=False)}
      {hto_card("2) 19 × 5", "19", "5", show_hundreds=False)}
      {hto_card("3) 34 × 4", "34", "4", show_hundreds=True)}
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">Part IV: Solve the Word Problems (4 Marks — 2 marks each)</div>
    <p>1. A packet has <strong>14 pencils</strong>. How many pencils are in <strong>5 packets</strong>?</p>
    <div class="w-line"></div>
    <p>2. Find the product of the place values of the two <strong>2</strong>s in <strong>212</strong>.</p>
    <div class="w-line"></div>
  </div>
</div>
"""


def build_french() -> str:
    return f"""
<div class="page-break ltr">
  {subject_header("2. FRENCH (SECOND LANGUAGE)", "Tuesday 19/01/2027", "Le verbe avoir, Expressions avec avoir, Je suis + sentiments, Les couleurs & l'accord, La maison")}

  <div class="section-bar">Section A: Quick Revision Notes</div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">1. Le verbe AVOIR (to have) au présent</div>
      <table style="margin:3pt 0 0 0; font-size:10pt;">
        <tr><th>Pronom</th><th>Verbe</th><th>English</th></tr>
        <tr><td>J'</td><td><strong>ai</strong></td><td>I have</td></tr>
        <tr><td>Tu</td><td><strong>as</strong></td><td>You have</td></tr>
        <tr><td>Il / Elle</td><td><strong>a</strong></td><td>He / She has</td></tr>
        <tr><td>Nous</td><td><strong>avons</strong></td><td>We have</td></tr>
        <tr><td>Vous</td><td><strong>avez</strong></td><td>You have (plural)</td></tr>
        <tr><td>Ils / Elles</td><td><strong>ont</strong></td><td>They have</td></tr>
      </table>
    </div>
    <div class="note-box">
      <div class="box-title">2. Expressions avec AVOIR</div>
      <ul style="margin-bottom:0;">
        <li><strong>J'ai faim</strong> &mdash; I am hungry (manger)</li>
        <li><strong>J'ai soif</strong> &mdash; I am thirsty (boire de l'eau)</li>
        <li><strong>J'ai chaud</strong> &mdash; I am hot (en été)</li>
        <li><strong>J'ai froid</strong> &mdash; I am cold (en hiver / manteau)</li>
        <li><strong>J'ai sommeil</strong> &mdash; I am sleepy (dormir)</li>
        <li><strong>J'ai mal</strong> &mdash; I am hurt / in pain (clinic)</li>
      </ul>
    </div>
  </div>

  <div class="two-col">
    <div class="note-box-gray">
      <div class="box-title">3. Je suis + Les sentiments (Feelings)</div>
      <ul style="margin-bottom:0;">
        <li><strong>Je suis content(e)</strong> &mdash; I am happy</li>
        <li><strong>Je suis triste</strong> &mdash; I am sad</li>
        <li><strong>Je suis fatigué(e)</strong> &mdash; I am tired</li>
        <li><strong>Je suis malade</strong> &mdash; I am sick</li>
        <li><strong>Je suis calme</strong> &mdash; I am calm</li>
        <li><strong>Je suis jaloux(se)</strong> &mdash; I am jealous</li>
      </ul>
    </div>
    <div class="note-box-gray">
      <div class="box-title">4. La maison (The House)</div>
      <ul style="margin-bottom:0;">
        <li><strong>Féminin (une / la):</strong><br><code>une porte</code> (door), <code>une fenêtre</code> (window), <code>une chaise</code> (chair)</li>
        <li><strong>Masculin (un / le):</strong><br><code>un lit</code> (bed), <code>un canapé</code> (sofa), <code>un miroir</code> (mirror)</li>
      </ul>
    </div>
  </div>

  <div class="note-box">
    <div class="box-title">5. Les couleurs &amp; L'accord (Masculin / Féminin)</div>
    <p style="margin-bottom:4pt;">When describing a feminine noun (<em>une robe, une gomme, une trousse</em>), most colors change! <strong>UAE Flag:</strong> <em>vert, rouge, noir, blanc</em>.</p>
    <table style="margin:0; font-size:9.8pt; text-align:center;">
      <tr><th>Masculin (un stylo...)</th><td>vert</td><td>bleu</td><td>noir</td><td>violet</td><td>blanc</td><td>rouge</td><td>rose</td><td>orange</td><td>marron</td></tr>
      <tr><th>Féminin (une robe...)</th><td><strong>verte</strong></td><td><strong>bleue</strong></td><td><strong>noire</strong></td><td><strong>violette</strong></td><td><strong>blanche</strong></td><td>rouge</td><td>rose</td><td>orange</td><td>marron</td></tr>
    </table>
  </div>

  <div class="section-bar page-break">Section B: Practice Worksheets</div>

  <div class="q-block">
    <div class="q-title">1. Complétez avec le verbe <em>avoir</em> (ai, as, a, avons, avez, ont):</div>
    <div class="two-col">
      <div>
        a) J' <span class="blank-sm"></span> une gomme.<br>
        b) Tu <span class="blank-sm"></span> un cartable.<br>
        c) Il <span class="blank-sm"></span> un livre bleu.
      </div>
      <div>
        d) Nous <span class="blank-sm"></span> des cahiers.<br>
        e) Vous <span class="blank-sm"></span> des stylos.<br>
        f) Elles <span class="blank-sm"></span> des trousses vertes.
      </div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">2. Reliez (Match) each expression/feeling to its meaning:</div>
    <table style="font-size:10pt;">
      <tr>
        <td style="width:25%;">1. J'ai faim</td><td style="width:25%;">A. I am sleepy</td>
        <td style="width:25%;">5. Je suis content(e)</td><td style="width:25%;">E. I am sick</td>
      </tr>
      <tr>
        <td>2. J'ai soif</td><td>B. I want to eat</td>
        <td>6. Je suis triste</td><td>F. I am happy</td>
      </tr>
      <tr>
        <td>3. J'ai sommeil</td><td>C. I am cold</td>
        <td>7. Je suis malade</td><td>G. I am calm</td>
      </tr>
      <tr>
        <td>4. J'ai froid</td><td>D. I want water</td>
        <td>8. Je suis calme</td><td>H. I am sad</td>
      </tr>
    </table>
    <p class="small-muted">Answers: 1-&gt;___ &nbsp; 2-&gt;___ &nbsp; 3-&gt;___ &nbsp; 4-&gt;___ &nbsp; 5-&gt;___ &nbsp; 6-&gt;___ &nbsp; 7-&gt;___ &nbsp; 8-&gt;___</p>
  </div>

  <div class="q-block">
    <div class="q-title">3. Trouvez l'intrus (Circle the odd word out):</div>
    <p>a) vert &ndash; rouge &ndash; orange &ndash; un livre &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; b) jaune &ndash; violet &ndash; rose &ndash; une gomme</p>
    <p>c) un stylo &ndash; nous avons &ndash; tu as &ndash; j'ai &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; d) rouge &ndash; rose &ndash; une fleur &ndash; noir</p>
  </div>

  <div class="q-block">
    <div class="q-title">4. Remettez les mots dans l'ordre (Put the words in order):</div>
    <p>a) une / J' / pomme / . / ai &rarr; <span class="blank-lg" style="min-width:240pt;"></span></p>
    <p>b) avons / des / Nous / trousses / . &rarr; <span class="blank-lg" style="min-width:210pt;"></span></p>
    <p>c) livre / un / Il / a / vert / . &rarr; <span class="blank-lg" style="min-width:230pt;"></span></p>
  </div>

  <div class="q-block">
    <div class="q-title">5. Accordez les adjectifs de couleurs entre parenthèses:</div>
    <div class="two-col">
      <div>
        1. J'ai une robe (rouge) <span class="blank"></span><br>
        2. J'ai une gomme (blanc) <span class="blank"></span><br>
        3. J'ai un stylo (noir) <span class="blank"></span>
      </div>
      <div>
        4. J'ai une gomme (bleu) <span class="blank"></span><br>
        5. J'ai une trousse (vert) <span class="blank"></span><br>
        6. J'ai une fleur (violet) <span class="blank"></span>
      </div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">6. La maison &mdash; Complétez avec <em>un</em> ou <em>une</em>, puis dessinez:</div>
    <p>a) Dans ma chambre, il y a <span class="blank-sm"></span> lit et <span class="blank-sm"></span> fenêtre. Dans le salon, il y a <span class="blank-sm"></span> canapé et <span class="blank-sm"></span> chaise.</p>
    <p>b) Dessinez une maison avec <em>une porte</em>, <em>une fenêtre</em> et <em>une chaise</em>, puis écrivez les mots:</p>
    <div class="drawing-box" style="height:82pt;"></div>
  </div>

  <div class="section-bar page-break">Section C: French Mini Mock Test</div>
  {mock_header("FRENCH MINI MOCK TEST")}

  <div class="q-block">
    <div class="q-title">Question 1: Choisissez la bonne réponse (5 Marks)</div>
    <p>1. J' ( ai / as / a ) un stylo bleu.</p>
    <p>2. Nous ( avez / avons / ont ) des livres.</p>
    <p>3. Ils ( avons / ont / a ) des trousses.</p>
    <p>4. Je veux boire de l'eau: J'ai ( faim / soif / froid ).</p>
    <p>5. En hiver, dans la neige: J'ai ( chaud / sommeil / froid ).</p>
  </div>

  <div class="q-block">
    <div class="q-title">Question 2: Écrivez l'accord correct de la couleur (5 Marks)</div>
    <p>1. Une robe (vert) &rarr; <span class="blank"></span> &nbsp;&nbsp;&nbsp; 2. Une gomme (blanc) &rarr; <span class="blank"></span></p>
    <p>3. Un crayon (noir) &rarr; <span class="blank"></span> &nbsp;&nbsp;&nbsp; 4. Une trousse (bleu) &rarr; <span class="blank"></span></p>
    <p>5. Une fleur (violet) &rarr; <span class="blank"></span></p>
  </div>

  <div class="q-block">
    <div class="q-title">Question 3: Complétez avec les sentiments (<em>content, triste, fatigué, malade</em>) (4 Marks)</div>
    <p>1. Je dors dans mon lit: Je suis <span class="blank"></span>. &nbsp;&nbsp;&nbsp; 2. J'ai un cadeau! Je suis <span class="blank"></span>.</p>
    <p>3. Je vais chez le docteur: Je suis <span class="blank"></span>. &nbsp;&nbsp;&nbsp; 4. Je pleure: Je suis <span class="blank"></span>.</p>
  </div>

  <div class="q-block">
    <div class="q-title">Question 4: La maison &mdash; Traduisez en français avec <em>un</em> ou <em>une</em> (6 Marks)</div>
    <p>1. A door &rarr; <span class="blank"></span> &nbsp;&nbsp; 2. A window &rarr; <span class="blank"></span> &nbsp;&nbsp; 3. A chair &rarr; <span class="blank"></span></p>
    <p>4. A bed &rarr; <span class="blank"></span> &nbsp;&nbsp;&nbsp; 5. A sofa &rarr; <span class="blank"></span> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 6. A mirror &rarr; <span class="blank"></span></p>
  </div>
</div>
"""


def build_computer() -> str:
    return f"""
<div class="page-break ltr">
  {subject_header("3. COMPUTER SCIENCE", "Wednesday 20/01/2027", "Unit 1: Artificial Intelligence (AI) & Patterns &bull; Unit 2: Tux Paint Interface & Tools")}

  <div class="section-bar">Section A: Quick Revision Notes</div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">1. Artificial Intelligence (AI) &amp; Patterns</div>
      <ul style="margin-bottom:0;">
        <li><strong>Pattern:</strong> A repeating design. Intelligent computers use <em>patterns</em> (sounds &amp; pictures) to learn.</li>
        <li><strong>Artificial:</strong> Something made by humans.</li>
        <li><strong>Artificial Intelligence (AI):</strong> Making a machine intelligent so it mimics the <strong>human brain</strong>.</li>
        <li><strong>Real-life AI Applications:</strong>
          <ul>
            <li><strong>Google Home &amp; Alexa:</strong> Smart speakers that play music, control the home, and check calendar dates.</li>
            <li><strong>SIRI:</strong> Voice assistant on Apple devices (iPhone, iPad, Apple TV).</li>
            <li><strong>Face Recognition:</strong> Unlocks phones/apps using your face.</li>
            <li><strong>Self-Driving Cars, Robots &amp; Google Maps/Lens.</strong></li>
          </ul>
        </li>
      </ul>
    </div>
    <div class="note-box">
      <div class="box-title">2. Tux Paint (Drawing Program)</div>
      <ul style="margin-bottom:0;">
        <li><strong>What is Tux Paint?</strong> A <strong>free</strong>, award-winning drawing program for children (plays sound effects when tools are clicked).</li>
        <li><strong>6 Parts of Tux Paint Window:</strong>
          <ol>
            <li>Tools bar</li>
            <li>Drawing Area / Canvas</li>
            <li>Sub toolbox</li>
            <li>Up &amp; down arrows</li>
            <li>Colours palette</li>
            <li>Help area</li>
          </ol>
        </li>
        <li><strong>Main Tools:</strong> <em>Paint</em> (freehand), <em>Lines</em> (straight lines &amp; patterns), <em>Shapes</em> (<strong>16 shapes</strong>; unique feature: <strong>Rotation</strong>), <em>Stamp</em> (in-built images).</li>
        <li><strong>Magic Effects:</strong> <em>Real Rainbow</em> (draws a sky rainbow), <em>Drip magic</em> (dripping effect), <em>Edges effect</em>.</li>
      </ul>
    </div>
  </div>

  <div class="section-bar page-break">Section B: Practice Worksheets</div>

  <div class="q-block">
    <div class="q-title">1. AI Fill in the blanks:</div>
    <div class="hint-box"><strong>Word Bank:</strong> Artificial &bull; pattern &bull; SIRI &bull; Human Brain &bull; Face Recognition</div>
    <p>a) A repeating design is known as a <span class="blank"></span>.</p>
    <p>b) AI stands for <span class="blank"></span> Intelligence (made by humans).</p>
    <p>c) AI makes computers mimic the <span class="blank"></span>.</p>
    <p>d) Ananya bought a new iPhone. Her smart assistant will be <span class="blank"></span>.</p>
    <p>e) Michael uses his face to unlock his phone. This AI is called <span class="blank"></span>.</p>
  </div>

  <div class="q-block">
    <div class="q-title">2. Circle the 5 AI-based devices/applications below:</div>
    <div class="pill-grid">
      <span class="word-chip">Pencil</span>
      <span class="word-chip">Google Home</span>
      <span class="word-chip">Table</span>
      <span class="word-chip">SIRI</span>
      <span class="word-chip">Eraser</span>
      <span class="word-chip">Alexa</span>
      <span class="word-chip">Self-Driving Car</span>
      <span class="word-chip">River</span>
      <span class="word-chip">Face Recognition Lock</span>
      <span class="word-chip">Chair</span>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">3. Label the 6 numbered parts of the Tux Paint window:</div>
    {svg_tuxpaint_window()}
    <div class="three-col" style="margin-top:6pt; font-size:10pt;">
      <div>1. <span class="blank"></span></div>
      <div>2. <span class="blank"></span></div>
      <div>3. <span class="blank"></span></div>
      <div>4. <span class="blank"></span></div>
      <div>5. <span class="blank"></span></div>
      <div>6. <span class="blank"></span></div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">4. Tux Paint &mdash; Write True (T) or False (F):</div>
    <div class="two-col">
      <div>
        a) Tux Paint is a paid hardware device. [ &nbsp;&nbsp; ]<br>
        b) Sound effects play when we select a tool. [ &nbsp;&nbsp; ]<br>
        c) Tux Paint can be used to create videos. [ &nbsp;&nbsp; ]
      </div>
      <div>
        d) The Shapes tool has 16 shapes and Rotation. [ &nbsp;&nbsp; ]<br>
        e) Rainbow effect is under the Magic tool. [ &nbsp;&nbsp; ]<br>
        f) Stamps are not installed with Tux Paint. [ &nbsp;&nbsp; ]
      </div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">5. Match the Tux Paint tool to its use:</div>
    <table style="font-size:10pt;">
      <tr><td>1. Paint tool</td><td>A. Draw straight lines and patterns</td><td>1 &rarr; ___</td></tr>
      <tr><td>2. Lines tool</td><td>B. Insert in-built images</td><td>2 &rarr; ___</td></tr>
      <tr><td>3. Shapes tool</td><td>C. Draw freehand</td><td>3 &rarr; ___</td></tr>
      <tr><td>4. Stamp tool</td><td>D. Gives a dripping effect</td><td>4 &rarr; ___</td></tr>
      <tr><td>5. Drip magic</td><td>E. Draw squares, circles &amp; rotate them</td><td>5 &rarr; ___</td></tr>
    </table>
  </div>

  <div class="section-bar page-break">Section C: Computer Science Mini Mock Test</div>
  {mock_header("COMPUTER SCIENCE MINI MOCK TEST")}

  <div class="q-block">
    <div class="q-title">Part I: Multiple Choice Questions (8 Marks — 2 marks each)</div>
    <p>1. Intelligent computers use ______________ to learn.</p>
    <div class="mcq-opts"><span>a) Colours</span><span>b) Patterns</span><span>c) Paper</span></div>
    <p>2. SIRI is used in:</p>
    <div class="mcq-opts"><span>a) iPhone</span><span>b) iPad</span><span>c) All Apple devices</span></div>
    <p>3. Which of the following is NOT a tool in Tux Paint?</p>
    <div class="mcq-opts"><span>a) Paint tool</span><span>b) Lines tool</span><span>c) Explore tool</span></div>
    <p>4. Which tool draws shapes that can be rotated?</p>
    <div class="mcq-opts"><span>a) Shapes tool</span><span>b) Stamp tool</span><span>c) Paint tool</span></div>
  </div>

  <div class="q-block">
    <div class="q-title">Part II: Identify "Who Am I?" (6 Marks — 2 marks each)</div>
    <p>1. I am a smart speaker that plays music and controls your home environment: <span class="blank"></span></p>
    <p>2. I am a Magic effect in Tux Paint that draws a rainbow like in the sky: <span class="blank"></span></p>
    <p>3. I unlock your phone by scanning your face: <span class="blank"></span></p>
  </div>

  <div class="q-block">
    <div class="q-title">Part III: Short Answers (6 Marks — 2 marks each)</div>
    <p>1. What is Artificial Intelligence (AI)?</p>
    <div class="w-line"></div>
    <p>2. What is Tux Paint and is it free or paid?</p>
    <div class="w-line"></div>
    <p>3. Name any two parts of the Tux Paint window.</p>
    <div class="w-line"></div>
  </div>
</div>
"""


def build_english() -> str:
    return f"""
<div class="page-break ltr">
  {subject_header("4. ENGLISH", "Friday 22/01/2027", "Prose: Bumoni's Banana Trees &bull; Poem: The Sun &bull; Prose: Owl and the Moon")}

  <div class="section-bar">Section A: Quick Revision Notes</div>

  <div class="note-box">
    <div class="box-title">Lesson 1 (Prose): Bumoni's Banana Trees</div>
    <ul style="margin-bottom:0;">
      <li><strong>Story Summary:</strong> Bumoni lives in a village near a national park and a river, with a backyard full of banana trees. Her family uses every part of the plant: <em>stems</em> (boats &amp; bowls), <em>blossoms</em> (curry), <em>leaves</em> (plates), and <em>fruits</em> (to eat).</li>
      <li><strong>Family Roles:</strong> Mother cooks, father catches fish, brother makes bowls, sister lays out plates.</li>
      <li><strong>Problem &amp; Kind Solution:</strong> Wild elephants come from the national park because they lack food there. Instead of lighting unsafe bamboo torches, the family plants <strong>citronella grass</strong> around the banana trees. Bumoni feels sad when elephants leave hungry and worries about neighbours' fields.</li>
      <li><strong>UAE Connect:</strong> The UAE builds nature reserves to protect camels and the Arabian Oryx.</li>
      <li><strong>Glossary:</strong> <em>backyard</em> (area behind a house), <em>bursting</em> (filled with many things), <em>chops</em> (cuts into pieces), <em>blossoms</em> (small flowers), <em>toss</em> (throw lightly), <em>pit</em> (large hole dug in the ground).</li>
    </ul>
  </div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">Lesson 2 (Poem): The Sun</div>
      <ul style="margin-bottom:0;">
        <li><strong>Key Ideas:</strong> The speaker thinks the moon is the other side of the sun, wonders if the sun rests behind the hills, or has a home in London or Rome.</li>
        <li><strong>Science Fact:</strong> The sun never sleeps &amp; the Earth spins and moves around the sun!</li>
        <li><strong>UAE Connect:</strong> The UAE uses sunlight to make electricity.</li>
        <li><strong>Glossary:</strong> <em>bright</em> (giving out much light), <em>chills</em> (becomes cold), <em>float</em> (move slowly in liquid or air).</li>
        <li><strong>Rhyming Words:</strong> bright&ndash;night, hide&ndash;side, hills&ndash;chills, rest&ndash;best, Rome&ndash;home, that&ndash;flat, round&ndash;ground.</li>
      </ul>
    </div>
    <div class="note-box">
      <div class="box-title">Lesson 3 (Prose): Owl and the Moon</div>
      <ul style="margin-bottom:0;">
        <li><strong>Story Summary:</strong> Owl first saw the moon at the <strong>seashore</strong>. Owl did not want the moon inside because his house was small. It seemed to follow him because the moon is very far away. Owl climbed a <strong>hill</strong> and shouted "Goodbye, moon!" before going to sleep, calling it a good friend.</li>
        <li><strong>UAE Connect:</strong> Sighting the new crescent moon marks Ramadan and Eid.</li>
        <li><strong>Glossary:</strong> <em>farther</em> (greater distance), <em>supper</em> (last meal of the day), <em>cheer me up</em> (make happier), <em>shining</em> (giving off light).</li>
        <li><strong>Synonyms:</strong> large = big/huge/massive; small = tiny/little.</li>
        <li><strong>Antonyms:</strong> dark&times;bright, short&times;long, day&times;night, open&times;close, enemy&times;friend.</li>
      </ul>
    </div>
  </div>

  <div class="section-bar page-break">Section B: Practice Worksheets</div>

  <div class="q-block">
    <div class="q-title">1. Vocabulary &mdash; Match each word to its correct meaning:</div>
    <table style="font-size:10pt;">
      <tr><td>1. backyard</td><td>A. Last meal of the day</td><td>1 &rarr; ___</td></tr>
      <tr><td>2. blossoms</td><td>B. Area behind a house</td><td>2 &rarr; ___</td></tr>
      <tr><td>3. supper</td><td>C. Giving out much light</td><td>3 &rarr; ___</td></tr>
      <tr><td>4. bright</td><td>D. Move slowly in liquid or air</td><td>4 &rarr; ___</td></tr>
      <tr><td>5. float</td><td>E. Small flowers</td><td>5 &rarr; ___</td></tr>
    </table>
  </div>

  <div class="q-block">
    <div class="q-title">2. Rhyming Words, Synonyms &amp; Antonyms:</div>
    <div class="two-col">
      <div>
        <strong>Write a rhyming word from the poem:</strong><br>
        a) bright &ndash; <span class="blank-sm"></span> &nbsp;&nbsp; b) hills &ndash; <span class="blank-sm"></span><br>
        c) rest &ndash; <span class="blank-sm"></span> &nbsp;&nbsp;&nbsp;&nbsp; d) round &ndash; <span class="blank-sm"></span>
      </div>
      <div>
        <strong>Write the opposite (antonym) or synonym:</strong><br>
        a) dark &times; <span class="blank-sm"></span> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; b) enemy &times; <span class="blank-sm"></span><br>
        c) large = <span class="blank-sm"></span> &nbsp;&nbsp;&nbsp; d) small = <span class="blank-sm"></span>
      </div>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">3. Frame neat sentences using these words:</div>
    <p>a) <strong>bright:</strong> <span class="blank-lg" style="min-width:340pt;"></span></p>
    <p>b) <strong>backyard:</strong> <span class="blank-lg" style="min-width:328pt;"></span></p>
    <p>c) <strong>shining:</strong> <span class="blank-lg" style="min-width:336pt;"></span></p>
  </div>

  <div class="q-block">
    <div class="q-title">4. Read the lines and answer the questions:</div>
    <div class="note-box-gray">
      <strong>Extract A:</strong> <em>"Now they know what to do."</em> (Bumoni's Banana Trees)<br>
      1. Who are "they"? <span class="blank-lg" style="min-width:260pt;"></span><br>
      2. What do they know to plant around the banana trees? <span class="blank-lg" style="min-width:160pt;"></span>
    </div>
    <div class="note-box-gray">
      <strong>Extract B:</strong> <em>"I think that you can't hear me." So, Owl climbed to the top of a hill.</em><br>
      1. Why did Owl say goodbye to the moon? <span class="blank-lg" style="min-width:210pt;"></span><br>
      2. Could the moon hear Owl? (Yes / No) <span class="blank-sm"></span>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">5. Short Answer Questions:</div>
    <p>a) How do Bumoni and her family use banana leaves and stems?</p>
    <div class="w-line"></div>
    <p>b) Does the sun really move around the Earth? Explain why or why not.</p>
    <div class="w-line"></div>
  </div>

  <div class="section-bar page-break">Section C: English Mini Mock Test</div>
  {mock_header("ENGLISH MINI MOCK TEST")}

  <div class="q-block">
    <div class="q-title">Part I: Vocabulary, Synonyms &amp; Antonyms (6 Marks)</div>
    <p>1. Write a word that means the same as <em>large</em>: <span class="blank"></span> &nbsp;&nbsp;(1m)</p>
    <p>2. Write the opposite of: a) <em>open</em> &times; <span class="blank-sm"></span> &nbsp; b) <em>day</em> &times; <span class="blank-sm"></span> &nbsp;&nbsp;(2m)</p>
    <p>3. Write a rhyming word for: a) <em>hide</em> &ndash; <span class="blank-sm"></span> &nbsp; b) <em>Rome</em> &ndash; <span class="blank-sm"></span> &nbsp;&nbsp;(2m)</p>
    <p>4. What does <em>pit</em> mean? <span class="blank-lg"></span> &nbsp;&nbsp;(1m)</p>
  </div>

  <div class="q-block">
    <div class="q-title">Part II: Reference to Context (6 Marks)</div>
    <div class="note-box-gray">
      <em>"What a good friend you are!"</em><br>
      a) Who said this line? <span class="blank"></span> &nbsp;&nbsp;(2m)<br>
      b) Who was the "good friend"? <span class="blank"></span> &nbsp;&nbsp;(2m)
    </div>
    <div class="note-box-gray">
      <em>"Yes, I think it must do that!"</em> (from The Sun)<br>
      c) What is "it" in this line? <span class="blank"></span> &nbsp;&nbsp;(2m)
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">Part III: Answer the following questions (8 Marks — 2 marks each)</div>
    <p>1. Where was Owl when he first saw the moon?</p>
    <div class="w-line"></div>
    <p>2. Why did Owl not want the moon to come into his house?</p>
    <div class="w-line"></div>
    <p>3. Why did the wild elephants come to Bumoni's backyard?</p>
    <div class="w-line"></div>
    <p>4. How does the UAE use the bright sun?</p>
    <div class="w-line"></div>
  </div>
</div>
"""


def build_science() -> str:
    return f"""
<div class="page-break ltr">
  {subject_header("5. SCIENCE", "Monday 25/01/2027", "Chapter 9: Air &bull; Chapter 13: Rocks of the Earth")}

  <div class="section-bar">Section A: Quick Revision Notes</div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">Chapter 9: Air</div>
      <ul style="margin-bottom:0;">
        <li><strong>Key Terms:</strong>
          <ul>
            <li><strong>Wind:</strong> Moving air. (A gentle, slow wind is a <em>breeze</em>).</li>
            <li><strong>Weight:</strong> How heavy an object is due to gravity.</li>
            <li><strong>Water vapour:</strong> Water particles in the air (heat turns water into vapour).</li>
            <li><strong>Polluted Air:</strong> Dirty air containing <em>dust, smoke, or germs</em>.</li>
          </ul>
        </li>
        <li><strong>Properties of Air:</strong>
          <ol>
            <li>Air <strong>takes up space</strong> &amp; gives shape (inflated balloon/tire).</li>
            <li>Air <strong>has weight</strong> (inflated balloon is heavier than flat balloon).</li>
          </ol>
        </li>
        <li><strong>Uses of Air:</strong> Breathing (fish use <em>gills</em>), burning candles, flying planes/kites, spinning wind turbines for electricity.</li>
        <li><strong>Clean Air:</strong> Green plants &amp; trees keep air fresh and clean!</li>
      </ul>
    </div>
    <div class="note-box">
      <div class="box-title">Chapter 13: Rocks of the Earth</div>
      <ul style="margin-bottom:0;">
        <li><strong>Rocks:</strong> Hard, solid materials on Earth made of <strong>minerals</strong>.</li>
        <li><strong>Hard Rocks (strong):</strong>
          <ul>
            <li><strong>Marble:</strong> White rock used in Sheikh Zayed Grand Mosque &amp; Taj Mahal.</li>
            <li><strong>Red Sandstone:</strong> Used to build the Red Fort.</li>
            <li><strong>Granite:</strong> Hard rock used for floors and statues.</li>
          </ul>
        </li>
        <li><strong>Soft Rocks (break/rub off easily):</strong>
          <ul>
            <li><strong>Coal:</strong> Black rock used as fuel for cooking.</li>
            <li><strong>Slate:</strong> Used for blackboards &amp; roofs.</li>
            <li><strong>Chalk:</strong> Soft rock for writing on blackboards.</li>
          </ul>
        </li>
        <li><strong>Useful Minerals:</strong> <strong>Diamond</strong> (hardest; jewellery &amp; glass cutting), <strong>Talc</strong> (softest; talcum powder), <strong>Graphite</strong> (pencil lead), <strong>Silica</strong> (in sand; glass &amp; mirrors), <strong>Iron</strong> (nails), <strong>China clay</strong> (crockery), <strong>Gemstones</strong> (jewellery).</li>
      </ul>
    </div>
  </div>

  <div class="section-bar page-break">Section B: Practice Worksheets</div>

  <div class="q-block">
    <div class="q-title">1. Chapter 9 (Air) &mdash; Fill in the blanks using the Hint Box:</div>
    <div class="hint-box"><strong>Hint Box:</strong> plants &bull; wind &bull; gills &bull; weight &bull; breeze &bull; water vapour &bull; space</div>
    <p>a) Animals and <span class="blank"></span> need air to live. &nbsp;&nbsp;&nbsp; b) Moving air is called <span class="blank"></span>.</p>
    <p>c) Fish take in air from water using their <span class="blank"></span>. &nbsp;&nbsp;&nbsp; d) A gentle, slow wind is called a <span class="blank"></span>.</p>
    <p>e) An inflated balloon is heavier because air has <span class="blank"></span>.</p>
    <p>f) Air takes up <span class="blank"></span> and gives shape to objects.</p>
    <p>g) Sun's heat turns water into <span class="blank"></span> in the air.</p>
  </div>

  <div class="q-block">
    <div class="q-title">2. Chapter 13 (Rocks &amp; Minerals) &mdash; Choose the correct answer:</div>
    <p>a) Which rock is used to decorate the Sheikh Zayed Grand Mosque? &nbsp; (1) chalk &nbsp; (2) white marble &nbsp; (3) coal</p>
    <p>b) Which is the hardest mineral? &nbsp; (1) talc &nbsp; (2) diamond &nbsp; (3) graphite</p>
    <p>c) Talcum powder is made from: &nbsp; (1) talc &nbsp; (2) silica &nbsp; (3) iron</p>
    <p>d) The lead of a pencil is made from: &nbsp; (1) marble &nbsp; (2) graphite &nbsp; (3) sandstone</p>
    <p>e) Nails are made of: &nbsp; (1) iron &nbsp; (2) China clay &nbsp; (3) chalk</p>
  </div>

  <div class="q-block">
    <div class="q-title">3. Complete the Useful Minerals Table:</div>
    <table style="font-size:10pt;">
      <thead>
        <tr><th style="width:22%;">Mineral</th><th style="width:22%;">Hard or Soft?</th><th style="width:56%;">One Use in Daily Life</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Diamond</strong></td><td></td><td></td></tr>
        <tr><td><strong>Talc</strong></td><td></td><td></td></tr>
        <tr><td><strong>Graphite</strong></td><td></td><td></td></tr>
        <tr><td><strong>Silica</strong></td><td></td><td></td></tr>
      </tbody>
    </table>
  </div>

  <div class="q-block">
    <div class="q-title">4. Critical Thinking &amp; Case Study Questions:</div>
    <p>a) A flat bicycle tire becomes round, hard, and heavier after pumping air into it. Which <strong>two properties</strong> of air does this show?</p>
    <div class="w-line"></div>
    <p>b) Write two ways we can keep the air around us fresh and clean.</p>
    <div class="w-line"></div>
    <p>c) Why would building the Taj Mahal out of <strong>coal</strong> instead of marble be a problem? (Give 2 reasons)</p>
    <div class="w-line"></div>
  </div>

  <div class="section-bar page-break">Section C: Science Mini Mock Test</div>
  {mock_header("SCIENCE MINI MOCK TEST")}

  <div class="q-block">
    <div class="q-title">Part I: Circle the correct answer (6 Marks — 1 mark each)</div>
    <p>1. Burning of a candle needs: &nbsp; a) water &nbsp; b) air &nbsp; c) sand</p>
    <p>2. Dirty air with dust, smoke, and germs is called: &nbsp; a) polluted air &nbsp; b) fresh air &nbsp; c) breeze</p>
    <p>3. Why does the UAE plant more trees? &nbsp; a) to make air clean &nbsp; b) to block the sun &nbsp; c) to hide houses</p>
    <p>4. Which soft rock is used as a fuel for cooking? &nbsp; a) granite &nbsp; b) coal &nbsp; c) marble</p>
    <p>5. Glass and mirrors are made from ______ found in sand: &nbsp; a) silica &nbsp; b) talc &nbsp; c) slate</p>
    <p>6. The Red Fort in Delhi is made of: &nbsp; a) white chalk &nbsp; b) red sandstone &nbsp; c) coal</p>
  </div>

  <div class="q-block">
    <div class="q-title">Part II: Fill in the blanks (6 Marks — 1 mark each)</div>
    <div class="hint-box"><strong>Word Bank:</strong> China clay &bull; wind &bull; slate &bull; gemstones &bull; minerals &bull; balloon</div>
    <p>1. All rocks are made of <span class="blank"></span>. &nbsp;&nbsp;&nbsp;&nbsp; 2. Crockery (cups &amp; plates) is made of <span class="blank"></span>.</p>
    <p>3. <span class="blank"></span> is a soft rock used for blackboards. &nbsp;&nbsp; 4. Very hard minerals for jewellery are <span class="blank"></span>.</p>
    <p>5. Moving air is called <span class="blank"></span>. &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 6. Air gives shape to a <span class="blank"></span>.</p>
  </div>

  <div class="q-block">
    <div class="q-title">Part III: Short Answers (8 Marks — 2 marks each)</div>
    <p>1. Name two things that make the air dirty.</p>
    <div class="w-line"></div>
    <p>2. How can wind be used to produce electricity?</p>
    <div class="w-line"></div>
    <p>3. Give one difference between chalk and granite when scratched.</p>
    <div class="w-line"></div>
    <p>4. What would happen if there were no sand (silica) on Earth?</p>
    <div class="w-line"></div>
  </div>
</div>
"""


def build_arabic() -> str:
    return f"""
<div class="page-break rtl" dir="rtl" lang="ar">
  <div class="part-banner" style="padding:7pt 12pt; margin-bottom:8pt;">
    <h2 style="font-size:14pt;">القسم الثاني &mdash; المواد باللغة العربية (للعرب &ndash; المسار أ)</h2>
    <p style="font-size:9.8pt;">اللغة العربية &bull; الدراسات الاجتماعية &bull; التربية الإسلامية</p>
  </div>

  {subject_header("6. اللغة العربية (للعرب)", "الخميس 14/01/2027", "التاء المفتوحة والمربوطة والهاء &bull; قصة الدجاج لا يرى في الظلام &bull; أسلوب الاستفهام", rtl=True)}

  <div class="section-bar" style="margin:6pt 0 5pt 0;">أولاً: الملخص السريع (Quick Revision)</div>

  <div class="note-box" style="padding:5pt 8pt; margin-bottom:6pt;">
    <div class="box-title">1. التاء المفتوحة (ت) والتاء المربوطة (ة / ـة) والهاء (ه / ـه)</div>
    <table style="margin:2pt 0 0 0; font-size:10pt;">
      <tr>
        <th style="width:23%; padding:3pt 5pt;">الحرف</th>
        <th style="width:49%; padding:3pt 5pt;">القاعدة</th>
        <th style="width:28%; padding:3pt 5pt;">أمثلة</th>
      </tr>
      <tr>
        <td style="padding:3pt 5pt;"><strong>التاء المفتوحة (ت)</strong></td>
        <td style="padding:3pt 5pt;">تُنطق <strong>تاءً</strong> دائماً في الوصل والحركة، وعند السكون (الوقف).</td>
        <td style="padding:3pt 5pt;">بنتٌ &ndash; حافلاتٌ &ndash; جلستْ &ndash; الإمارا<strong>ت</strong></td>
      </tr>
      <tr>
        <td style="padding:3pt 5pt;"><strong>التاء المربوطة (ة / ـة)</strong></td>
        <td style="padding:3pt 5pt;">تُنطق <strong>تاءً</strong> عند الحركة والوصل، و<strong>هاءً</strong> عند السكون (الوقف).</td>
        <td style="padding:3pt 5pt;">شجر<strong>ة</strong> &ndash; مدرس<strong>ة</strong> &ndash; حقيب<strong>ة</strong> &ndash; دول<strong>ة</strong></td>
      </tr>
      <tr>
        <td style="padding:3pt 5pt;"><strong>الهاء (ه / ـه)</strong></td>
        <td style="padding:3pt 5pt;">تُنطق <strong>هاءً</strong> دائماً في الحركة والوصل، وعند السكون (الوقف).</td>
        <td style="padding:3pt 5pt;">لهُ &ndash; فيهِ &ndash; كتابهُ &ndash; مياهْ &ndash; منبّه</td>
      </tr>
    </table>
  </div>

  <div class="two-col" style="gap:7pt;">
    <div class="note-box" style="padding:5pt 8pt; margin-bottom:6pt; font-size:10.5pt; line-height:1.55;">
      <div class="box-title">2. قصة «الدجاج لا يرى في الظلام»</div>
      <ul style="margin-bottom:0;">
        <li><strong>الكاتبة والرسامة:</strong> كرستينا ليتين.</li>
        <li><strong>الشخصيات:</strong> الدجاجة الصغيرة <strong>بيبا</strong>، السيد حازم، السيدة بومة، السيدة ظريفة.</li>
        <li><strong>المكان:</strong> مزرعة الإشراق، منزل السيدة بومة، المتجر، مكتبة السيدة ظريفة.</li>
        <li><strong>المشكلة والحل:</strong> شعرت بيبا بالإحباط لأن الدجاج لا يرى في الظلام؛ فقرأت كتاب «حكايات الدجاج الشعبية» وعرفت أن <strong>الجزر يقوي النظر</strong>، فصنعت وليمة من الجزر وصار الجميع يرون في الظلام.</li>
        <li><strong>المغزى:</strong> الحرص على العمل والبحث وعدم الاستسلام للإحباط.</li>
      </ul>
    </div>
    <div class="note-box" style="padding:5pt 8pt; margin-bottom:6pt; font-size:10.5pt; line-height:1.55;">
      <div class="box-title">مفردات القصة + رحلتي مع كلمة «التقط»</div>
      <ul style="margin-bottom:0;">
        <li><strong>الإحباط:</strong> اليأس &nbsp;|&nbsp; <strong>ضد الظلام:</strong> النور</li>
        <li><strong>هُراء:</strong> الحمق والسخافة &nbsp;|&nbsp; <strong>خلّاب:</strong> جذّاب ورائع</li>
        <li><strong>ربّتَ على:</strong> مسح مسحاً خفيفاً &nbsp;|&nbsp; <strong>بدا:</strong> ظهر وبان</li>
        <li><strong>وليمة:</strong> طعام كثير يُعدّ لدعوة &nbsp;|&nbsp; <strong>فاحت:</strong> انتشرت</li>
        <li><strong>معاني «التقط»:</strong> التقط المزارع العنب = <em>جمعه</em> &bull; التقط من غير قصد = <em>عثر عليه</em> &bull; التقط أنفاسه = <em>استراح واطمأن</em> &bull; التقط صوراً = <em>أخذها بآلة التصوير</em>.</li>
      </ul>
    </div>
  </div>

  <div class="note-box-gray" style="padding:5pt 8pt; margin-bottom:0;">
    <div class="box-title">3. أسلوب الاستفهام وأدواته (أداة استفهام + الجملة + ؟)</div>
    <table style="margin:2pt 0 0 0; font-size:9.8pt;">
      <tr><th style="padding:2.5pt 5pt;">الأداة</th><th style="padding:2.5pt 5pt;">تُسأل عن</th><th style="padding:2.5pt 5pt;">مثال</th><th style="padding:2.5pt 5pt;">الأداة</th><th style="padding:2.5pt 5pt;">تُسأل عن</th><th style="padding:2.5pt 5pt;">مثال</th></tr>
      <tr><td style="padding:2.5pt 5pt;"><strong>مَتَى</strong></td><td style="padding:2.5pt 5pt;">الزمان (الوقت)</td><td style="padding:2.5pt 5pt;">متى تنتهي الحصة؟</td><td style="padding:2.5pt 5pt;"><strong>أَيْنَ</strong></td><td style="padding:2.5pt 5pt;">المكان</td><td style="padding:2.5pt 5pt;">أين يقع برج خليفة؟</td></tr>
      <tr><td style="padding:2.5pt 5pt;"><strong>مَنْ</strong></td><td style="padding:2.5pt 5pt;">العاقل (الشخص)</td><td style="padding:2.5pt 5pt;">مَنْ أكل طعامي؟</td><td style="padding:2.5pt 5pt;"><strong>لِمَاذَا</strong></td><td style="padding:2.5pt 5pt;">السبب</td><td style="padding:2.5pt 5pt;">لماذا تحضر للمدرسة؟</td></tr>
      <tr><td style="padding:2.5pt 5pt;"><strong>مَا / مَاذَا</strong></td><td style="padding:2.5pt 5pt;">غير العاقل</td><td style="padding:2.5pt 5pt;">ماذا قرأتَ اليوم؟</td><td style="padding:2.5pt 5pt;"><strong>كَيْفَ</strong></td><td style="padding:2.5pt 5pt;">الحال / الوسيلة</td><td style="padding:2.5pt 5pt;">كيف حالكَ اليوم؟</td></tr>
      <tr><td style="padding:2.5pt 5pt;"><strong>هَلْ</strong></td><td style="padding:2.5pt 5pt;">نعم / لا</td><td style="padding:2.5pt 5pt;">هل تحب القراءة؟</td><td style="padding:2.5pt 5pt;"></td><td style="padding:2.5pt 5pt;"></td><td style="padding:2.5pt 5pt;"></td></tr>
    </table>
  </div>

  <div class="section-bar page-break">ثانياً: أوراق العمل والتدريبات</div>

  <div class="q-block">
    <div class="q-title">1. اقرأ الفقرة الآتية ثم صنّف الكلمات التي تنتهي بـ (تاء مفتوحة / تاء مربوطة / هاء):</div>
    <div class="note-box-gray">
      «ذَهَبَتْ فَاطِمَةُ إِلَى الْبَقَّالَةِ لِتَشْتَرِيَ التُّوتَ لَهَا وَلِصَدِيقَتِهَا، ثُمَّ لَعِبَتِ الطِّفْلَةُ فِي حَدِيقَةِ الْبَيْتِ بِمِياهِ النَّافُورَةِ مَعَ أَخِيهِ.»
    </div>
    <table>
      <tr><th>تاء مفتوحة (ت)</th><th>تاء مربوطة (ة / ـة)</th><th>هاء في آخر الكلمة (ه / ـه)</th></tr>
      <tr><td style="height:44pt;"></td><td></td><td></td></tr>
    </table>
  </div>

  <div class="q-block">
    <div class="q-title">2. أكمل الكلمة بالحرف الصحيح (ت &ndash; ة &ndash; هـ):</div>
    <p>أ) دَوْلَـ<span class="blank-xs"></span> الإمارا<span class="blank-xs"></span> &nbsp;&nbsp; ب) كتابُـ<span class="blank-xs"></span> جميلٌ &nbsp;&nbsp; ج) زهر<span class="blank-xs"></span> جميلة &nbsp;&nbsp; د) بنا<span class="blank-xs"></span> المدرسة &nbsp;&nbsp; هـ) منبّـ<span class="blank-xs"></span></p>
  </div>

  <div class="q-block">
    <div class="q-title">3. من قصة «الدجاج لا يرى في الظلام» &mdash; اقرأ ثم أجب:</div>
    <div class="note-box-gray">
      «أَحَسَّتْ بَيْبَا الصَّغِيرَةُ بِالإِحْبَاطِ كَثِيراً لأَنَّهَا طَالَمَا كَانَتْ تَتَمَنَّى أَنْ تَرَى فِي الظَّلامِ، فَقَدْ فَكَّرَتْ فِي شَخْصٍ يُسَاعِدُهَا، وَذَهَبَتْ إِلَى مَنْزِلِ السَّيِّدَةِ بُومَةٍ أَعْلَى الشَّجَرَةِ.»
    </div>
    <p>أ) استخرج من الفقرة: 1. معنى كلمة (اليأس): <span class="blank"></span> &nbsp;&nbsp; 2. ضد كلمة (النور): <span class="blank"></span></p>
    <p>ب) كيف تمكنت بيبا الصغيرة من الرؤية في الظلام؟ <span class="blank-lg" style="min-width:250pt;"></span></p>
    <p>ج) ما معنى كلمة «التقط» في جملة: <em>«التقط المزارع العنب من الشجرة»</em>؟ ( &nbsp; جمع &nbsp;/&nbsp; عثر على &nbsp; )</p>
  </div>

  <div class="q-block">
    <div class="q-title">4. أسلوب الاستفهام &mdash; ضع أداة الاستفهام المناسبة لكل جملة:</div>
    <div class="hint-box"><strong>أدوات الاستفهام:</strong> أَيْنَ &bull; مَتَى &bull; كَيْفَ &bull; مَاذَا &bull; هَلْ &bull; مَنْ</div>
    <p>أ) <span class="blank-sm"></span> يذهب الطالب إلى المدرسة؟ (الإجابة: في الصباح) &nbsp;&nbsp; ب) <span class="blank-sm"></span> تلعب سلمى؟ (الإجابة: في الحديقة)</p>
    <p>ج) <span class="blank-sm"></span> ذهب أحمد إلى القرية؟ (الإجابة: بالحافلة) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; د) <span class="blank-sm"></span> قرأ أحمد؟ (الإجابة: لافتات الطريق)</p>
    <p>هـ) <span class="blank-sm"></span> قابلتَ اليوم؟ (الإجابة: صديقي راشد) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; و) <span class="blank-sm"></span> تحب القراءة؟ (الإجابة: نعم)</p>
  </div>

  <div class="section-bar page-break">ثالثاً: الاختبار التجريبي المصغّر (اللغة العربية)</div>
  {mock_header("الاختبار التجريبي — اللغة العربية (أ)", rtl=True)}

  <div class="q-block">
    <div class="q-title">السؤال الأول: ضع علامة (✓) أو (✗) أمام العبارات الآتية (5 درجات):</div>
    <p>1. كلمة (ورقةٌ) تنتهي بتاء مفتوحة. ( &nbsp;&nbsp; )</p>
    <p>2. التاء المفتوحة تقبل السكون والحركة وتُنطق تاءً دائماً. ( &nbsp;&nbsp; )</p>
    <p>3. ساعدت السيدة بومة الدجاجة بيبا عندما ذهبت إليها. ( &nbsp;&nbsp; )</p>
    <p>4. الثمرة التي استخدمتها بيبا في إعداد الوليمة هي الجزر. ( &nbsp;&nbsp; )</p>
    <p>5. تُوضَع علامة الاستفهام (؟) في نهاية جملة الاستفهام. ( &nbsp;&nbsp; )</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الثاني: حوّط الإجابة الصحيحة (6 درجات — درجتان لكل فقرة):</div>
    <p>1. ( مَتَى &ndash; هَلْ &ndash; مَا ) تعيشُ في الإمارات؟ &mdash; الإجابة: نعم.</p>
    <p>2. ( أَيْنَ &ndash; مَتَى &ndash; كَيْفَ ) حالُكَ اليومَ؟ &mdash; الإجابة: بخير والحمد لله.</p>
    <p>3. كان الدجاج يعيش في: ( الغابة &ndash; مزرعة الإشراق &ndash; الحديقة ).</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الثالث: مَنْ أكون؟ + اكتب سؤالاً (5 درجات):</div>
    <p>1. أداة استفهام تُستخدم للسؤال عن المكان: <span class="blank"></span> &nbsp;&nbsp;(1 درجة)</p>
    <p>2. أداة استفهام يُسأل بها عن السبب: <span class="blank"></span> &nbsp;&nbsp;(1 درجة)</p>
    <p>3. اكتب سؤالاً مناسباً للإجابة الآتية: <em>«فازت أختي بالجائزة»</em> &rarr; <span class="blank-lg" style="min-width:210pt;"></span>؟ &nbsp;&nbsp;(3 درجات)</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الرابع: أكمل الكلمات بالتاء المفتوحة (ت) أو التاء المربوطة (ة) أو الهاء (هـ) (4 درجات):</div>
    <p>1. حقيبـ<span class="blank-xs"></span> &nbsp;&nbsp;&nbsp; 2. نَبَا<span class="blank-xs"></span> &nbsp;&nbsp;&nbsp; 3. مِيَا<span class="blank-xs"></span> &nbsp;&nbsp;&nbsp; 4. مَجَلَّـ<span class="blank-xs"></span></p>
  </div>
</div>
"""


def build_uae_sst() -> str:
    return f"""
<div class="page-break rtl" dir="rtl" lang="ar">
  {subject_header("7. الدراسات الاجتماعية والتربية الوطنية (أ)", "الجمعة 15/01/2027", "هويتي إماراتية &bull; الألعاب الشعبية &bull; من عاداتي إكرام ضيفي &bull; السلع وأنواعها &bull; الخدمات وأنواعها", rtl=True)}

  <div class="section-bar">أولاً: الملخص السريع (Quick Revision)</div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">1. درس: هويتي إماراتية</div>
      <ul style="margin-bottom:0;">
        <li><strong>الهوية الوطنية:</strong> حب الوطن والدفاع عنه.</li>
        <li><strong>الوثائق الرسمية المهمة:</strong>
          <ul>
            <li><strong>بطاقة الهوية:</strong> وثيقة يوجد بها اسمي وصورتي.</li>
            <li><strong>جواز السفر:</strong> وثيقة تُستخدم عند السفر من دولة إلى أخرى.</li>
            <li><strong>شهادة الميلاد:</strong> يحصل عليها المولود بعد ولادته.</li>
            <li><strong>خلاصة القيد:</strong> وثيقة تُكتب فيها أسماء أفراد الأسرة.</li>
          </ul>
        </li>
      </ul>
    </div>
    <div class="note-box">
      <div class="box-title">2. الألعاب الشعبية + 3. إكرام الضيف</div>
      <ul style="margin-bottom:0;">
        <li><strong>الألعاب الشعبية القديمة:</strong>
          <ul>
            <li><strong>الغميضة:</strong> لعبة تُعصَب فيها عين الأطفال.</li>
            <li><strong>خوصة بوصة:</strong> لعبة مخصصة للفتيات فقط.</li>
            <li><strong>التيلة / الصقلة</strong> (تُستخدم فيها الحجارة) / <strong>المريحانة</strong>.</li>
          </ul>
        </li>
        <li><strong>من عاداتي إكرام ضيفي:</strong>
          <ul>
            <li><strong>السنع:</strong> الآداب والأخلاق والسلوك الإماراتي الأصيل.</li>
            <li><strong>الفوالة:</strong> سفرة عليها طعام وشراب تُقدَّم للضيف (القهوة والتمر).</li>
            <li><strong>هزّ الفنجان:</strong> يعني أن الضيف <em>انتهى من شرب القهوة</em>.</li>
          </ul>
        </li>
      </ul>
    </div>
  </div>

  <div class="two-col">
    <div class="note-box-gray">
      <div class="box-title">4. درس: السلع وأنواعها</div>
      <ul style="margin-bottom:0;">
        <li><strong>السلع:</strong> أشياء نشتريها ونستخدمها (مثل الطعام والملابس والألعاب).</li>
        <li><strong>أنواع السلع:</strong>
          <br>&bull; <strong>سلع أساسية:</strong> لا نستطيع العيش بدونها (الطعام، الماء، الملابس).
          <br>&bull; <strong>سلع غير أساسية:</strong> يمكن العيش بدونها (الأجهزة الإلكترونية، المثلجات، الحلوى).
          <br>&bull; <strong>سلع طبيعية مجانية:</strong> من الله تعالى (مثل الشمس).</li>
        <li><strong>خصائص السلع:</strong> تختلف في <strong>السعر</strong> و<strong>الحجم</strong> و<strong>الأهمية / الاستخدام</strong>.</li>
      </ul>
    </div>
    <div class="note-box-gray">
      <div class="box-title">5. درس: الخدمات وأنواعها</div>
      <ul style="margin-bottom:0;">
        <li><strong>الخدمة:</strong> ما تقدمه الدولة للمواطنين والمقيمين لتسهيل حياتهم (لا نلمسها باليد كالسلع).</li>
        <li><strong>خدمات مجانية (بدون نقود):</strong> التعليم، الصحة، الطرق، الحدائق.</li>
        <li><strong>خدمات غير مجانية (بدفع نقود):</strong> الاتصالات، المواصلات.</li>
        <li><strong>خدمات أساسية:</strong> التعليم، الصحة، إنارة الشوارع، الدفاع المدني، شبكات المياه.</li>
        <li><strong>خدمات غير أساسية:</strong> الحدائق والمدن الترفيهية.</li>
      </ul>
    </div>
  </div>

  <div class="section-bar page-break">ثانياً: أوراق العمل والتدريبات</div>

  <div class="q-block">
    <div class="q-title">1. أكمل الفراغات بالكلمات المناسبة من صندوق الكلمات:</div>
    <div class="hint-box"><strong>صندوق الكلمات:</strong> بطاقة الهوية &bull; الهوية الوطنية &bull; جواز السفر &bull; الغميضة &bull; السنع &bull; الفوالة &bull; خلاصة القيد</div>
    <p>أ) وثيقة يوجد بها اسمي وصورتي تُسمى <span class="blank"></span>.</p>
    <p>ب) حب الوطن والدفاع عنه يعني <span class="blank"></span>.</p>
    <p>ج) وثيقة تُستخدم عند السفر من دولة إلى أخرى هي <span class="blank"></span>.</p>
    <p>د) لعبة تُعصَب فيها عين الأطفال هي <span class="blank"></span>.</p>
    <p>هـ) الآداب والأخلاق والسلوك الحميد يعني <span class="blank"></span>.</p>
    <p>و) سفرة عليها طعام وشراب تُقدَّم للضيف تُسمى <span class="blank"></span>.</p>
    <p>ز) الوثيقة التي يكتب فيها الأب أسماء أفراد أسرته هي <span class="blank"></span>.</p>
  </div>

  <div class="q-block">
    <div class="q-title">2. مواقف حياتية &mdash; اقرأ الموقف ثم أجب:</div>
    <div class="note-box-gray">
      <strong>الموقف (1):</strong> وُلدَ أخٌ جديدٌ لخالد، وتريد الأسرة استخراج وثيقة رسمية له بعد ولادته.<br>
      ما اسم هذه الوثيقة؟ <span class="blank"></span> &nbsp;&nbsp; وهل يصح أن يعبث الطفل بوثائق أسرته؟ (نعم / لا) <span class="blank-sm"></span>
    </div>
    <div class="note-box-gray">
      <strong>الموقف (2):</strong> دخل ضيفٌ إلى المجلس، فسلّم عليه الطفل وقدّم القهوة والتمر. وبعد الانتهاء قام الضيفُ <strong>بهزّ الفنجان</strong>.<br>
      ما معنى هذا التصرف؟ (يريد الضيف المزيد &nbsp;/&nbsp; انتهى الضيف من شرب القهوة) &rarr; <span class="blank-lg"></span>
    </div>
  </div>

  <div class="q-block">
    <div class="q-title">3. صنّف السلع والخدمات الآتية في الجدول:</div>
    <div class="hint-box"><strong>الكلمات:</strong> الطعام &bull; المثلجات &bull; الملابس &bull; الدفاع المدني &bull; المدن الترفيهية &bull; شبكات المياه</div>
    <table>
      <tr><th>سلع أساسية</th><th>سلع غير أساسية</th><th>خدمات أساسية</th><th>خدمات غير أساسية</th></tr>
      <tr><td style="height:28pt;"></td><td></td><td></td><td></td></tr>
    </table>
  </div>

  <div class="section-bar page-break">ثالثاً: الاختبار التجريبي المصغّر (الدراسات الاجتماعية)</div>
  {mock_header("الاختبار التجريبي — الدراسات الاجتماعية (أ)", rtl=True)}

  <div class="q-block">
    <div class="q-title">السؤال الأول: اختر الإجابة الصحيحة (6 درجات — درجة لكل فقرة):</div>
    <p>1. لعبة شعبية كانت للفتيات فقط هي: ( التيلة &ndash; خوصة بوصة &ndash; الغميضة )</p>
    <p>2. لعبة كانت تُستخدم فيها الحجارة هي: ( الصقلة &ndash; المريحانة &ndash; خوصة بوصة )</p>
    <p>3. الأجهزة الإلكترونية تُعد من السلع: ( الأساسية &ndash; غير الأساسية &ndash; المجانية )</p>
    <p>4. كل ما تقدمه الدولة للمواطنين والمقيمين لتسهيل حياتهم يُسمى: ( السلع &ndash; الخدمات &ndash; الألعاب )</p>
    <p>5. خدمة نحصل عليها مقابل دفع النقود هي: ( المواصلات &ndash; الطرق &ndash; الحدائق )</p>
    <p>6. من الخدمات الأساسية المهمة في الدولة: ( الحدائق &ndash; الدفاع المدني &ndash; المدن الترفيهية )</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الثاني: ضع علامة (✓) أو (✗) (5 درجات):</div>
    <p>1. الشمس من السلع الطبيعية المجانية التي نحصل عليها من الطبيعة. ( &nbsp;&nbsp; )</p>
    <p>2. من سنع إكرام الضيف تقديم القهوة العربية مع التمر. ( &nbsp;&nbsp; )</p>
    <p>3. تختلف السلع في السعر والحجم والأهمية. ( &nbsp;&nbsp; )</p>
    <p>4. التيلة لعبة للفتيات فقط. ( &nbsp;&nbsp; )</p>
    <p>5. الخدمات الصحية من الخدمات المهمة التي توفرها الدولة. ( &nbsp;&nbsp; )</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الثالث: اكتب ثلاث خطوات مرتبة لإكرام الضيف في البيت (6 درجات):</div>
    <p>الخطوة الأولى: <span class="blank-lg" style="min-width:300pt;"></span></p>
    <p>الخطوة الثانية: <span class="blank-lg" style="min-width:300pt;"></span></p>
    <p>الخطوة الثالثة: <span class="blank-lg" style="min-width:300pt;"></span></p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الرابع: اذكر مثالاً واحداً لخدمة مجانية تقدمها دولة الإمارات (3 درجات):</div>
    <div class="w-line"></div>
  </div>
</div>
"""


def build_islamic() -> str:
    return f"""
<div class="page-break rtl" dir="rtl" lang="ar">
  {subject_header("8. التربية الإسلامية (للعرب)", "الخميس 21/01/2027", "سورة القدر &bull; السيدة فاطمة رضي الله عنها &bull; فضل تلاوة القرآن الكريم", rtl=True)}

  <div class="section-bar">أولاً: الملخص السريع (Quick Revision)</div>

  <div class="note-box">
    <div class="box-title">1. الدرس الأول: سورة القدر (حفظ وفهم)</div>
    <div class="quran-box">
      بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ<br>
      ﴿إِنَّا أَنزَلْنَاهُ فِي لَيْلَةِ الْقَدْرِ (1) وَمَا أَدْرَاكَ مَا لَيْلَةُ الْقَدْرِ (2) لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ (3) تَنَزَّلُ الْمَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِم مِّن كُلِّ أَمْرٍ (4) سَلَامٌ هِيَ حَتَّىٰ مَطْلَعِ الْفَجْرِ (5)﴾
    </div>
    <div class="two-col">
      <div>
        <strong>معاني المفردات:</strong>
        <ul style="margin-bottom:0;">
          <li><strong>أَنزَلْنَاهُ:</strong> أنزلنا القرآن الكريم (على سيدنا محمد ﷺ).</li>
          <li><strong>لَيْلَةُ الْقَدْرِ:</strong> ليلة عظيمة مباركة.</li>
          <li><strong>الرُّوحُ:</strong> سيدنا جبريل عليه السلام (الموكل بنزول القرآن).</li>
          <li><strong>سَلَامٌ:</strong> أمانٌ وطمأنينةٌ وبركة.</li>
        </ul>
      </div>
      <div>
        <strong>حقائق مهمة عن ليلة القدر:</strong>
        <ul style="margin-bottom:0;">
          <li><strong>فضلها:</strong> العبادة فيها خير من <strong>ألف شهر</strong> (أكثر من 83 سنة).</li>
          <li><strong>وقتها:</strong> في <strong>العشر الأواخر</strong> من شهر <strong>رمضان</strong>، خاصةً الليالي الفردية: <strong>21، 23، 25، 27، 29</strong>.</li>
          <li><strong>بدايتها ونهايتها:</strong> من <strong>غروب الشمس</strong> إلى <strong>طلوع الفجر</strong>.</li>
          <li><strong>الأعمال الصالحة:</strong> قراءة القرآن، الدعاء، الصلاة، والذكر.</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="two-col">
    <div class="note-box">
      <div class="box-title">2. الدرس الثاني: السيدة فاطمة رضي الله عنها</div>
      <ul style="margin-bottom:0;">
        <li><strong>نسبها:</strong> هي <strong>أصغر بنات</strong> النبي محمد ﷺ، وأمها السيدة <strong>خديجة بنت خويلد</strong> رضي الله عنها.</li>
        <li><strong>إخوتها وأخواتها:</strong> القاسم، عبد الله، زينب، رقية، أم كلثوم.</li>
        <li><strong>أسرتها:</strong> زوجها <strong>علي بن أبي طالب</strong> رضي الله عنه، ومن أبنائها الحسن والحسين رضي الله عنهما.</li>
        <li><strong>بشارة النبي ﷺ ولقبها:</strong> بشّرها أنها <strong>سيدة نساء أهل الجنة</strong>، وتُلقّب بـ <strong>فاطمة الزهراء</strong>.</li>
        <li><strong>صفاتها:</strong> الشجاعة، الصبر، حب واحترام وطاعة الوالدين، ومساعدة أمها.</li>
        <li><strong>الذكر الذي علّمها النبي ﷺ بدل الخادم:</strong> <em>سبحان الله (33) &ndash; الحمد لله (33) &ndash; الله أكبر (34)</em> قبل النوم.</li>
        <li><strong>الربط الوطني:</strong> سمو الشيخة فاطمة بنت مبارك لقبت بـ <strong>«أم الإمارات»</strong>.</li>
      </ul>
    </div>
    <div class="note-box">
      <div class="box-title">3. الدرس الثالث: فضل تلاوة القرآن الكريم</div>
      <div class="hadith-box" style="font-size:11.8pt; padding:6pt 8pt; margin-top:2pt;">
        قال رسول الله ﷺ: «مَنْ قَرَأَ حَرْفًا مِنْ كِتَابِ اللَّهِ فَلَهُ بِهِ حَسَنَةٌ، وَالْحَسَنَةُ بِعَشْرِ أَمْثَالِهَا، لَا أَقُولُ (الم) حَرْفٌ، وَلَكِنْ أَلِفٌ حَرْفٌ، وَلَامٌ حَرْفٌ، وَمِيمٌ حَرْفٌ».
      </div>
      <ul style="margin-bottom:0;">
        <li><strong>كتاب الله:</strong> القرآن الكريم.</li>
        <li><strong>بعشر أمثالها:</strong> تتضاعف الحسنة <strong>عشر مرات</strong>.</li>
        <li><strong>من فضائل التلاوة:</strong> الماهر بالقرآن مع <strong>الملائكة</strong> في أعلى درجات الجنة؛ نور في الأرض وذخر في السماء؛ <strong>يشفع</strong> للإنسان يوم القيامة.</li>
        <li><strong>من آداب التلاوة:</strong> الطهارة (الوضوء)، الترتيل الحسن، الإنصات والخشوع.</li>
      </ul>
    </div>
  </div>

  <div class="section-bar page-break">ثانياً: أوراق العمل والتدريبات</div>

  <div class="q-block">
    <div class="q-title">1. تدريبات سورة القدر &mdash; ضع الكلمة المناسبة في مكانها الصحيح:</div>
    <div class="hint-box"><strong>الكلمات:</strong> جِبْرِيلَ عليه السلام &bull; الْقَدْرِ &bull; الْعَشْرِ الأَوَاخِرِ &bull; أَلْفِ شَهْرٍ</div>
    <p>أ) أنزل الله القرآن الكريم في ليلة <span class="blank"></span> من شهر رمضان.</p>
    <p>ب) توجد ليلة القدر في <span class="blank"></span> من رمضان (في الليالي الفردية: 21، 23، 25، 27، 29).</p>
    <p>ج) ليلة القدر خيرٌ من <span class="blank"></span>.</p>
    <p>د) المقصود بـ «الروح» في سورة القدر هو الملك <span class="blank"></span>.</p>
  </div>

  <div class="q-block">
    <div class="q-title">2. تدريبات السيدة فاطمة رضي الله عنها &mdash; اختر الإجابة الصحيحة:</div>
    <p>أ) أم السيدة فاطمة رضي الله عنها هي: ( السيدة عائشة &ndash; السيدة خديجة بنت خويلد &ndash; السيدة حليمة )</p>
    <p>ب) زوج السيدة فاطمة رضي الله عنها هو: ( علي بن أبي طالب &ndash; عمر بن الخطاب &ndash; أبو بكر الصديق )</p>
    <p>ج) بشّر النبي ﷺ ابنته فاطمة بأنها: ( سيدة نساء أهل الجنة &ndash; أم المؤمنين &ndash; أم الإمارات )</p>
    <p>د) صلة قرابة السيدة فاطمة بالنبي محمد ﷺ هي: ( أخته &ndash; بنته &ndash; عمته )</p>
  </div>

  <div class="q-block">
    <div class="q-title">3. تدريبات فضل تلاوة القرآن الكريم &mdash; احسب عدد الحسنات (الحرف = 10 حسنات):</div>
    <div class="note-box-gray">
      <p>أ) الآية الأولى: <strong>﴿قُلْ هُوَ اللَّهُ أَحَدٌ﴾</strong> &rarr; عدد الحروف = ( <strong>11</strong> ) حرفاً &rarr; عدد الحسنات = <span class="blank-sm"></span> حسنة.</p>
      <p style="margin-bottom:0;">ب) الآية الثانية: <strong>﴿اللَّهُ الصَّمَدُ﴾</strong> &rarr; عدد الحروف = ( <strong>9</strong> ) أحرف &rarr; عدد الحسنات = <span class="blank-sm"></span> حسنة.</p>
    </div>
    <p>ج) صل الكلمة بالمعنى المناسب: &nbsp; 1. كتاب الله ( <span class="blank-sm"></span> ) &nbsp;&nbsp; 2. بعشر أمثالها ( <span class="blank-sm"></span> )</p>
    <p class="small-muted">الاختيارات: ( أ: تتضاعف الحسنة عشر مرات &nbsp;|&nbsp; ب: القرآن الكريم )</p>
  </div>

  <div class="section-bar page-break">ثالثاً: الاختبار التجريبي المصغّر (التربية الإسلامية)</div>
  {mock_header("الاختبار التجريبي — التربية الإسلامية (أ)", rtl=True)}

  <div class="q-block">
    <div class="q-title">السؤال الأول: ضع علامة (✓) أمام العبارة الصحيحة وعلامة (✗) أمام العبارة الخاطئة (6 درجات):</div>
    <p>1. ليلة القدر خيرٌ من ألف يوم. ( &nbsp;&nbsp; )</p>
    <p>2. يبدأ وقت ليلة القدر من غروب الشمس إلى طلوع الفجر. ( &nbsp;&nbsp; )</p>
    <p>3. الماهر بالقرآن يكون مع الملائكة يوم القيامة. ( &nbsp;&nbsp; )</p>
    <p>4. السيدة فاطمة رضي الله عنها هي الابنة الوحيدة للنبي ﷺ. ( &nbsp;&nbsp; )</p>
    <p>5. أستطيع إحياء ليلة القدر باللعب وإضاعة الوقت. ( &nbsp;&nbsp; )</p>
    <p>6. ألتزم بآداب تلاوة القرآن فأقرؤه بترتيلٍ حسن. ( &nbsp;&nbsp; )</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الثاني: أكمل الفراغات الآتية (6 درجات — درجتان لكل فقرة):</div>
    <p>1. من صفات السيدة فاطمة رضي الله عنها: <span class="blank"></span> و <span class="blank"></span>.</p>
    <p>2. الليالي الفردية في العشر الأواخر من رمضان هي: 21، <span class="blank-sm"></span>، <span class="blank-sm"></span>، 27، <span class="blank-sm"></span>.</p>
    <p>3. من قرأ حرفاً من كتاب الله فله به <span class="blank-sm"></span>، والحسنة بعشر <span class="blank-sm"></span>.</p>
  </div>

  <div class="q-block">
    <div class="q-title">السؤال الثالث: أجب عن الأسئلة الآتية (8 درجات — درجتان لكل سؤال):</div>
    <p>1. اذكر عملين صالحين تحرص عليهما في ليلة القدر:</p>
    <div class="w-line"></div>
    <p>2. ما الذِّكر الذي علّمه النبي ﷺ للسيدة فاطمة رضي الله عنها بدلاً من خادم؟</p>
    <div class="w-line"></div>
    <p>3. اذكر فضلاً واحداً من فضائل تلاوة القرآن الكريم:</p>
    <div class="w-line"></div>
    <p>4. ما واجبك نحو والديك اقتداءً بالسيدة فاطمة رضي الله عنها؟</p>
    <div class="w-line"></div>
  </div>
</div>
"""


def build_answer_key_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Grade 2 Term-2 Parent Answer Key (Jan 2027)</title>
<style>
{CSS_COMMON}
@page {{
  size: A4 portrait;
  margin: 12mm 15mm 14mm 15mm;
  @bottom-center {{
    content: "Parent Answer Key (Grade 2 Jan 2027)  •  Page " counter(page) " of " counter(pages);
    font-family: 'Helvetica Neue', Arial, sans-serif;
    font-size: 9pt;
    color: #555;
  }}
}}
body {{ font-size: 9.6pt; line-height: 1.35; }}
.rtl {{ font-size: 11.2pt; line-height: 1.62; }}
.ak-banner {{
  border: 2pt solid #111;
  background: #f2f2f2;
  padding: 7pt 10pt;
  text-align: center;
  margin-bottom: 7pt;
}}
.ak-subj {{
  border-top: 1.8pt solid #111;
  border-bottom: 1pt solid #444;
  background: #f5f5f5;
  padding: 3pt 7pt;
  font-weight: 800;
  font-size: 10.8pt;
  margin: 7pt 0 4pt 0;
  page-break-after: avoid;
  break-after: avoid;
}}
.ak-card {{
  border: 0.8pt solid #999;
  padding: 4.5pt 8pt;
  margin-bottom: 4.5pt;
  page-break-inside: avoid;
  break-inside: avoid;
}}
</style>
</head>
<body>

<div class="ak-banner ltr">
  <h1 style="font-size:16pt; margin:0 0 3pt 0;">CITY PRIVATE SCHOOL &mdash; GRADE 2 (TERM 2)</h1>
  <div style="font-size:12pt; font-weight:700;">PARENT ANSWER KEY &amp; MARKING GUIDE (JANUARY 2027)</div>
  <div style="font-size:9.5pt; color:#444; margin-top:3pt;">Covers all Practice Worksheets &amp; Mini Mock Tests (20 Marks each) across all 8 subjects.</div>
</div>

<!-- 1. MATH -->
<div class="ak-subj ltr">1. MATHEMATICS (Exam: Mon 18/01/27)</div>
<div class="ak-card ltr">
  <strong>Section B &mdash; Practice Worksheets:</strong><br>
  <strong>Q1:</strong> A) 3 + 3 + 3 + 3 = 12 lights; 4 &times; 3 = 12 lights. &nbsp;|&nbsp; B) 4 + 4 + 4 + 4 = 16 petals; 4 &times; 4 = 16 petals.<br>
  <strong>Q2:</strong> a) 1 &nbsp; b) 0 &nbsp; c) product &nbsp; d) T &nbsp; e) F (4 &times; 0 = 0) &nbsp; f) T.<br>
  <strong>Q3:</strong> a) 28 &nbsp; b) 27 &nbsp; c) 8 &nbsp; d) 5 &times; 5 = 25 &nbsp; e) 42 &nbsp; f) 24 eggs.<br>
  <strong>Q4:</strong> Student B is correct (24 &times; 3 = 72). Student A forgot to add the carried 1 ten (from 4 &times; 3 = 12) to 2 &times; 3 = 6.<br>
  <strong>Q5:</strong> a) 32 &times; 3 = 96 &nbsp; b) 46 &times; 2 = 92 &nbsp; c) 18 &times; 4 = 72 &nbsp; d) 24 &times; 7 = 168.<br>
  <strong>Q6:</strong> a) 18 &times; 4 = 72 chairs &nbsp; b) 12 &times; 6 = 72 years &nbsp; c) 6 &times; 8 = 48 and 12 &times; 4 = 48 (or 16 &times; 3 = 48) &nbsp; d) 300 &times; 3 = 900.
</div>
<div class="ak-card ltr">
  <strong>Section C &mdash; Mini Mock Test (20 Marks):</strong><br>
  <strong>Part I:</strong> 1) 4 &times; 5 = 20 &nbsp; 2) 0 ; 15 &nbsp; 3) 6 ; 48.<br>
  <strong>Part II:</strong> 1) T &nbsp; 2) F &nbsp; 3) T &nbsp; 4) T.<br>
  <strong>Part III:</strong> 1) 69 &nbsp; 2) 95 &nbsp; 3) 136.<br>
  <strong>Part IV:</strong> 1) 14 &times; 5 = 70 pencils &nbsp; 2) 200 &times; 2 = 400.
</div>

<!-- 2. FRENCH -->
<div class="ak-subj ltr">2. FRENCH (Exam: Tue 19/01/27)</div>
<div class="ak-card ltr">
  <strong>Section B &mdash; Practice Worksheets:</strong><br>
  <strong>Q1:</strong> a) ai &nbsp; b) as &nbsp; c) a &nbsp; d) avons &nbsp; e) avez &nbsp; f) ont.<br>
  <strong>Q2:</strong> 1&rarr;B &nbsp; 2&rarr;D &nbsp; 3&rarr;A &nbsp; 4&rarr;C &nbsp; 5&rarr;F &nbsp; 6&rarr;H &nbsp; 7&rarr;E &nbsp; 8&rarr;G.<br>
  <strong>Q3 (Intrus):</strong> a) un livre &nbsp; b) une gomme &nbsp; c) un stylo &nbsp; d) une fleur.<br>
  <strong>Q4:</strong> a) J'ai une pomme. &nbsp; b) Nous avons des trousses. &nbsp; c) Il a un livre vert.<br>
  <strong>Q5:</strong> 1) rouge &nbsp; 2) blanche &nbsp; 3) noir &nbsp; 4) bleue &nbsp; 5) verte &nbsp; 6) violette.<br>
  <strong>Q6:</strong> a) un lit, une fenêtre, un canapé, une chaise. &nbsp; b) Drawing should label: <em>une porte, une fenêtre, une chaise</em>.
</div>
<div class="ak-card ltr">
  <strong>Section C &mdash; Mini Mock Test (20 Marks):</strong><br>
  <strong>Q1:</strong> 1) ai &nbsp; 2) avons &nbsp; 3) ont &nbsp; 4) soif &nbsp; 5) froid.<br>
  <strong>Q2:</strong> 1) verte &nbsp; 2) blanche &nbsp; 3) noir &nbsp; 4) bleue &nbsp; 5) violette.<br>
  <strong>Q3:</strong> 1) fatigué(e) &nbsp; 2) content(e) &nbsp; 3) malade &nbsp; 4) triste.<br>
  <strong>Q4:</strong> 1) une porte &nbsp; 2) une fenêtre &nbsp; 3) une chaise &nbsp; 4) un lit &nbsp; 5) un canapé &nbsp; 6) un miroir.
</div>

<!-- 3. COMPUTER SCIENCE -->
<div class="ak-subj ltr">3. COMPUTER SCIENCE (Exam: Wed 20/01/27)</div>
<div class="ak-card ltr">
  <strong>Section B &mdash; Practice Worksheets:</strong><br>
  <strong>Q1:</strong> a) pattern &nbsp; b) Artificial &nbsp; c) Human Brain &nbsp; d) SIRI &nbsp; e) Face Recognition.<br>
  <strong>Q2 (AI Devices):</strong> Google Home, SIRI, Alexa, Self-Driving Car, Face Recognition Lock.<br>
  <strong>Q3 (Tux Paint Window):</strong> 1) Tools bar &nbsp; 2) Drawing Area / Canvas &nbsp; 3) Sub-toolbox &nbsp; 4) Up &amp; down arrows &nbsp; 5) Colours palette &nbsp; 6) Help area.<br>
  <strong>Q4:</strong> a) F &nbsp; b) T &nbsp; c) F &nbsp; d) T &nbsp; e) T &nbsp; f) F.<br>
  <strong>Q5:</strong> 1&rarr;C &nbsp; 2&rarr;A &nbsp; 3&rarr;E &nbsp; 4&rarr;B &nbsp; 5&rarr;D.
</div>
<div class="ak-card ltr">
  <strong>Section C &mdash; Mini Mock Test (20 Marks):</strong><br>
  <strong>Part I:</strong> 1) b (Patterns) &nbsp; 2) c (All Apple devices) &nbsp; 3) c (Explore tool) &nbsp; 4) a (Shapes tool).<br>
  <strong>Part II:</strong> 1) Google Home / Alexa &nbsp; 2) Real Rainbow &nbsp; 3) Face Recognition.<br>
  <strong>Part III:</strong> 1) Making a machine intelligent (to mimic the human brain). &nbsp; 2) A free drawing program for children. &nbsp; 3) Any two of: Tools bar, Drawing Area/Canvas, Sub-toolbox, Colours palette, Help area, Up &amp; down arrows.
</div>

<!-- 4. ENGLISH -->
<div class="ak-subj ltr">4. ENGLISH (Exam: Fri 22/01/27)</div>
<div class="ak-card ltr">
  <strong>Section B &mdash; Practice Worksheets:</strong><br>
  <strong>Q1:</strong> 1&rarr;B &nbsp; 2&rarr;E &nbsp; 3&rarr;A &nbsp; 4&rarr;C &nbsp; 5&rarr;D.<br>
  <strong>Q2:</strong> Rhyming: a) night &nbsp; b) chills &nbsp; c) best &nbsp; d) ground. &nbsp;|&nbsp; Antonyms/Synonyms: a) bright &nbsp; b) friend &nbsp; c) big/huge/massive &nbsp; d) tiny/little.<br>
  <strong>Q3:</strong> Sample sentences: a) It was a bright, sunny day. &nbsp; b) Bumoni has a big backyard full of banana trees. &nbsp; c) The moon was shining brightly.<br>
  <strong>Q4:</strong> Extract A: 1) Bumoni's family &nbsp; 2) Citronella grass. &nbsp;|&nbsp; Extract B: 1) Because Owl was going home to sleep &nbsp; 2) No.<br>
  <strong>Q5:</strong> a) They use leaves as plates and stems to make boats and bowls. &nbsp; b) No, the Earth moves around the sun and spins.
</div>
<div class="ak-card ltr">
  <strong>Section C &mdash; Mini Mock Test (20 Marks):</strong><br>
  <strong>Part I:</strong> 1) big / huge / massive &nbsp; 2) a) close &nbsp; b) night &nbsp; 3) a) side &nbsp; b) home &nbsp; 4) A large hole dug in the ground.<br>
  <strong>Part II:</strong> a) Owl &nbsp; b) The Moon &nbsp; c) The Sun.<br>
  <strong>Part III:</strong> 1) At the seashore. &nbsp; 2) Because Owl thought his house was too small and the moon wouldn't fit through the door. &nbsp; 3) Because there was not enough food in the national park. &nbsp; 4) The UAE uses the sun's light to make electricity.
</div>

<!-- 5. SCIENCE -->
<div class="ak-subj ltr">5. SCIENCE (Exam: Mon 25/01/27)</div>
<div class="ak-card ltr">
  <strong>Section B &mdash; Practice Worksheets:</strong><br>
  <strong>Q1:</strong> a) plants &nbsp; b) wind &nbsp; c) gills &nbsp; d) breeze &nbsp; e) weight &nbsp; f) space &nbsp; g) water vapour.<br>
  <strong>Q2:</strong> a) (2) white marble &nbsp; b) (2) diamond &nbsp; c) (1) talc &nbsp; d) (2) graphite &nbsp; e) (1) iron.<br>
  <strong>Q3:</strong> Diamond (Hard; jewellery &amp; cutting glass) &bull; Talc (Soft; talcum powder) &bull; Graphite (Soft; pencil lead) &bull; Silica (Hard; glass &amp; mirrors).<br>
  <strong>Q4:</strong> a) Air takes up space/gives shape, and air has weight. &nbsp; b) Plant more trees; avoid burning waste/reduce smoke. &nbsp; c) Coal is soft so it would crumble/break, black/dirty, and burns easily.
</div>
<div class="ak-card ltr">
  <strong>Section C &mdash; Mini Mock Test (20 Marks):</strong><br>
  <strong>Part I:</strong> 1) b &nbsp; 2) a &nbsp; 3) a &nbsp; 4) b &nbsp; 5) a &nbsp; 6) b.<br>
  <strong>Part II:</strong> 1) minerals &nbsp; 2) China clay &nbsp; 3) Slate &nbsp; 4) gemstones &nbsp; 5) wind &nbsp; 6) balloon.<br>
  <strong>Part III:</strong> 1) Smoke and dust (or germs). &nbsp; 2) Wind turns the blades of a wind turbine to make electricity. &nbsp; 3) Chalk rubs off into powder (soft rock); granite does not change (hard rock). &nbsp; 4) Without sand there would be no silica to make glass windows and mirrors.
</div>

<!-- PART 2: ARABIC TRACK A -->
<div class="page-break rtl" dir="rtl" lang="ar">
  <div class="ak-subj">6. اللغة العربية — المسار (أ) (الامتحان: الخميس 14/01/2027)</div>
  <div class="ak-card">
    <strong>ثانياً — أوراق العمل:</strong><br>
    <strong>1. التصنيف:</strong><br>
    &bull; تاء مفتوحة: ذهبتْ &ndash; التوت &ndash; لعبتِ &ndash; البيت &nbsp;|&nbsp; &bull; تاء مربوطة: فاطمة &ndash; البقالة &ndash; الطفلة &ndash; حديقة &ndash; النافورة &nbsp;|&nbsp; &bull; هاء: لها &ndash; مياه &ndash; أخيه.<br>
    <strong>2. الإكمال:</strong> أ) دول<strong>ة</strong> الإمارا<strong>ت</strong> &nbsp; ب) كتاب<strong>ه</strong> &nbsp; ج) زهر<strong>ة</strong> &nbsp; د) بنا<strong>ت</strong> &nbsp; هـ) منبّ<strong>ه</strong>.<br>
    <strong>3. القصة:</strong> أ) 1. الإحباط &nbsp; 2. الظلام &nbsp;|&nbsp; ب) تعلمت أن الجزر يقوي النظر فصنعت وليمة من الجزر وأكلوا منه &nbsp;|&nbsp; ج) جمع.<br>
    <strong>4. الاستفهام:</strong> أ) متى &nbsp; ب) أين &nbsp; ج) كيف &nbsp; د) ماذا &nbsp; هـ) مَنْ &nbsp; و) هل.
  </div>
  <div class="ak-card">
    <strong>ثالثاً — الاختبار التجريبي (20 درجة):</strong><br>
    <strong>السؤال الأول:</strong> 1) ✗ (تاء مربوطة) &nbsp; 2) ✓ &nbsp; 3) ✗ (ضحكت عليها ولم تساعدها) &nbsp; 4) ✓ &nbsp; 5) ✓.<br>
    <strong>السؤال الثاني:</strong> 1) هَلْ &nbsp; 2) كَيْفَ &nbsp; 3) مزرعة الإشراق.<br>
    <strong>السؤال الثالث:</strong> 1) أين &nbsp; 2) لماذا &nbsp; 3) مَن فازت بالجائزة؟ (أو: بماذا فازت أختك؟).<br>
    <strong>السؤال الرابع:</strong> 1) حقيب<strong>ة</strong> &nbsp; 2) نبا<strong>ت</strong> &nbsp; 3) ميا<strong>ه</strong> &nbsp; 4) مجلّ<strong>ة</strong>.
  </div>

  <div class="ak-subj">7. الدراسات الاجتماعية — المسار (أ) (الامتحان: الجمعة 15/01/2027)</div>
  <div class="ak-card">
    <strong>ثانياً — أوراق العمل:</strong><br>
    <strong>1. الفراغات:</strong> أ) بطاقة الهوية &nbsp; ب) الهوية الوطنية &nbsp; ج) جواز السفر &nbsp; د) الغميضة &nbsp; هـ) السنع &nbsp; و) الفوالة &nbsp; ز) خلاصة القيد.<br>
    <strong>2. المواقف:</strong> (1) شهادة الميلاد &ndash; لا (تصرف خاطئ) &nbsp;|&nbsp; (2) انتهى الضيف من شرب القهوة.<br>
    <strong>3. التصنيف:</strong> سلع أساسية (الطعام، الملابس) &bull; سلع غير أساسية (المثلجات) &bull; خدمات أساسية (الدفاع المدني، شبكات المياه) &bull; خدمات غير أساسية (المدن الترفيهية).
  </div>
  <div class="ak-card">
    <strong>ثالثاً — الاختبار التجريبي (20 درجة):</strong><br>
    <strong>السؤال الأول:</strong> 1) خوصة بوصة &nbsp; 2) الصقلة &nbsp; 3) غير الأساسية &nbsp; 4) الخدمات &nbsp; 5) المواصلات &nbsp; 6) الدفاع المدني.<br>
    <strong>السؤال الثاني:</strong> 1) ✓ &nbsp; 2) ✓ &nbsp; 3) ✓ &nbsp; 4) ✗ (خوصة بوصة هي التي للفتيات فقط) &nbsp; 5) ✓.<br>
    <strong>السؤال الثالث (مثال للخطوات):</strong> 1. الترحيب بالضيف وإدخاله المجلس &nbsp; 2. تقديم القهوة العربية والتمر (الفوالة) &nbsp; 3. توديعه بابتسامة وكلمات طيبة.<br>
    <strong>السؤال الرابع:</strong> التعليم (أو الصحة / الطرق / الحدائق).
  </div>

  <div class="ak-subj">8. التربية الإسلامية — المسار (أ) (الامتحان: الخميس 21/01/2027)</div>
  <div class="ak-card">
    <strong>ثانياً — أوراق العمل:</strong><br>
    <strong>1. سورة القدر:</strong> أ) القدر &nbsp; ب) العشر الأواخر &nbsp; ج) ألف شهر &nbsp; د) جبريل عليه السلام.<br>
    <strong>2. السيدة فاطمة:</strong> أ) السيدة خديجة بنت خويلد &nbsp; ب) علي بن أبي طالب &nbsp; ج) سيدة نساء أهل الجنة &nbsp; د) بنته.<br>
    <strong>3. فضل التلاوة:</strong> أ) 110 حسنات &nbsp; ب) 90 حسنة &nbsp;|&nbsp; ج) 1&rarr;ب (القرآن الكريم) &nbsp; 2&rarr;أ (تتضاعف الحسنة عشر مرات).
  </div>
  <div class="ak-card">
    <strong>ثالثاً — الاختبار التجريبي (20 درجة):</strong><br>
    <strong>السؤال الأول:</strong> 1) ✗ (خير من ألف شهر) &nbsp; 2) ✓ &nbsp; 3) ✓ &nbsp; 4) ✗ (لها أخوات: زينب ورقية وأم كلثوم) &nbsp; 5) ✗ &nbsp; 6) ✓.<br>
    <strong>السؤال الثاني:</strong> 1) الشجاعة والصبر (أو طاعة الوالدين) &nbsp; 2) 23، 25، 29 &nbsp; 3) حسنة &ndash; أمثالها.<br>
    <strong>السؤال الثالث:</strong><br>
    1. قراءة القرآن الكريم، الدعاء (أو الصلاة).<br>
    2. سبحان الله (33)، الحمد لله (33)، الله أكبر (34) قبل النوم.<br>
    3. يكسب الأجر (كل حرف بعشر حسنات) / يكون مع الملائكة / يشفع له يوم القيامة / نور في الأرض.<br>
    4. أحبهما وأطيعهما وأحترمهما وأساعدهما.
  </div>
</div>

</body>
</html>
"""


def build_workbook_html() -> str:
    sections = [
        build_cover_and_tracker(),
        build_math(),
        build_french(),
        build_computer(),
        build_english(),
        build_science(),
        build_arabic(),
        build_uae_sst(),
        build_islamic(),
    ]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Grade 2 Term-2 Exam Preparation Workbook (January 2027)</title>
<style>
{CSS_COMMON}
</style>
</head>
<body>
{"".join(sections)}
</body>
</html>
"""


def render_pdf(html_path: Path, pdf_path: Path) -> None:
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
        raise RuntimeError(f"Failed to generate PDF {pdf_path}: {res.stderr}")
    print(f"Generated: {pdf_path} ({pdf_path.stat().st_size:,} bytes)")


def main() -> None:
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    WORKBOOK_HTML.write_text(build_workbook_html(), encoding="utf-8")
    ANSWER_KEY_HTML.write_text(build_answer_key_html(), encoding="utf-8")
    print(f"Wrote HTML: {WORKBOOK_HTML}")
    print(f"Wrote HTML: {ANSWER_KEY_HTML}")
    render_pdf(WORKBOOK_HTML, WORKBOOK_PDF)
    render_pdf(ANSWER_KEY_HTML, ANSWER_KEY_PDF)


if __name__ == "__main__":
    main()
