# -*- coding: utf-8 -*-
"""
Term 2 (January 2027 Monthly Test) — Official Syllabus & Date Sheet Entrypoint
Replaces old Term 2 data with exact syllabus topics from:
  JANUARY MONTH SYLLABUS- GRADE2 (3).pdf
  PRIMARY MONTHLY TEST DATE SHEET (JANUARY 2027): 14/01/27 → 25/01/27
"""

from data_term2_part1 import TERM2_SUBJECTS_PART1
from data_term2_part2 import TERM2_SUBJECTS_PART2

TERM2_DATE_SHEET = [
    {"date": "14/01/27", "day": "Thursday", "subject": "Arabic (A) — اللغة العربية", "id": "arabic", "short": "14 Jan", "icon": "🦉", "image": "images/img_arabic.svg", "topic": "الدجاج لا يرى في الظلام • مطابقة الخبر للمبتدأ"},
    {"date": "15/01/27", "day": "Friday", "subject": "UAE SST (A) — الدراسات الاجتماعية", "id": "sst", "short": "15 Jan", "icon": "🌴", "image": "images/img_sst.svg", "topic": "هويتي الوطنية • السلع والخدمات"},
    {"date": "18/01/27", "day": "Monday", "subject": "Mathematics", "id": "math", "short": "18 Jan", "icon": "🐸", "image": "images/img_math.jpg", "topic": "Ch. 5 Multiplication • Ch. 12 Data Handling"},
    {"date": "19/01/27", "day": "Tuesday", "subject": "French (Second Language)", "id": "french", "short": "19 Jan", "icon": "🎨", "image": "images/img_french.svg", "topic": "avoir • sentiments • couleurs"},
    {"date": "20/01/27", "day": "Wednesday", "subject": "Computer Science", "id": "cs", "short": "20 Jan", "icon": "🐧", "image": "images/img_cs.svg", "topic": "Chapter 3: Tux Paint"},
    {"date": "21/01/27", "day": "Thursday", "subject": "Islamic Education (A) — التربية الإسلامية", "id": "islamic", "short": "21 Jan", "icon": "🌙", "image": "images/img_islamic.svg", "topic": "سورة القدر • السيدة فاطمة (رضي الله عنها)"},
    {"date": "22/01/27", "day": "Friday", "subject": "English", "id": "english", "short": "22 Jan", "icon": "🍌", "image": "images/img_english.svg", "topic": "Unseen • Time Prep • Conjunctions • Process • Bumoni"},
    {"date": "25/01/27", "day": "Monday", "subject": "Science", "id": "science", "short": "25 Jan", "icon": "💎", "image": "images/img_science.svg", "topic": "Ch. 9 Air • Ch. 13 Rocks of the Earth"},
]

TERM2_NOTE_CLIPS = [
    {"key": "jan27_ar_story", "voice": "ar-AE-FatimaNeural", "text": "الدجاج لا يرى في الظلام. بيبا الصغيرة تعيش في مزرعة الإشراق، وساعدتها السيدة بومة. معنى الإحباط: اليأس. ضد النور: الظلام."},
    {"key": "jan27_ar_mubtada", "voice": "ar-AE-FatimaNeural", "text": "الولد نشيط. البنت نشيطة. الطالبان مجتهدان. المعلمون مخلصون. الشمس ساطعة. القمر منير."},
    {"key": "jan27_math_basics", "voice": "en-US-JennyNeural", "text": "Multiplication is repeated addition. Factors times factors equals product. On a number line, make equal jumps starting at zero. In Data Handling, we sort by one attribute or more than one attribute."},
    {"key": "jan27_fr_avoir", "voice": "fr-FR-DeniseNeural", "text": "J'ai. Tu as. Il a. Elle a. Nous avons. Vous avez. Ils ont. Elles ont."},
    {"key": "jan27_fr_sentiments", "voice": "fr-FR-DeniseNeural", "text": "J'ai faim. J'ai soif. J'ai chaud. J'ai froid. J'ai sommeil. J'ai mal. Je suis content. Je suis triste. Je suis calme. Je suis fatigué. Je suis malade. Je suis jaloux."},
    {"key": "jan27_cs_parts", "voice": "en-US-JennyNeural", "text": "Tux Paint is a free drawing software with Tux the Penguin. The five parts are Toolbar, Drawing Canvas, Selector, Colors Palette, and Help Area."},
    {"key": "jan27_cs_tools", "voice": "en-US-JennyNeural", "text": "Paint, Stamp, Lines, Shapes with rotation, Text, Fill, Eraser, and Magic effects like Real Rainbow, Grass, and Bricks."},
    {"key": "jan27_isl_qadr", "voice": "ar-AE-FatimaNeural", "text": "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ. إِنَّا أَنزَلْنَاهُ فِي لَيْلَةِ الْقَدْرِ. وَمَا أَدْرَاكَ مَا لَيْلَةُ الْقَدْرِ. لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ. تَنَزَّلُ الْمَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِم مِّن كُلِّ أَمْرٍ. سَلَامٌ هِيَ حَتَّىٰ مَطْلَعِ الْفَجْرِ."},
    {"key": "jan27_isl_fatima", "voice": "ar-AE-FatimaNeural", "text": "السيدة فاطمة أصغر بنات النبي صلى الله عليه وسلم، أمها السيدة خديجة، وزوجها علي بن أبي طالب، وعلمها النبي سبحان الله ثلاثا وثلاثين، والحمد لله ثلاثا وثلاثين، والله أكبر أربعا وثلاثين."},
    {"key": "jan27_en_grammar", "voice": "en-US-JennyNeural", "text": "Prepositions of time: at for clock time and night, on for days and dates, in for months and morning. Conjunctions: and, but, or, because, so."},
    {"key": "jan27_en_bumoni", "voice": "en-US-JennyNeural", "text": "First, Next, Then, After that, Finally. Bumoni's family used banana stems for a boat and bowls, leaves as plates, blossoms for curry, and planted citronella grass."},
    {"key": "jan27_sci_air", "voice": "en-US-JennyNeural", "text": "Wind is moving air. A gentle wind is a breeze. Air has weight, fills space, and is needed for breathing and burning. Fish breathe using gills."},
    {"key": "jan27_sci_rocks", "voice": "en-US-JennyNeural", "text": "Marble, red sandstone, granite, slate, coal, and chalk. Useful minerals are diamond, talc, graphite, silica, China clay, and iron."},
]

TERM2_SUBJECTS = TERM2_SUBJECTS_PART1 + TERM2_SUBJECTS_PART2
