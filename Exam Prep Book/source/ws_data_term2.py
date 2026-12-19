# -*- coding: utf-8 -*-
"""
Term 2 Worksheets Data — All 8 Subjects (Arabs Track A + French 2nd Lang)
Includes Term 2 Date Sheet (January 2027) metadata and all school worksheets/IBAs.
"""

TERM2_DATE_SHEET = [
    ("14/01/27 (Thursday)", "Arabic A", "العربية"),
    ("15/01/27 (Friday)", "UAE Social Studies A", "الدراسات الاجتماعية"),
    ("18/01/27 (Monday)", "Mathematics", "الرياضيات"),
    ("19/01/27 (Tuesday)", "French (2nd Language)", "الفرنسية"),
    ("20/01/27 (Wednesday)", "Computer Science", "الحاسوب"),
    ("21/01/27 (Thursday)", "Islamic Education A", "التربية الإسلامية"),
    ("22/01/27 (Friday)", "English", "الإنجليزية"),
    ("25/01/27 (Monday)", "Science", "العلوم"),
]

AIR_WEIGHT_SVG = """
<svg viewBox="0 0 430 130" width="400" xmlns="http://www.w3.org/2000/svg" style="border:1pt solid #444;background:#fff;margin:4pt 0;">
  <!-- Balanced beam (left side) -->
  <text x="105" y="16" text-anchor="middle" font-size="9.5" font-weight="bold">Before Popping (Balanced)</text>
  <polygon points="105,82 88,112 122,112" fill="#e5e5e5" stroke="#111" stroke-width="1"/>
  <line x1="35" y1="82" x2="175" y2="82" stroke="#111" stroke-width="2"/>
  <ellipse cx="52" cy="52" rx="16" ry="22" fill="#f0f0f0" stroke="#111" stroke-width="1.2"/>
  <text x="52" y="55" text-anchor="middle" font-size="8">Air</text>
  <line x1="52" y1="74" x2="52" y2="82" stroke="#111"/>
  <ellipse cx="158" cy="52" rx="16" ry="22" fill="#f0f0f0" stroke="#111" stroke-width="1.2"/>
  <text x="158" y="55" text-anchor="middle" font-size="8">Air</text>
  <line x1="158" y1="74" x2="158" y2="82" stroke="#111"/>
  <!-- Divider -->
  <line x1="215" y1="10" x2="215" y2="120" stroke="#999" stroke-dasharray="3,3"/>
  <!-- Tilted beam (right side) -->
  <text x="322" y="16" text-anchor="middle" font-size="9.5" font-weight="bold">After Popping 1 Balloon</text>
  <polygon points="322,82 305,112 339,112" fill="#e5e5e5" stroke="#111" stroke-width="1"/>
  <line x1="252" y1="97" x2="392" y2="67" stroke="#111" stroke-width="2"/>
  <ellipse cx="268" cy="65" rx="16" ry="22" fill="#d9d9d9" stroke="#111" stroke-width="1.2"/>
  <text x="268" y="68" text-anchor="middle" font-size="8">Heavy</text>
  <line x1="268" y1="87" x2="268" y2="94" stroke="#111"/>
  <path d="M372,56 L382,48 M378,60 L388,58 M370,48 L368,38" stroke="#111" stroke-width="1.2"/>
  <text x="378" y="42" text-anchor="middle" font-size="8" font-style="italic">Popped!</text>
</svg>
"""

TUX_PAINT_SVG = """
<svg viewBox="0 0 440 165" width="415" xmlns="http://www.w3.org/2000/svg" style="border:1pt solid #444;background:#fff;margin:4pt 0;">
  <!-- Tux Paint Window Mockup in B&W -->
  <rect x="8" y="8" width="424" height="148" fill="#fff" stroke="#111" stroke-width="1.4"/>
  <!-- Top window bar -->
  <rect x="8" y="8" width="424" height="16" fill="#e5e5e5" stroke="#111" stroke-width="1"/>
  <text x="220" y="19" text-anchor="middle" font-size="9" font-weight="bold">Tux Paint Window</text>
  <!-- Left: Tools / Toolbar [1] -->
  <rect x="12" y="28" width="76" height="92" fill="#f5f5f5" stroke="#111" stroke-width="1"/>
  <text x="50" y="42" text-anchor="middle" font-size="8.5" font-weight="bold">Tools</text>
  <text x="50" y="57" text-anchor="middle" font-size="7.5">Paint | Stamp</text>
  <text x="50" y="69" text-anchor="middle" font-size="7.5">Lines | Shapes</text>
  <text x="50" y="81" text-anchor="middle" font-size="7.5">Text | Magic</text>
  <text x="50" y="93" text-anchor="middle" font-size="7.5">Eraser | Quit</text>
  <rect x="34" y="100" width="32" height="14" fill="#fff" stroke="#111"/><text x="50" y="110" text-anchor="middle" font-size="8.5" font-weight="bold">[ 1 ]</text>
  <!-- Center: Drawing Canvas [2] -->
  <rect x="94" y="28" width="250" height="92" fill="#fff" stroke="#111" stroke-width="1.2"/>
  <text x="219" y="68" text-anchor="middle" font-size="10" fill="#444">( Blank Drawing Area )</text>
  <rect x="200" y="76" width="38" height="16" fill="#f5f5f5" stroke="#111"/><text x="219" y="87" text-anchor="middle" font-size="9" font-weight="bold">[ 2 ]</text>
  <!-- Right: Selector / Brushes [3] -->
  <rect x="350" y="28" width="78" height="92" fill="#f5f5f5" stroke="#111" stroke-width="1"/>
  <text x="389" y="42" text-anchor="middle" font-size="8.5" font-weight="bold">Brushes</text>
  <circle cx="372" cy="58" r="3" fill="#111"/><circle cx="389" cy="58" r="5" fill="#111"/><circle cx="408" cy="58" r="7" fill="#111"/>
  <rect x="372" y="100" width="34" height="14" fill="#fff" stroke="#111"/><text x="389" y="110" text-anchor="middle" font-size="8.5" font-weight="bold">[ 3 ]</text>
  <!-- Bottom: Colors Palette [4] & Help Area [5] -->
  <rect x="12" y="124" width="416" height="16" fill="#f0f0f0" stroke="#111" stroke-width="1"/>
  <text x="150" y="135" text-anchor="middle" font-size="8" font-weight="bold">Colors:  ●  ○  ◐  ◑  ■  □   —   [ 4 ]</text>
  <rect x="12" y="142" width="416" height="12" fill="#fff" stroke="#111" stroke-width="0.8"/>
  <text x="220" y="151" text-anchor="middle" font-size="7.5">Pick a color and brush shape to draw with!   [ 5 ]</text>
</svg>
"""

TERM2_SUBJECTS = [
    # =========================================================================
    # SUBJECT 1: ARABIC A (TERM 2)
    # =========================================================================
    {
        "id": "t2_arabic",
        "num": 1,
        "name": "اللغة العربية — المسار (أ)  |  Arabic A",
        "subtitle": "Term 2 (Jan 2027) — All 3 School Worksheets (التاء المفتوحة والمربوطة والهاء، قصة الدجاج لا يرى في الظلام، أسلوب الاستفهام)",
        "rtl": True,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "ورقة عمل 1: التاء المفتوحة والتاء المربوطة والهاء",
                "source_ref": "ورقة عمل التاء المفتوحة والتاء المربوطة والهاء.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: اِقْرَأِ الفِقْرَةَ ثُمَّ صَنِّفِ الكَلِمَاتِ فِي الجَدْوَلِ",
                        "passage": "لَعِبَتِ الطِّفْلَةُ فِي حَدِيقَةِ البَيْتِ، ثُمَّ ذَهَبَتْ إِلَى البَقَّالَةِ لِتَشْتَرِيَ التُّوتَ لَهَا وَلِصَدِيقَتِهَا فَاطِمَةَ.",
                        "table": {
                            "headers": ["تَاء مَفْتُوحَة (ت)", "تَاء مَرْبُوطَة (ة / ـة)", "هَاء (ه / ـه)"],
                            "rows": [["", "", ""], ["", "", ""]],
                        },
                        "questions": [
                            {"q": "1. صَنِّفْ كَلِمَاتِ الفِقْرَةِ إِلَى (تَاء مَفْتُوحَة / تَاء مَرْبُوطَة / هَاء):", "so": "Af-Soomaali: U kala saar ereyada ku dhammaada Taa furan (ت), Taa xidhan (ة), iyo Haa (ه).", "type": "lines", "lines": 2, "ans": "تاء مفتوحة: لَعِبَتْ، البَيْتِ، ذَهَبَتْ، التُّوتَ | تاء مربوطة: الطِّفْلَةُ، حَدِيقَةِ، البَقَّالَةِ، فَاطِمَةَ | هاء: وَلِصَدِيقَتِهَا / لَهَا (أو هُوَ / وَجْه)"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث والرابع: أَمْثِلَةٌ وَصَحْ أَمْ خَطَأْ",
                        "questions": [
                            {"q": "1. اكْتُبْ كَلِمَاتٍ مِنْ عِنْدِكَ تَنْتَهِي بـ:  تَاء مَفْتُوحَة (..........)  |  تَاء مَرْبُوطَة (..........)  |  هَاء مَرْبُوطَة (..........)", "so": "Af-Soomaali: Qor min hal erey oo ku dhammaada ت، ة، iyo ه.", "type": "fill", "ans": "بَيْت (ت)  |  مَدْرَسَة (ة)  |  وَلَدُهُ / وَجْه (ه)"},
                            {"q": "2. ضَعْ (✔) أَوْ (✖): كَلِمَةُ (وَرَقَةٌ) تَنْتَهِي بِتَاءٍ مَفْتُوحَةٍ.", "so": "Af-Soomaali: Sax ama Qalad — Ereyga (ورقة) ma Taa furan buu ku dhammaadaa?", "type": "tf", "ans": "✖ (تَاء مَرْبُوطَة)"},
                            {"q": "3. ضَعْ (✔) أَوْ (✖): كَلِمَةُ (مُنَبِّهْ) تَنْتَهِي بِتَاءٍ مَرْبُوطَةٍ.", "so": "Af-Soomaali: Sax ama Qalad — Ereyga (منبه) ma Taa xidhan buu ku dhammaadaa (mise Haa)?", "type": "tf", "ans": "✖ (هَاء)"},
                            {"q": "4. ضَعْ (✔) أَوْ (✖): التَّاءُ المَفْتُوحَةُ تَقْبَلُ السُّكُونَ وَالحَرَكَةَ (تُنْطَقُ تَاءً فِي الوَقْفِ وَالوَصْلِ).", "so": "Af-Soomaali: Sax ama Qalad — Taa furan mar walba sida 'T' baa loogu dhawaaqaa.", "type": "tf", "ans": "✔"},
                            {"q": "5. اكْتُبْ ثَلَاثَ جُمَلٍ تَحْتَوِي عَلَى كَلِمَاتٍ بِتَاءٍ مَفْتُوحَةٍ أَوْ مَرْبُوطَةٍ أَوْ هَاءٍ:", "so": "Af-Soomaali: Qor jumlad ama laba jumladood oo ay ku jiraan ereyo leh ت، ة، ه.", "type": "lines", "lines": 2, "ans": "ذَهَبَتِ التِّلْمِيذَةُ إِلَى المَدْرَسَةِ وَأَخَذَتْ كِتَابَهُ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "ورقة عمل 2: قصة الدجاج لا يرى في الظلام",
                "source_ref": "ورقة عمل الدجاج لا يرى في الظلام.pdf",
                "sections": [
                    {
                        "heading": "أَوَّلًا: اِقْرَأِ الفِقْرَةَ ثُمَّ اسْتَخْرِجْ وَأَجِبْ",
                        "passage": "بَدَأَتِ القِصَّةُ عِنْدَمَا قَالَ السَّيِّدُ حَازِمٌ لِطُلَّابِهِ: «لَيْسَ هُنَاكَ شَكٌّ أَنَّ الدَّجَاجَ لَا يُمْكِنُ أَنْ يَرَى فِي الظَّلَامِ» أَحَسَّتْ بِيْبَا الصَّغِيرَةُ بِالإِحْبَاطِ كَثِيرًا لِأَنَّهَا طَالَمَا كَانَتْ تَتَمَنَّى أَنْ تَرَى فِي الظَّلَامِ أَكْثَرَ مِنْ أَيِّ شَيْءٍ آخَرَ. وَمُجَرَّدَ أَنِ انْتَهَى اليَوْمُ الدِّرَاسِيُّ، ذَهَبَتْ إِلَى مَنْزِلِ السَّيِّدَةِ بُومَةَ أَعْلَى الشَّجَرَةِ.",
                        "questions": [
                            {"q": "1. اسْتَخْرِجْ مِنَ الفِقْرَةِ:  أ) ضِدَّ كَلِمَةِ «النُّورِ»: ______   ب) مَعْنَى كَلِمَةِ «اليَأْسِ»: ______   ج) كَلِمَةً بِلَامٍ شَمْسِيَّةٍ: ______   د) كَلِمَةً بِتَاءٍ مَرْبُوطَةٍ: ______", "so": "Af-Soomaali: Ka soo saar qoraalka liddiga 'النور', macnaha 'اليأس', erey Laam Shamsiyah leh, iyo erey Taa Marbuudah leh.", "type": "lines", "lines": 2, "ans": "أ) الظَّلَامِ   ب) الإِحْبَاطِ   ج) الدَّجَاجُ / الظَّلَامِ / الشَّجَرَةِ   د) القِصَّةُ / الصَّغِيرَةُ / بُومَةَ"},
                            {"q": "2. لِمَاذَا شَعَرَتْ بِيْبَا بِالإِحْبَاطِ؟", "so": "Af-Soomaali: Qor sababta Biiba u niyad-jabtay.", "type": "lines", "lines": 2, "ans": "لِأَنَّ الدَّجَاجَ لَا يَسْتَطِيعُ الرُّؤْيَةَ فِي الظَّلَامِ، وَكَانَتْ تَتَمَنَّى أَنْ تَرَى فِي الظَّلَامِ."},
                            {"q": "3. كَيْفَ تَمَكَّنَتْ بِيْبَا الصَّغِيرَةُ مِنَ الرُّؤْيَةِ فِي الظَّلَامِ؟", "so": "Af-Soomaali: Qor sida ay Biiba ugu guulaysatay inay mugdiga wax ku aragto.", "type": "lines", "lines": 2, "ans": "بِالقِرَاءَةِ وَالبَحْثِ وَزِرَاعَةِ الجَزَرِ وَتَنَاوُلِهِ (أَوْ بِمُسَاعَدَةِ السَّيِّدَةِ بُومَةَ)."},
                        ],
                    },
                    {
                        "heading": "ثَانِيًا: ضَعْ (✔) أَوْ (✖) وَحَوِّطِ الإِجَابَةَ الصَّحِيحَةَ",
                        "questions": [
                            {"q": "4. ضَعْ (✔) أَوْ (✖): سَاعَدَتِ السَّيِّدَةُ بُومَةُ الدَّجَاجَةَ بِيْبَا الصَّغِيرَةَ.", "so": "Af-Soomaali: Sax ama Qalad — Marwo Guumays ma caawisay digaagadda Biiba?", "type": "tf", "ans": "✔"},
                            {"q": "5. ضَعْ (✔) أَوْ (✖): ذَهَبَتْ بِيْبَا إِلَى مَكْتَبَةِ السَّيِّدَةِ ظَرِيفَةَ لِشِرَاءِ الطَّعَامِ.", "so": "Af-Soomaali: Sax ama Qalad — Biiba ma maktabadda cunto iibsi bay u aadday (mise wax akhris)?", "type": "tf", "ans": "✖"},
                            {"q": "6. ضَعْ (✔) أَوْ (✖): تَهْتَمُّ دَوْلَةُ الإِمَارَاتِ بِإِضَاءَةِ الطُّرُقِ فِي اللَّيْلِ مِمَّا يَجْعَلُ المُدُنَ أَكْثَرَ أَمَانًا وَرَاحَةً.", "so": "Af-Soomaali: Sax ama Qalad — Imaaraadku waddooyinka habeenkii way shidaan si nabad iyo raaxo loo helo.", "type": "tf", "ans": "✔"},
                            {"q": "7. الثَّمَرَةُ الَّتِي اسْتَخْدَمَتْهَا بِيْبَا فِي إِعْدَادِ الوَلِيمَةِ هِيَ:", "so": "Af-Soomaali: Dooro khudaarta ay Biiba cuntada ka samaysay.", "type": "mcq", "options": ["أ- الجَزَرُ", "ب- التُّفَّاحُ", "ت- الخِيَارُ"], "ans": "أ- الجَزَرُ"},
                            {"q": "8. كَانَ يَعِيشُ الدَّجَاجُ فِي:", "so": "Af-Soomaali: Dooro halka digaaggu ku noolaa.", "type": "mcq", "options": ["أ- مَزْرَعَةِ الإِشْرَاقِ", "ب- الحَدِيقَةِ", "ت- الغَابَةِ"], "ans": "أ- مَزْرَعَةِ الإِشْرَاقِ"},
                            {"q": "9. مَا هُوَ المَغْزَى مِنَ القِصَّةِ؟", "so": "Af-Soomaali: Dooro dulucda / ujeedada sheekadan.", "type": "mcq", "options": ["أ- التَّعَرُّفُ عَلَى فَوَائِدِ الجَزَرِ", "ب- الحِرْصُ عَلَى العَمَلِ وَالبَحْثِ", "ت- التَّعَرُّفُ عَلَى أَهَمِّيَّةِ القِرَاءَةِ"], "ans": "ب- الحِرْصُ عَلَى العَمَلِ وَالبَحْثِ (وَالقِرَاءَةِ)"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 3",
                "title": "ورقة عمل 3: أسلوب الاستفهام وأدوات الاستفهام",
                "source_ref": "WORK SHEET أسلوب الاستفهام.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: ضَعْ أَدَاةَ الِاسْتِفْهَامِ المُنَاسِبَةَ لِكُلِّ سُؤَالٍ مُسْتَعِينًا بِالإِجَابَةِ",
                        "questions": [
                            {"q": "1. ............ يَذْهَبُ الطَّالِبُ؟  — الإِجَابَةُ: يَذْهَبُ الطَّالِبُ إِلَى المَدْرَسَةِ.", "so": "Af-Soomaali: Qor ereyga weydiintan ku habboon (Xaggee / Meesha).", "type": "fill", "ans": "أَيْنَ"},
                            {"q": "2. ............ قَرَأَ أَحْمَدُ؟  — الإِجَابَةُ: قَرَأَ أَحْمَدُ لَافِتَاتِ الطَّرِيقِ.", "so": "Af-Soomaali: Qor ereyga weydiinta shayga (Maxaa / Maxay).", "type": "fill", "ans": "مَاذَا"},
                            {"q": "3. ............ ذَهَبَ أَحْمَدُ إِلَى القَرْيَةِ؟  — الإِجَابَةُ: ذَهَبَ أَحْمَدُ إِلَى القَرْيَةِ بِالحَافِلَةِ.", "so": "Af-Soomaali: Qor ereyga weydiinta qaabka / sidee.", "type": "fill", "ans": "كَيْفَ"},
                            {"q": "4. ............ تَلْعَبُ سَلْمَى؟  — الإِجَابَةُ: تَلْعَبُ سَلْمَى فِي الحَدِيقَةِ.", "so": "Af-Soomaali: Qor ereyga weydiinta meesha (Xaggee).", "type": "fill", "ans": "أَيْنَ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث والرابع: حَوِّطْ وَمَنْ أَكُونُ وَصِغْ سُؤَالًا",
                        "questions": [
                            {"q": "1. ............ تَعِيشُ فِي الإِمَارَاتِ؟ (الإِجَابَةُ: نَعَمْ)", "so": "Af-Soomaali: Dooro ereyga jawaabtiisu tahay Haa/Maya (هَلْ).", "type": "mcq", "options": ["مَا", "مَتَى", "هَلْ"], "ans": "هَلْ"},
                            {"q": "2. ............ حَالُكَ اليَوْمَ؟", "so": "Af-Soomaali: Dooro ereyga weydiinta xaaladda (Sidee).", "type": "mcq", "options": ["كَيْفَ", "مَتَى", "أَيْنَ"], "ans": "كَيْفَ"},
                            {"q": "3. ............ قَابَلْتَ اليَوْمَ؟", "so": "Af-Soomaali: Dooro ereyga weydiinta qofka (Kuma).", "type": "mcq", "options": ["مَنْ", "كَيْفَ", "مَتَى"], "ans": "مَنْ"},
                            {"q": "4. مَنْ أَكُونُ؟  أ) أَدَاةُ اسْتِفْهَامٍ تُسْتَخْدَمُ لِلسُّؤَالِ عَنِ المَكَانِ: ______   ب) أَدَاةُ اسْتِفْهَامٍ يُسْأَلُ بِهَا عَنِ السَّبَبِ: ______", "so": "Af-Soomaali: Qor labada erey ee lagu weydiiyo Meesha (أين) iyo Sababta (لماذا).", "type": "fill", "ans": "أ) أَيْنَ   ب) لِمَاذَا"},
                            {"q": "5. اكْتُبْ سُؤَالًا لِلْإِجَابَةِ الآتِيَةِ: «فَازَتْ أُخْتِي بِالجَائِزَةِ.»  ← السُّؤَالُ: .............................................؟", "so": "Af-Soomaali: U samee su'aal ku habboon jawaabta 'Walaashay baa ku guulaysatay abaalmarinta'.", "type": "lines", "lines": 2, "ans": "مَنْ فَازَتْ بِالجَائِزَةِ؟ (أو بِمَاذَا فَازَتْ أُخْتُكَ؟)"},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 2: ISLAMIC EDUCATION A (TERM 2)
    # =========================================================================
    {
        "id": "t2_islamic",
        "num": 2,
        "name": "التربية الإسلامية — المسار (أ)  |  Islamic Education A",
        "subtitle": "Term 2 (Jan 2027) — All 3 School Worksheets (سورة القدر، السيدة فاطمة رضي الله عنها، فضل تلاوة القرآن الكريم)",
        "rtl": True,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "ورقة عمل 1: درس سورة القدر (القرآن الكريم)",
                "source_ref": "ورقة عمل سورة القدر.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول والثاني: اخْتَرْ وَضَعْ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. لَيْلَةُ القَدْرِ تَكُونُ فِي شَهْرِ ............", "so": "Af-Soomaali: Dooro bisha ay ku jirto Habeenka Qadrigu.", "type": "mcq", "options": ["رَمَضَان", "شَوَّال", "مُحَرَّم"], "ans": "رَمَضَان"},
                            {"q": "2. لَيْلَةُ القَدْرِ خَيْرٌ مِنْ ............", "so": "Af-Soomaali: Dooro inta ay ka khayr badan tahay Laylatul Qadri.", "type": "mcq", "options": ["أَلْفِ شَهْرٍ", "أَلْفِ يَوْمٍ", "أَلْفِ سَنَةٍ"], "ans": "أَلْفِ شَهْرٍ"},
                            {"q": "3. ضَعْ (✔) أَوْ (✖): لَيْلَةُ القَدْرِ لَيْلَةٌ عَظِيمَةٌ وَمُبَارَكَةٌ.", "so": "Af-Soomaali: Sax ama Qalad — Habeenka Qadrigu waa habeen weyn oo barakaysan.", "type": "tf", "ans": "✔"},
                            {"q": "4. ضَعْ (✔) أَوْ (✖): أَسْتَطِيعُ إِحْيَاءَ لَيْلَةِ القَدْرِ بِاللَّعِبِ وَإِضَاعَةِ الوَقْتِ.", "so": "Af-Soomaali: Sax ama Qalad — Ma ciyaar iyo waqti-lumis baa lagu nooleeyaa Habeenka Qadriga?", "type": "tf", "ans": "✖"},
                            {"q": "5. ضَعْ (✔) أَوْ (✖): مِنَ الأَعْمَالِ الصَّالِحَةِ فِي رَمَضَانَ قِرَاءَةُ القُرْآنِ وَالدُّعَاءُ.", "so": "Af-Soomaali: Sax ama Qalad — Qur'aan akhriska iyo ducadu waxay ka mid yihiin camalka wanaagsan ee Ramadaanka.", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: أَكْمِلْ وَأَجِبْ",
                        "word_bank": ["جِبْرِيل", "العَشْرُ الأَوَاخِرُ", "القَدْر"],
                        "questions": [
                            {"q": "6. أَنْزَلَ اللهُ القُرْآنَ الكَرِيمَ فِي لَيْلَةِ ............", "so": "Af-Soomaali: Buuxi magaca habeenka Qur'aanka la soo dejiyay.", "type": "fill", "ans": "القَدْر"},
                            {"q": "7. تُوجَدُ لَيْلَةُ القَدْرِ فِي ............ مِنْ رَمَضَانَ.", "so": "Af-Soomaali: Buuxi tobanka habeen ee dambe ee Ramadaanka.", "type": "fill", "ans": "العَشْرُ الأَوَاخِرُ"},
                            {"q": "8. المَلَكُ المُوَكَّلُ بِنُزُولِ القُرْآنِ الكَرِيمِ عَلَى سَيِّدِنَا مُحَمَّدٍ ﷺ هُوَ ............ عَلَيْهِ السَّلَامُ.", "so": "Af-Soomaali: Buuxi magaca malagga waxyiga keena.", "type": "fill", "ans": "جِبْرِيل"},
                            {"q": "9. اذْكُرْ عَمَلَيْنِ صَالِحَيْنِ تَحْرِصُ عَلَيْهِمَا فِي لَيْلَةِ القَدْرِ:", "so": "Af-Soomaali: Qor laba camal oo wanaagsan oo aad samaynayso Habeenka Qadriga.", "type": "lines", "lines": 2, "ans": "1- الصَّلَاةُ وَالدُّعَاءُ  2- قِرَاءَةُ القُرْآنِ الكَرِيمِ وَالِاسْتِغْفَارُ"},
                            {"q": "10. مَا هِيَ اللَّيَالِي الفَرْدِيَّةُ فِي العَشْرِ الأَوَاخِرِ مِنْ رَمَضَانَ؟", "so": "Af-Soomaali: Qor habeenada kisiga ah ee tobanka dambe ee Ramadaan (21, 23, 25, 27, 29).", "type": "fill", "ans": "21 - 23 - 25 - 27 - 29"},
                            {"q": "11. مَنِ المَقْصُودُ بِـ «الرُّوحُ» فِي قَوْلِهِ تَعَالَى: ﴿تَنَزَّلُ الْمَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِم مِّن كُلِّ أَمْرٍ﴾؟", "so": "Af-Soomaali: Qor cidda looga jeedo «الرُّوحُ» ee aayadda ku jirta.", "type": "short", "ans": "سَيِّدُنَا جِبْرِيلُ عَلَيْهِ السَّلَامُ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "ورقة عمل 2: السيدة فاطمة رَضِيَ اللهُ عَنْهَا",
                "source_ref": "ورقة عمل السيدة فاطمة رضي الله عنها.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: اخْتَرِ الإِجَابَةَ الصَّحِيحَةَ",
                        "questions": [
                            {"q": "1. أُمُّ السَّيِّدَةِ فَاطِمَةَ رَضِيَ اللهُ عَنْهَا هِيَ السَّيِّدَةُ:", "so": "Af-Soomaali: Dooro hooyada dhashay Sayidatu Faadimah.", "type": "mcq", "options": ["أ- خَدِيجَةُ رَضِيَ اللهُ عَنْهَا", "ب- حَلِيمَةُ", "ج- عَائِشَةُ رَضِيَ اللهُ عَنْهَا"], "ans": "أ- خَدِيجَةُ رَضِيَ اللهُ عَنْهَا"},
                            {"q": "2. صِلَةُ قَرَابَةِ السَّيِّدَةِ فَاطِمَةَ بِالنَّبِيِّ مُحَمَّدٍ ﷺ:", "so": "Af-Soomaali: Dooro xidhiidhka ay Sayidatu Faadimah la leedahay Nabiga ﷺ.", "type": "mcq", "options": ["أ- أُخْتُهُ", "ب- بِنْتُهُ", "ج- زَوْجَتُهُ"], "ans": "ب- بِنْتُهُ"},
                            {"q": "3. أَصْغَرُ بَنَاتِ النَّبِيِّ ﷺ هِيَ السَّيِّدَةُ:", "so": "Af-Soomaali: Dooro gabadha ugu yar hablaha Nabiga ﷺ.", "type": "mcq", "options": ["أ- فَاطِمَةُ رَضِيَ اللهُ عَنْهَا", "ب- رُقَيَّةُ رَضِيَ اللهُ عَنْهَا", "ج- زَيْنَبُ رَضِيَ اللهُ عَنْهَا"], "ans": "أ- فَاطِمَةُ رَضِيَ اللهُ عَنْهَا"},
                            {"q": "4. صَدِيقُكَ فِي الصَّفِّ حَزِينٌ وَيَحْتَاجُ إِلَى المُسَاعَدَةِ، مَاذَا تَفْعَلُ لِتَقْتَدِيَ بِالسَّيِّدَةِ فَاطِمَةَ؟", "so": "Af-Soomaali: Dooro tallaabada wanaagsan haddii saaxiibkaa murugaysan yahay.", "type": "mcq", "options": ["أ- أُسَاعِدُهُ بِلُطْفٍ", "ب- أَضْحَكُ عَلَيْهِ وَأَتْرُكُهُ حَزِينًا", "ج- لَا أَهْتَمُّ بِهِ"], "ans": "أ- أُسَاعِدُهُ بِلُطْفٍ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث والرابع: صَحْ أَمْ خَطَأْ، الصِّفَات وَالذِّكْر",
                        "questions": [
                            {"q": "5. ضَعْ (✔) أَوْ (✖): أُحِبُّ السَّيِّدَةَ فَاطِمَةَ وَأَقْتَدِي بِهَا فِي طَاعَةِ الوَالِدَيْنِ.", "so": "Af-Soomaali: Sax ama Qalad — Waan jeclahay Sayidatu Faadimah waxaana kaga daydaa adeecidda waalidka.", "type": "tf", "ans": "✔"},
                            {"q": "6. ضَعْ (✔) أَوْ (✖): عُمَرُ بْنُ الخَطَّابِ رَضِيَ اللهُ عَنْهُ هُوَ زَوْجُ السَّيِّدَةِ فَاطِمَةَ.", "so": "Af-Soomaali: Sax ama Qalad — Sayidatu Faadimah ma waxaa guursaday Cumar bin Khaddaab (mise Cali bin Abii Taalib)?", "type": "tf", "ans": "✖"},
                            {"q": "7. ضَعْ (✔) أَوْ (✖): بَشَّرَ الرَّسُولُ ﷺ السَّيِّدَةَ فَاطِمَةَ بِالجَنَّةِ.", "so": "Af-Soomaali: Sax ama Qalad — Nabigu ﷺ wuxuu Sayidatu Faadimah ugu bishaareeyay Jannada.", "type": "tf", "ans": "✔"},
                            {"q": "8. ضَعْ (✔) أَوْ (✖): السَّيِّدَةُ فَاطِمَةُ هِيَ الِابْنَةُ الوَحِيدَةُ لِلنَّبِيِّ ﷺ.", "so": "Af-Soomaali: Sax ama Qalad — Sayidatu Faadimah ma gabadha kaliya ee Nabigu ﷺ dhalay bay ahayd?", "type": "tf", "ans": "✖"},
                            {"q": "9. مِنْ صِفَاتِ السَّيِّدَةِ فَاطِمَةَ رَضِيَ اللهُ عَنْهَا (اذْكُرْ 3 صِفَات):", "so": "Af-Soomaali: Qor saddex sifo oo wanaagsan oo Sayidatu Faadimah lahayd.", "type": "fill", "ans": "طَاعَةُ الوَالِدَيْنِ، الصَّبْرُ، الكَرَمُ، حُبُّ الفُقَرَاءِ وَالمَسَاكِينِ"},
                            {"q": "10. مَا الذِّكْرُ الَّذِي عَلَّمَهُ النَّبِيُّ ﷺ لِلسَّيِّدَةِ فَاطِمَةَ بَدَلًا مِنْ خَادِمٍ؟", "so": "Af-Soomaali: Qor tasbiixda uu Nabigu ﷺ baray Sayidatu Faadimah halkii shaqaale laga siin lahaa.", "type": "lines", "lines": 2, "ans": "سُبْحَانَ اللهِ (33 مَرَّةً)، الحَمْدُ لِلَّهِ (33 مَرَّةً)، اللهُ أَكْبَرُ (34 مَرَّةً) قَبْلَ النَّوْمِ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 3",
                "title": "ورقة عمل 3: فضل تلاوة القرآن الكريم",
                "source_ref": "ورقة عمل درس فضل تلاوة القرآن الكريم.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول والثاني والثالث والرابع",
                        "questions": [
                            {"q": "1. ضَعْ (✔) أَوْ (✖): المَاهِرُ بِالقُرْآنِ يَكُونُ مَعَ المَلَائِكَةِ يَوْمَ القِيَامَةِ.", "so": "Af-Soomaali: Sax ama Qalad — Qofka ku xirfadda leh Qur'aanku wuxuu la jiraa malaa'igta maalinta Qiyaame.", "type": "tf", "ans": "✔"},
                            {"q": "2. ضَعْ (✔) أَوْ (✖): أَتْلُو القُرْآنَ الكَرِيمَ بِسُرْعَةٍ دُونَ تَدَبُّرٍ.", "so": "Af-Soomaali: Sax ama Qalad — Ma fiican tahay in Qur'aanka degdeg loo akhriyo iyadoon la fahmin?", "type": "tf", "ans": "✖"},
                            {"q": "3. ضَعْ (✔) أَوْ (✖): أَحْصُلُ عَلَى الأَجْرِ وَالثَّوَابِ عِنْدَ تِلَاوَةِ القُرْآنِ الكَرِيمِ.", "so": "Af-Soomaali: Sax ama Qalad — Akhrinta Qur'aanka waxaa laga helaa ajar iyo abaalmarin.", "type": "tf", "ans": "✔"},
                            {"q": "4. صِلْ الكَلِمَةَ بِمَعْنَاهَا:  أ) «كِتَابَ اللهِ» ← ______   ب) «الحَسَنَةُ بِعَشْرِ أَمْثَالِهَا» ← ______  [القُرْآنُ الكَرِيمُ / يُضَاعِفُ اللهُ الأَجْرَ وَالثَّوَابَ عَشْرَ مَرَّاتٍ]", "so": "Af-Soomaali: Qor macnaha 'Kitaabka Alle' iyo 'Xasanadu toban laab bay noqotaa'.", "type": "lines", "lines": 2, "ans": "أ) القُرْآنُ الكَرِيمُ   |   ب) يُضَاعِفُ اللهُ الأَجْرَ وَالثَّوَابَ عَشْرَ مَرَّاتٍ"},
                            {"q": "5. احْسُبْ عَدَدَ الحَسَنَاتِ الَّتِي سَتَحْصُلُ عَلَيْهَا عِنْدَ تِلَاوَةِ:  أ) «قُلْ هُوَ اللَّهُ أَحَدٌ» (11 حَرْفًا): ______ حَسَنَةً.   ب) «اللَّهُ الصَّمَدُ» (9 أَحْرُفٍ): ______ حَسَنَةً.", "so": "Af-Soomaali: Xisaabi ajarka (xaraf walba × 10) ee aad ka helayso labada aayadood.", "type": "fill", "ans": "أ) 11 × 10 = 110 حَسَنَةً   |   ب) 9 × 10 = 90 حَسَنَةً"},
                            {"q": "6. اذْكُرْ فَضْلًا وَاحِدًا مِنْ فَضَائِلِ تِلَاوَةِ القُرْآنِ الكَرِيمِ:", "so": "Af-Soomaali: Qor hal fadli oo ka mid ah fadliga akhrinta Qur'aanka.", "type": "lines", "lines": 2, "ans": "نَيْلُ الأَجْرِ العَظِيمِ (كُلُّ حَرْفٍ بِعَشْرِ حَسَنَاتٍ)، وَشَفَاعَةُ القُرْآنِ يَوْمَ القِيَامَةِ، وَطُمَأْنِينَةُ القَلْبِ."},
                        ],
                    }
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 3: UAE SOCIAL STUDIES A (TERM 2)
    # =========================================================================
    {
        "id": "t2_sst",
        "num": 3,
        "name": "الدراسات الاجتماعية — المسار (أ)  |  UAE Social Studies A",
        "subtitle": "Term 2 (Jan 2027) — ورقة عمل هويتي إماراتية + تدريبات الألعاب الشعبية وإكرام الضيف والسلع والخدمات",
        "rtl": True,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "ورقة عمل 1: هويتي إماراتية (الوثائق الرسمية، الألعاب الشعبية، إكرام الضيف)",
                "source_ref": "ورقة عمل هويتي إماراتية.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: أَكْمِلِ الفَرَاغَاتِ بِالكَلِمَاتِ المُنَاسِبَةِ",
                        "word_bank": ["السَّنَع", "الغُمَيْضَة", "الهَوِيَّة الوَطَنِيَّة", "بِطَاقَة الهَوِيَّة", "الفَوَالَة", "جَوَاز السَّفَر"],
                        "questions": [
                            {"q": "1. وَثِيقَةٌ يُوجَدُ بِهَا اسْمِي وَصُورَتِي: ............", "so": "Af-Soomaali: Buuxi magaca kaadhka aqoonsiga leh sawirkaaga iyo magacaaga.", "type": "fill", "ans": "بِطَاقَة الهَوِيَّة"},
                            {"q": "2. حُبُّ الوَطَنِ وَالدِّفَاعُ عَنْهُ يَعْنِي: ............", "so": "Af-Soomaali: Buuxi ereyga macnihiisu yahay jacaylka iyo difaaca dalka (Waddaniyadda).", "type": "fill", "ans": "الهَوِيَّة الوَطَنِيَّة"},
                            {"q": "3. لُعْبَةٌ تُعْصَبُ فِيهَا عَيْنَا الأَطْفَالِ: ............", "so": "Af-Soomaali: Buuxi magaca ciyaarta indhaha laga xidho (dhuumaalaysiga).", "type": "fill", "ans": "الغُمَيْضَة"},
                            {"q": "4. وَثِيقَةٌ تُسْتَخْدَمُ عِنْدَ السَّفَرِ مِنْ دَوْلَةٍ إِلَى أُخْرَى: ............", "so": "Af-Soomaali: Buuxi magaca dukumeentiga lagu safro (Baasaboorka).", "type": "fill", "ans": "جَوَاز السَّفَر"},
                            {"q": "5. الآدَابُ وَالأَخْلَاقُ وَالسُّلُوكُ الحَسَنُ يَعْنِي: ............", "so": "Af-Soomaali: Buuxi ereyga asluubta iyo dhaqanka wanaagsan.", "type": "fill", "ans": "السَّنَع"},
                            {"q": "6. سُفْرَةٌ عَلَيْهَا طَعَامٌ وَشَرَابٌ تُقَدَّمُ لِلضَّيْفِ تُسَمَّى: ............", "so": "Af-Soomaali: Buuxi magaca cunto/fawaalah loo dhigo martida.", "type": "fill", "ans": "الفَوَالَة"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني إلى الخامس: مَوَاقِفُ حَيَاتِيَّةٌ وَالْوَثَائِقُ وَالسَّنَعُ الإِمَارَاتِيُّ",
                        "questions": [
                            {"q": "7. احْتَاجَتْ أُسْرَتُكَ قَضَاءَ إِجَازَةِ الصَّيْفِ فِي دَوْلَةٍ أُخْرَى، أَيَّ الوَثَائِقِ سَتَخْتَارُ وَلِمَاذَا؟", "so": "Af-Soomaali: Qor dukumeentiga aad u baahan tahay markaad dal kale u safrayso iyo sababta.", "type": "lines", "lines": 2, "ans": "اسْمُ الوَثِيقَةِ: جَوَازُ السَّفَرِ | السَّبَبُ: لِأَنَّهُ وَثِيقَةٌ رَسْمِيَّةٌ لِلسَّفَرِ مِنْ دَوْلَةٍ إِلَى أُخْرَى."},
                            {"q": "8. وُلِدَ أَخٌ جَدِيدٌ لِخَالِدٍ: أ) مَا اسْمُ الوَثِيقَةِ الَّتِي سَيَكْتُبُ فِيهَا الأَبُ أَسْمَاءَ أَفْرَادِ أُسْرَتِهِ؟  ب) مَا الوَثِيقَةُ الَّتِي سَيَحْصُلُ عَلَيْهَا المَوْلُودُ بَعْدَ وِلَادَتِهِ؟", "so": "Af-Soomaali: Qor magaca buugga qoyska (خلاصة القيد) iyo shahaadada dhalashada.", "type": "lines", "lines": 2, "ans": "أ) خُلَاصَةُ القَيْدِ (تُسَجَّلُ فِيهَا أَسْمَاءُ أَفْرَادِ الأُسْرَةِ) | ب) شَهَادَةُ المِيلَادِ (لِإِثْبَاتِ الوِلَادَةِ وَالِاسْمِ وَالتَّارِيخِ)"},
                            {"q": "9. دَخَلَ ضَيْفٌ إِلَى المَجْلِسِ وَبَعْدَ شُرْبِ القَهْوَةِ هَزَّ الفِنْجَانَ. مَا مَعْنَى هَذَا التَّصَرُّفِ؟", "so": "Af-Soomaali: Dooro waxa loola jeedo haddii martigu koobka qaxwaha ruxo.", "type": "mcq", "options": ["1- هَلْ يُرِيدُ الضَّيْفُ المَزِيدَ مِنَ القَهْوَةِ", "2- انْتَهَى الضَّيْفُ مِنْ شُرْبِ القَهْوَةِ"], "ans": "2- انْتَهَى الضَّيْفُ مِنْ شُرْبِ القَهْوَةِ"},
                            {"q": "10. طِفْلٌ يَعْبَثُ بِوَثَائِقِ أُسْرَتِهِ وَقَدْ يُضَيِّعُهَا، هَلْ تَصَرُّفُهُ صَحِيحٌ؟ وَلِمَاذَا؟", "so": "Af-Soomaali: Sheeg haddii ay sax tahay in ilmaha yari ku ciyaaro waraaqaha rasmiga ah iyo sababta.", "type": "lines", "lines": 2, "ans": "لَا، تَصَرُّفُهُ خَاطِئٌ؛ لِأَنَّهَا وَثَائِقُ رَسْمِيَّةٌ مُهِمَّةٌ يَجِبُ الحِفَاظُ عَلَيْهَا."},
                            {"q": "11. اكْتُبْ ثَلَاثَ خُطُوَاتٍ مُرَتَّبَةٍ لِإِكْرَامِ الضَّيْفِ فِي السَّنَعِ الإِمَارَاتِيِّ:", "so": "Af-Soomaali: Qor saddex tallaabo oo isku xiga oo lagu soo dhaweeyo martida.", "type": "lines", "lines": 2, "ans": "1- التَّرْحِيبُ وَالِابْتِسَامَةُ وَالسَّلَامُ  2- تَقْدِيمُ القَهْوَةِ العَرَبِيَّةِ وَالفَوَالَةِ  3- التَّبَخُّرُ وَتَوْدِيعُ الضَّيْفِ بِكَرَمٍ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "ورقة عمل 2: الألعاب الشعبية وإكرام الضيف والسلع والخدمات",
                "source_ref": "محتوى الدفتر (الألعاب الشعبية، إكرام الضيف، السلع، الخدمات)",
                "sections": [
                    {
                        "heading": "تَصْنِيفُ السِّلَعِ وَالخِدْمَاتِ وَالأَلْعَابِ الشَّعْبِيَّةِ",
                        "questions": [
                            {"q": "1. مِنْ أَشْهَرِ الأَلْعَابِ الشَّعْبِيَّةِ فِي الإِمَارَاتِ (اخْتَرْ 3): ............ و ............ و ............ [الغُمَيْضَة، التِّيلَة، الصَّقْلَة، المَرِيحَانَة، خُوصَة بُوصَة]", "so": "Af-Soomaali: Qor saddex ka mid ah ciyaaraha dhaqameedka Imaaraadka (sida xoozaha carruurta).", "type": "fill", "ans": "الغُمَيْضَة، التِّيلَة، الصَّقْلَة (المَرِيحَانَة لِلْفَتَيَاتِ فَقَطْ)"},
                            {"q": "2. السِّلَعُ نَوْعَانِ: سِلَعٌ ............ وَسِلَعٌ ............، وَتَخْتَلِفُ السِّلَعُ فِي: ............ وَ ............ وَ ............ .", "so": "Af-Soomaali: Buuxi labada nooc ee alaabta (asaasi / aan asaasi ahayn) iyo saddexda wax ee ay ku kala duwan yihiin (qiimaha, cabbirka, isticmaalka).", "type": "lines", "lines": 2, "ans": "أَسَاسِيَّةٌ وَغَيْرُ أَسَاسِيَّةٍ | تَخْتَلِفُ فِي: السِّعْرِ، الحَجْمِ، الِاسْتِخْدَامِ."},
                            {"q": "3. صَنِّفِ السِّلَعَ الآتِيَةَ إِلَى (أَسَاسِيَّةٍ) وَ (غَيْرِ أَسَاسِيَّةٍ): [الخُبْزُ وَالمَاءُ  |  الدَّوَاءُ  |  الأَلْعَابُ الإِلِكْتُرُونِيَّةُ  |  الحَلْوَى]", "so": "Af-Soomaali: U kala saar alaabta: daruuri/asaasi (سِلَعٌ أَسَاسِيَّة) iyo madadaalo/aan asaasi ahayn (غَيْرُ أَسَاسِيَّة).", "type": "lines", "lines": 2, "ans": "سِلَعٌ أَسَاسِيَّةٌ: الخُبْزُ وَالمَاءُ، الدَّوَاءُ  |  غَيْرُ أَسَاسِيَّةٍ: الأَلْعَابُ الإِلِكْتُرُونِيَّةُ، الحَلْوَى"},
                            {"q": "4. الخِدْمَاتُ نَوْعَانِ: خِدْمَاتٌ ............ وَخِدْمَاتٌ ............ . صَنِّفْ: (التَّعْلِيمُ، الصِّحَّةُ، الحَدَائِقُ، المُدُنُ التَّرْفِيهِيَّةُ).", "so": "Af-Soomaali: Kala saar adeegyada asaasiga ah (waxbarasho, caafimaad) iyo kuwa aan asaasiga ahayn (beero, madadaalo).", "type": "lines", "lines": 2, "ans": "أَسَاسِيَّةٌ (التَّعْلِيمُ، الصِّحَّةُ)  |  غَيْرُ أَسَاسِيَّةٍ (الحَدَائِقُ، المُدُنُ التَّرْفِيهِيَّةُ)"},
                        ],
                    }
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 4: ENGLISH (TERM 2)
    # =========================================================================
    {
        "id": "t2_english",
        "num": 4,
        "name": "English  |  اللغة الإنجليزية",
        "subtitle": "Term 2 (Jan 2027) — Worksheets for Poem: The Sun, Prose: Owl and the Moon, and Prose: Bumoni's Banana Trees",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Poem — The Sun (Glossary, Rhyming Words & Comprehension)",
                "source_ref": "GR 2 THE SUN POEM CLASS WORK NOTES & REFERENCE NOTES 2026",
                "sections": [
                    {
                        "heading": "Vocabulary, Rhyming Words & Questions from 'The Sun'",
                        "word_bank": ["bright", "chills", "float"],
                        "questions": [
                            {"q": "1. Match the words to their meanings:  a) bright = ______   b) chills = ______   c) float = ______", "so": "Af-Soomaali: Qor macnaha saddexdan erey (dhalaalaya, qabow noqda, dul sabbeeya).", "type": "lines", "lines": 2, "ans": "a) giving out much light  b) becomes cold  c) move slowly in a liquid or the air"},
                            {"q": "2. Frame sentences using:  a) bright: ____________   b) float: ____________", "so": "Af-Soomaali: Ku samee jumlado Ingiriisi ah adigoo adeegsanaya 'bright' iyo 'float'.", "type": "lines", "lines": 2, "ans": "a) It was a bright, sunny day.   b) The duck floats on the river."},
                            {"q": "3. Write the rhyming word from the poem:  a) bright – ____  b) hide – ____  c) hills – ____  d) rest – ____  e) Rome – ____  f) round – ____", "so": "Af-Soomaali: Qor ereyga la qaafiyadda ah mid kasta oo gabayga 'The Sun' ka mid ah.", "type": "fill", "ans": "a) night  b) side  c) chills  d) best  e) home  f) ground"},
                            {"q": "4. Answer the questions:  a) What does the speaker think the moon is?  b) Where is the sun's hiding place?  c) Where does the speaker think the sun has a home?", "so": "Af-Soomaali: Ka jawaab saddexda su'aalood ee gabayga Qorraxda.", "type": "lines", "lines": 3, "ans": "a) The other side of the sun.  b) Behind the hills.  c) In London or Rome."},
                            {"q": "5. Read the line: “Yes, I think it must do that!” — What is 'it', and what does 'it' do? Also, how does the UAE use the bright sun?", "so": "Af-Soomaali: Sharax waxa 'it' tahay (Qorraxda) iyo sida Imaaraadku u isticmaalo iftiinka qorraxda.", "type": "lines", "lines": 2, "ans": "'It' is the sun; it moves from town to town to spread sunshine. The UAE uses sunlight to make electricity (solar power)."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet 2: Prose — Owl and the Moon (Synonyms, Antonyms & Comprehension)",
                "source_ref": "GR 2 OWL AND THE MOON CLASS WORK NOTES & REFERENCE NOTES 2026",
                "sections": [
                    {
                        "heading": "Word Power (Glossary, Synonyms, Antonyms) & Comprehension",
                        "questions": [
                            {"q": "1. Write meanings & frame sentences:  a) farther = ______   b) supper = ______   c) cheer me up = ______", "so": "Af-Soomaali: Qor macnaha saddexdan erey (meel ka sii fog, casho, i farxad-geli).", "type": "lines", "lines": 2, "ans": "a) a greater distance   b) last meal of the day   c) make me feel happier than before"},
                            {"q": "2. Synonyms & Antonyms:  a) Synonym for 'large': ______  b) Synonym for 'small': ______  c) Antonyms: dark × ______, short × ______, day × ______, enemy × ______", "so": "Af-Soomaali: Qor ereyo isku macno ah (Synonyms) iyo ereyo liddi isku ah (Antonyms).", "type": "fill", "ans": "a) big / huge  b) tiny / little  c) bright, long, night, friend"},
                            {"q": "3. Answer in sentences:  a) Where was Owl when he first saw the moon?  b) Why did Owl NOT want the moon to come home with him?", "so": "Af-Soomaali: Qor halka Guumaystu (Owl) joogtay markay dayaxa aragtay iyo sababtay ugu diiday gurigeeda.", "type": "lines", "lines": 2, "ans": "a) Owl was at the seashore.  b) Owl thought his house was too small and the moon would not fit through the door."},
                            {"q": "4. “I think that you can’t hear me. Goodbye, moon!”  a) Why did Owl say goodbye to the moon?  b) Was the moon really following Owl? Why did it seem so?", "so": "Af-Soomaali: Qor sababta Guumaystu nabadeey ugu tidhi dayaxa iyo haddii dayaxu run u daba socday.", "type": "lines", "lines": 2, "ans": "a) Because Owl was going home to sleep.  b) No, the moon is far away in the sky; as we move, it only looks like it is following us."},
                            {"q": "5. UAE Connect: How is the moon important in the UAE calendar?", "so": "Af-Soomaali: Qor muhiimadda uu bisha cusub ee dayaxu u leeyahay taariikhda Imaaraadka.", "type": "lines", "lines": 2, "ans": "Sighting the new crescent moon marks the start of Islamic months, including Ramadan and Eid."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 3",
                "title": "Worksheet 3: Prose — Bumoni's Banana Trees (Glossary, Comprehension & RTC)",
                "source_ref": "GR 02 Bumoni's Banana Trees CLASS WORK & REFERENCE NOTES 2026",
                "sections": [
                    {
                        "heading": "Glossary, Story Questions & Reference to Context",
                        "questions": [
                            {"q": "1. Match glossary words:  a) backyard  b) bursting  c) blossoms  d) pit  [A. deep hole in ground, B. small flowers, C. area behind a house, D. filled with many things]", "so": "Af-Soomaali: Isku beeg afarta erey iyo macnahooda Ingiriisiga ah.", "type": "short", "ans": "a-C, b-D, c-B, d-A"},
                            {"q": "2. Where does Bumoni live, and how does her family use each part of the banana plant?", "so": "Af-Soomaali: Qor halka Bumoni deggan tahay iyo sida qoyskeedu u adeegsadaan qaybaha geedka muuska.", "type": "lines", "lines": 3, "ans": "She lives in a village near a river and national park. They use stems for a boat and bowls, blossoms for curry, leaves as plates, and eat the bananas."},
                            {"q": "3. How does each person in Bumoni's family help in the house?", "so": "Af-Soomaali: Qor shaqada qof kasta oo qoyska Bumoni ka mid ah guriga ka qabto.", "type": "lines", "lines": 2, "ans": "Mother cooks, Father catches fish, Brother makes bowls from stems, and Sister lays out the leaf plates."},
                            {"q": "4. Why is Bumoni NOT happy when the elephants go back without eating?", "so": "Af-Soomaali: Qor sababta ay Bumoni uga murugootay in maroodiyaashu iyagoo gaajaysan noqdaan.", "type": "lines", "lines": 2, "ans": "Because they might stay hungry or enter the neighbours' fields and get into trouble."},
                            {"q": "5. Read the line: “Now they know what to do.”  a) Who are 'they'?  b) What clever solution do they use instead of fire torches?", "so": "Af-Soomaali: Qor cidda ay yihiin 'they' iyo xalka nabadgelyo ee ay heleen.", "type": "lines", "lines": 2, "ans": "a) Bumoni's family.  b) Planting citronella grass around the banana trees instead of using unsafe bamboo torches."},
                        ],
                    }
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 5: MATHEMATICS (TERM 2)
    # =========================================================================
    {
        "id": "t2_math",
        "num": 5,
        "name": "Mathematics  |  الرياضيات",
        "subtitle": "Term 2 (Jan 2027) — Unit 5: Chapter 5 Multiplication Worksheet (Levels 1, 2 & 3 Complete)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet Ch. 5 — Level 1: Repeated Addition, Skip Counting & Properties",
                "source_ref": "Worksheet Ch -5 MULTIPLICATION.26-27 (1) (1).pdf",
                "sections": [
                    {
                        "heading": "Level 1 — Complete the repeated addition, skip counting & properties",
                        "table": {
                            "headers": ["Diagram A (4 Traffic Lights × 3 Lights each)", "Diagram B (4 Flowers × 4 Petals each)"],
                            "rows": [
                                ["[● ● ●]  [● ● ●]  [● ● ●]  [● ● ●]", "[✿ 4 petals]  [✿ 4 petals]  [✿ 4 petals]  [✿ 4 petals]"],
                                ["___ + ___ + ___ + ___ = ___ lights  |  ___ × ___ = ___", "___ + ___ + ___ + ___ = ___ petals  |  ___ × ___ = ___"],
                            ],
                        },
                        "questions": [
                            {"q": "1. Complete Repeated Addition & Multiplication from Diagram A and Diagram B above.", "so": "Af-Soomaali: Buuxi isku-darka soo noqnoqda iyo iskudhuftada sawirrada A iyo B.", "type": "fill", "ans": "A) 3+3+3+3 = 12 lights; 4 × 3 = 12   |   B) 4+4+4+4 = 16; 4 × 4 = 16"},
                            {"q": "2. Complete the missing numbers:  A) Skip counting by 2s: [ 2 ] [ _ ] [ 6 ] [ _ ] [ _ ] [ 12 ] [ _ ] [ 16 ] [ _ ] [ _ ]", "so": "Af-Soomaali: Buuxi tirooyinka laba-laba u boodaya (2, 4, 6...).", "type": "fill", "ans": "2, 4, 6, 8, 10, 12, 14, 16, 18, 20"},
                            {"q": "3. B) Skip counting by 5s: [ 5 ] [ _ ] [ 15 ] [ _ ] [ _ ] [ 30 ] [ _ ] [ _ ] [ _ ]", "so": "Af-Soomaali: Buuxi tirooyinka shan-shan u boodaya (5, 10, 15...).", "type": "fill", "ans": "5, 10, 15, 20, 25, 30, 35, 40, 45"},
                            {"q": "4. Fill in properties:  A) When a number is multiplied by ______, the product is the number itself.  B) When a number is multiplied by 0, the product is always ______.", "so": "Af-Soomaali: Buuxi xeerka iskudhuftada 1 iyo 0.", "type": "fill", "ans": "A) 1   |   B) 0"},
                            {"q": "5. Write True (T) or False (F):  A) 3 × 6 = 6 × 3 [   ]   B) 4 × 0 = 4 [   ]   C) 7 × 1 = 7 [   ]", "so": "Af-Soomaali: Qor T (Run) ama F (Been).", "type": "fill", "ans": "A) T   B) F   C) T"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet Ch. 5 — Level 2 & Level 3: Facts, Vertical Multiplication & Problem Solving",
                "source_ref": "Worksheet Ch -5 MULTIPLICATION.26-27 (1) (1).pdf + Ch-5 Notes",
                "sections": [
                    {
                        "heading": "Level 2 — Tables, Spot the Mistake & Vertical Multiplication",
                        "table": {
                            "headers": ["3a)  T | O", "3b)  T | O", "Q4 Missing-1", "Q4 Missing-2", "Q4 Missing-3", "Q4 Missing-4"],
                            "rows": [
                                ["3 | 2", "4 | 6", "[  ]", "6", "9", "H 0 | T 2 | O [ ]"],
                                ["× 3", "× 2", "× 5", "× 5", "× [ ]", "× 5"],
                                ["___ | ___", "___ | ___", "1  5", "[ ] 0", "3  6", "1   1   [ ]"],
                            ],
                        },
                        "questions": [
                            {"q": "1. Fill in the blanks: A) 7 × 4 = ____  B) 9 × 3 = ____  C) 8 × ____ = 64  D) The product of ____ and ____ is 25.  E) 1 dozen = 12, so 2 dozen = ____ eggs.", "so": "Af-Soomaali: Buuxi shantan xisaabood ee jadwalka iskudhuftada.", "type": "fill", "ans": "A) 28  B) 27  C) 8  D) 5 and 5 (or 25 and 1)  E) 24 eggs"},
                            {"q": "2. Who solved 24 × 3 correctly?  Student A: 24 × 3 = 62  |  Student B: 24 × 3 = 72. What mistake did the other student make?", "so": "Af-Soomaali: Sheeg ardayga saxda ah iyo khaladkii kan kale sameeyay (wuxuu illaaway 10-kii la gudbiyay).", "type": "lines", "lines": 2, "ans": "Student B (72) is correct. Student A forgot to add the carry-over 1 ten (4×3=12; 2×3+1=7)."},
                            {"q": "3. Vertical Multiply (see table):  a) 32 × 3 = ______   b) 46 × 2 = ______", "so": "Af-Soomaali: Ku dhufo si toos ah (32 × 3 iyo 46 × 2).", "type": "fill", "ans": "a) 96   |   b) 92"},
                        ],
                    },
                    {
                        "heading": "Level 3 — Word Problems & Missing Digits",
                        "questions": [
                            {"q": "4. A school arranges 4 rows of chairs. There are 18 chairs in each row. How many chairs are there altogether?", "so": "Af-Soomaali: Ku dhufo 18 tirada 4 si aad u hesho wadarta kuraasta.", "type": "lines", "lines": 2, "ans": "18 × 4 = 72 chairs"},
                            {"q": "5. Create two different multiplication sentences that have the same product of 48:  ____ × ____ = 48  |  ____ × ____ = 48", "so": "Af-Soomaali: Qor laba xisaabood oo kala duwan oo jawaabtoodu tahay 48.", "type": "fill", "ans": "6 × 8 = 48  and  12 × 4 = 48 (or 8 × 6 = 48 / 24 × 2 = 48)"},
                            {"q": "6. Mary is 12 years old. Her grandmother is 6 times her age. How old is her grandmother?", "so": "Af-Soomaali: Ku dhufo 12 × 6 si aad u hesho da'da ayeeyadeed.", "type": "lines", "lines": 2, "ans": "12 × 6 = 72 years old"},
                            {"q": "7. Write the missing digits (from Q4 table above):  1) [ ] × 5 = 15  |  2) 6 × 5 = [ ]0  |  3) 9 × [ ] = 36  |  4) 2[ ] × 5 = 11[ ]", "so": "Af-Soomaali: Hel tirooyinka ka maqan sanduuqyada shaxda sare.", "type": "fill", "ans": "1) 3   |   2) 3 (makes 30)   |   3) 4   |   4) 22 × 5 = 110 (or 23 × 5 = 115)"},
                            {"q": "8. MIND GRIND: Find the product of the place values of the 1's in 2141 (Hint: hundreds place 1 × ones place 1).", "so": "Af-Soomaali: Hel qiimaha booska labada '1' ee tirada 2141 (100 iyo 1) ka dibna isku dhufo.", "type": "short", "ans": "Place values are 100 and 1. Product = 100 × 1 = 100."},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 6: SCIENCE (TERM 2)
    # =========================================================================
    {
        "id": "t2_science",
        "num": 6,
        "name": "Science  |  العلوم",
        "subtitle": "Term 2 (Jan 2027) — All 4 School Worksheets & IBAs (Ch. 9 Air WS + IBA, Ch. 13 Rocks of the Earth WS + IBA)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Chapter 9 — Air (Levels 1, 2 & 3 Complete)",
                "source_ref": "G2_CH 9_Air_ Worksheet (1).pdf",
                "sections": [
                    {
                        "heading": "Level 1 — Choose the Correct Answer",
                        "questions": [
                            {"q": "1. Burning of candle needs __________.", "so": "Af-Soomaali: Dooro waxa shubta shumaca u baahan yahay si uu u gubto.", "type": "mcq", "options": ["a. water", "b. air", "c. wood"], "ans": "b. air"},
                            {"q": "2. Things become __________ when we fill air in them.", "so": "Af-Soomaali: Dooro sida wax noqdaan marka hawo lagu afuufo.", "type": "mcq", "options": ["a. smaller", "b. bigger", "c. squeezed"], "ans": "b. bigger"},
                            {"q": "3. Air gives shape to a __________.", "so": "Af-Soomaali: Dooro shayga hawadu qaabka u samayso.", "type": "mcq", "options": ["a. cycle tube", "b. balloon", "c. Both"], "ans": "c. Both"},
                            {"q": "4. Aeroplanes, helicopters and hot air balloons need __________ to fly.", "so": "Af-Soomaali: Dooro waxa diyaaraduhu u baahan yihiin si ay u duulaan.", "type": "mcq", "options": ["a. water", "b. clouds", "c. air"], "ans": "c. air"},
                            {"q": "5. Why does the UAE plant more trees?", "so": "Af-Soomaali: Dooro sababta Imaaraadku geedo badan u beero.", "type": "mcq", "options": ["a. To make the air clean", "b. To block the sun", "c. To make sand harder"], "ans": "a. To make the air clean"},
                            {"q": "6. Moving air is called __________.", "so": "Af-Soomaali: Dooro magaca hawada dhaqaaqda (dabaysha).", "type": "mcq", "options": ["a. wind", "b. smoke", "c. water vapour"], "ans": "a. wind"},
                            {"q": "7. Dirty air containing dust, smoke, and germs is called __________ air.", "so": "Af-Soomaali: Dooro magaca hawada wasakhaysan.", "type": "mcq", "options": ["a. fresh", "b. polluted", "c. clean"], "ans": "b. polluted"},
                        ],
                    },
                    {
                        "heading": "Level 2 (Fill in Blanks) & Level 3 (Short Answers & Properties of Air)",
                        "word_bank": ["plants", "wind", "gills", "air", "weight", "breeze", "water vapour"],
                        "questions": [
                            {"q": "8. Fill in the blanks: 1) Animals and ____ need air to live.  2) Moving air is called ____.  3) Fish take in air in water through their ____.  4) ____ is present all around us.", "so": "Af-Soomaali: Buuxi afarta meelood adigoo ka qaadanaya Hint Box-ka.", "type": "fill", "ans": "1) plants   2) wind   3) gills   4) Air"},
                            {"q": "9. Fill in the blanks: 5) Heat from the sun changes wet water into ______ in the air.  6) A gentle, slow wind is a ______.  7) An inflated balloon proves air has ______.", "so": "Af-Soomaali: Buuxi saddexda meelood ee bannaan.", "type": "fill", "ans": "5) water vapour   6) breeze   7) weight"},
                            {"q": "10. Level 3: A) Name two things you can blow air into.   B) Write two ways we can keep the air around us fresh and clean.", "so": "Af-Soomaali: Qor laba shay oo hawo lagu afuufo iyo laba hab oo hawada nadiif loogu hayo.", "type": "lines", "lines": 2, "ans": "A) Balloon and football (or cycle tyre).  B) Plant more trees and avoid burning waste / using smoky vehicles."},
                            {"q": "11. Look at the pictures from Worksheet C and write the property/use of air shown: 1) Tilted balloon balance scale  2) Wet clothes drying on line  3) Burning candle covered by glass jar.", "so": "Af-Soomaali: Qor sifooyinka hawada ee ka muuqda saddexdan sawir (miisaan, qalajin, gubasho).", "type": "lines", "lines": 3, "ans": "1) Air has weight.  2) Moving air / wind dries wet clothes.  3) Air is needed for burning (candle goes out without air)."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "IBA 1: Chapter 9 — Inquiry Based Activity (Can Air Have Weight?)",
                "source_ref": "IBA_G_2_CH 9_AIR (1).pdf",
                "sections": [
                    {
                        "heading": "Lab Experiment: Balancing Balloons (Materials: 2 Balloons, Stick, Cardboard Support)",
                        "svg": AIR_WEIGHT_SVG,
                        "questions": [
                            {"q": "1. Hypothesis (Guess): Before popping one balloon, what do you think?  I think air will ______________________.", "so": "Af-Soomaali: Qor qiyaastaada ka hor intaadan buufinta dillaacin (ma leedahay miisaan?).", "type": "short", "ans": "I think air will have weight."},
                            {"q": "2. Procedure & Observation: After inflating two equal balloons, balancing them on a stick, and popping ONE balloon — what did you notice on the stick?", "so": "Af-Soomaali: Qor waxaad ku aragtay usha markii hal buufin la dillaaciyay (ee ku xiga sawirka midig).", "type": "lines", "lines": 2, "ans": "The side with the inflated balloon went down because it is heavier, and the popped side went up."},
                            {"q": "3. Conclusion: From this activity, I concluded that ______________________.", "so": "Af-Soomaali: Qor gabagabada tijaabadan sayniska ah.", "type": "short", "ans": "Air has weight (and takes up space)."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 3",
                "title": "Worksheet 3: Chapter 13 — Rocks of the Earth (Levels 1, 2 & 3 Complete)",
                "source_ref": "Grade_2-Rocks of the Earth_Worksheet.1 (1).pdf",
                "sections": [
                    {
                        "heading": "Level 1 — Choose the Correct Answer",
                        "questions": [
                            {"q": "1. The Red Fort in Delhi is made of __________.", "so": "Af-Soomaali: Dooro dhagaxa laga dhisay Red Fort.", "type": "mcq", "options": ["a. marble", "b. red sandstone", "c. coal"], "ans": "b. red sandstone"},
                            {"q": "2. __________ is a soft, black rock used as a fuel.", "so": "Af-Soomaali: Dooro dhagaxa madow ee jilicsan ee shidaalka loo isticmaalo (dhuxul-dhagax).", "type": "mcq", "options": ["a. Coal", "b. Granite", "c. Marble"], "ans": "a. Coal"},
                            {"q": "3. The hardest mineral is __________.", "so": "Af-Soomaali: Dooro macdanta ugu adag dhammaan (Dheeman).", "type": "mcq", "options": ["a. talc", "b. diamond", "c. graphite"], "ans": "b. diamond"},
                            {"q": "4. Talcum powder is made from __________.", "so": "Af-Soomaali: Dooro macdanta laga sameeyo budada.", "type": "mcq", "options": ["a. talc", "b. silica", "c. iron"], "ans": "a. talc"},
                            {"q": "5. Which rock is used for making blackboards?", "so": "Af-Soomaali: Dooro dhagaxa sabuuradaha madow laga sameeyo.", "type": "mcq", "options": ["a. slate", "b. sandstone", "c. granite"], "ans": "a. slate"},
                            {"q": "6. The Sheikh Zayed Grand Mosque in Abu Dhabi is decorated with white __________.", "so": "Af-Soomaali: Dooro dhagaxa cad ee lagu qurxiyay Masjidka Sheekh Zaayid.", "type": "mcq", "options": ["a. chalk", "b. marble", "c. coal"], "ans": "b. marble"},
                            {"q": "7. Nails are made of __________.", "so": "Af-Soomaali: Dooro macdanta musmaarrada laga sameeyo (bir).", "type": "mcq", "options": ["a. gold", "b. iron", "c. China clay"], "ans": "b. iron"},
                        ],
                    },
                    {
                        "heading": "Level 2 (Fill in Blanks) & Level 3 (Justify & Explain)",
                        "word_bank": ["minerals", "granite", "chalk", "graphite", "silica", "China clay", "gemstones"],
                        "questions": [
                            {"q": "8. Fill in the blanks: 1) All rocks are made of ______.  2) ______ is a hard rock used for floors and statues.  3) ______ is a soft rock for writing on the blackboard.  4) Pencil lead is made of ______.", "so": "Af-Soomaali: Buuxi afarta meelood adigoo ka qaadanaya Hint Box-ka.", "type": "fill", "ans": "1) minerals   2) Granite   3) Chalk   4) graphite"},
                            {"q": "9. Fill in the blanks: 5) ______ is found in sand and used for glass and mirrors.  6) Crockery is made of ______.  7) ______ are hard minerals cut and polished for jewellery.", "so": "Af-Soomaali: Buuxi saddexda meelood ee bannaan.", "type": "fill", "ans": "5) Silica   6) China clay   7) Gemstones"},
                            {"q": "10. Level 3: a) Why is diamond more suitable for jewellery than an ordinary rock?  b) Why is a strong rock like red sandstone important for buildings like Red Fort?  c) Explain why chalk (a soft rock) is useful.", "so": "Af-Soomaali: Ka jawaab saddexda su'aalood ee xirfadda sare (dheeman, dhagax adag, iyo jeeso).", "type": "lines", "lines": 3, "ans": "a) Diamond is very hard, rare, and shiny when cut and polished.  b) Strong rock makes buildings durable and long-lasting.  c) Chalk is soft so it rubs off easily to write clearly on blackboards."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 4",
                "title": "IBA 2: Chapter 13 — Inquiry Based Activity (Exploring Useful Minerals)",
                "source_ref": "IBA- CHAPTER 13 - Rocks of the Earth.pdf",
                "sections": [
                    {
                        "heading": "Collect & Record Data: Classify each mineral as Hard or Soft and write One Use",
                        "table": {
                            "headers": ["Mineral Name", "Hard or Soft?", "One Use in Daily Life"],
                            "rows": [
                                ["1. Diamond", "________________", "____________________________________"],
                                ["2. Talc", "________________", "____________________________________"],
                                ["3. Graphite", "________________", "____________________________________"],
                                ["4. Gemstone", "________________", "____________________________________"],
                                ["5. Silica", "________________", "____________________________________"],
                            ],
                        },
                        "questions": [
                            {"q": "1. Complete the Useful Minerals table above (Hard/Soft + One Use for each of the 5 minerals).", "so": "Af-Soomaali: Buuxi shaxda macdanta adigoo qoraya inay adag tahay ama jilicsan tahay iyo hal isticmaal.", "type": "short", "ans": "Diamond (Hard, cutting glass/jewellery) | Talc (Soft, talcum powder) | Graphite (Soft, pencil lead) | Gemstone (Hard, jewellery) | Silica (Hard, glass & mirrors)"},
                            {"q": "2. Conclusion: __________ can be hard or soft. Their __________ decides how we use them in daily life.", "so": "Af-Soomaali: Buuxi labada erey ee gabagabada (Minerals / hardness or properties).", "type": "fill", "ans": "Minerals / hardness (properties)"},
                        ],
                    }
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 7: COMPUTER SCIENCE (TERM 2)
    # =========================================================================
    {
        "id": "t2_cs",
        "num": 7,
        "name": "Computer Science  |  الحاسوب",
        "subtitle": "Term 2 (Jan 2027) — All 2 School Worksheets (Artificial Intelligence WS + Chapter 2 Tux Paint WS)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Introduction to Artificial Intelligence (AI)",
                "source_ref": "AI worksheet ...pdf + AI worksheet Answers.pdf",
                "sections": [
                    {
                        "heading": "I–III Fill in the Blanks, Circle AI Devices & Identify",
                        "questions": [
                            {"q": "1. Fill in the blanks:  a) Repeating design is known as __________.  b) AI stands for __________ Intelligence.  c) AI uses sound and pictures for __________ identification.  d) iPhone's smart digital assistant is __________.  e) Something made by humans is called __________.", "so": "Af-Soomaali: Buuxi shantan meelood ee bannaan ee ku saabsan AI.", "type": "lines", "lines": 2, "ans": "a) pattern   b) Artificial   c) pattern   d) SIRI   e) artificial"},
                            {"q": "2. Circle ONLY the AI devices from this list:  [Pencil, Eraser, Google Home, Table, Microwave, Chair, SIRI, Fan, Flower, Alexa, Pen, Self-Driving Car, Face Recognition lock, Rock, River]", "so": "Af-Soomaali: Goobo geli qalabka leh sirdoonka macmalka ah (AI) oo keliya.", "type": "fill", "ans": "Google Home, SIRI, Alexa, Self-Driving Car, Face Recognition lock"},
                            {"q": "3. AI makes computers mimic the __________.", "so": "Af-Soomaali: Dooro waxa AI ka dhigto kombuyuutarka inuu ku daydo.", "type": "mcq", "options": ["a) Human Brain", "b) Animals", "c) Birds", "d) None of the above"], "ans": "a) Human Brain"},
                            {"q": "4. Intelligent computers use __________ to learn.", "so": "Af-Soomaali: Dooro waxa kombuyuutarka caqliga lihi wax ku barto (qaababka soo noqnoqda).", "type": "mcq", "options": ["a) Pattern", "b) Colours", "c) Sensors", "d) None of the above"], "ans": "a) Pattern"},
                            {"q": "5. An AI-based device that controls the home environment is:", "so": "Af-Soomaali: Dooro qalabka guriga xukuma sida Google Home.", "type": "mcq", "options": ["a. Computer", "b. Gmail", "c. Google Home", "d. Laptop"], "ans": "c. Google Home (and Alexa)"},
                            {"q": "6. SIRI is used in:", "so": "Af-Soomaali: Dooro qalabka Apple ee SIRI ku shaqayso.", "type": "mcq", "options": ["a. iPhone", "b. Apple TV", "c. iPad", "d. All of the above"], "ans": "d. All of the above"},
                        ],
                    },
                    {
                        "heading": "V. Identify Who Am I? & VI. Match AI Tools to Descriptions",
                        "table": {
                            "headers": ["AI Device / App", "Descriptions to Match"],
                            "rows": [
                                ["1. Google Home", "A. Drives a car without a human driver."],
                                ["2. Face Recognition", "B. Plays your favourite music & controls home with voice."],
                                ["3. Self-driving cars", "C. Personal voice assistant for Apple devices."],
                                ["4. SIRI", "D. Sees faces and unlocks your phone."],
                            ],
                        },
                        "questions": [
                            {"q": "7. Who Am I?  a) I can play music, control home environment, and tell dates from the calendar: I am ______.  b) I am the personal assistant software for all Apple devices: I am ______.  c) I identify you through face image/video to unlock apps: I am ______.", "so": "Af-Soomaali: Qor magacyada saddexda tignoolajiyadood ee AI is sharaxaya.", "type": "fill", "ans": "a) Google Home (or Alexa)   b) SIRI   c) Face Recognition"},
                            {"q": "8. Match AI Tools (1–4) with Descriptions (A–D) in the table above:", "so": "Af-Soomaali: Isku beeg 1–4 iyo A–D ee shaxda sare.", "type": "short", "ans": "1-B, 2-D, 3-A, 4-C"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet 2: Chapter 2 — Tux Paint Worksheet (Window Labels, T/F, Tools & Magic Effects)",
                "source_ref": "Chapter 2_Tux Paint worsheet.pdf",
                "sections": [
                    {
                        "heading": "Q1: Label the Tux Paint Window [1 to 5] & Q2: True or False",
                        "svg": TUX_PAINT_SVG,
                        "word_bank": ["Toolbar", "Drawing Canvas", "Selector / Brushes", "Colors Palette", "Help Area"],
                        "questions": [
                            {"q": "1. Label parts [1] to [5] on the Tux Paint Window diagram above:", "so": "Af-Soomaali: Qor magacyada shanta qaybood ee daaqadda Tux Paint [1] ilaa [5].", "type": "fill", "ans": "[1] Toolbar (Tools)  [2] Drawing Canvas  [3] Selector / Brushes  [4] Colors Palette  [5] Help Area"},
                            {"q": "2. True or False (T/F):  a) Tux Paint is a hardware. [ ]   b) Sound effects are played when we select any tool. [ ]   c) Unique feature of Shapes tool is Rotation. [ ]   d) Lines tool has same brush shapes as Paint tool. [ ]   e) Stamps will NOT be installed with Tux Paint. [ ]", "so": "Af-Soomaali: Ku qor T (Run) ama F (Been) shantan weedhood.", "type": "fill", "ans": "a) F   b) T   c) T   d) T   e) F"},
                        ],
                    },
                    {
                        "heading": "Q3: Match Tools to Drawings & Q4: Identify Tools Used",
                        "table": {
                            "headers": ["Tux Paint Tool", "What It Draws (Match A–E)"],
                            "rows": [
                                ["1. Stamp", "A. Colorful Magic grass / bricks effect"],
                                ["2. Paint", "B. Straight lines using brush shapes"],
                                ["3. Lines", "C. Ready-made stickers (e.g. a duck)"],
                                ["4. Shapes", "D. Freehand painted strokes / dots"],
                                ["5. Magic", "E. Filled / unfilled geometric shapes (circle, square)"],
                            ],
                        },
                        "questions": [
                            {"q": "3. Match each Tux Paint Tool (1–5) to what it draws (A–E) in the table above:", "so": "Af-Soomaali: Isku beeg qalabka Tux Paint (1–5) iyo waxa uu sawiro (A–E).", "type": "short", "ans": "1-C (Stamp), 2-D (Paint), 3-B (Lines), 4-E (Shapes), 5-A (Magic)"},
                            {"q": "4. Which tool is used to draw a house made of squares, triangles and circles? (Paint / Text / Shapes / Fill)", "so": "Af-Soomaali: Dooro qalabka lagu sawiro guri ka kooban qaabab joomatari ah.", "type": "mcq", "options": ["A. Paint tool", "B. Text tool", "C. Shapes tool", "D. Fill tool"], "ans": "C. Shapes tool"},
                            {"q": "5. Which Magic effect draws a bright arch of rainbow colours across the sky?", "so": "Af-Soomaali: Dooro saamaynta Magic-ga ee samaysa qaanso-roobaadka dhabta ah.", "type": "mcq", "options": ["A. Real Rainbow", "B. Edges effect", "C. Stamp tool", "D. Drip effect"], "ans": "A. Real Rainbow"},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 8: FRENCH (2ND LANGUAGE — TERM 2)
    # =========================================================================
    {
        "id": "t2_french",
        "num": 8,
        "name": "French (2nd Language)  |  اللغة الفرنسية",
        "subtitle": "Term 2 (Jan 2027) — All 2 School Worksheets (Fiche 1 Week 24: Avoir & Couleurs | Fiche 2 Week 27: Je suis + Sentiments & La Maison)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Fiche 1 (Week 24): Le Verbe Avoir, L'Intrus & L'Accord des Couleurs",
                "source_ref": "Fiche de travail grade 2 week 2.pdf + correction",
                "sections": [
                    {
                        "heading": "Questions 1–4 : Expressions avec Avoir, Verbe Avoir, L'Intrus & Ordre",
                        "questions": [
                            {"q": "1. Reliez l'expression avec 'avoir' à son sens en anglais :  J'ai faim = ______  |  J'ai soif = ______  |  J'ai froid = ______  |  J'ai chaud = ______  |  J'ai sommeil = ______  |  J'ai mal = ______", "so": "Af-Soomaali: Qor macnaha lixdan dareen (gaajo, harraad, qabow, kulayl, hurdo, xanuun).", "type": "lines", "lines": 2, "ans": "I am hungry | I am thirsty | I am cold | I am hot | I am sleepy | I have pain"},
                            {"q": "2. Complétez avec le verbe avoir :  a) J'____ une gomme.  b) Tu ____ une banane.  c) Il ____ un stylo.  d) Nous ____ des cartables.  e) Vous ____ des livres.  f) Ils ____ des trousses vertes.", "so": "Af-Soomaali: Ku buuxi falka 'avoir' oo loo qoondeeyay qof walba (ai, as, a, avons, avez, ont).", "type": "fill", "ans": "a) ai   b) as   c) a   d) avons   e) avez   f) ont"},
                            {"q": "3. Trouvez l'intrus (Odd one out) :  a) vert – rouge – orange – un livre   b) jaune – violet – rose – une gomme   c) un stylo – nous avons – tu as – j'ai   d) rouge – rose – une fleur – noir", "so": "Af-Soomaali: Ka dhex saar midka ka duwan koox kasta (tusaale: shay qalab iskuul ah oo midabbo ku dhex jira).", "type": "fill", "ans": "a) un livre   b) une gomme   c) un stylo   d) une fleur"},
                            {"q": "4. Remettez les mots dans l'ordre :  a) une / J' / pomme / . / ai   b) avons / des / Nous / trousses / .   c) livre / un / Il / a / vert / .", "so": "Af-Soomaali: Isku hagaaji ereyada si ay u noqdaan jumlado Faransiis ah oo sax ah.", "type": "lines", "lines": 2, "ans": "a) J'ai une pomme.   b) Nous avons des trousses.   c) Il a un livre vert."},
                        ],
                    },
                    {
                        "heading": "Questions 5–7 : Phrases & Accord des Adjectifs de Couleurs",
                        "questions": [
                            {"q": "5. Écrivez 2 phrases simples en utilisant le verbe avoir :", "so": "Af-Soomaali: Qor laba jumladood oo fudud adigoo adeegsanaya 'avoir'.", "type": "lines", "lines": 2, "ans": "1. Elle a un stylo.   2. J'ai soif. (Accept any valid avoir sentence)"},
                            {"q": "6. Accordez correctement les couleurs (Masculin / Féminin) :  1) une robe (rouge) ____   2) une gomme (blanc) ____   3) un stylo (noir) ____   4) une gomme (bleu) ____   5) un stylo (rose) ____   6) une robe (marron) ____   7) un livre (vert) ____   8) une robe (vert) ____", "so": "Af-Soomaali: Waafaji midabka lab iyo dheddig (tusaale: blanc -> blanche, vert -> verte, bleu -> bleue; marron isma beddelo).", "type": "lines", "lines": 2, "ans": "1) rouge  2) blanche  3) noir  4) bleue  5) rose  6) marron  7) vert  8) verte"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "Fiche 2 (Week 27): Je suis + Les Sentiments, Avoir & La Maison",
                "source_ref": "Fiche de travail2 grade 2.pdf",
                "sections": [
                    {
                        "heading": "Sentiments avec 'Je suis', Verbe 'Avoir' & Vocabulaire de la Maison",
                        "questions": [
                            {"q": "1. Traduisez les sentiments (Je suis...) :  a) Je suis content = ______  b) Je suis calme = ______  c) Je suis triste = ______  d) Je suis fatigué = ______  e) Je suis malade = ______  f) Je suis jaloux = ______", "so": "Af-Soomaali: Qor macnaha lixdan dareen (faraxsan, deggan, murugaysan, daallan, xanuunsan, xaasid/masayrsan).", "type": "lines", "lines": 2, "ans": "a) happy  b) calm  c) sad  d) tired  e) sick  f) jealous"},
                            {"q": "2. Complétez avec le verbe avoir :  1) Nous ____ des gommes.  2) Tu ____ un cartable.  3) Il ____ un livre bleu.  4) Elles ____ des trousses rouges.  5) Vous ____ des cahiers verts.  6) Ils ____ des stylos noirs.  7) J'____ des crayons gris.  8) Elle ____ une robe orange.", "so": "Af-Soomaali: Ku buuxi falka 'avoir' siddeeddan jumladood.", "type": "lines", "lines": 2, "ans": "1) avons  2) as  3) a  4) ont  5) avez  6) ont  7) ai  8) a"},
                            {"q": "3. La Maison — Reliez en anglais :  Un miroir = ______  |  Une chaise = ______  |  Un canapé = ______  |  Un lit = ______  |  Une fenêtre = ______  |  Une porte = ______  |  Une table = ______", "so": "Af-Soomaali: Qor macnaha alaabta guriga (muraayad, kursi, fadhi/sofa, sariir, daaqad, albaab, miis).", "type": "lines", "lines": 2, "ans": "mirror | chair | sofa | bed | window | door | table"},
                            {"q": "4. Écrivez et décrivez dans le cadre (ou dessinez) : « Une maison blanche avec une porte marron, deux fenêtres bleues, une chaise rouge et une table verte. »", "so": "Af-Soomaali: Sawir ama ku qor sanduuqa hoose guri cad oo leh albaab bunni ah, laba daaqadood oo buluug ah, kursi cas iyo miis cagaar ah.", "type": "lines", "lines": 4, "ans": "Drawing/Description: Une maison blanche avec une porte marron, deux fenêtres bleues, une chaise rouge et une table verte."},
                        ],
                    }
                ],
            },
        ],
    },
]
