# -*- coding: utf-8 -*-
"""
January 2027 Monthly Test — Days 1 to 4 (Official Syllabus 100% Aligned)
1. Arabic A (Thu 14/01/27): قصة الدجاج لا يرى في الظلام + مطابقة الخبر للمبتدأ
2. UAE SST A (Fri 15/01/27): درس هويتي الوطنية + درس السلع والخدمات
3. Mathematics (Mon 18/01/27): Ch. 5 Multiplication (all 7 bullets) + Ch. 12 Data Handling
4. French (Tue 19/01/27): le verbe avoir / exprimer les sentiments / les couleurs
"""

TERM2_SUBJECTS_PART1 = [
    # =========================================================================
    # DAY 1 — THU 14/01/27: ARABIC A
    # =========================================================================
    {
        "id": "arabic",
        "term": "term2",
        "title": "العربية (المسار أ)",
        "subtitle": "قصة الدجاج لا يرى في الظلام + مطابقة الخبر للمبتدأ",
        "part": "ar",
        "examDate": "Thu 14/01/27",
        "examDateShort": "14 Jan",
        "examDay": "Day 1 • Thu 14 Jan",
        "examOrder": 1,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#7C3AED",
        "softBg": "#F5F3FF",
        "border": "#DDD6FE",
        "image": "images/img_arabic.svg",
        "sticker": {"icon": "🦉", "title": "Arabic Story Owl"},
        "syllabusPills": ["قصة الدجاج لا يرى في الظلام", "مطابقة الخبر للمبتدأ"],
        "labType": "arabic_mubtada",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="15" fill="#7C3AED"/><path d="M12 22c2-6 10-6 12 0M14 14h2M20 14h2" stroke="#fff" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card rtl">
            <h3>1. قِصَّة: الدَّجَاجُ لَا يَرَى فِي الظَّلَامِ <button class="play-btn" onclick="speakKey('jan27_ar_story')">🔊 استمع</button></h3>
            <ul>
              <li><strong>الشَّخْصِيَّاتُ:</strong> بِيْبَا الصَّغِيرَةُ، السَّيِّدُ حَازِمٌ (المُعَلِّمُ)، السَّيِّدَةُ بُومَةُ، السَّيِّدَةُ ظَرِيفَةُ. <span class="so-hint">🇸🇴 Jilayaasha: Biiba (digaag yar), Macallin Xaazim, Marwo Guumays</span></li>
              <li><strong>المَكَانُ:</strong> مَزْرَعَةُ الإِشْرَاقِ. <span class="so-hint">🇸🇴 Beerta Al-Ishraaq</span></li>
              <li><strong>مَعْنَى الإِحْبَاطِ:</strong> اليَأْسُ وَالحُزْنُ الشَّدِيدُ. <span class="so-hint">🇸🇴 Niyad-jab / rajo-beel</span></li>
              <li><strong>ضِدُّ النُّورِ:</strong> الظَّلَامُ. <span class="so-hint">🇸🇴 Liddiga iftiinka waa mugdi</span></li>
              <li><strong>الحَلُّ وَالعِبْرَةُ:</strong> القِرَاءَةُ وَالبَحْثُ وَزِرَاعَةُ الجَزَرِ؛ الحِرْصُ عَلَى العَمَلِ وَالتَّعَلُّمِ. <span class="so-hint">🇸🇴 Wax akhris, baadhis, iyo beero-falasho</span></li>
            </ul>
          </div>
          <div class="note-card rtl">
            <h3>2. القَوَاعِدُ: مُطَابَقَةُ الخَبَرِ لِلْمُبْتَدَأِ <button class="play-btn" onclick="speakKey('jan27_ar_mubtada')">🔊 استمع</button></h3>
            <ul>
              <li><strong>المُذَكَّرُ (Lab):</strong> الوَلَدُ <strong>نَشِيطٌ</strong> &bull; القَمَرُ <strong>مُنِيرٌ</strong>. <span class="so-hint">🇸🇴 Labku wuxuu qaataa khabar lab ah</span></li>
              <li><strong>المُؤَنَّثُ (Dheddig):</strong> البِنْتُ <strong>نَشِيطَةٌ</strong> &bull; الشَّمْسُ <strong>سَاطِعَةٌ</strong>. <span class="so-hint">🇸🇴 Dheddigu wuxuu qaataa khabar (ة) leh</span></li>
              <li><strong>المُثَنَّى (Laba):</strong> الطَّالِبَانِ <strong>مُجْتَهِدَانِ</strong> &bull; البِنْتَانِ <strong>ذَكِيَّتَانِ</strong>. <span class="so-hint">🇸🇴 Labada waxay qaataan (-ان)</span></li>
              <li><strong>الجَمْعُ (Wadar):</strong> المُعَلِّمُونَ <strong>مُخْلِصُونَ</strong> &bull; التِّلْمِيذَاتُ <strong>مُتَفَوِّقَاتٌ</strong>. <span class="so-hint">🇸🇴 Wadartu (-ون) ama (-ات)</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "مَنْ بَطَلَةُ قِصَّةِ «الدَّجَاجُ لَا يَرَى فِي الظَّلَامِ»؟", "a": "الدَّجَاجَةُ بِيْبَا الصَّغِيرَةُ", "speak": "الدجاجة بيبا الصغيرة", "so": "Geediga/geesiyadda sheekadu waa digaagadda yar ee Biiba."},
            {"q": "أَيْنَ كَانَ يَعِيشُ الدَّجَاجُ فِي القِصَّةِ؟", "a": "مَزْرَعَةُ الإِشْرَاقِ", "speak": "مزرعة الإشراق", "so": "Waxay ku noolaayeen beerta Al-Ishraaq."},
            {"q": "مَنْ سَاعَدَتْ بِيْبَا الصَّغِيرَةَ؟", "a": "السَّيِّدَةُ بُومَةُ", "speak": "السيدة بومة", "so": "Marwo Guumays (Owl) ayaa caawisay Biiba."},
            {"q": "مَا مَعْنَى كَلِمَةِ «الإِحْبَاط»؟", "a": "اليَأْسُ", "speak": "اليأس", "so": "Niyad-jab / quusasho."},
            {"q": "مَا ضِدُّ كَلِمَةِ «النُّور»؟", "a": "الظَّلَامُ", "speak": "الظلام", "so": "Liddiga iftiinka (النور) waa mugdi (الظلام)."},
            {"q": "مَا الثَّمَرَةُ الَّتِي اسْتَخْدَمَتْهَا بِيْبَا فِي الوَلِيمَةِ؟", "a": "الجَزَرُ", "speak": "الجزر", "so": "Kaarootada (Carrot) — indhaha u fiican!"},
            {"q": "مَا الخَبَرُ المُنَاسِبُ لِـ «الوَلَدُ ...»؟", "a": "نَشِيطٌ (مُذَكَّرٌ)", "speak": "الولد نشيط", "so": "Wiilku waa firfircoon yahay (lab + lab)."},
            {"q": "مَا الخَبَرُ المُنَاسِبُ لِـ «البِنْتُ ...»؟", "a": "نَشِيطَةٌ (مُؤَنَّثٌ)", "speak": "البنت نشيطة", "so": "Gabadhu waa firfircoon tahay (dheddig + ة)."},
            {"q": "مَا الخَبَرُ المُنَاسِبُ لِـ «الشَّمْسُ ...»؟", "a": "سَاطِعَةٌ", "speak": "الشمس ساطعة", "so": "Qorraxdu way iftiimaysaa (الشمس waa dheddig)."},
            {"q": "مَا الخَبَرُ المُنَاسِبُ لِـ «الطَّالِبَانِ ...»؟", "a": "مُجْتَهِدَانِ (مُثَنَّى)", "speak": "الطالبان مجتهدان", "so": "Labada arday way dadaalayaan (laba + ان)."},
            {"q": "مَا الخَبَرُ المُنَاسِبُ لِـ «المُعَلِّمُونَ ...»؟", "a": "مُخْلِصُونَ (جَمْعُ مُذَكَّرٍ)", "speak": "المعلمون مخلصون", "so": "Macallimiintu way daacad yihiin (wadar lab + ون)."},
            {"q": "مَا المَغْزَى مِنْ قِصَّةِ بِيْبَا؟", "a": "الحِرْصُ عَلَى القِرَاءَةِ وَالبَحْثِ وَالعَمَلِ", "speak": "الحرص على القراءة والبحث والعمل", "so": "Casharka sheekadu waa in wax la akhriyo, la baadho, lana shaqeeyo."},
        ],
        "memoryPairs": [
            {"a": "مَعْنَى الإِحْبَاطِ", "b": "اليَأْسُ"},
            {"a": "ضِدُّ النُّورِ", "b": "الظَّلَامُ"},
            {"a": "الوَلَدُ ...", "b": "نَشِيطٌ"},
            {"a": "البِنْتُ ...", "b": "نَشِيطَةٌ"},
            {"a": "الطَّالِبَانِ ...", "b": "مُجْتَهِدَانِ"},
            {"a": "مَكَانُ القِصَّةِ", "b": "مَزْرَعَةُ الإِشْرَاقِ"},
        ],
        "builderItems": [
            {"prompt": "رَتِّبْ الجُمْلَةَ الاسْمِيَّةَ (المُبْتَدَأُ + الخَبَرُ) 🇸🇴 Isku xidh jumladda saxda ah:", "tokens": ["الوَلَدُ", "نَشِيطٌ", "فِي", "الصَّفِّ"], "answer": ["الوَلَدُ", "نَشِيطٌ", "فِي", "الصَّفِّ"]},
            {"prompt": "رَتِّبْ الجُمْلَةَ (المُؤَنَّث) 🇸🇴 Qor jumladda dheddigga ah:", "tokens": ["الشَّمْسُ", "سَاطِعَةٌ", "فِي", "السَّمَاءِ"], "answer": ["الشَّمْسُ", "سَاطِعَةٌ", "فِي", "السَّمَاءِ"]},
            {"prompt": "رَتِّبْ الجُمْلَةَ (المُثَنَّى) 🇸🇴 Qor jumladda labada arday:", "tokens": ["الطَّالِبَانِ", "مُجْتَهِدَانِ", "دَائِمًا"], "answer": ["الطَّالِبَانِ", "مُجْتَهِدَانِ", "دَائِمًا"]},
            {"prompt": "رَتِّبْ جُمْلَةَ القِصَّةِ 🇸🇴 Isku hagaaji warkii Biiba:", "tokens": ["سَاعَدَتِ", "السَّيِّدَةُ", "بُومَةُ", "بِيْبَا"], "answer": ["سَاعَدَتِ", "السَّيِّدَةُ", "بُومَةُ", "بِيْبَا"]},
        ],
        "worksheets": [
            {
                "title": "ورقة عمل 1: قصة الدجاج لا يرى في الظلام",
                "subtitle": "من أوراق عمل المدرسة الرسمية — Term 2",
                "items": [
                    {"type": "fill", "q": "1. ضِدُّ كَلِمَةِ «النُّورِ» فِي القِصَّةِ:", "so": "Liddiga iftiinka (الظلام)", "answers": ["الظلام", "الظَّلَام", "الظلامُ"]},
                    {"type": "fill", "q": "2. مَعْنَى كَلِمَةِ «اليَأْسِ» فِي القِصَّةِ:", "so": "Macnaha rajo-beelka (الإحباط)", "answers": ["الإحباط", "الاحباط", "الإحباطُ"]},
                    {"type": "mcq", "q": "3. الثَّمَرَةُ الَّتِي اسْتَخْدَمَتْهَا بِيْبَا فِي إِعْدَادِ الوَلِيمَةِ هِيَ:", "so": "Khudaartii Biiba adeegsatay", "opts": ["الجَزَرُ", "التُّفَّاحُ", "الخِيَارُ"], "ans": 0},
                    {"type": "mcq", "q": "4. كَانَ يَعِيشُ الدَّجَاجُ فِي:", "so": "Halkii digaaggu ku noolaa", "opts": ["الغَابَةِ", "الحَدِيقَةِ", "مَزْرَعَةِ الإِشْرَاقِ"], "ans": 2},
                    {"type": "mcq", "q": "5. سَاعَدَتِ السَّيِّدَةُ بُومَةُ الدَّجَاجَةَ بِيْبَا الصَّغِيرَةَ:", "so": "Sax mise Qalad?", "opts": ["✔ صَحّ", "✖ خَطَأ"], "ans": 0},
                    {"type": "write", "q": "6. لِمَاذَا شَعَرَتْ بِيْبَا بِالإِحْبَاطِ؟", "so": "Sababtii Biiba u niyad-jabtay", "model": "لِأَنَّ الدَّجَاجَ لَا يَسْتَطِيعُ الرُّؤْيَةَ فِي الظَّلَامِ وَكَانَتْ تَتَمَنَّى أَنْ تَرَى فِي الظَّلَامِ."},
                ],
            },
            {
                "title": "ورقة عمل 2: القواعد — مطابقة الخبر للمبتدأ",
                "subtitle": "المذكر والمؤنث والمثنى والجمع",
                "items": [
                    {"type": "mcq", "q": "1. البِنْتُ .............. .", "so": "Dooro khabar dheddig (ة)", "opts": ["مُجْتَهِدٌ", "مُجْتَهِدَةٌ", "مُجْتَهِدُونَ"], "ans": 1},
                    {"type": "mcq", "q": "2. القَمَرُ .............. لَيْلًا.", "so": "القمر waa lab — dooro khabar lab ah", "opts": ["مُنِيرَةٌ", "مُنِيرٌ", "مُنِيرَانِ"], "ans": 1},
                    {"type": "mcq", "q": "3. الطَّالِبَانِ .............. .", "so": "Laba arday — dooro khabar (-ان) leh", "opts": ["نَشِيطٌ", "نَشِيطَانِ", "نَشِيطُونَ"], "ans": 1},
                    {"type": "mcq", "q": "4. المُعَلِّمُونَ .............. .", "so": "Macallimiin badan — dooro khabar (-ون) leh", "opts": ["مُخْلِصُونَ", "مُخْلِصٌ", "مُخْلِصَةٌ"], "ans": 0},
                    {"type": "fill", "q": "5. أَكْمِلْ بِخَبَرٍ مُنَاسِبٍ: الشَّمْسُ .............. . (ساطعة / ساطع)", "so": "الشمس waa dheddig", "answers": ["ساطعة", "سَاطِعَةٌ"]},
                    {"type": "write", "q": "6. اكْتُبْ جُمْلَتَيْنِ يَتَطَابَقُ فِيهِمَا الخَبَرُ مَعَ المُبْتَدَأِ (مُذَكَّر وَمُؤَنَّث):", "so": "Qor hal jumlad lab ah iyo hal jumlad dheddig ah", "model": "1. التِّلْمِيذُ مُهَذَّبٌ.  2. الحَدِيقَةُ جَمِيلَةٌ."},
                ],
            },
        ],
        "practice": [
            {"q": "مَا ضِدُّ كَلِمَةِ «النُّورُ»؟", "opts": ["الضَّوْءُ", "الظَّلَامُ", "النَّهَارُ"], "ans": 1, "exp": "ضد النور هو الظلام. 🇸🇴 Liddiga iftiinka waa mugdi."},
            {"q": "مَا مَعْنَى «الإِحْبَاطُ»؟", "opts": ["الفَرَحُ", "النَّجَاحُ", "اليَأْسُ"], "ans": 2, "exp": "الإحباط يعني اليأس والحزن."},
            {"q": "أَيْنَ تَعِيشُ بِيْبَا؟", "opts": ["مَزْرَعَةِ الإِشْرَاقِ", "الصَّحْرَاءِ", "البَحْرِ"], "ans": 0, "exp": "في مزرعة الإشراق."},
            {"q": "مَنْ سَاعَدَتْ بِيْبَا لِتَرَى فِي الظَّلَامِ؟", "opts": ["الأَسَدُ", "السَّيِّدَةُ بُومَةُ", "الأَرْنَبُ"], "ans": 1, "exp": "السيدة بومة ساعدتها في البحث والقراءة."},
            {"q": "اخْتَرِ الخَبَرَ الصَّحِيحَ: «الوَلَدُ ...»", "opts": ["نَشِيطَةٌ", "نَشِيطٌ", "نَشِيطَاتٌ"], "ans": 1, "exp": "الولد مفرد مذكر ← نشيطٌ."},
            {"q": "اخْتَرِ الخَبَرَ الصَّحِيحَ: «الزَّهْرَةُ ...»", "opts": ["جَمِيلَةٌ", "جَمِيلٌ", "جَمِيلُونَ"], "ans": 0, "exp": "الزهرة مفرد مؤنث ← جميلةٌ."},
            {"q": "اخْتَرِ الخَبَرَ الصَّحِيحَ: «التِّلْمِيذَانِ ...»", "opts": ["ذَكِيٌّ", "ذَكِيَّانِ", "ذَكِيَّةٌ"], "ans": 1, "exp": "التلميذان مثنى مذكر ← ذكيان."},
            {"q": "اخْتَرِ الخَبَرَ الصَّحِيحَ: «الطَّالِبَاتُ ...»", "opts": ["مُتَفَوِّقٌ", "مُتَفَوِّقُونَ", "مُتَفَوِّقَاتٌ"], "ans": 2, "exp": "الطالبات جمع مؤنث ← متفوقاتٌ."},
            {"q": "فِي الجُمْلَةِ «السَّمَاءُ صَافِيَةٌ»، المُبْتَدَأُ هُوَ:", "opts": ["السَّمَاءُ", "صَافِيَةٌ", "لَا يُوجَدُ"], "ans": 0, "exp": "الاسم الذي تبدأ به الجملة هو المبتدأ (السماءُ)."},
            {"q": "مَا المَغْزَى مِنْ قِصَّةِ الدَّجَاجُ لَا يَرَى فِي الظَّلَامِ؟", "opts": ["النَّوْمُ كَثِيرًا", "الحِرْصُ عَلَى القِرَاءَةِ وَالبَحْثِ", "الكَسَلُ"], "ans": 1, "exp": "القراءة والبحث والمثابرة تساعدنا على الحل."},
        ],
        "writtenExam": {
            "title": "الاختبار الشهري (يناير 2027) — اللغة العربية",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "القسم الأول: اختر الإجابة الصحيحة (8 درجات)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. مَا مَعْنَى «الإِحْبَاطُ»؟", "opts": ["السَّعَادَةُ", "اليَأْسُ", "اللَّعِبُ"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "2. الثَّمَرَةُ فِي وَلِيمَةِ بِيْبَا هِيَ:", "opts": ["الجَزَرُ", "المَوْزُ", "العِنَبُ"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "3. «المَدْرَسَةُ ............»", "opts": ["كَبِيرٌ", "كَبِيرَةٌ", "كَبِيرُونَ"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "4. «المُهَنْدِسُونَ ............»", "opts": ["بَارِعُونَ", "بَارِعٌ", "بَارِعَةٌ"], "ans": 0},
                    ],
                },
                {
                    "title": "القسم الثاني: أكمل الفراغ (6 درجات)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. ضِدُّ كَلِمَةِ «النُّورِ» هُوَ:", "answers": ["الظلام", "الظَّلَام"]},
                        {"type": "fill", "marks": 2, "q": "6. أَكْمِلْ بِخَبَرٍ مُطَابِقٍ: البِنْتَانِ ............ (ذَكِيَّتَانِ / ذَكِيٌّ)", "answers": ["ذكيتان", "ذَكِيَّتَانِ"]},
                        {"type": "fill", "marks": 2, "q": "7. أَكْمِلْ بِخَبَرٍ مُطَابِقٍ: الطَّالِبُ ............ (مُجْتَهِدٌ / مُجْتَهِدَةٌ)", "answers": ["مجتهد", "مُجْتَهِدٌ"]},
                    ],
                },
                {
                    "title": "القسم الثالث: أسئلة كتابية (6 درجات)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. لِمَاذَا ذَهَبَتْ بِيْبَا إِلَى السَّيِّدَةِ بُومَةَ؟", "model": "لِتَسْأَلَهَا وَتَتَعَلَّمَ كَيْفَ تَتَمَكَّنُ مِنَ الرُّؤْيَةِ فِي الظَّلَامِ."},
                        {"type": "write", "marks": 3, "q": "9. اكْتُبْ جُمْلَتَيْنِ اسْمِيَّتَيْنِ تُطَبِّقُ فِيهِمَا مُطَابَقَةَ الخَبَرِ لِلْمُبْتَدَأِ (مُفْرَد وَجَمْع):", "model": "1. السَّيَّارَةُ سَرِيعَةٌ.  2. اللَّاعِبُونَ نَشِيطُونَ."},
                    ],
                },
            ],
        },
    },

    # =========================================================================
    # DAY 2 — FRI 15/01/27: UAE SOCIAL STUDIES A
    # =========================================================================
    {
        "id": "sst",
        "term": "term2",
        "title": "الدراسات الاجتماعية (المسار أ)",
        "subtitle": "درس هويتي الوطنية + درس السلع والخدمات",
        "part": "ar",
        "examDate": "Fri 15/01/27",
        "examDateShort": "15 Jan",
        "examDay": "Day 2 • Fri 15 Jan",
        "examOrder": 2,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#0D9488",
        "softBg": "#F0FDFA",
        "border": "#99F6E4",
        "image": "images/img_sst.svg",
        "sticker": {"icon": "🌴", "title": "UAE Heritage Star"},
        "syllabusPills": ["درس هويتي الوطنية", "درس السلع والخدمات"],
        "labType": "sst_sorter",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="15" fill="#0D9488"/><path d="M18 8c-4 5-7 9-7 13a7 7 0 0 0 14 0c0-4-3-8-7-13z" fill="#fff"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card rtl">
            <h3>1. دَرْسُ هَوِيَّتِي الوَطَنِيَّةُ (هَوِيَّتِي إِمَارَاتِيَّةٌ)</h3>
            <ul>
              <li><strong>الهَوِيَّةُ الوَطَنِيَّةُ:</strong> حُبُّ الوَطَنِ وَالدِّفَاعُ عَنْهُ. <span class="so-hint">🇸🇴 Jacaylka iyo difaaca dalka</span></li>
              <li><strong>بِطَاقَةُ الهَوِيَّةِ:</strong> وَثِيقَةٌ فِيهَا اسْمِي وَصُورَتِي. <span class="so-hint">🇸🇴 Kaadhka aqoonsiga (Emirates ID)</span></li>
              <li><strong>جَوَازُ السَّفَرِ:</strong> لِلسَّفَرِ مِنْ دَوْلَةٍ إِلَى أُخْرَى. <span class="so-hint">🇸🇴 Baasaboorka safarka</span></li>
              <li><strong>خُلَاصَةُ القَيْدِ / شَهَادَةُ المِيلَادِ:</strong> سِجِلُّ أَسْمَاءِ الأُسْرَةِ وَتَارِيخُ الوِلَادَةِ. <span class="so-hint">🇸🇴 Buugga qoyska iyo warqadda dhalashada</span></li>
              <li><strong>السَّنَعُ وَالفَوَالَةُ:</strong> الآدَابُ الإِمَارَاتِيَّةُ وَسُفْرَةُ الضِّيَافَةِ، وَهَزُّ الفِنْجَانِ يَعْنِي الِانْتِهَاءَ مِنَ القَهْوَةِ! <span class="so-hint">🇸🇴 Asluubta soo dhawaynta martida</span></li>
            </ul>
          </div>
          <div class="note-card rtl">
            <h3>2. دَرْسُ السِّلَعِ وَالخِدْمَاتِ</h3>
            <ul>
              <li><strong>السِّلَعُ (الأَشْيَاءُ الَّتِي نَشْتَرِيهَا):</strong> نَوْعَانِ: <span class="so-hint">🇸🇴 Alaabta la iibsado</span>
                <br>• <strong>أَسَاسِيَّةٌ:</strong> الخُبْزُ، المَاءُ، الدَّوَاءُ، المَلَابِسُ.
                <br>• <strong>غَيْرُ أَسَاسِيَّةٍ:</strong> الأَلْعَابُ، الحَلْوَى، الهَدَايَا.</li>
              <li><strong>تَخْتَلِفُ السِّلَعُ فِي:</strong> السِّعْرِ، الحَجْمِ، وَالِاسْتِخْدَامِ. <span class="so-hint">🇸🇴 Qiimaha, cabbirka, iyo isticmaalka</span></li>
              <li><strong>الخِدْمَاتُ (أَعْمَالٌ لِمُسَاعَدَتِنَا):</strong> نَوْعَانِ: <span class="so-hint">🇸🇴 Adeegyada bulshada</span>
                <br>• <strong>أَسَاسِيَّةٌ:</strong> التَّعْلِيمُ (المَدَارِسُ)، الصِّحَّةُ (المُسْتَشْفَيَاتُ).
                <br>• <strong>غَيْرُ أَسَاسِيَّةٍ:</strong> الحَدَائِقُ، المُدُنُ التَّرْفِيهِيَّةُ.</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "مَا مَعْنَى الهَوِيَّةِ الوَطَنِيَّةِ؟", "a": "حُبُّ الوَطَنِ وَالدِّفَاعُ عَنْهُ", "speak": "حب الوطن والدفاع عنه", "so": "Jacaylka iyo difaaca dalkaaga."},
            {"q": "وَثِيقَةٌ يُوجَدُ بِهَا اسْمِي وَصُورَتِي:", "a": "بِطَاقَةُ الهَوِيَّةِ", "speak": "بطاقة الهوية", "so": "Kaadhka aqoonsiga (Emirates ID)."},
            {"q": "وَثِيقَةٌ تُسْتَخْدَمُ عِنْدَ السَّفَرِ مِنْ دَوْلَةٍ إِلَى أُخْرَى:", "a": "جَوَازُ السَّفَرِ", "speak": "جواز السفر", "so": "Baasaboorka lagu safro."},
            {"q": "الآدَابُ وَالأَخْلَاقُ وَالسُّلُوكُ الحَسَنُ فِي الإِمَارَاتِ:", "a": "السَّنَعُ", "speak": "السنع", "so": "Dhaqanka iyo asluubta wanaagsan ee Imaaraadka."},
            {"q": "سُفْرَةٌ عَلَيْهَا طَعَامٌ وَشَرَابٌ تُقَدَّمُ لِلضَّيْفِ:", "a": "الفَوَالَةُ", "speak": "الفوالة", "so": "Marti-qaadka cuntada iyo cabbitaanka."},
            {"q": "مَاذَا يَعْنِي هَزُّ الفِنْجَانِ بَعْدَ القَهْوَةِ؟", "a": "انْتَهَى الضَّيْفُ مِنْ شُرْبِ القَهْوَةِ", "speak": "انتهى الضيف من شرب القهوة", "so": "Martigu wuxuu dhammeeyay qaxwaha (kuma rabo mid kale)."},
            {"q": "لُعْبَةٌ تُرَاثِيَّةٌ تُعْصَبُ فِيهَا عَيْنَا الأَطْفَالِ:", "a": "الغُمَيْضَةُ", "speak": "الغميضة", "so": "Ciyaarta indho-qarsiga (dhuumaalaysiga)."},
            {"q": "أَذْكُرُ أَمْثِلَةً عَلَى السِّلَعِ الأَسَاسِيَّةِ:", "a": "الخُبْزُ وَالمَاءُ وَالدَّوَاءُ", "speak": "الخبز والماء والدواء", "so": "Alaabta nolosha daruuriga u ah."},
            {"q": "أَذْكُرُ أَمْثِلَةً عَلَى السِّلَعِ غَيْرِ الأَسَاسِيَّةِ:", "a": "الأَلْعَابُ وَالحَلْوَى", "speak": "الألعاب والحلوى", "so": "Alaabta madadaalada (aan daruuriga ahayn)."},
            {"q": "فِيمَا تَخْتَلِفُ السِّلَعُ؟", "a": "السِّعْرُ وَالحَجْمُ وَالِاسْتِخْدَامُ", "speak": "السعر والحجم والاستخدام", "so": "Qiimaha, cabbirka, iyo sida loo isticmaalo."},
            {"q": "مِنَ الخِدْمَاتِ الأَسَاسِيَّةِ:", "a": "التَّعْلِيمُ وَالصِّحَّةُ", "speak": "التعليم والصحة", "so": "Waxbarashada iyo caafimaadka."},
            {"q": "مِنَ الخِدْمَاتِ غَيْرِ الأَسَاسِيَّةِ:", "a": "الحَدَائِقُ وَالمُدُنُ التَّرْفِيهِيَّةُ", "speak": "الحدائق والمدن الترفيهية", "so": "Beeraha nasashada iyo goobaha ciyaaraha."},
        ],
        "memoryPairs": [
            {"a": "لِلسَّفَرِ بَيْنَ الدُّوَلِ", "b": "جَوَازُ السَّفَرِ"},
            {"a": "الآدَابُ وَالأَخْلَاقُ", "b": "السَّنَعُ"},
            {"a": "سُفْرَةُ الضِّيَافَةِ", "b": "الفَوَالَةُ"},
            {"a": "سِلْعَةٌ أَسَاسِيَّةٌ", "b": "الخُبْزُ وَالمَاءُ"},
            {"a": "خِدْمَةٌ أَسَاسِيَّةٌ", "b": "التَّعْلِيمُ وَالصِّحَّةُ"},
            {"a": "خِدْمَةٌ تَرْفِيهِيَّةٌ", "b": "الحَدَائِقُ"},
        ],
        "builderItems": [
            {"prompt": "رَتِّبْ خُطُوَاتِ إِكْرَامِ الضَّيْفِ 🇸🇴 Tallaabooyinka soo dhawaynta martida:", "tokens": ["التَّرْحِيبُ", "تَقْدِيمُ القَهْوَةِ", "الفَوَالَةُ", "التَّبَخُّرُ"], "answer": ["التَّرْحِيبُ", "تَقْدِيمُ القَهْوَةِ", "الفَوَالَةُ", "التَّبَخُّرُ"]},
            {"prompt": "كَوِّنْ جُمْلَةَ السِّلَعِ 🇸🇴 Alaabtu maxay ku kala duwan tahay?", "tokens": ["تَخْتَلِفُ السِّلَعُ", "فِي السِّعْرِ", "وَالحَجْمِ", "وَالِاسْتِخْدَامِ"], "answer": ["تَخْتَلِفُ السِّلَعُ", "فِي السِّعْرِ", "وَالحَجْمِ", "وَالِاسْتِخْدَامِ"]},
            {"prompt": "كَوِّنْ تَعْرِيفَ الهَوِيَّةِ 🇸🇴 Macnaha waddaniyadda:", "tokens": ["الهَوِيَّةُ الوَطَنِيَّةُ", "حُبُّ الوَطَنِ", "وَالدِّفَاعُ عَنْهُ"], "answer": ["الهَوِيَّةُ الوَطَنِيَّةُ", "حُبُّ الوَطَنِ", "وَالدِّفَاعُ عَنْهُ"]},
            {"prompt": "رَتِّبْ جُمْلَةَ الخِدْمَاتِ 🇸🇴 Adeegyada asaasiga ah:", "tokens": ["التَّعْلِيمُ", "وَالصِّحَّةُ", "خِدْمَاتٌ", "أَسَاسِيَّةٌ"], "answer": ["التَّعْلِيمُ", "وَالصِّحَّةُ", "خِدْمَاتٌ", "أَسَاسِيَّةٌ"]},
        ],
        "worksheets": [
            {
                "title": "ورقة عمل 1: هويتي إماراتية",
                "subtitle": "الوثائق الرسمية، السنع، والألعاب الشعبية",
                "items": [
                    {"type": "fill", "q": "1. وَثِيقَةٌ يُوجَدُ بِهَا اسْمِي وَصُورَتِي:", "so": "Kaadhka aqoonsiga", "answers": ["بطاقة الهوية", "الهوية"]},
                    {"type": "fill", "q": "2. وَثِيقَةٌ تُسْتَخْدَمُ عِنْدَ السَّفَرِ مِنْ دَوْلَةٍ إِلَى أُخْرَى:", "so": "Baasaboorka", "answers": ["جواز السفر", "الجواز"]},
                    {"type": "fill", "q": "3. الآدَابُ وَالأَخْلَاقُ وَالسُّلُوكُ الحَسَنُ:", "so": "Dhaqanka iyo asluubta", "answers": ["السنع", "السَّنَع"]},
                    {"type": "fill", "q": "4. سُفْرَةٌ عَلَيْهَا طَعَامٌ وَشَرَابٌ تُقَدَّمُ لِلضَّيْفِ:", "so": "Marti-qaadka", "answers": ["الفوالة", "الفَوَالَة"]},
                    {"type": "mcq", "q": "5. مَا مَعْنَى هَزِّ الضَّيْفِ لِلْفِنْجَانِ؟", "so": "Maxay ka dhigan tahay ruxitaanka koobka qaxwaha?", "opts": ["يُرِيدُ المَزِيدَ", "انْتَهَى مِنْ شُرْبِ القَهْوَةِ"], "ans": 1},
                    {"type": "write", "q": "6. مَا اسْمُ الوَثِيقَةِ الَّتِي يَحْصُلُ عَلَيْهَا المَوْلُودُ الجَدِيدُ؟ وَأَيْنَ تُكْتَبُ أَسْمَاءُ الأُسْرَةِ؟", "so": "Shahaadada dhalashada & buugga qoyska", "model": "المَوْلُودُ: شَهَادَةُ المِيلَادِ. أَسْمَاءُ الأُسْرَةِ: خُلَاصَةُ القَيْدِ."},
                ],
            },
            {
                "title": "ورقة عمل 2: السلع والخدمات",
                "subtitle": "أساسية وغير أساسية",
                "items": [
                    {"type": "mcq", "q": "1. «الخُبْزُ وَالمَاءُ» مِنْ:", "so": "Biyo & rooti waa daruuri", "opts": ["السِّلَعِ الأَسَاسِيَّةِ", "السِّلَعِ غَيْرِ الأَسَاسِيَّةِ"], "ans": 0},
                    {"type": "mcq", "q": "2. «الحَدَائِقُ وَالمُدُنُ التَّرْفِيهِيَّةُ» مِنْ:", "so": "Goobaha madadaalada", "opts": ["الخِدْمَاتِ الأَسَاسِيَّةِ", "الخِدْمَاتِ غَيْرِ الأَسَاسِيَّةِ"], "ans": 1},
                    {"type": "mcq", "q": "3. «المَدَارِسُ وَالمُسْتَشْفَيَاتُ» مِنْ:", "so": "Waxbarasho & caafimaad", "opts": ["الخِدْمَاتِ الأَسَاسِيَّةِ", "السِّلَعِ التَّرْفِيهِيَّةِ"], "ans": 0},
                    {"type": "fill", "q": "4. السِّلَعُ نَوْعَانِ: أَسَاسِيَّةٌ وَ ................ .", "so": "Nooca labaad ee alaabta", "answers": ["غير أساسية", "غير اساسية", "غَيْرُ أَسَاسِيَّةٍ"]},
                    {"type": "write", "q": "5. اذْكُرْ ثَلَاثَةَ أَشْيَاءَ تَخْتَلِفُ فِيهَا السِّلَعُ:", "so": "3 wax oo alaabtu ku kala duwan tahay", "model": "تَخْتَلِفُ السِّلَعُ فِي: السِّعْرِ، وَالحَجْمِ، وَالِاسْتِخْدَامِ."},
                ],
            },
        ],
        "practice": [
            {"q": "وَثِيقَةٌ تُسْتَخْدَمُ لِلسَّفَرِ بَيْنَ الدُّوَلِ:", "opts": ["بِطَاقَةُ الهَوِيَّةِ", "جَوَازُ السَّفَرِ", "الرُّخْصَةُ"], "ans": 1, "exp": "جواز السفر يستخدم للسفر بين الدول."},
            {"q": "مَا مَعْنَى «السَّنَعُ»؟", "opts": ["اللُّعْبَةُ", "الآدَابُ وَالأَخْلَاقُ الحَسَنَةُ", "المَلَابِسُ"], "ans": 1, "exp": "السنع هو السلوك والآداب الإماراتية الحسنة."},
            {"q": "سُفْرَةُ الضِّيَافَةِ تُسَمَّى:", "opts": ["الفَوَالَةَ", "المَزْرَعَةَ", "الغُمَيْضَةَ"], "ans": 0, "exp": "الفوالة هي الطعام والشراب المقدم للضيف."},
            {"q": "لُعْبَةٌ شَعْبِيَّةٌ تُعْصَبُ فِيهَا العَيْنَانِ:", "opts": ["الصَّقْلَةُ", "الغُمَيْضَةُ", "التِّيلَةُ"], "ans": 1, "exp": "الغميضة لعبة تعصب فيها عينا الطفل."},
            {"q": "هَزُّ الفِنْجَانِ يَعْنِي:", "opts": ["أُرِيدُ المَزِيدَ", "انْتَهَيْتُ مِنْ شُرْبِ القَهْوَةِ", "أُرِيدُ المَاءَ"], "ans": 1, "exp": "يعني اكتفى الضيف وانتهى."},
            {"q": "أَيٌّ مِمَّا يَلِي سِلْعَةٌ أَسَاسِيَّةٌ؟", "opts": ["الحَلْوَى", "الدَّوَاءُ", "الأَلْعَابُ"], "ans": 1, "exp": "الدواء ضروري للصحة فهو سلعة أساسية."},
            {"q": "أَيٌّ مِمَّا يَلِي سِلْعَةٌ غَيْرُ أَسَاسِيَّةٍ؟", "opts": ["المَاءُ", "الخُبْزُ", "الأَلْعَابُ الإِلِكْتُرُونِيَّةُ"], "ans": 2, "exp": "الألعاب سلعة غير أساسية."},
            {"q": "التَّعْلِيمُ وَالصِّحَّةُ هُمَا:", "opts": ["خِدْمَاتٌ أَسَاسِيَّةٌ", "سِلَعٌ غَيْرُ أَسَاسِيَّةٍ", "أَلْعَابٌ"], "ans": 0, "exp": "المدارس والمستشفيات خدمات أساسية."},
            {"q": "المُدُنُ التَّرْفِيهِيَّةُ تُعَدُّ مِنْ:", "opts": ["الخِدْمَاتِ الأَسَاسِيَّةِ", "الخِدْمَاتِ غَيْرِ الأَسَاسِيَّةِ", "الوثائق"], "ans": 1, "exp": "الترفيه خدمة غير أساسية."},
            {"q": "الوَثِيقَةُ الَّتِي تُثْبِتُ وِلَادَةَ الطِّفْلِ:", "opts": ["جَوَازُ السَّفَرِ", "شَهَادَةُ المِيلَادِ", "الفَوَالَةُ"], "ans": 1, "exp": "شهادة الميلاد تُصدر للمولود الجديد."},
        ],
        "writtenExam": {
            "title": "الاختبار الشهري (يناير 2027) — الدراسات الاجتماعية",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "القسم الأول: اختر الإجابة الصحيحة (8 درجات)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. لِلسَّفَرِ إِلَى دَوْلَةٍ أُخْرَى نَحْتَاجُ إِلَى:", "opts": ["جَوَازِ السَّفَرِ", "الفَوَالَةِ", "اللُّعْبَةِ"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "2. حُبُّ الوَطَنِ وَالدِّفَاعُ عَنْهُ هُوَ:", "opts": ["السِّلْعَةُ", "الهَوِيَّةُ الوَطَنِيَّةُ", "الحَدِيقَةُ"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "3. «المُسْتَشْفَى» يُقَدِّمُ:", "opts": ["خِدْمَةً صِحِّيَّةً أَسَاسِيَّةً", "سِلْعَةً غَيْرَ أَسَاسِيَّةٍ", "لُعْبَةً شَعْبِيَّةً"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "4. «الحَلْوَى» هِيَ:", "opts": ["سِلْعَةٌ أَسَاسِيَّةٌ", "سِلْعَةٌ غَيْرُ أَسَاسِيَّةٍ", "خِدْمَةٌ"], "ans": 1},
                    ],
                },
                {
                    "title": "القسم الثاني: أكمل الفراغ (6 درجات)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. وَثِيقَةٌ فِيهَا اسْمِي وَصُورَتِي:", "answers": ["بطاقة الهوية", "الهوية"]},
                        {"type": "fill", "marks": 2, "q": "6. سُفْرَةُ الضِّيَافَةِ الإِمَارَاتِيَّةِ تُسَمَّى:", "answers": ["الفوالة", "الفَوَالَة"]},
                        {"type": "fill", "marks": 2, "q": "7. الآدَابُ وَالسُّلُوكُ الحَسَنُ فِي الإِمَارَاتِ:", "answers": ["السنع", "السَّنَع"]},
                    ],
                },
                {
                    "title": "القسم الثالث: أسئلة كتابية (6 درجات)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. اذْكُرْ مِثَالَيْنِ لِلسِّلَعِ الأَسَاسِيَّةِ وَمِثَالَيْنِ لِلْخِدْمَاتِ الأَسَاسِيَّةِ:", "model": "السلع الأساسية: الخبز والماء والدواء. الخدمات الأساسية: التعليم والصحة."},
                        {"type": "write", "marks": 3, "q": "9. اكْتُبْ خُطُوَاتِ إِكْرَامِ الضَّيْفِ فِي الإِمَارَاتِ (3 خُطُوَات):", "model": "1- الترحيب والسلام. 2- تقديم القهوة والفوالة. 3- التبخر وتوديع الضيف بلطف."},
                    ],
                },
            ],
        },
    },

    # =========================================================================
    # DAY 3 — MON 18/01/27: MATHEMATICS
    # =========================================================================
    {
        "id": "math",
        "term": "term2",
        "title": "Mathematics",
        "subtitle": "Ch. 5: Multiplication (incl. Number Line) + Ch. 12: Data Handling",
        "part": "en",
        "examDate": "Mon 18/01/27",
        "examDateShort": "18 Jan",
        "examDay": "Day 3 • Mon 18 Jan",
        "examOrder": 3,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#2563EB",
        "softBg": "#EFF6FF",
        "border": "#BFDBFE",
        "image": "images/img_math.jpg",
        "sticker": {"icon": "🐸", "title": "Math Hopper Hero"},
        "syllabusPills": ["Ch. 5: Multiplication", "Number Line", "Ch. 12: Data Handling"],
        "labType": "math_lab",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="4" width="12" height="12" rx="3" fill="#2563EB"/><rect x="20" y="4" width="12" height="12" rx="3" fill="#60A5FA"/><rect x="4" y="20" width="12" height="12" rx="3" fill="#60A5FA"/><rect x="20" y="20" width="12" height="12" rx="3" fill="#1D4ED8"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Ch. 5: Multiplication Basics <button class="play-btn" onclick="speakKey('jan27_math_basics')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Repeated Addition:</strong> <code>4 &times; 3 = 3 + 3 + 3 + 3 = 12</code>. <span class="so-hint">🇸🇴 Isku-dhufasho waa isugayn soo noqnoqota</span></li>
              <li><strong>Factors &amp; Product:</strong> In <code>4 &times; 3 = 12</code>, <code>4</code> &amp; <code>3</code> are <em>factors</em>; <code>12</code> is the <em>product</em>. <span class="so-hint">🇸🇴 Factors = la isku dhufto; Product = natiijada</span></li>
              <li><strong>Properties:</strong> Order (<code>3&times;6 = 6&times;3</code>) &bull; Zero (<code>8&times;0 = 0</code>) &bull; One (<code>7&times;1 = 7</code>). <span class="so-hint">🇸🇴 Xeerarka eberka, kowda, iyo kala beddelka</span></li>
              <li><strong>Number Line:</strong> Equal jumps starting at <code>0</code>! Example: <code>3 jumps of 4 = 12</code>. <span class="so-hint">🇸🇴 Booddooyin isla eg oo laga bilaabo eber</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. 2-Digit &times; 1-Digit &amp; Ch. 12: Data Handling</h3>
            <ul>
              <li><strong>Without Regrouping:</strong> <code>32 &times; 3</code> &rarr; Ones: <code>2&times;3=6</code>, Tens: <code>3&times;3=9</code> &rarr; <strong>96</strong>. <span class="so-hint">🇸🇴 Gudbin la'aan</span></li>
              <li><strong>With Regrouping:</strong> <code>18 &times; 4</code> &rarr; Ones: <code>8&times;4=32</code> (write 2, carry 3), Tens: <code>1&times;4+3=7</code> &rarr; <strong>72</strong>. <span class="so-hint">🇸🇴 Gudbin leh (carry-over)</span></li>
              <li><strong>Sorting by 1 Attribute:</strong> Group items by ONE feature (e.g., <em>only Color</em> OR <em>only Shape</em>). <span class="so-hint">🇸🇴 U kala soocid hal sifo</span></li>
              <li><strong>Sorting by &gt;1 Attribute:</strong> Group by TWO+ features (e.g., <em>Red AND Circle</em>, or <em>Big AND Blue</em>). <span class="so-hint">🇸🇴 U kala soocid laba sifo ama ka badan</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "What is 4 + 4 + 4 written as multiplication?", "a": "3 × 4 = 12", "speak": "3 times 4 equals 12", "so": "Saddex jeer oo afar ah waa 12."},
            {"q": "In 6 × 5 = 30, what are 6 and 5 called?", "a": "Factors", "speak": "Factors", "so": "Labada tiro ee la isku dhufto waxaa la dhahaa Factors."},
            {"q": "In 6 × 5 = 30, what is 30 called?", "a": "Product", "speak": "Product", "so": "Jawaabta isku-dhufashada waxaa la dhahaa Product."},
            {"q": "Zero Property: What is 9 × 0?", "a": "0", "speak": "Zero", "so": "Tiro kasta oo eber lagu dhufto waa eber."},
            {"q": "Property of 1: What is 14 × 1?", "a": "14", "speak": "Fourteen", "so": "Tiro kasta oo kow lagu dhufto waa isla iyadii."},
            {"q": "Order Property: 3 × 7 equals what?", "a": "7 × 3 = 21", "speak": "7 times 3 equals 21", "so": "Kala beddelidda tirada natiijada ma beddesho."},
            {"q": "Number Line: 4 jumps of 5 starting at 0 lands on?", "a": "20", "speak": "Twenty", "so": "Afar booddo oo min 5 ah = 5, 10, 15, 20."},
            {"q": "Without Regrouping: 32 × 3 = ?", "a": "96", "speak": "Ninety-six", "so": "2×3=6 iyo 3×3=9 → 96."},
            {"q": "With Regrouping: 24 × 3 = ?", "a": "72", "speak": "Seventy-two", "so": "4×3=12 (qor 2, gudbi 1); 2×3+1=7 → 72."},
            {"q": "With Regrouping: 18 × 4 = ?", "a": "72", "speak": "Seventy-two", "so": "8×4=32 (qor 2, gudbi 3); 1×4+3=7 → 72."},
            {"q": "Data Handling: Sorting red vs. blue balls uses how many attributes?", "a": "1 attribute (Color)", "speak": "One attribute: Color", "so": "Hal sifo kaliya: midabka."},
            {"q": "Data Handling: Sorting BIG RED circles vs. SMALL BLUE squares uses?", "a": "More than 1 attribute (Size, Color & Shape)", "speak": "More than one attribute", "so": "Laba sifo ama ka badan isku mar."},
        ],
        "memoryPairs": [
            {"a": "3 + 3 + 3 + 3", "b": "4 × 3 = 12"},
            {"a": "Factors × Factors", "b": "Product"},
            {"a": "18 × 0", "b": "0"},
            {"a": "32 × 3", "b": "96"},
            {"a": "24 × 3", "b": "72"},
            {"a": "Red + Circle", "b": "2 Attributes"},
        ],
        "builderItems": [
            {"prompt": "Build the Number Line jump equation for 3 jumps of 5 🇸🇴 Dhis xisaabta booddooyinka:", "tokens": ["3", "×", "5", "=", "15"], "answer": ["3", "×", "5", "=", "15"]},
            {"prompt": "Build the Order Property rule 🇸🇴 Dhis xeerka kala beddelka:", "tokens": ["4 × 6", "=", "6 × 4", "=", "24"], "answer": ["4 × 6", "=", "6 × 4", "=", "24"]},
            {"prompt": "Build the repeated addition for 4 × 2 🇸🇴 Isku-darka soo noqnoqda:", "tokens": ["2 + 2", "+", "2 + 2", "=", "8"], "answer": ["2 + 2", "+", "2 + 2", "=", "8"]},
            {"prompt": "Build a Data Handling sentence 🇸🇴 U kala soocidda 2 sifo:", "tokens": ["Big Red Circle", "uses", "more than", "1 attribute"], "answer": ["Big Red Circle", "uses", "more than", "1 attribute"]},
        ],
        "worksheets": [
            {
                "title": "WS 1: Repeated Addition, Properties & Number Line",
                "subtitle": "Ch. 5 Multiplication — Level 1",
                "items": [
                    {"type": "fill", "q": "1. Each pole has 3 lights. 4 poles = 3 + 3 + 3 + 3 = ____ lights (4 × 3).", "so": "Isku dar afarta 3 ama ku dhufo 4 × 3", "answers": ["12"]},
                    {"type": "fill", "q": "2. Skip counting on a number line by 5s: 0 → 5 → 10 → ____ → 20 → 25.", "so": "Tirada u dhexaysa 10 iyo 20 (shan-shan)", "answers": ["15"]},
                    {"type": "mcq", "q": "3. On a number line, 6 equal jumps of 2 land on:", "so": "Lix booddo oo min 2 ah", "opts": ["8", "10", "12", "14"], "ans": 2},
                    {"type": "mcq", "q": "4. True or False: 4 × 0 = 4", "so": "Tiro × 0 mar walba waa 0", "opts": ["True", "False"], "ans": 1},
                    {"type": "fill", "q": "5. In 7 × 4 = 28, the product is ____.", "so": "Natiijada (Product)", "answers": ["28"]},
                    {"type": "fill", "q": "6. Fill in: 9 × ____ = 9 (Property of 1).", "so": "Xeerka kowda", "answers": ["1"]},
                ],
            },
            {
                "title": "WS 2: 2-Digit × 1-Digit & Multiplication Stories",
                "subtitle": "Without & With Regrouping",
                "items": [
                    {"type": "fill", "q": "1. Without regrouping: 32 × 3 = ____", "so": "2×3=6, 3×3=9", "answers": ["96"]},
                    {"type": "fill", "q": "2. Without regrouping: 21 × 4 = ____", "so": "1×4=4, 2×4=8", "answers": ["84"]},
                    {"type": "fill", "q": "3. With regrouping: 46 × 2 = ____", "so": "6×2=12 (gudbi 1), 4×2+1=9", "answers": ["92"]},
                    {"type": "fill", "q": "4. With regrouping: 24 × 3 = ____", "so": "4×3=12 (gudbi 1), 2×3+1=7", "answers": ["72"]},
                    {"type": "fill", "q": "5. A school arranges 4 rows with 18 chairs in each row. Total chairs = ____", "so": "Ku dhufo 18 × 4", "answers": ["72"]},
                    {"type": "write", "q": "6. Mary is 12 years old. Her grandmother is 6 times her age. Show working and answer:", "so": "Ku dhufo 12 × 6", "model": "12 × 6 = 72 years old (2×6=12 write 2 carry 1; 1×6+1=7)."},
                ],
            },
            {
                "title": "WS 3: Ch. 12 — Data Handling (Sorting by 1 & >1 Attribute)",
                "subtitle": "Color, Shape & Size Sorting",
                "items": [
                    {"type": "mcq", "q": "1. Sorting shapes into [Circles] and [Squares] is sorting by:", "so": "Hal sifo: qaabka", "opts": ["1 attribute (Shape)", "2 attributes (Shape & Size)", "Color only"], "ans": 0},
                    {"type": "mcq", "q": "2. Sorting toys into [Small Red Cars] vs [Big Blue Cars] is sorting by:", "so": "Cabbir + Midab = ka badan 1 sifo", "opts": ["1 attribute", "More than 1 attribute"], "ans": 1},
                    {"type": "fill", "q": "3. From [🔴 🔵 🔴 🟢 🔴 🔵], how many RED circles are there?", "so": "Tiri kuwa cas ee ku jira liiska", "answers": ["3"]},
                    {"type": "mcq", "q": "4. Which shape matches BOTH attributes: (Blue AND Star)?", "so": "Dooro xiddig buluug ah", "opts": ["🔴 Red Circle", "⭐ Yellow Star", "🔵 Blue Circle", "🔷 Blue Star"], "ans": 3},
                    {"type": "write", "q": "5. Name TWO attributes you can use to sort apples and bananas together:", "so": "Qor laba sifo (midab iyo qaab/cabbir)", "model": "Color (red/yellow), Shape (round/curved), or Size (big/small)."},
                ],
            },
        ],
        "practice": [
            {"q": "Which repeated addition equals 4 × 5?", "opts": ["4 + 5", "5 + 5 + 5 + 5", "4 + 4 + 4"], "ans": 1, "exp": "4 groups of 5 = 5+5+5+5 = 20."},
            {"q": "In 8 × 3 = 24, what is 24?", "opts": ["Factor", "Product", "Sum"], "ans": 1, "exp": "The answer to multiplication is the product."},
            {"q": "What is 15 × 0?", "opts": ["15", "1", "0"], "ans": 2, "exp": "Zero property: any number × 0 = 0."},
            {"q": "On a number line, 5 jumps of 4 lands on:", "opts": ["9", "16", "20"], "ans": 2, "exp": "0→4→8→12→16→20."},
            {"q": "Solve: 33 × 3 = ?", "opts": ["66", "99", "39"], "ans": 1, "exp": "Without regrouping: 3×3=9, 3×3=9 → 99."},
            {"q": "Solve: 16 × 4 = ?", "opts": ["44", "54", "64"], "ans": 2, "exp": "6×4=24 (carry 2), 1×4+2=6 → 64."},
            {"q": "2 dozen eggs = ? (1 dozen = 12)", "opts": ["14", "24", "20"], "ans": 1, "exp": "2 × 12 = 24 eggs."},
            {"q": "Putting green items in Box A and yellow items in Box B sorts by:", "opts": ["1 attribute (Color)", "2 attributes", "3 attributes"], "ans": 0, "exp": "Only color is used = 1 attribute."},
            {"q": "Choosing ONLY 'Big Green Triangles' uses how many attributes?", "opts": ["1", "2", "3 (Size, Color, Shape)"], "ans": 2, "exp": "Size + Color + Shape = 3 attributes!"},
            {"q": "Which fact equals 48?", "opts": ["6 × 7", "6 × 8", "5 × 9"], "ans": 1, "exp": "6 × 8 = 48."},
        ],
        "writtenExam": {
            "title": "January 2027 Monthly Test — Mathematics",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "Section A: Multiple Choice (8 marks)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. What is 5 × 4 on a number line?", "opts": ["15", "20", "25"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "2. In 3 × 9 = 27, 3 and 9 are called:", "opts": ["Factors", "Products", "Differences"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "3. Sorting buttons into 'Large & Blue' vs 'Small & Red' uses:", "opts": ["1 attribute", "More than 1 attribute"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "4. True or False: 7 × 0 = 0", "opts": ["True", "False"], "ans": 0},
                    ],
                },
                {
                    "title": "Section B: Calculate & Type (6 marks)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. Without regrouping: 23 × 3 = ____", "answers": ["69"]},
                        {"type": "fill", "marks": 2, "q": "6. With regrouping: 24 × 3 = ____", "answers": ["72"]},
                        {"type": "fill", "marks": 2, "q": "7. Repeated addition: 6 + 6 + 6 = ____ × 6 = 18", "answers": ["3"]},
                    ],
                },
                {
                    "title": "Section C: Word Problems & Data Handling (6 marks)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. There are 4 rows with 18 chairs in each row. How many chairs altogether?", "model": "18 × 4 = 72 chairs."},
                        {"type": "write", "marks": 3, "q": "9. Explain the difference between sorting by ONE attribute and sorting by MORE THAN ONE attribute with an example:", "model": "One attribute uses 1 feature (e.g., all red items). More than one uses 2+ features together (e.g., big red circles)."},
                    ],
                },
            ],
        },
    },

    # =========================================================================
    # DAY 4 — TUE 19/01/27: FRENCH (2ND LANGUAGE)
    # =========================================================================
    {
        "id": "french",
        "term": "term2",
        "title": "French (2nd Lang)",
        "subtitle": "le verbe avoir • exprimer les sentiments • les couleurs",
        "part": "en",
        "examDate": "Tue 19/01/27",
        "examDateShort": "19 Jan",
        "examDay": "Day 4 • Tue 19 Jan",
        "examOrder": 4,
        "rtl": False,
        "lang": "fr-FR",
        "voice": "fr-FR-DeniseNeural",
        "color": "#EC4899",
        "softBg": "#FDF2F8",
        "border": "#FBCFE8",
        "image": "images/img_french.svg",
        "sticker": {"icon": "🎨", "title": "French Color Artist"},
        "syllabusPills": ["le verbe avoir", "les sentiments", "les couleurs"],
        "labType": "french_colors",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="15" fill="#EC4899"/><circle cx="13" cy="14" r="3" fill="#FEF08A"/><circle cx="22" cy="13" r="3" fill="#93C5FD"/><circle cx="21" cy="23" r="3" fill="#86EFAC"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Le verbe « avoir » (to have) <button class="play-btn" onclick="speakKey('jan27_fr_avoir')">🔊 Écouter</button></h3>
            <ul>
              <li><strong>J'ai</strong> (I have) &bull; <strong>Tu as</strong> (you have) <span class="so-hint">🇸🇴 Waan leeyahay / Waad leedahay</span></li>
              <li><strong>Il / Elle a</strong> (he / she has) <span class="so-hint">🇸🇴 Wuu / Way leedahay</span></li>
              <li><strong>Nous avons</strong> (we have) &bull; <strong>Vous avez</strong> (you all have)</li>
              <li><strong>Ils / Elles ont</strong> (they have) <span class="so-hint">🇸🇴 Way leeyihiin</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Exprimer les sentiments <button class="play-btn" onclick="speakKey('jan27_fr_sentiments')">🔊 Écouter</button></h3>
            <ul>
              <li><strong>Avec « avoir »:</strong> J'ai <em>faim</em> (gaajo), <em>soif</em> (harraad), <em>chaud</em> (kulayl), <em>froid</em> (qabow), <em>sommeil</em> (hurdo), <em>mal</em> (xanuun).</li>
              <li><strong>Avec « être »:</strong> Je suis <em>content(e)</em> (faraxsan), <em>triste</em> (murugaysan), <em>calme</em> (deggan), <em>fatigué(e)</em> (daallan), <em>malade</em> (buka), <em>jaloux(se)</em> (xaasid).</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "J'___ une gomme. (avoir)", "a": "J'ai", "speak": "J'ai une gomme.", "so": "Waxaan haystaa tirtire."},
            {"q": "Nous ___ des cartables. (avoir)", "a": "Nous avons", "speak": "Nous avons des cartables.", "so": "Waxaan leenahay shandado."},
            {"q": "Ils ___ des trousses vertes. (avoir)", "a": "Ils ont", "speak": "Ils ont des trousses vertes.", "so": "Waxay haystaan sanduuqyo qalin cagaaran."},
            {"q": "J'ai faim = ?", "a": "I am hungry", "speak": "J'ai faim.", "so": "Waan gaajoonayaa."},
            {"q": "J'ai soif = ?", "a": "I am thirsty", "speak": "J'ai soif.", "so": "Waan harraadsanahay."},
            {"q": "J'ai sommeil = ?", "a": "I am sleepy", "speak": "J'ai sommeil.", "so": "Hurdadaa i haysa."},
            {"q": "J'ai chaud / J'ai froid", "a": "I am hot / I am cold", "speak": "J'ai chaud. J'ai froid.", "so": "Waan kululahay / Waan qabow ahay."},
            {"q": "Je suis content = ?", "a": "I am happy", "speak": "Je suis content.", "so": "Waan faraxsanahay."},
            {"q": "Je suis triste = ?", "a": "I am sad", "speak": "Je suis triste.", "so": "Waan murugaysanahay."},
            {"q": "Je suis fatigué = ?", "a": "I am tired", "speak": "Je suis fatigué.", "so": "Waan daallan ahay."},
            {"q": "Une gomme (blanc) → ?", "a": "blanche", "speak": "Une gomme blanche.", "so": "Dheddig: blanc wuxuu noqdaa blanche (cad)."},
            {"q": "Une robe (vert) → ?", "a": "verte", "speak": "Une robe verte.", "so": "Dheddig: vert wuxuu noqdaa verte (cagaar)."},
        ],
        "memoryPairs": [
            {"a": "J'ai faim", "b": "I am hungry"},
            {"a": "J'ai soif", "b": "I am thirsty"},
            {"a": "Je suis content", "b": "I am happy"},
            {"a": "Je suis triste", "b": "I am sad"},
            {"a": "blanc (féminin)", "b": "blanche"},
            {"a": "Ils / Elles + avoir", "b": "ont"},
        ],
        "builderItems": [
            {"prompt": "Put in order: I have an apple 🇸🇴 Isku hagaaji jumladda:", "tokens": ["J'", "ai", "une", "pomme."], "answer": ["J'", "ai", "une", "pomme."]},
            {"prompt": "Put in order: He has a green book 🇸🇴 Buug cagaaran:", "tokens": ["Il", "a", "un", "livre", "vert."], "answer": ["Il", "a", "un", "livre", "vert."]},
            {"prompt": "Put in order: We have pencil cases 🇸🇴:", "tokens": ["Nous", "avons", "des", "trousses."], "answer": ["Nous", "avons", "des", "trousses."]},
            {"prompt": "Put in order: I am very happy 🇸🇴:", "tokens": ["Je", "suis", "très", "content."], "answer": ["Je", "suis", "très", "content."]},
        ],
        "worksheets": [
            {
                "title": "Fiche 1 (Week 24): Le Verbe Avoir & Les Couleurs",
                "subtitle": "Complétez, l'intrus & accord des couleurs",
                "items": [
                    {"type": "fill", "q": "1. J'______ une gomme.", "so": "avoir la socda J'", "answers": ["ai"]},
                    {"type": "fill", "q": "2. Nous ______ des cartables.", "so": "avoir la socda Nous", "answers": ["avons"]},
                    {"type": "fill", "q": "3. Ils ______ des trousses vertes.", "so": "avoir la socda Ils", "answers": ["ont"]},
                    {"type": "mcq", "q": "4. Trouvez l'intrus: vert – rouge – orange – un livre", "so": "Midka aan midabka ahayn", "opts": ["vert", "rouge", "orange", "un livre"], "ans": 3},
                    {"type": "fill", "q": "5. Accord: une gomme (blanc) → ______", "so": "Dheddig: blanc → blanche", "answers": ["blanche"]},
                    {"type": "fill", "q": "6. Accord: une robe (vert) → ______", "so": "Dheddig: vert → verte", "answers": ["verte"]},
                    {"type": "write", "q": "7. Remettez dans l'ordre: livre / un / Il / a / vert / .", "so": "Isku hagaaji jumladda", "model": "Il a un livre vert."},
                ],
            },
            {
                "title": "Fiche 2: Exprimer les Sentiments",
                "subtitle": "J'ai... & Je suis...",
                "items": [
                    {"type": "mcq", "q": "1. « J'ai sommeil » means:", "so": "Dareenka hurdada", "opts": ["I am hungry", "I am sleepy", "I am happy"], "ans": 1},
                    {"type": "mcq", "q": "2. « J'ai froid » means:", "so": "Dareenka qabowga", "opts": ["I am cold", "I am hot", "I am sick"], "ans": 0},
                    {"type": "mcq", "q": "3. « Je suis malade » means:", "so": "Dareenka xanuunka", "opts": ["I am calm", "I am sad", "I am sick"], "ans": 2},
                    {"type": "fill", "q": "4. Vous ______ des cahiers verts. (avoir)", "so": "avoir la socda Vous", "answers": ["avez"]},
                    {"type": "fill", "q": "5. Tu ______ une banane. (avoir)", "so": "avoir la socda Tu", "answers": ["as"]},
                    {"type": "write", "q": "6. Écrivez une phrase avec « Je suis » et une phrase avec « J'ai »:", "so": "Qor laba jumladood", "model": "1. Je suis content.  2. J'ai un stylo bleu."},
                ],
            },
        ],
        "practice": [
            {"q": "J'___ un stylo bleu.", "opts": ["as", "ai", "a"], "ans": 1, "exp": "Avec J' → ai."},
            {"q": "Tu ___ une gomme.", "opts": ["as", "ont", "avons"], "ans": 0, "exp": "Avec Tu → as."},
            {"q": "Elles ___ des robes rouges.", "opts": ["avez", "ont", "avons"], "ans": 1, "exp": "Avec Ils / Elles → ont."},
            {"q": "« J'ai faim » means:", "opts": ["I am hungry", "I am thirsty", "I am hot"], "ans": 0, "exp": "faim = hungry 🇸🇴 gaajo."},
            {"q": "« J'ai mal » means:", "opts": ["I am calm", "I have pain", "I am cold"], "ans": 1, "exp": "mal = pain/hurt."},
            {"q": "« Je suis fatigué » means:", "opts": ["I am tired", "I am happy", "I am jealous"], "ans": 0, "exp": "fatigué = tired."},
            {"q": "Feminine form of « bleu »:", "opts": ["bleu", "bleue", "bleus"], "ans": 1, "exp": "Add -e: une gomme bleue."},
            {"q": "Which color NEVER changes in feminine?", "opts": ["vert", "blanc", "marron"], "ans": 2, "exp": "marron (and orange) stay the same!"},
            {"q": "Find the odd one out:", "opts": ["jaune", "rose", "une fleur", "noir"], "ans": 2, "exp": "une fleur is not a color."},
            {"q": "« Nous ___ des livres. »", "opts": ["avons", "avez", "ont"], "ans": 0, "exp": "Avec Nous → avons."},
        ],
        "writtenExam": {
            "title": "January 2027 Monthly Test — French",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "Section A: Multiple Choice (8 marks)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. « J'ai soif » means:", "opts": ["I am thirsty", "I am sleepy", "I am hungry"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "2. « Je suis triste » means:", "opts": ["happy", "sad", "calm"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "3. Which is feminine agreement?", "opts": ["une robe vert", "une robe verte", "un stylo verte"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "4. Il ___ un cahier.", "opts": ["ai", "as", "a"], "ans": 2},
                    ],
                },
                {
                    "title": "Section B: Complete the Sentences (6 marks)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. Ils ______ des trousses.", "answers": ["ont"]},
                        {"type": "fill", "marks": 2, "q": "6. Une gomme (blanc) → ______", "answers": ["blanche"]},
                        {"type": "fill", "marks": 2, "q": "7. Nous ______ des pommes.", "answers": ["avons"]},
                    ],
                },
                {
                    "title": "Section C: Writing (6 marks)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. Put the words in order: une / J' / pomme / . / ai", "model": "J'ai une pomme."},
                        {"type": "write", "marks": 3, "q": "9. Write 1 sentence using « avoir » + color, and 1 sentence using « Je suis » + feeling:", "model": "1. J'ai un stylo bleu.  2. Je suis content."},
                    ],
                },
            ],
        },
    },
]
