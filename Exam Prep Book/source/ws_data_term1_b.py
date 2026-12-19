# -*- coding: utf-8 -*-
"""
Term 1 Worksheets Data — Subjects 5 to 8 (Arabs Track A + French 2nd Lang)
5. Mathematics
6. Science
7. Computer Science
8. French (2nd Language)
"""

SARA_PLANT_SVG = """
<svg viewBox="0 0 420 175" width="380" xmlns="http://www.w3.org/2000/svg" style="border:1pt solid #444;background:#fff;margin:4pt 0;">
  <text x="210" y="16" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#000">Sara's Plant Growth Over Days (Height in cm)</text>
  <!-- Y axis grid -->
  <line x1="55" y1="30" x2="55" y2="145" stroke="#111" stroke-width="1.2"/>
  <line x1="55" y1="145" x2="395" y2="145" stroke="#111" stroke-width="1.2"/>
  <text x="18" y="92" text-anchor="middle" font-size="9.5" transform="rotate(-90 18 92)" fill="#111">Height in cm</text>
  <!-- Grid lines & labels: 0..7 -> y = 145 - val*15 -->
  <line x1="55" y1="130" x2="395" y2="130" stroke="#ccc" stroke-width="0.7"/><text x="48" y="133" text-anchor="end" font-size="8.5">1</text>
  <line x1="55" y1="115" x2="395" y2="115" stroke="#ccc" stroke-width="0.7"/><text x="48" y="118" text-anchor="end" font-size="8.5">2</text>
  <line x1="55" y1="100" x2="395" y2="100" stroke="#ccc" stroke-width="0.7"/><text x="48" y="103" text-anchor="end" font-size="8.5">3</text>
  <line x1="55" y1="85" x2="395" y2="85" stroke="#ccc" stroke-width="0.7"/><text x="48" y="88" text-anchor="end" font-size="8.5">4</text>
  <line x1="55" y1="70" x2="395" y2="70" stroke="#ccc" stroke-width="0.7"/><text x="48" y="73" text-anchor="end" font-size="8.5">5</text>
  <line x1="55" y1="55" x2="395" y2="55" stroke="#ccc" stroke-width="0.7"/><text x="48" y="58" text-anchor="end" font-size="8.5">6</text>
  <line x1="55" y1="40" x2="395" y2="40" stroke="#ccc" stroke-width="0.7"/><text x="48" y="43" text-anchor="end" font-size="8.5">7</text>
  <text x="48" y="148" text-anchor="end" font-size="8.5">0</text>
  <!-- Bars: Day 1 = 0 cm, Day 2 = 2 cm, Day 3 = 4 cm, Day 4 = 6 cm, Day 5 = ? -->
  <text x="90" y="159" text-anchor="middle" font-size="9">Day 1</text>
  <rect x="142" y="115" width="26" height="30" fill="#d9d9d9" stroke="#111" stroke-width="1"/>
  <text x="155" y="159" text-anchor="middle" font-size="9">Day 2</text>
  <rect x="208" y="85" width="26" height="60" fill="#b8b8b8" stroke="#111" stroke-width="1"/>
  <text x="221" y="159" text-anchor="middle" font-size="9">Day 3</text>
  <rect x="274" y="55" width="26" height="90" fill="#8c8c8c" stroke="#111" stroke-width="1"/>
  <text x="287" y="159" text-anchor="middle" font-size="9">Day 4</text>
  <text x="353" y="159" text-anchor="middle" font-size="9">Day 5 (?)</text>
</svg>
"""

KEYBOARD_SVG = """
<svg viewBox="0 0 460 135" width="430" xmlns="http://www.w3.org/2000/svg" style="border:1pt solid #444;background:#fff;margin:4pt 0;">
  <!-- Outer frame -->
  <rect x="10" y="34" width="440" height="92" rx="4" fill="#f7f7f7" stroke="#111" stroke-width="1.2"/>
  <!-- Number row -->
  <rect x="22" y="42" width="160" height="18" fill="#fff" stroke="#111" stroke-width="1"/>
  <text x="102" y="54" text-anchor="middle" font-size="8.5" font-weight="bold">1   2   3   4   5   6   7   8   9   0</text>
  <!-- Symbol keys -->
  <rect x="188" y="42" width="76" height="18" fill="#fff" stroke="#111" stroke-width="1"/>
  <text x="226" y="54" text-anchor="middle" font-size="8.5" font-weight="bold">@  #  $  %  &amp;  *</text>
  <!-- Alphabet block -->
  <rect x="22" y="65" width="185" height="34" fill="#fff" stroke="#111" stroke-width="1"/>
  <text x="114" y="79" text-anchor="middle" font-size="8.5" font-weight="bold">Q  W  E  R  T  Y  U  I  O  P</text>
  <text x="114" y="92" text-anchor="middle" font-size="8.5" font-weight="bold">A  S  D  F  G  H  J  K  L</text>
  <!-- Enter / Spacebar -->
  <rect x="214" y="65" width="50" height="20" fill="#e8e8e8" stroke="#111" stroke-width="1"/>
  <text x="239" y="78" text-anchor="middle" font-size="8">Enter ↵</text>
  <rect x="52" y="103" width="150" height="16" fill="#e8e8e8" stroke="#111" stroke-width="1"/>
  <text x="127" y="114" text-anchor="middle" font-size="8">Spacebar</text>
  <!-- Delete key -->
  <rect x="278" y="42" width="46" height="22" fill="#e8e8e8" stroke="#111" stroke-width="1.2"/>
  <text x="301" y="56" text-anchor="middle" font-size="8.5" font-weight="bold">Delete</text>
  <!-- Arrow keys -->
  <rect x="278" y="76" width="66" height="42" fill="#fff" stroke="#111" stroke-width="1"/>
  <text x="311" y="92" text-anchor="middle" font-size="10" font-weight="bold">↑</text>
  <text x="311" y="109" text-anchor="middle" font-size="10" font-weight="bold">←  ↓  →</text>
  <!-- Number Pad -->
  <rect x="354" y="42" width="84" height="76" fill="#fff" stroke="#111" stroke-width="1"/>
  <text x="396" y="60" text-anchor="middle" font-size="8">7   8   9</text>
  <text x="396" y="76" text-anchor="middle" font-size="8">4   5   6</text>
  <text x="396" y="92" text-anchor="middle" font-size="8">1   2   3</text>
  <text x="396" y="108" text-anchor="middle" font-size="8">0   .</text>
  <!-- Numbered Labels pointing cleanly -->
  <rect x="30" y="6" width="38" height="18" fill="#fff" stroke="#111"/><text x="49" y="18" text-anchor="middle" font-size="9" font-weight="bold">[ 1 ]</text>
  <line x1="49" y1="24" x2="49" y2="42" stroke="#111" stroke-width="1"/>
  <rect x="115" y="6" width="38" height="18" fill="#fff" stroke="#111"/><text x="134" y="18" text-anchor="middle" font-size="9" font-weight="bold">[ 2 ]</text>
  <line x1="134" y1="24" x2="115" y2="65" stroke="#111" stroke-width="1"/>
  <rect x="206" y="6" width="38" height="18" fill="#fff" stroke="#111"/><text x="225" y="18" text-anchor="middle" font-size="9" font-weight="bold">[ 3 ]</text>
  <line x1="225" y1="24" x2="225" y2="42" stroke="#111" stroke-width="1"/>
  <rect x="282" y="6" width="38" height="18" fill="#fff" stroke="#111"/><text x="301" y="18" text-anchor="middle" font-size="9" font-weight="bold">[ 4 ]</text>
  <line x1="301" y1="24" x2="301" y2="42" stroke="#111" stroke-width="1"/>
  <rect x="377" y="6" width="38" height="18" fill="#fff" stroke="#111"/><text x="396" y="18" text-anchor="middle" font-size="9" font-weight="bold">[ 5 ]</text>
  <line x1="396" y1="24" x2="335" y2="78" stroke="#111" stroke-width="1"/>
</svg>
"""

TERM1_SUBJECTS_B = [
    # =========================================================================
    # SUBJECT 5: MATHEMATICS
    # =========================================================================
    {
        "id": "t1_math",
        "num": 5,
        "name": "Mathematics  |  الرياضيات",
        "subtitle": "Term 1 Half-Yearly — All 6 School Worksheets & Revision Booklet (Week 1–2, Unit 1 Place Value, Unit 2 Addition, Unit 3 Subtraction, Unit 4 Bigger Numbers)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Place Value, Face Value, Expanded Form & Comparison (Week 1)",
                "source_ref": "Week 1-Worksheet.pdf",
                "sections": [
                    {
                        "heading": "Q1: Fill in the blanks & Q2: Expanded / Standard Form",
                        "questions": [
                            {"q": "1. a) The place value of 5 in 352 is __________.   b) The face value of 5 in 352 is __________.   c) In 409, the digit 0 is in the __________ place.", "so": "Af-Soomaali: Qor qiimaha booska (place value), qiimaha tirada (face value), iyo booska uu eberku ku jiro.", "type": "fill", "ans": "a) 50 (5 tens)   b) 5   c) tens"},
                            {"q": "2. Write expanded or standard form:  a) 624 = ____ + ____ + ____   b) 205 = ____ + ____ + ____   c) 700 + 90 + 7 = ____   d) 300 + 0 + 5 = ____", "so": "Af-Soomaali: Kala fidi tirada (boqol + toban + keli) ama isku soo ururi.", "type": "fill", "ans": "a) 600 + 20 + 4   b) 200 + 0 + 5   c) 797   d) 305"},
                            {"q": "3. Count and write from 599 to 609:  599, ____, ____, ____, ____, ____, ____, ____, ____, ____, 609", "so": "Af-Soomaali: Ku qor tirooyinka isku xiga ee u dhexeeya 599 ilaa 609.", "type": "fill", "ans": "600, 601, 602, 603, 604, 605, 606, 607, 608"},
                            {"q": "4. Compare using ( < , > , = ):  a) 578 [  ] 75   b) 457 [  ] 578   c) 563 [  ] 521   d) 731 [  ] 736   e) 348 [  ] 348", "so": "Af-Soomaali: Isbarbardhig tirooyinka adigoo ku qoraya calaamadaha (< ka yar, > ka weyn, = la mid).", "type": "fill", "ans": "a) >   b) <   c) >   d) <   e) ="},
                        ],
                    }
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet 2: Ascending/Descending Order & Forming Numbers (Week 2)",
                "source_ref": "Week 2-Worksheet.pdf",
                "sections": [
                    {
                        "heading": "Q1: Ascending & Descending Order and Q2: Greatest & Smallest 3-Digit Numbers",
                        "table": {
                            "headers": ["Order Type", "Numbers Given: 245, 120, 899, 435", "Your Arranged Answer"],
                            "rows": [
                                ["Ascending Order (Smallest → Greatest)", "245, 120, 899, 435", "______ , ______ , ______ , ______"],
                                ["Descending Order (Greatest → Smallest)", "245, 120, 899, 435", "______ , ______ , ______ , ______"],
                            ],
                        },
                        "questions": [
                            {"q": "1. Write 245, 120, 899, 435 in (a) Ascending order and (b) Descending order in the table above.", "so": "Af-Soomaali: U habee tirooyinka yaryar ilaa weyn (Ascending) iyo weyn ilaa yar (Descending).", "type": "short", "ans": "Ascending: 120, 245, 435, 899  |  Descending: 899, 435, 245, 120"},
                            {"q": "2. Form the Greatest and Smallest 3-digit numbers using digits:  a) [ 8 ] [ 3 ] [ 6 ] → Greatest: ______  Smallest: ______   b) [ 1 ] [ 9 ] [ 4 ] → Greatest: ______  Smallest: ______", "so": "Af-Soomaali: Ka samee tirooyinka ugu weyn iyo ugu yar ee 3-god ah lambaradan la siiyay.", "type": "fill", "ans": "a) Greatest: 863, Smallest: 368   |   b) Greatest: 941, Smallest: 149"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 3",
                "title": "Worksheet 3: Unit 1 — Place Value & 3-Digit Numbers (Levels 1, 2 & 3)",
                "source_ref": "Chapter 1 - WS.pdf",
                "sections": [
                    {
                        "heading": "Level 1 & Level 2 — Concepts, Expanded Form & Ordering",
                        "questions": [
                            {"q": "1. Fill in the blanks:  a) The position of a digit in a number is called its __________.  b) The face value of a digit is always the __________.  c) In 345, 3 is in the __________ place.  d) The smallest 3-digit number is __________.", "so": "Af-Soomaali: Buuxi meelaha bannaan (place value, tirada lafteeda, hundreds, iyo 100).", "type": "fill", "ans": "a) place value  b) digit itself  c) hundreds  d) 100"},
                            {"q": "2. Level-2:  a) Place value of 7 in 176 = ______.   b) 600 + 40 + 2 = ______.   c) 624 = ___ hundreds + ___ tens + ___ ones.   d) 205 = ___ hundreds + ___ tens + ___ ones.", "so": "Af-Soomaali: Buuxi qiimaha booska iyo foomka la fidiyay.", "type": "fill", "ans": "a) 70  b) 642  c) 6 hundreds + 2 tens + 4 ones  d) 2 hundreds + 0 tens + 5 ones"},
                            {"q": "3. Arrange (a) 167, 176, 166, 177 and (b) 548, 584, 488, 485 in Ascending and Descending order:", "so": "Af-Soomaali: U habee labada kooxood midba yaryar-ilaa-weyn iyo weyn-ilaa-yar.", "type": "lines", "lines": 2, "ans": "(a) Asc: 166, 167, 176, 177 | Desc: 177, 176, 167, 166   (b) Asc: 485, 488, 548, 584 | Desc: 584, 548, 488, 485"},
                        ],
                    },
                    {
                        "heading": "Level 3, HOTS & ASSET — Challenge Problems",
                        "questions": [
                            {"q": "4. a) The number with 5 hundreds, 0 tens and 8 ones is ______.  b) Digit 6 in 462 has place value ______, which is ______ times its face value.  c) Difference between greatest and smallest 3-digit numbers (999 − 100) = ______.", "so": "Af-Soomaali: Xisaabi saddexdan su'aalood ee xirfadda sare.", "type": "fill", "ans": "a) 508  b) 60, 10  c) 899"},
                            {"q": "5. Write number names:  a) 257 = ____________   b) 698 = ____________   c) 901 = ____________   d) 118 = ____________", "so": "Af-Soomaali: Qor magacyada tirooyinkan oo erayo Ingiriisi ah.", "type": "lines", "lines": 2, "ans": "a) Two hundred fifty-seven  b) Six hundred ninety-eight  c) Nine hundred one  d) One hundred eighteen"},
                            {"q": "6. HOTS: a) Next 5 odd numbers: 157, 159, ____, ____, ____, ____, ____.   b) Next 5 even numbers: 574, 576, ____, ____, ____, ____, ____.", "so": "Af-Soomaali: Qor 5 tiro oo kisi ah (odd) iyo 5 tiro oo lammaane ah (even) oo ku xiga.", "type": "fill", "ans": "a) 161, 163, 165, 167, 169   |   b) 578, 580, 582, 584, 586"},
                            {"q": "7. ASSET List [1. Tiger, 2. Elephant, 3. Giraffe, 4. Lion, 5. Zebra]:  a) 3rd animal: ______  b) 1st animal: ______  c) 5th animal: ______  d) 2nd animal: ______", "so": "Af-Soomaali: Ka eeg liiska xoolaha oo qor xayawaanka ku jira boosaska la weydiiyay.", "type": "fill", "ans": "a) Giraffe  b) Tiger  c) Zebra  d) Elephant"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 4",
                "title": "Worksheet 4: Addition Worksheet (Week 5)",
                "source_ref": "Addition worksheet-1 (2).pdf",
                "sections": [
                    {
                        "heading": "Fill in the blanks & Vertical Addition",
                        "table": {
                            "headers": ["(a)  T  |  O", "(b)  T  |  O"],
                            "rows": [
                                ["4  |  2", "5  |  2"],
                                ["+ 1  |  6", "+ 2  |  4"],
                                ["___ | ___", "___ | ___"],
                            ],
                        },
                        "questions": [
                            {"q": "1. 24 ones = ______ tens + ______ ones.", "so": "Af-Soomaali: U qaybi 24 tobanley (tens) iyo keli (ones).", "type": "fill", "ans": "2 tens + 4 ones"},
                            {"q": "2. 50 + 30 = ______ + 20", "so": "Af-Soomaali: Hel tirada maqan ee labada dhinac isku mid ka dhigaysa (50+30=80).", "type": "fill", "ans": "60"},
                            {"q": "3. 99 + ______ = 100   |   4. 55 + 0 = ______", "so": "Af-Soomaali: Buuxi tirada 99 ka dhigta 100 iyo natiijada 55 + 0.", "type": "fill", "ans": "3) 1   |   4) 55"},
                            {"q": "5. Add vertically in the table above:  a) 42 + 16 = ______   b) 52 + 24 = ______", "so": "Af-Soomaali: Isku dar laba-godleyga kor ku qoran (keli-keli, toban-toban).", "type": "fill", "ans": "a) 58   |   b) 76"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 5",
                "title": "Worksheet 5: Unit 3 — Subtraction Worksheet (Levels 1, 2, 3 & HOTS)",
                "source_ref": "Ch 3 Subtraction_ WORKSHEET (1) (3).pdf",
                "sections": [
                    {
                        "heading": "Level 1 & Level 2 — Properties & Subtraction (with/without regrouping)",
                        "table": {
                            "headers": ["L1 (a) 64 − 34", "L1 (b) 76 − 31", "L1 (c) 89 − 46", "L2 (a) 72 − 39", "L2 (b) 90 − 47", "L2 (c) 41 − 26"],
                            "rows": [["Ans: _____", "Ans: _____", "Ans: _____", "Ans: _____", "Ans: _____", "Ans: _____"]],
                        },
                        "questions": [
                            {"q": "1. Level 1 Blanks:  a) 100 − 1 = ______   b) 38 − 38 = ______   c) Subtracting 0 from any number gives the __________.", "so": "Af-Soomaali: Buuxi kala-goynta iyo sharciga eberka (same number).", "type": "fill", "ans": "a) 99  b) 0  c) same number (number itself)"},
                            {"q": "2. Level 2 Blanks:  a) ______ − 5 = 25   b) The answer in subtraction is called the __________.  c) Subtracting 1 from any number gives the __________.", "so": "Af-Soomaali: Hel tirada laga jaray 5, magaca jawaabta kala-goynta (difference), iyo tirada ka horreysa (predecessor).", "type": "fill", "ans": "a) 30  b) difference  c) predecessor (number before)"},
                            {"q": "3. Solve the 6 vertical subtraction sums in the table above:", "so": "Af-Soomaali: Xisaabi lixda kala-goynood ee shaxda sare ku yaalla.", "type": "short", "ans": "L1: (a) 30, (b) 45, (c) 43  |  L2: (a) 33, (b) 43, (c) 15"},
                        ],
                    },
                    {
                        "heading": "Level 3 & HOTS — Word Problems",
                        "questions": [
                            {"q": "4. In a cricket match, Sunil scored 54 runs and Vikas scored 76 runs. What is the difference in the runs scored by these two?", "so": "Af-Soomaali: Ka jar 54 tirada 76 si aad u hesho farqiga u dhexeeya.", "type": "lines", "lines": 2, "ans": "76 − 54 = 22 runs"},
                            {"q": "5. 46 birds were sitting on a tree. If 18 of them flew away, how many birds are left on the tree?", "so": "Af-Soomaali: Ka jar 18 shimbir tiradii guud ee 46.", "type": "lines", "lines": 2, "ans": "46 − 18 = 28 birds"},
                            {"q": "6. HOTS: There are 95 chocolates in a box. Zoya takes 5; Omar takes 10; John takes 13; Shiva adds 28 in the box. How many chocolates are there now?", "so": "Af-Soomaali: Ka jar inta la qaatay (5 + 10 + 13) ka dibna ku dar 28.", "type": "lines", "lines": 2, "ans": "95 − 5 − 10 − 13 = 67;  67 + 28 = 95 chocolates"},
                            {"q": "7. HOTS: Which subtraction gives 42 as the answer?", "so": "Af-Soomaali: Dooro xisaabta natiijadeedu tahay 42.", "type": "mcq", "options": ["a) 90 − 52", "b) 90 − 48", "c) 90 − 42", "d) 90 − 28"], "ans": "b) 90 − 48"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 6",
                "title": "Worksheet 6: Half-Yearly Math Revision Booklet (Units 1–4 Complete)",
                "source_ref": "G2 Math-Revision booklet CH (1-4).pdf",
                "sections": [
                    {
                        "heading": "Unit 1 — Place Value & Comparison Revision",
                        "questions": [
                            {"q": "1. Write in expanded form: A) 246 = __________   B) 583 = __________   C) 701 = __________", "so": "Af-Soomaali: Kala fidi saddexdan tiro (tusaale: 200 + 40 + 6).", "type": "fill", "ans": "A) 200+40+6  B) 500+80+3  C) 700+0+1"},
                            {"q": "2. What comes after 678? ____   Before 720? ____   Between 34 and 36? ____", "so": "Af-Soomaali: Qor tirada xigta, ta ka horreysa, iyo ta u dhexaysa.", "type": "fill", "ans": "679  |  719  |  35"},
                            {"q": "3. Compare using >, < or = :  272 [ ] 281  |  620 [ ] 719  |  899 [ ] 900  |  385 [ ] 198", "so": "Af-Soomaali: Isbarbardhig adigoo gelinaya (<, >, ama =).", "type": "fill", "ans": "<  |  <  |  <  |  >"},
                            {"q": "4. Four shops sold 315, 351, 513 and 531 toys. Sara says 315 is the greatest because it has 3 digits. Is she correct? Arrange Ascending & Descending.", "so": "Af-Soomaali: Sheeg haddii Saara sax tahay oo u habee kor-u-socod iyo hoos-u-socod.", "type": "lines", "lines": 2, "ans": "No, all have 3 digits and 315 is the smallest. Asc: 315, 351, 513, 531 | Desc: 531, 513, 351, 315"},
                            {"q": "5. HOTS: I am a 3-digit number. My hundreds digit is 5, tens digit is 2, ones digit is 8. Who am I?", "so": "Af-Soomaali: Qor tirada 3-god ah ee leh 5 boqol, 2 toban, iyo 8 keli.", "type": "fill", "ans": "528"},
                        ],
                    },
                    {
                        "heading": "Unit 2 & Unit 3 — Addition & Subtraction Revision",
                        "questions": [
                            {"q": "6. Missing numbers: 1) 25 + ___ = 40   2) ___ + 15 = 35   3) 41 + ___ = 61   4) ___ + 24 = 54", "so": "Af-Soomaali: Hel tirooyinka ka maqan isku-darka.", "type": "fill", "ans": "1) 15  2) 20  3) 20  4) 30"},
                            {"q": "7. Solve vertically:  10 + 67 = ____   |   13 + 53 = ____   |   2 + 93 = ____   |   58 − 27 = ____   |   87 − 49 = ____", "so": "Af-Soomaali: Xisaabi shantan isku-dar iyo kala-goyn.", "type": "fill", "ans": "77  |  66  |  95  |  31  |  38"},
                            {"q": "8. Find the mistake: Sara solved 68 + 27 = 85. What is the correct answer and what mistake did she make?", "so": "Af-Soomaali: Qor jawaabta saxda ah ee 68 + 27 iyo khaladkii Saara samaysay.", "type": "lines", "lines": 2, "ans": "No, correct answer is 95. She forgot to add the carry-over 1 ten."},
                            {"q": "9. Word problems: (a) A library received 45 storybooks and 26 activity books. Total = ____  (b) 75 students in school, 39 went on a trip. Students left = ____", "so": "Af-Soomaali: Xisaabi (a) isku-darka buugaagta iyo (b) inta arday ee iskuulka ku hadhay.", "type": "lines", "lines": 2, "ans": "(a) 45 + 26 = 71 books   (b) 75 − 39 = 36 students"},
                            {"q": "10. Section E: Rahul wrote 63 − 45 = 28. Is he correct? Write the correct answer and explain his mistake.", "so": "Af-Soomaali: Sax khaladka Rahul oo qor jawaabta saxda ah iyo sababta.", "type": "lines", "lines": 2, "ans": "No; 63 − 45 = 18. He did not do regrouping (borrowing)."},
                        ],
                    },
                    {
                        "heading": "Unit 4 — Addition & Subtraction of Bigger 3-Digit Numbers",
                        "questions": [
                            {"q": "11. Quick MCQs: a) 125 + 214 = ___ (329/339/349)  b) Difference between 486 and 253 = ___ (223/233/243)  c) 456 ___ 123 = 333 (+ / −)  d) 425 + ___ = 678 (243/253/263)", "so": "Af-Soomaali: Dooro ama qor jawaabaha saxda ah ee afarta xisaabood.", "type": "fill", "ans": "a) 339   b) 233   c) −   d) 253"},
                            {"q": "12. Mental & Vertical: a) 200 + 300 = ____  b) 650 − 200 = ____  c) 325 + ____ = 400  d) 356 + 243 = ____  e) 695 − 352 = ____", "so": "Af-Soomaali: Xisaabi shantan isku-dar iyo kala-goyn.", "type": "fill", "ans": "a) 500  b) 450  c) 75  d) 599  e) 343"},
                            {"q": "13. A school library has 245 storybooks and 179 science books. How many books altogether?", "so": "Af-Soomaali: Isku dar 245 iyo 179 si aad u hesho tirada guud.", "type": "lines", "lines": 2, "ans": "245 + 179 = 424 books"},
                            {"q": "14. A shop had 625 pencils. It sold 287 pencils. How many pencils are left?", "so": "Af-Soomaali: Ka jar 287 qalin tiradii ahayd 625.", "type": "lines", "lines": 2, "ans": "625 − 287 = 338 pencils"},
                            {"q": "15. Ali says 345 + 216 = 551. Riya says 345 + 216 = 561. Who is correct? Explain.", "so": "Af-Soomaali: Sheeg qofka saxda ah (Cali ama Riya) oo caddee sababta.", "type": "lines", "lines": 2, "ans": "Riya is correct (345 + 216 = 561). In tens place: 4 + 1 + 1 carry-over = 6."},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 6: SCIENCE
    # =========================================================================
    {
        "id": "t1_science",
        "num": 6,
        "name": "Science  |  العلوم",
        "subtitle": "Term 1 Half-Yearly — All 5 School Worksheets (Ch. 1 Plants Around Us, Ch. 2 Plants Useful for Us, Ch. 6 Food, Ch. 3 Wild Animals, Half-Yearly Revision WS)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Chapter 1 — Plants Around Us (incl. Sara's Pictograph)",
                "source_ref": "CH-1-WORKSHEET.pdf",
                "sections": [
                    {
                        "heading": "Level 1 — MCQ & Matching Plant Descriptions",
                        "table": {
                            "headers": ["S.No.", "Plant Type", "Descriptions to Match"],
                            "rows": [
                                ["1.", "Shrubs", "A. Small and weak plants with soft green stems."],
                                ["2.", "Herbs", "B. Big and tall plants with a woody trunk."],
                                ["3.", "Trees", "C. Plants with thorns like a cactus."],
                                ["4.", "Thorny Plants", "D. Small plants with woody stems and many branches."],
                            ],
                        },
                        "questions": [
                            {"q": "1. Which type of plants have a hard and woody stem called a trunk?", "so": "Af-Soomaali: Dooro dhirta leh jirridda adag ee loo yaqaan trunk.", "type": "mcq", "options": ["A) Shrubs", "B) Herbs", "C) Trees", "D) Climbers"], "ans": "C) Trees"},
                            {"q": "2. Which of these plants needs the support of a wall or stick to grow straight?", "so": "Af-Soomaali: Dooro geedka u baahan derbi ama ul uu ku tiirsado si uu kor ugu baxo.", "type": "mcq", "options": ["A) Tree", "B) Climber", "C) Herb", "D) Creeper"], "ans": "B) Climber"},
                            {"q": "3. Plants that grow along the ground, like pumpkin, are called:", "so": "Af-Soomaali: Dooro dhirta dhulka ku fida sida bocorka.", "type": "mcq", "options": ["A) Aquatic plants", "B) Shrubs", "C) Creepers", "D) Trees"], "ans": "C) Creepers"},
                            {"q": "4. Where would you typically find an aquatic plant like the Lotus?", "so": "Af-Soomaali: Dooro halka laga helo dhirta biyaha ku baxda sida Lotus.", "type": "mcq", "options": ["A) In a desert", "B) On a mountain", "C) In water", "D) In a forest"], "ans": "C) In water"},
                            {"q": "5. Match Plant Type (1–4) with its correct Description (A–D) from the table above:", "so": "Af-Soomaali: Isku beeg nooca geedka iyo sifadiisa shaxda sare.", "type": "short", "ans": "1-D (Shrubs), 2-A (Herbs), 3-B (Trees), 4-C (Thorny Plants)"},
                        ],
                    },
                    {
                        "heading": "Level 2 (Bar Chart) & Level 3 — Observe Sara's Plant Growth Chart",
                        "svg": SARA_PLANT_SVG,
                        "questions": [
                            {"q": "6. Look at Sara's chart: a) On which day was the plant tallest?  b) What was the height on Day 4?  c) On which day was it 2 cm?  d) Predict height on Day 5.", "so": "Af-Soomaali: Ka eeg jaantuska Saara oo ka jawaab afarta su'aalood (maalinta ugu dheer, dhererka Day 4, Day 2, iyo saadaasha Day 5).", "type": "lines", "lines": 2, "ans": "a) Day 4   b) 6 cm   c) Day 2   d) 8 cm"},
                            {"q": "7. Did the plant grow the same amount each day? How can you tell?", "so": "Af-Soomaali: Qor haddii geedku maalin walba isku si u korayay iyo sidaad ku ogaatay.", "type": "lines", "lines": 2, "ans": "Yes, it grew 2 cm each day (0, 2, 4, 6 cm)."},
                            {"q": "8. Level 3: a) Why are some plants called 'seasonal plants'? Give an example.  b) Preeti collected a pea plant for her 'Climbers' homework. Did she choose correctly? Why?", "so": "Af-Soomaali: (a) Sharax dhirta xilliga ah (b) Sheeg haddii Preeti ku saxsanayd geedka digirta (Climber).", "type": "lines", "lines": 3, "ans": "a) They live only for one season (e.g., tomato, rice).  b) Yes, pea plant has a weak stem and needs support to climb."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet 2: Chapter 2 — Plants Are Useful for Us",
                "source_ref": "WORKSHEET -Ch-2 Plants are Useful for Us.pdf",
                "sections": [
                    {
                        "heading": "Level 1 — Multiple Choice Questions",
                        "questions": [
                            {"q": "1. Why is turmeric applied to a small cut on the skin?", "so": "Af-Soomaali: Dooro sababta huruudda loo mariyo nabarka yar.", "type": "mcq", "options": ["A. To add color", "B. To help prevent infection", "C. To make it disappear", "D. To make it smell nice"], "ans": "B. To help prevent infection"},
                            {"q": "2. Why is black pepper added to food?", "so": "Af-Soomaali: Dooro sababta filfisha madow cuntada loogu daro.", "type": "mcq", "options": ["A. For decoration", "B. To make it hard", "C. For flavor and health", "D. To make it sweet"], "ans": "C. For flavor and health"},
                            {"q": "3. If trees in a park are cut down, what happens to the birds?", "so": "Af-Soomaali: Dooro waxa shimbiraha ku dhaca haddii geedaha la jaro.", "type": "mcq", "options": ["A. No place for nests", "B. Sleep on ground", "C. Eat more food", "D. Grow bigger wings"], "ans": "A. No place for nests"},
                            {"q": "4. Paper mostly comes from which part of a plant?", "so": "Af-Soomaali: Dooro qaybta geedka ee waraaqda laga sameeyo.", "type": "mcq", "options": ["A. Root", "B. Flower", "C. Wood (trunk)", "D. Fruit"], "ans": "C. Wood (trunk)"},
                            {"q": "5. Which tree gives natural gum to make glue?", "so": "Af-Soomaali: Dooro geedka bixiya xabagta dabiiciga ah.", "type": "mcq", "options": ["A. Acacia tree", "B. Banana tree", "C. Coconut tree", "D. Mango tree"], "ans": "A. Acacia tree"},
                        ],
                    },
                    {
                        "heading": "Level 2 & Level 3 — Matching, Fill in Blanks & Reading",
                        "table": {
                            "headers": ["Column A", "Column B"],
                            "rows": [
                                ["a) We eat this stem to get energy", "1) Sunflower"],
                                ["b) A fruit that is also used as a vegetable", "2) Cauliflower"],
                                ["c) This leafy vegetable is rich in iron", "3) Potato"],
                                ["d) We eat the flower of this plant", "4) Spinach"],
                                ["e) This seed is used to make oil", "5) Tomato"],
                            ],
                        },
                        "questions": [
                            {"q": "6. Match Column A (a–e) with Column B (1–5) from the table above:", "so": "Af-Soomaali: Isku beeg tiirka A iyo tiirka B.", "type": "short", "ans": "a-3 (Potato), b-5 (Tomato), c-4 (Spinach), d-2 (Cauliflower), e-1 (Sunflower)"},
                            {"q": "7. Fill in the blanks: a) Plants give us ________ to breathe.  b) We eat the ________ of potato and ginger.  c) Perfumes are made from ________.  d) We eat the ________ of cauliflower.  e) Rice and wheat are ________.", "so": "Af-Soomaali: Buuxi meelaha bannaan (oxygen, stems, flowers, flowers, grains/cereals).", "type": "lines", "lines": 2, "ans": "a) oxygen  b) stems  c) flowers  d) flowers  e) grains (cereals)"},
                            {"q": "8. Level 3: a) Name two spices used in the UAE.  b) Why do people use neem leaves?  c) How can we protect plants?", "so": "Af-Soomaali: Qor laba xawaash oo Imaaraadka laga isticmaalo, faa'iidada caleenta neem, iyo sida dhirta loo ilaaliyo.", "type": "lines", "lines": 3, "ans": "a) Cardamom and saffron (or turmeric).  b) To treat skin problems.  c) By watering them and not cutting down trees."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 3",
                "title": "Worksheet 3: Chapter 6 — Food & Healthy Habits",
                "source_ref": "WORKSHEET- chapter 6- FOOD-.pdf",
                "sections": [
                    {
                        "heading": "Level 1 — MCQ, Level 2 — Blanks & Matching, Level 3 — Comprehension",
                        "questions": [
                            {"q": "1. Which of these foods gives us the energy to run and play?", "so": "Af-Soomaali: Dooro cuntada tamarta bixisa ee aad ku ordo kuna ciyaarto.", "type": "mcq", "options": ["A. Spinach", "B. Rice and Potato", "C. Water", "D. Salt"], "ans": "B. Rice and Potato"},
                            {"q": "2. Protective foods are important because they:", "so": "Af-Soomaali: Dooro sababta cuntooyinka difaaca jidhku muhiim u yihiin.", "type": "mcq", "options": ["A. Make us sleep", "B. Help our body fight diseases", "C. Make food sour", "D. Only for decoration"], "ans": "B. Help our body fight diseases"},
                            {"q": "3. To grow taller and build strong muscles, a child should eat:", "so": "Af-Soomaali: Dooro cuntada jidhka dhista ee korriinka iyo muruqyada u fiican.", "type": "mcq", "options": ["A. Clear candy", "B. Butter and oil", "C. Eggs, milk, and pulses", "D. Soda"], "ans": "C. Eggs, milk, and pulses"},
                            {"q": "4. A 'Balanced Diet' is a meal that contains:", "so": "Af-Soomaali: Dooro macnaha 'Balanced Diet' (cunto dheellitiran).", "type": "mcq", "options": ["A. Only chocolate", "B. The right amount of all food groups", "C. Water and bread", "D. Fruit"], "ans": "B. The right amount of all food groups"},
                            {"q": "5. Which of these is a healthy food habit?", "so": "Af-Soomaali: Dooro caadada caafimaadka leh ee cuntada.", "type": "mcq", "options": ["A. Eating very fast", "B. Washing hands before eating", "C. Eating uncovered food", "D. Skipping breakfast"], "ans": "B. Washing hands before eating"},
                            {"q": "6. Fill in the blanks: a) Bread and rice give us ______ to work.  b) ______ foods like pulses help our body grow.  c) A ______ diet has all food types.  d) We should ______ our food well.  e) ______ and minerals are in protective foods.", "so": "Af-Soomaali: Buuxi meelaha bannaan (energy, body-building, balanced, chew, vitamins).", "type": "lines", "lines": 2, "ans": "a) energy  b) body-building  c) balanced  d) chew  e) Vitamins"},
                            {"q": "7. Match: a) Energy-giving food (___)  b) Body-building food (___)  c) Protective food (___)  d) Healthy habit (___) — [1. Milk & Meat, 2. Fruits & Veg, 3. Wheat & Sugar, 4. Drink 8 glasses water]", "so": "Af-Soomaali: Isku beeg qaybaha cuntada iyo tusaalahooda.", "type": "short", "ans": "a-3, b-1, c-2, d-4"},
                            {"q": "8. Level 3: a) Name two healthy foods commonly eaten in the UAE.  b) Why is a balanced diet important?  c) List two healthy food habits.", "so": "Af-Soomaali: Qor laba cunto oo caafimaad leh oo Imaaraadka laga cuno, sababta cunto dheellitiran loogu baahan yahay, iyo laba caado oo wanaagsan.", "type": "lines", "lines": 3, "ans": "a) Dates and grilled fish / rice.  b) It gives energy, helps growth, and protects from illness.  c) Wash hands before eating; eat fresh covered food."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 4",
                "title": "Worksheet 4: Chapter 3 — Wild Animals (Levels 1, 2 & 3)",
                "source_ref": "CH-3 Wild Animals Worksheet.pdf",
                "sections": [
                    {
                        "heading": "Level 1, Level 2 & Level 3 — Habitats, Feeding Habits & Passage",
                        "questions": [
                            {"q": "1. Where does a lion usually live?", "so": "Af-Soomaali: Dooro halka uu libaaxu ku nool yahay.", "type": "mcq", "options": ["A. In a nest", "B. In a burrow", "C. In a den", "D. On a tree"], "ans": "C. In a den"},
                            {"q": "2. Animals that eat grass, leaves, and green plants are called:", "so": "Af-Soomaali: Dooro magaca xoolaha cuna dhirta oo keliya.", "type": "mcq", "options": ["A. Carnivores", "B. Herbivores", "C. Omnivores", "D. Scavengers"], "ans": "B. Herbivores"},
                            {"q": "3. Why is cutting down many trees harmful to wild animals?", "so": "Af-Soomaali: Dooro dhibaatada ay dhir-jariddu u geysato xayawaanka duurjoogta ah.", "type": "mcq", "options": ["A. Animals may lose their homes", "B. Animals become bigger", "C. Animals stop sleeping", "D. Animals can fly"], "ans": "A. Animals may lose their homes"},
                            {"q": "4. Why are vultures and hyenas important in the jungle?", "so": "Af-Soomaali: Dooro muhiimadda dhurwaaga iyo haadda bakhtiga cuna.", "type": "mcq", "options": ["A. Build nests", "B. Eat dead animals and keep jungle clean", "C. Protect trees", "D. Climb trees"], "ans": "B. Eat dead animals and keep jungle clean"},
                            {"q": "5. Why do rabbits live in burrows?", "so": "Af-Soomaali: Dooro sababta bakayluhu godadka hoose ugu noolaado.", "type": "mcq", "options": ["A. To fly", "B. To protect themselves from enemies", "C. To catch fish", "D. To climb trees"], "ans": "B. To protect themselves from enemies"},
                            {"q": "6. Fill in the blanks: a) Birds build ______ to lay eggs.  b) Monkeys and squirrels live on ______.  c) Bears find cosy ______ to live in.  d) Animals that eat both plants and animals are called ______.", "so": "Af-Soomaali: Buuxi guryaha xoolaha iyo ereyga omnivores.", "type": "fill", "ans": "a) nests  b) trees  c) caves  d) omnivores"},
                            {"q": "7. Passage (Sara & Omar at Zoo — Deer eating grass, Lion in den): a) Where was the lion resting?  b) Why are deer called herbivores?  c) Why should we protect forests?", "so": "Af-Soomaali: Ka jawaab saddexda su'aalood ee booqashada beerta xayawaanka.", "type": "lines", "lines": 2, "ans": "a) Inside its den.  b) Because they eat plants, grass and leaves.  c) Forests are homes of wild animals."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 5",
                "title": "Worksheet 5: Half-Yearly Revision Worksheet (Chapters 2, 3 & 6)",
                "source_ref": "G02_RW_HYE_2026-27.pdf",
                "sections": [
                    {
                        "heading": "Sections A, B & C — Quick Recall, Definitions & Reading",
                        "questions": [
                            {"q": "1. MCQ Quick Check: a) Body-building food: (Rice / Egg / Butter / Orange)  b) Edible leaf: Spinach is a (Root / Leaf / Stem)  c) Omnivore: (Lion / Zebra / Bear)  d) Healthy habit: (Eating uncovered food / Washing hands before meals)", "so": "Af-Soomaali: Dooro afarta jawaabood ee saxda ah.", "type": "fill", "ans": "a) Egg   b) Leaf   c) Bear   d) Washing hands before meals"},
                            {"q": "2. Match: A. Tulsi (___)  B. Neem (___)  C. Pepper (___)  D. Rice (___)  [a. Skin problems, b. Energy-giving food, c. Cough & cold, d. Spice]", "so": "Af-Soomaali: Isku beeg geedka/cuntada iyo faa'iidadiisa.", "type": "short", "ans": "A-c, B-a, C-d, D-b"},
                            {"q": "3. Define: a) Animals eating both plants and animals = ______.  b) Food that fights diseases = ______.  c) Sugar cane gives ______, Sunflower gives ______.", "so": "Af-Soomaali: Qor magacyada saxda ah.", "type": "fill", "ans": "a) Omnivores   b) Protective food   c) Sugar, Oil"},
                            {"q": "4. Reading (Sara eats fruits, vegetables, rice, eggs, milk; avoids chips/sweets): a) Write one healthy food from Sara's diet.  b) Write one healthy habit.  c) Why avoid too much junk food?", "so": "Af-Soomaali: Ka jawaab saddexda su'aalood ee cuntada Saara.", "type": "lines", "lines": 2, "ans": "a) Fruits / Eggs / Milk   b) Washing hands before eating   c) It is unhealthy and can make us sick."},
                        ],
                    },
                    {
                        "heading": "Sections D & E — Reasoning, Odd One Out & Mind Maps",
                        "table": {
                            "headers": ["Carnivores", "Omnivores", "Herbivores"],
                            "rows": [["Tiger, ______, ______", "Bear, ______, ______", "Zebra, ______, ______"]],
                        },
                        "questions": [
                            {"q": "5. Why does a lion have sharp teeth while a giraffe has flat teeth?", "so": "Af-Soomaali: Qor farqiga u dhexeeya ilkaha libaaxa iyo kuwa geriga.", "type": "lines", "lines": 2, "ans": "A lion has sharp teeth to tear meat, while a giraffe has flat teeth to chew leaves and plants."},
                            {"q": "6. Circle the Odd One Out & give reason:  a) Deer, Lion, Giraffe, Zebra   b) Cardamom, Clove, Pepper, Milk   c) Apple, Mango, Watermelon, Egg", "so": "Af-Soomaali: Sheeg midka ka duwan koox kasta iyo sababta.", "type": "lines", "lines": 2, "ans": "a) Lion (carnivore; others are herbivores).  b) Milk (body-building food; others are spices).  c) Egg (body-building food; others are protective fruits)."},
                            {"q": "7. Complete the Animal Mind Map above AND list 2 foods each for Energy-Giving, Body-Building & Protective Food.", "so": "Af-Soomaali: Buuxi shaxda xoolaha kor ku yaalla iyo tusaalooyinka saddexda kooxood ee cuntada.", "type": "lines", "lines": 2, "ans": "Carnivores: Lion, Cheetah | Omnivores: Crow, Human | Herbivores: Giraffe, Deer || Energy: Rice, Butter | Body-building: Milk, Egg | Protective: Apple, Spinach"},
                            {"q": "8. Section E: a) Would you advise Riya to eat uncovered roadside snacks? Why?  b) Name two steps to protect wild animals.", "so": "Af-Soomaali: (a) Maxaad kula talin lahayd Riya oo ku saabsan cunto aan daboolnayn? (b) Laba tallaabo oo lagu ilaaliyo duurjoogta.", "type": "lines", "lines": 2, "ans": "a) No, uncovered food has dust and germs that can make her sick.  b) Protect forests/habitats and stop hunting animals."},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 7: COMPUTER SCIENCE
    # =========================================================================
    {
        "id": "t1_cs",
        "num": 7,
        "name": "Computer Science  |  الحاسوب",
        "subtitle": "Term 1 Half-Yearly — All 3 School Worksheets (Types of Computers & IPO, Typing Worksheet, ICT & Scratch 3.0 Revision)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Chapter 1 — Types of Computers & Input / Output / Storage Devices",
                "source_ref": "Chapter 1_Worksheet2.pdf",
                "sections": [
                    {
                        "heading": "MCQs, Matching & IPO Cycle (Pizza Making)",
                        "table": {
                            "headers": ["Picture A (Cooked Pizza on Plate)", "Picture B (Kneading Dough & Toppings)", "Picture C (Baking inside Hot Oven)"],
                            "rows": [["Stage: ________________", "Stage: ________________", "Stage: ________________"]],
                        },
                        "questions": [
                            {"q": "1. Hari uses me to type poems and stories on his computer. Can you guess who I am?", "so": "Af-Soomaali: Dooro qalabka lagu qoro sheekooyinka.", "type": "mcq", "options": ["a. Monitor", "b. Keyboard", "c. Printer"], "ans": "b. Keyboard"},
                            {"q": "2. Which device is used as input for recording voice?", "so": "Af-Soomaali: Dooro qalabka codka lagu duubo.", "type": "mcq", "options": ["a. Microphone", "b. Scanner", "c. Joystick"], "ans": "a. Microphone"},
                            {"q": "3. Which component is considered the 'brain' of a computer?", "so": "Af-Soomaali: Dooro maskaxda kombuyuutarka.", "type": "mcq", "options": ["a. Output device", "b. Processor (CPU)", "c. Input"], "ans": "b. Processor (CPU)"},
                            {"q": "4. Which output device displays information on a screen?", "so": "Af-Soomaali: Dooro qalabka shaashadda macluumaadka ka muujiya.", "type": "mcq", "options": ["a. Printer", "b. Speaker", "c. Monitor"], "ans": "c. Monitor"},
                            {"q": "5. Match: 1. Watch (___)  2. Input devices (___)  3. Storage devices (___)  4. Output devices (___)  5. Computer (___) — [A. Smart machine, B. Get info from computer, C. Cartoons & Movies, D. Give info to computer, E. Store information]", "so": "Af-Soomaali: Isku beeg 1–5 iyo xarafka A–E ee saxda ah.", "type": "short", "ans": "1-C, 2-D, 3-E, 4-B, 5-A"},
                            {"q": "6. Look at the Pizza IPO table above: Identify A, B, and C as Input, Process, or Output.", "so": "Af-Soomaali: Sheeg A, B, iyo C mid walba inuu yahay Input, Process, ama Output.", "type": "fill", "ans": "A = Output (Cooked pizza) | B = Input (Raw dough & toppings) | C = Process (Baking in oven)"},
                            {"q": "7. Unscramble device names:  1. KIDHARDS → ______  2. BATLET → ______  3. CROMIPHONE → ______  4. REASPEK → ______  5. BODRAKEY → ______", "so": "Af-Soomaali: Sax xarfaha isku dhex yaacsan si aad u hesho magacyada qalabka.", "type": "fill", "ans": "1. HARD DISK  2. TABLET  3. MICROPHONE  4. SPEAKER  5. KEYBOARD"},
                            {"q": "8. Answer in one word: a) Kept on top of the desk: ______  b) Placed in the lap: ______  c) Touched with the finger: ______  d) IPO stands for: ______", "so": "Af-Soomaali: Hal erey ku jawaab afartan weydiinood.", "type": "fill", "ans": "a) Desktop  b) Laptop  c) Tablet  d) Input-Process-Output"},
                            {"q": "9. Why are speakers useful during school assemblies in the UAE?", "so": "Af-Soomaali: Qor sababta sameecaduhu (speakers) muhiim ugu yihiin safka iskuulka.", "type": "lines", "lines": 2, "ans": "Speakers play sound loudly so all students can hear announcements and the national anthem clearly."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet 2: Keyboard & Typing Skills",
                "source_ref": "typing worksheet.pdf",
                "sections": [
                    {
                        "heading": "I. Identify Keyboard Sections [1 to 5] & II–IV Questions",
                        "svg": KEYBOARD_SVG,
                        "word_bank": ["Number key", "Alphabet key", "Symbol key", "Delete key", "Arrow keys"],
                        "questions": [
                            {"q": "1. Look at labels [1] to [5] on the keyboard diagram above and write the key type for each number:", "so": "Af-Soomaali: Ka eeg sawirka kiiboodhka ee sare oo qor magaca badhan kasta [1] ilaa [5].", "type": "fill", "ans": "[1] Number key  [2] Alphabet key  [3] Symbol key  [4] Delete key  [5] Arrow keys"},
                            {"q": "2. Fill in the blanks (Which key am I?):  a) Used to write letters: ______ key.  b) Moves cursor to beginning of next line: ______ key.  c) Longest key on keyboard: ______ key.  d) Deletes letter to the right of cursor: ______ key.  e) Moves cursor up, down, left, right: ______ key.", "so": "Af-Soomaali: Qor magacyada badhammada shaqooyinkan qabta.", "type": "lines", "lines": 2, "ans": "a) Alphabet  b) Enter  c) Spacebar  d) Delete  e) Arrow"},
                            {"q": "3. State True (T) or False (F):  a) Backspace deletes character to left of cursor. [ ]  b) Alphabet keys have A–Z. [ ]  c) Arrow key moves cursor to top of page. [ ]  d) Another name of Enter key is Page Down. [ ]  e) Key A is a number key. [ ]", "so": "Af-Soomaali: Ku qor T (Run) ama F (Been) shantan weedhood.", "type": "fill", "ans": "a) T   b) T   c) F   d) F   e) F"},
                            {"q": "4. Match key to function: 1. Caps Lock (___)  2. Enter (___)  3. Del (___)  4. Backspace (___)  5. PgUp (___) — [A. Move page up, B. Delete left, C. Write capital letters, D. Next line, E. Delete right]", "so": "Af-Soomaali: Isku beeg badhanka iyo shaqadiisa.", "type": "short", "ans": "1-C, 2-D, 3-E, 4-B, 5-A"},
                            {"q": "5. Application: a) Rani wants to move her cursor UP. Which key should she press?  b) Adam wants to move to the next line. Which key should he press?", "so": "Af-Soomaali: Qor badhanka ay adeegsanayaan Rani iyo Adam.", "type": "fill", "ans": "a) Up Arrow key   b) Enter key"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 3",
                "title": "Worksheet 3: Half-Yearly ICT Revision Worksheet (Devices, Typing & Scratch 3.0)",
                "source_ref": "GRADE 2ICT REVISION WORKSHEET.pdf + SCRATCH worksheet answers.pdf",
                "sections": [
                    {
                        "heading": "I–VI Revision Practice — Devices, Typing & Scratch 3.0",
                        "table": {
                            "headers": ["Q.No.", "Picture Description", "Name of Device / Icon", "Input or Output? (for 14–17)"],
                            "rows": [
                                ["14.", "Computer Mouse", "__________________", "__________________"],
                                ["15.", "Computer Screen (Monitor)", "__________________", "__________________"],
                                ["16.", "Typing Keyboard", "__________________", "__________________"],
                                ["17.", "Paper Printer", "__________________", "__________________"],
                            ],
                        },
                        "questions": [
                            {"q": "1. Quick MCQs: a) Key used to erase letters: (Spacebar / Backspace / Shift)  b) Small portable computer: (Desktop / Laptop / Supercomputer)  c) Scratch is used to create: (Food / Clothes / Stories and games)  d) Output device: (Scanner / Mouse / Speaker)", "so": "Af-Soomaali: Dooro afarta jawaabood ee saxda ah.", "type": "fill", "ans": "a) Backspace key   b) Laptop   c) Stories and games   d) Speaker"},
                            {"q": "2. Fill in the blanks: a) The ______ flag starts a Scratch program.  b) The ______ key writes capital letters.  c) ______ are used to give instructions to the sprite in Scratch.  d) A ______ scans pictures into the computer.", "so": "Af-Soomaali: Buuxi meelaha bannaan ee Scratch iyo qalabka.", "type": "fill", "ans": "a) Green   b) Caps Lock (or Shift)   c) Blocks (Scripts)   d) Scanner"},
                            {"q": "3. True or False: a) Shift key helps write capital letters. [ ]  b) A monitor is an input device. [ ]  c) We use blocks to build a program in Scratch. [ ]  d) Enter key moves cursor to next line. [ ]  e) Desktop can be easily carried everywhere. [ ]", "so": "Af-Soomaali: Qor True ama False.", "type": "fill", "ans": "a) True  b) False  c) True  d) True  e) False"},
                            {"q": "4. Identify devices 14–17 in the table above (Input vs Output) AND name: 18) Red Stop button in Scratch = ______  19) Arrow keys = ______  20) Tablet = ______  21) Number pad = ______", "so": "Af-Soomaali: Buuxi shaxda kore (14–17) kuna dar magacyada 18–21.", "type": "lines", "lines": 2, "ans": "14. Mouse (Input)  15. Monitor (Output)  16. Keyboard (Input)  17. Printer (Output) | 18. Stop button  19. Arrow keys  20. Tablet  21. Number pad"},
                            {"q": "5. Scratch Questions: a) What is the default sprite in Scratch?  b) We change how a sprite looks by giving it a different ______.  c) ______ shows all color-coded blocks available for programming.", "so": "Af-Soomaali: Ka jawaab saddexda su'aalood ee barnaamijka Scratch.", "type": "lines", "lines": 2, "ans": "a) Cat (Scratch Cat)   b) Costume   c) Blocks Palette"},
                        ],
                    }
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 8: FRENCH (2ND LANGUAGE)
    # =========================================================================
    {
        "id": "t1_french",
        "num": 8,
        "name": "French (2nd Language)  |  اللغة الفرنسية",
        "subtitle": "Term 1 Half-Yearly — All 4 School Worksheets & Revision Booklet (L'Alphabet A–Z, La France & Ponctuation, Salutations & Nombres 11–20, Animaux, Genre & Pluriel, Compréhension)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Fiche 1: L'Alphabet Français (A–Z Condensed Practice)",
                "source_ref": "L'Alphabet Français.pdf (condensed cleanly from 28 slides)",
                "sections": [
                    {
                        "heading": "Révision Complète de l'Alphabet Français (26 Lettres : A–Z)",
                        "table": {
                            "headers": ["Lettres Majuscules & Minuscules", "Voyelles (6) & Consonnes (20)", "Exemples en Français"],
                            "rows": [
                                ["A a  B b  C c  D d  E e  F f  G g  H h  I i  J j  K k  L l  M m", "Voyelles (Vowels): A, E, I, O, U, Y", "A = Avion / Ami | B = Ballon / Bonjour"],
                                ["N n  O o  P p  Q q  R r  S s  T t  U u  V v  W w  X x  Y y  Z z", "Total = 26 lettres en français", "D = Dubai | S = Sharjah | Z = Zèbre"],
                            ],
                        },
                        "questions": [
                            {"q": "1. Complétez l'alphabet avec les lettres manquantes :  A – B – ___ – D – ___ – F – G – H – ___ – J", "so": "Af-Soomaali: Buuxi xarfaha ka maqan alifbeetada Faransiiska.", "type": "fill", "ans": "C – E – I"},
                            {"q": "2. Répondez aux questions : a) Quelle est la première lettre de l'alphabet ? ____  b) Quelle est la dernière lettre ? ____  c) Écrivez une lettre majuscule et sa minuscule : ____", "so": "Af-Soomaali: Qor xarafka ugu horreeya, kan u dambeeya, iyo hal xaraf oo weyn iyo mid yar.", "type": "fill", "ans": "a) A   b) Z   c) Par exemple : B / b"},
                            {"q": "3. Formez des mots simples & épelez : a) M A M A N → ________  b) Épellez « DUBAI » en français : __ - __ - __ - __ - __", "so": "Af-Soomaali: Isku xidh xarfaha si aad u hesho ereyga (MAMAN) oo u higgaadi DUBAI.", "type": "fill", "ans": "a) MAMAN   b) D – U – B – A – I"},
                            {"q": "4. Écrivez un mot français pour chaque lettre : A : ________  B : ________  C : ________  P : ________  Z : ________", "so": "Af-Soomaali: Qor hal erey oo Faransiis ah oo ku bilaabma xaraf kasta.", "type": "lines", "lines": 2, "ans": "A: Ami / Avion | B: Bonjour / Ballon | C: Chat | P: Papa / Pomme | Z: Zèbre / Zoo"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 2",
                "title": "Fiche 2: La France & Les Signes de Ponctuation",
                "source_ref": "Fiche de travail.pdf",
                "sections": [
                    {
                        "heading": "Q1 & Q2 — La France et La Ponctuation",
                        "word_bank": ["Le Français", "l'euro", "l'hexagone", "Paris", "deux points", "le point d'exclamation", "virgule", "point"],
                        "questions": [
                            {"q": "1. Complétez les phrases : a) La Capitale de la France est ________.  b) La langue officielle de la France est ________.  c) La monnaie de la France est ________.  d) La France est connue sous le nom de ________.", "so": "Af-Soomaali: Buuxi caasimadda Faransiiska (Paris), luqadda, lacagta (Euro), iyo naanaysta (l'hexagone).", "type": "lines", "lines": 2, "ans": "a) Paris   b) Le Français   c) l'euro   d) l'hexagone"},
                            {"q": "2. Écrivez les noms des signes de ponctuation :  ( , ) = ________   ( . ) = ________   ( ! ) = ________   ( : ) = ________", "so": "Af-Soomaali: Qor magacyada calaamadaha qoraalka ee Faransiiska.", "type": "fill", "ans": "(,) virgule  |  (.) point  |  (!) le point d'exclamation  |  (:) deux points"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 3",
                "title": "Fiche 3: Révision Générale (Nombres 11–20, Salutations, Formes, Animaux, Genre)",
                "source_ref": "une fiche de travail ( révision générale ).pdf",
                "sections": [
                    {
                        "heading": "Nombres 11–20, Salutations & Vocabulaire",
                        "questions": [
                            {"q": "1. Écrivez les nombres avant et après : a) ____ – dix-neuf (19) – ____   b) ____ – seize (16) – ____   c) ____ – douze (12) – ____", "so": "Af-Soomaali: Qor tirada ka horreysa iyo ta ka dambaysa Faransiis ahaan.", "type": "fill", "ans": "a) dix-huit, vingt   b) quinze, dix-sept   c) onze, treize"},
                            {"q": "2. Écrivez les nombres en lettres :  11 = ________   15 = ________   17 = ________   18 = ________   20 = ________", "so": "Af-Soomaali: Ku qor tirooyinkan ereyo Faransiis ah.", "type": "fill", "ans": "11: onze | 15: quinze | 17: dix-sept | 18: dix-huit | 20: vingt"},
                            {"q": "3. Cerclez la bonne réponse : a) Meaning of 'have a nice day': (Bonjour / Bonne soirée / Bonne journée)  b) Meaning of 'good bye': (Au revoir / Salut / À demain)", "so": "Af-Soomaali: Dooro macnaha Faransiiska ee 'have a nice day' iyo 'good bye'.", "type": "fill", "ans": "a) Bonne journée   b) Au revoir"},
                            {"q": "4. Complétez les mots (animaux) : a) Un s__ng__  b) Une v__c__e  c) Un t__gr__  d) Un __ion  e) Un ch__v__l", "so": "Af-Soomaali: Buuxi xarfaha ka maqan magacyada xayawaanka (daanyeer, sac, shabeel, libaax, faras).", "type": "fill", "ans": "a) singe   b) vache   c) tigre   d) lion   e) cheval"},
                            {"q": "5. Classez en Masculin ou Féminin : (Une fille / un garçon / ce cahier / cette trousse / ma gomme / mon stylo / une table / un crayon)", "so": "Af-Soomaali: U kala saar ereyadan Lab (Masculin: un/mon/ce) iyo Dheddig (Féminin: une/ma/cette).", "type": "lines", "lines": 2, "ans": "Masculin: un garçon, ce cahier, mon stylo, un crayon | Féminin: une fille, cette trousse, ma gomme, une table"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 4",
                "title": "Fiche 4: Livret de Révision (Genre, Singulier/Pluriel & Compréhension « Mahra au zoo »)",
                "source_ref": "French Booklet Grade 2. 2026 (1).pdf",
                "sections": [
                    {
                        "heading": "Exercices 1–2 : Masculin/Féminin & Singulier/Pluriel",
                        "questions": [
                            {"q": "1. Cerclez Masculin ou Féminin : a) Une fille (M/F)  b) Ma trousse (M/F)  c) Cette classe (M/F)  d) Mon stylo (M/F)  e) Le livre (M/F)  f) Un garçon (M/F)  g) La gomme (M/F)", "so": "Af-Soomaali: Qor (Masculin) ama (Féminin) toddobadan erey.", "type": "fill", "ans": "a) Féminin  b) Féminin  c) Féminin  d) Masculin  e) Masculin  f) Masculin  g) Féminin"},
                            {"q": "2. Soulignez Singulier ou Pluriel : a) Des Tables (S/P)  b) Un Stylo (S/P)  c) Des Filles (S/P)  d) Une Trousse (S/P)  e) Un Crayon (S/P)", "so": "Af-Soomaali: Qor (Singulier - keli) ama (Pluriel - wadar) shantan erey.", "type": "fill", "ans": "a) Pluriel  b) Singulier  c) Pluriel  d) Singulier  e) Singulier"},
                        ],
                    },
                    {
                        "heading": "Compréhension Écrite : Lisez le texte puis répondez par « Vrai » ou « Faux »",
                        "passage": "Bonjour mes amis, comment allez-vous ? Je m’appelle Mahra. J’adore les animaux. Je vais souvent au zoo. Il y a des animaux de la ferme : le chat, le chien et le lapin. Et il y a aussi des animaux sauvages : la girafe, le crocodile et le singe…",
                        "questions": [
                            {"q": "3. a) Mahra dit « Bonjour » à ses amis.", "so": "Af-Soomaali: Run (Vrai) ama Been (Faux) — Mahra waxay saaxiibbadeed ku tidhi 'Bonjour'.", "type": "mcq", "options": ["Vrai", "Faux"], "ans": "Vrai"},
                            {"q": "4. b) Mahra voit dix animaux au zoo.", "so": "Af-Soomaali: Run (Vrai) ama Been (Faux) — Mahra ma waxay aragtay toban xayawaan?", "type": "mcq", "options": ["Vrai", "Faux"], "ans": "Faux"},
                            {"q": "5. c) Les animaux de la ferme = les animaux domestiques.", "so": "Af-Soomaali: Run (Vrai) ama Been (Faux) — Xayawaanka beerta iyo xayawaanka guryuhu waa isku mid.", "type": "mcq", "options": ["Vrai", "Faux"], "ans": "Vrai"},
                            {"q": "6. d) Mahra voit un tigre au zoo.", "so": "Af-Soomaali: Run (Vrai) ama Been (Faux) — Mahra ma waxay aragtay shabeel (tigre)?", "type": "mcq", "options": ["Vrai", "Faux"], "ans": "Faux"},
                            {"q": "7. e) Le chat, le chien et le lapin sont les animaux de la ferme.", "so": "Af-Soomaali: Run (Vrai) ama Been (Faux) — Bisadda, eyga iyo bakayluhu waa xayawaanka beerta.", "type": "mcq", "options": ["Vrai", "Faux"], "ans": "Vrai"},
                        ],
                    },
                ],
            },
        ],
    },
]
