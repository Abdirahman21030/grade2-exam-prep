# -*- coding: utf-8 -*-
"""
Term 1 Worksheets Data — Subjects 1 to 4 (Arabs Track A)
1. Arabic A (اللغة العربية — المسار أ)
2. Islamic Education A (التربية الإسلامية — المسار أ)
3. UAE Social Studies A (الدراسات الاجتماعية — المسار أ)
4. English
"""

TERM1_SUBJECTS_A = [
    # =========================================================================
    # SUBJECT 1: ARABIC A
    # =========================================================================
    {
        "id": "t1_arabic",
        "num": 1,
        "name": "اللغة العربية — المسار (أ)  |  Arabic A",
        "subtitle": "Term 1 Half-Yearly — All School Worksheets (قصة مسعودة، أقسام الكلام، اللام الشمسية والقمرية، ما أطيب التفاح، خويلد والبطاطا، بيت وسط العاصفة والتنوين وحروف العطف)",
        "rtl": True,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "ورقة عمل 1: قصة مسعودة السلحفاة",
                "source_ref": "قصة مسعودة الصف الثاني.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: اقرأ الفقرة ثم اختر الإجابة الصحيحة",
                        "passage": "فَرِحَتْ مَسْعُودَةُ لِأَنَّهَا سَتَذْهَبُ إِلَى البَقَّالَةِ كُلَّ يَوْمِ عَطْلَةٍ صَيْفِيَّةٍ لِشِرَاءِ مَا لَذَّ وَطَابَ مِنَ الطَّعَامِ. وَعِنْدَمَا جَاءَ وَقْتُ الذَّهَابِ، ذَهَبَتْ إِلَى أَبِيهَا لِأَخْذِ النُّقُودِ، لَكِنَّهُ سَأَلَهَا عَمَّا تَرْغَبُ فِي شِرَائِهِ وَطَلَبَ مِنْهَا أَلَّا تَشْتَرِيَ رَقَائِقَ البَطَاطِسِ المُقَرْمِشَةَ بِاللَّوْنِ الأَصْفَرِ، بَلْ تَشْتَرِيَ مَا يُفِيدُهَا.",
                        "questions": [
                            {
                                "q": "1. مَن هُمْ شَخْصِيَّاتُ القِصَّةِ؟",
                                "so": "Af-Soomaali: Dooro dadka / jilayaasha ku jira sheekada.",
                                "type": "mcq",
                                "options": ["أ- مَسْعُودَة", "ب- مَسْعُودَة وَأَبُوهَا", "ت- مَسْعُودَة وَأَبُوهَا وَالبَائِع"],
                                "ans": "ت- مَسْعُودَة وَأَبُوهَا وَالبَائِع",
                            },
                            {
                                "q": "2. طَلَبَ وَالِدُ مَسْعُودَةَ أَلَّا تَشْتَرِيَ لَهُ رَقَائِقَ بِاللَّوْنِ ............",
                                "so": "Af-Soomaali: Dooro midabka chips-ka uu aabbaheed u diiday inay iibsato.",
                                "type": "mcq",
                                "options": ["أ- الأَخْضَر", "ب- الأَصْفَر", "ت- الأَحْمَر"],
                                "ans": "ب- الأَصْفَر",
                            },
                            {
                                "q": "3. مَعْنَى «دُونَ جَدْوَى»: ............",
                                "so": "Af-Soomaali: Dooro macnaha saxda ah ee ereyga «دُونَ جَدْوَى» (waxtar la'aan).",
                                "type": "mcq",
                                "options": ["أ- دُونَ رَغْبَة", "ب- دُونَ مَعْرِفَة", "ت- دُونَ فَائِدَة"],
                                "ans": "ت- دُونَ فَائِدَة",
                            },
                        ],
                    },
                    {
                        "heading": "السؤال الثاني: صِلِ الكَلِمَةَ فِي العَمُودِ الأَوَّلِ بِمَا يُنَاسِبُهَا مِنَ العَمُودِ الثَّانِي",
                        "table": {
                            "headers": ["العَمُود الأَوَّل", "العَمُود الثَّانِي (المَعَانِي)"],
                            "rows": [
                                ["1. قَضَمْتُ", "أ- قِطَعٌ مُنْبَسِطَةٌ رَقِيقَةٌ"],
                                ["2. رَقَائِق", "ب- شَهِيَّةٌ"],
                                ["3. لَذِيذَة", "ت- مَضَغْتُ بِأَسْنَانِي قِطْعَةً"],
                            ],
                        },
                        "questions": [
                            {"q": "1. مَعْنَى «قَضَمْتُ»:", "so": "Af-Soomaali: Ku qor macnaha «قضمت» (waan qaniinay/ruugay).", "type": "fill", "ans": "مَضَغْتُ بِأَسْنَانِي قِطْعَةً (ت)"},
                            {"q": "2. مَعْنَى «رَقَائِق»:", "so": "Af-Soomaali: Ku qor macnaha «رقائق» (jabab khafiif ah).", "type": "fill", "ans": "قِطَعٌ مُنْبَسِطَةٌ رَقِيقَةٌ (أ)"},
                            {"q": "3. مَعْنَى «لَذِيذَة»:", "so": "Af-Soomaali: Ku qor macnaha «لذيذة» (macaan / dhadhan fiican).", "type": "fill", "ans": "شَهِيَّةٌ (ب)"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث: ضَعْ عَلَامَةَ (✔) أَمَامَ العِبَارَةِ الصَّحِيحَةِ وَعَلَامَةَ (✖) أَمَامَ العِبَارَةِ الخَاطِئَةِ",
                        "questions": [
                            {"q": "1. أَحَبَّتْ مَسْعُودَةُ أَوْرَاقَ الخَسِّ المُقَرْمِشَةَ وَأَصَابِعَ الجَزَرِ النَّاعِمَةَ وَحَلَقَاتِ البَصَلِ الطَّازَجَةِ.", "so": "Af-Soomaali: Calaamadee Run (✔) ama Been (✖) — Masuudah ma jeclayd khudaartaas?", "type": "tf", "ans": "✔"},
                            {"q": "2. حَزِنَتْ مَسْعُودَةُ بِمَجِيءِ العُطْلَةِ الصَّيْفِيَّةِ.", "so": "Af-Soomaali: Calaamadee Run (✔) ama Been (✖) — Ma waxay ka naxday fasaxa xagaaga?", "type": "tf", "ans": "✖"},
                        ],
                    },
                    {
                        "heading": "السؤال الرابع: أَجِبْ عَمَّا يَأْتِي",
                        "questions": [
                            {"q": "1. لِمَاذَا فَرِحَتْ مَسْعُودَةُ عِنْدَمَا جَاءَتِ العُطْلَةُ الصَّيْفِيَّةُ؟", "so": "Af-Soomaali: Qor sababta Masuudah ay ugu faraxday fasaxa xagaaga.", "type": "lines", "lines": 2, "ans": "لِأَنَّهَا سَتَذْهَبُ إِلَى البَقَّالَةِ لِشِرَاءِ مَا لَذَّ وَطَابَ مِن رَقَائِقِ البَطَاطِسِ المُقَرْمِشَةِ."},
                            {"q": "2. أَيْنَ سَتَذْهَبُ مَسْعُودَةُ؟", "so": "Af-Soomaali: Qor halka ay Masuudah aadi doonto.", "type": "short", "ans": "سَتَذْهَبُ إِلَى البَقَّالَةِ."},
                            {"q": "3. مَتَى سَتَذْهَبُ مَسْعُودَةُ إِلَى البَقَّالَةِ؟", "so": "Af-Soomaali: Qor goorta ay Masuudah dukaanka aadi doonto.", "type": "short", "ans": "كُلَّ يَوْمِ عَطْلَةٍ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "ورقة عمل 2: أقسام الكلام (الاسم والفعل والحرف)",
                "source_ref": "WORK SHEET أقسام الكلام جديد.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: اِقْرَأِ الفِقْرَةَ الآتِيَةَ ثُمَّ اسْتَخْرِجْ مَا يَلِي",
                        "passage": "ذَهَبَ أَمِيرٌ إِلَى حَدِيقَةِ الحَيَوَانِ، وَشَاهَدَ الفِيلَ الضَّخْمَ يَعِيشُ فِي القَفَصِ. وَعِنْدَمَا حَاوَلَ أَمِيرٌ الاقْتِرَابَ مِنَ الفِيلِ صَاحَ وَالِدُهُ: احْتَرِسْ!",
                        "questions": [
                            {"q": "1. اسْمُ إِنْسَانٍ مِنَ الفِقْرَةِ:", "so": "Af-Soomaali: Ka soo saar qoraalka magac qof.", "type": "fill", "ans": "أَمِيرٌ"},
                            {"q": "2. فِعْلٌ مِنَ الفِقْرَةِ:", "so": "Af-Soomaali: Ka soo saar qoraalka fal (ficil).", "type": "fill", "ans": "ذَهَبَ / شَاهَدَ / يَعِيشُ / حَاوَلَ / صَاحَ / احْتَرِسْ"},
                            {"q": "3. حَرْفٌ مِنَ الفِقْرَةِ:", "so": "Af-Soomaali: Ka soo saar qoraalka xaraf xidhiidhiye (sida إلى، في، من).", "type": "fill", "ans": "إِلَى / فِي / مِنْ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني: صَنِّفِ الكَلِمَاتِ الآتِيَةَ فِي مَكَانِهَا الصَّحِيحِ",
                        "word_bank": ["مَدْرَسَة", "يَكْتُبُ", "الإِمَارَات", "فِي", "ضَحِكَ", "عَلَى"],
                        "table": {
                            "headers": ["اسْم", "فِعْل", "حَرْف"],
                            "rows": [["", "", ""], ["", "", ""]],
                        },
                        "questions": [
                            {"q": "صَنِّفِ الكَلِمَاتِ المَوْجُودَةَ فِي الصُّنْدُوقِ إِلَى (اسْم / فِعْل / حَرْف):", "so": "Af-Soomaali: U kala saar ereyada sanduuqa Magac (اسم), Ficil (فعل), iyo Xaraf (حرف) shaxda sare.", "type": "lines", "lines": 2, "ans": "اسم: مَدْرَسَة، الإِمَارَات | فعل: يَكْتُبُ، ضَحِكَ | حرف: فِي، عَلَى"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: أَكْمِلِ العِبَارَاتِ الآتِيَةِ وَعَبِّرْ عَنِ الصُّورَةِ",
                        "questions": [
                            {"q": "1. يَنْقَسِمُ الكَلَامُ إِلَى ................ وَ ................ وَ ................ .", "so": "Af-Soomaali: Buuxi saddexda qaybood ee hadalka Carabiga.", "type": "fill", "ans": "اسْمٍ، فِعْلٍ، حَرْفٍ"},
                            {"q": "2. تُوجَدُ إِمَارَةُ عَجْمَان ................ دَوْلَةِ الإِمَارَاتِ. (حَرْف)", "so": "Af-Soomaali: Ku buuxi xaraf ku habboon meesha bannaan.", "type": "fill", "ans": "فِي"},
                            {"q": "3. يُدَافِعُ الجُنْدِيُّ عَنْ ................ بِشَجَاعَةٍ. (اسْم)", "so": "Af-Soomaali: Ku buuxi magac ku habboon meesha bannaan.", "type": "fill", "ans": "وَطَنِهِ"},
                            {"q": "4. ................ المَرِيضُ الدَّوَاءَ. (فِعْل)", "so": "Af-Soomaali: Ku buuxi fal/ficil ku habboon meesha bannaan.", "type": "fill", "ans": "يَتَنَاوَلُ / شَرِبَ"},
                            {"q": "5. عَبِّرْ عَن صُورَةِ بِنْتٍ تَضَعُ كِتَابًا فِي الحَقِيبَةِ بِجُمْلَةٍ تَحْتَوِي عَلَى أَقْسَامِ الكَلِمَةِ:", "so": "Af-Soomaali: Qor jumlad ka kooban Magac, Ficil iyo Xaraf oo ku saabsan gabadh buug shandad gelinaysa.", "type": "lines", "lines": 2, "ans": "تَضَعُ البِنْتُ الكِتَابَ فِي الحَقِيبَةِ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 3",
                "title": "ورقة عمل 3: اللام الشمسية واللام القمرية",
                "source_ref": "ورقة عمل اللام الشمسية و اللام القمرية (1).pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: اِقْرَأِ الفِقْرَةَ ثُمَّ اسْتَخْرِجْ مَا يَلِي",
                        "passage": "يَعْرِفُ النَّمْلُ بِالجِدِّ وَالنَّشَاطِ، يَعْمَلُ طُولَ الصَّيْفِ وَالخَرِيفِ لِيَجْمَعَ قُوتَهُ، وَمِنْ عَادَتِهِ أَنْ يُخَزِّنَ مَا يَجْمَعُهُ مِنَ الطَّعَامِ حَتَّى يَأْكُلَهُ فِي فَصْلِ الشِّتَاءِ.",
                        "questions": [
                            {"q": "1. كَلِمَتَيْنِ تَحْتَوِيَانِ عَلَى لَامٍ شَمْسِيَّةٍ:", "so": "Af-Soomaali: Ka soo saar qoraalka laba erey oo leh Laam Shamsiyah (الشمسية).", "type": "fill", "ans": "النَّمْلُ، النَّشَاطِ (أو الصَّيْفِ، الطَّعَامِ، الشِّتَاءِ)"},
                            {"q": "2. كَلِمَتَيْنِ تَحْتَوِيَانِ عَلَى لَامٍ قَمَرِيَّةٍ:", "so": "Af-Soomaali: Ka soo saar qoraalka laba erey oo leh Laam Qamariyah (القمرية).", "type": "fill", "ans": "الجِدِّ، الخَرِيفِ"},
                            {"q": "3. اسْتَخْرِجْ مِنَ الفِقْرَةِ: حَرْفًا، وَاسْمًا، وَفِعْلًا:", "so": "Af-Soomaali: Ka soo saar qoraalka hal xaraf, hal magac, iyo hal ficil.", "type": "lines", "lines": 2, "ans": "حَرْف: فِي / مِنْ | اسْم: النَّمْلُ / الطَّعَامِ | فِعْل: يَعْمَلُ / يَجْمَعُ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني: ضَعْ عَلَامَةَ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. اللَّامُ الشَّمْسِيَّةُ هِيَ اللَّامُ الَّتِي تُكْتَبُ وَلَا تُنْطَقُ وَيَكُونُ الحَرْفُ الَّذِي بَعْدَهَا مُشَدَّدًا.", "so": "Af-Soomaali: Sax ama Qalad — Laam Shamsiyah waa la qoraa lagumase dhawaaqo, xarafka ku xigana shaddah buu leeyahay.", "type": "tf", "ans": "✔"},
                            {"q": "2. اللَّامُ فِي كَلِمَةِ (السَّمَاء) لَامٌ قَمَرِيَّةٌ.", "so": "Af-Soomaali: Sax ama Qalad — Ereyga (السماء) ma Laam Qamariyah baa?", "type": "tf", "ans": "✖"},
                            {"q": "3. اللَّامُ القَمَرِيَّةُ هِيَ اللَّامُ الَّتِي تُكْتَبُ وَتُنْطَقُ وَتَكُونُ سَاكِنَةً.", "so": "Af-Soomaali: Sax ama Qalad — Laam Qamariyah waa la qoraa waana lagu dhawaaqaa (sukun bay leedahay).", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: مَيِّزِ اللَّامَ الشَّمْسِيَّةَ وَالقَمَرِيَّةَ فِي الجُمَلِ وَعَبِّرْ بِجُمْلَةٍ",
                        "questions": [
                            {"q": "1. ضَعْ دَائِرَةً حَوْلَ الكَلِمَةِ الَّتِي تَحْتَوِي عَلَى لَامٍ شَمْسِيَّةٍ وَخَطًّا تَحْتَ القَمَرِيَّةِ: «ذَهَبَ الوَلَدُ إِلَى الحَدِيقَةِ.»", "so": "Af-Soomaali: Goobo geli ereyga Laam Shamsiyah leh, xariiqna hoos mari kan Laam Qamariyah leh.", "type": "fill", "ans": "شمسية: لا يوجد | قمرية: الوَلَدُ، الحَدِيقَةِ"},
                            {"q": "2. «الشَّمْسُ سَاطِعَةٌ اليَوْمَ.» (شَمْسِيَّة أمْ قَمَرِيَّة؟)", "so": "Af-Soomaali: Kala sheeg labada erey ee AL leh midka Shamsiyah ah iyo midka Qamariyah ah.", "type": "fill", "ans": "الشَّمْسُ: لَامٌ شَمْسِيَّة | اليَوْمَ: لَامٌ قَمَرِيَّة"},
                            {"q": "3. «الشَّارِقَةُ وَأُمُّ القَيْوَيْنِ مِنْ مُدُنِ دَوْلَةِ الإِمَارَاتِ.» (صَنِّفِ الكَلِمَاتِ)", "so": "Af-Soomaali: U kala saar ereyada AL leh Laam Shamsiyah iyo Laam Qamariyah.", "type": "fill", "ans": "شمسية: الشَّارِقَةُ | قمرية: القَيْوَيْنِ، الإِمَارَاتِ"},
                            {"q": "4. اكْتُبْ جُمْلَةً تَصِفُ بِهَا بَيْتًا مُسْتَخْدِمًا كَلِمَاتٍ تَحْتَوِي عَلَى اللَّامِ الشَّمْسِيَّةِ وَاللَّامِ القَمَرِيَّةِ:", "so": "Af-Soomaali: Qor jumlad leh ereyo Laam Shamsiyah iyo Laam Qamariyah ku jiraan.", "type": "lines", "lines": 2, "ans": "البَيْتُ جَمِيلٌ وَتُشْرِقُ الشَّمْسُ فَوْقَ السَّطْحِ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 4",
                "title": "ورقة عمل 4: نشيد ما أطيب التفاح",
                "source_ref": "ورقة عمل ما أطيب التفاح.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: أَكْمِلْ أَبْيَاتَ النَّشِيدِ بِمَا يُنَاسِبُهَا مِنَ الكَلِمَاتِ بَيْنَ القَوْسَيْنِ",
                        "word_bank": ["خَدُّهُ", "عِطْرُ", "التُّفَّاح", "المِصْبَاح", "العَنْبَر"],
                        "questions": [
                            {"q": "1. مَا أَطْيَبَ ....................! ثِمَارُهُ المُضِيئَةُ كَالنُّورِ فِي ....................", "so": "Af-Soomaali: Ku buuxi labada erey ee ka maqan baytka 1aad adigoo ka qaadanaya sanduuqa sare.", "type": "fill", "ans": "التُّفَّاحِ / المِصْبَاحِ"},
                            {"q": "2. هَلْ .................... أَحْمَرُ كَالوَرْدِ أَمْ أَصْفَرُ؟ طَعْمٌ لَهُ سُكَّرٌ .................... بِهِ يُنْثَرُ كَالمِسْكِ وَ ....................", "so": "Af-Soomaali: Ku buuxi saddexda erey ee ka maqan baytka 2aad adigoo ka qaadanaya sanduuqa sare.", "type": "fill", "ans": "خَدُّهُ / عِطْرٌ / العَنْبَرِ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث والرابع والخامس: اسْتَخْرِجْ وَاخْتَرْ وَأَجِبْ",
                        "questions": [
                            {"q": "1. اسْتَخْرِجْ مِنَ النَّشِيدِ: (مُرَادِفُ يَنْتَشِرُ) - (حَرْفُ جَرٍّ) - (جَمْعُ تُفَّاحَةٍ) - (فِعْلٌ).", "so": "Af-Soomaali: Ka soo saar gabayga: erey micnihiisu yahay 'faafo/firdhiyo', xaraf jar ah, wadarta 'tufaax', iyo hal ficil.", "type": "lines", "lines": 2, "ans": "مرادف ينتشر: يُنْثَرُ | حرف جر: فِي | جمع تفاحة: التُّفَّاحُ | فعل: لَاحَ / يُنْثَرُ"},
                            {"q": "2. مَا مَعْنَى كَلِمَةِ «المِسْك»؟", "so": "Af-Soomaali: Dooro macnaha saxda ah ee ereyga «المسك».", "type": "mcq", "options": ["أ- الرَّائِحَةُ الكَرِيهَةُ", "ب- الطِّيبُ وَالرَّائِحَةُ الزَّكِيَّةُ", "ت- رَائِحَةُ الوَرْدِ"], "ans": "ب- الطِّيبُ وَالرَّائِحَةُ الزَّكِيَّةُ"},
                            {"q": "3. طَعْمُ التُّفَّاحِ فِي النَّشِيدِ:", "so": "Af-Soomaali: Dooro dhadhanka tufaaxa sida gabaygu sheegay.", "type": "mcq", "options": ["أ- حَامِضٌ", "ب- حُلْوٌ", "ت- مُرٌّ"], "ans": "ب- حُلْوٌ"},
                            {"q": "4. مَا الفِكْرَةُ الرَّئِيسِيَّةُ لِلنَّشِيدِ؟", "so": "Af-Soomaali: Qor fikradda ugu weyn ee gabaygan.", "type": "lines", "lines": 2, "ans": "وَصْفُ جَمَالِ ثِمَارِ التُّفَّاحِ وَطَعْمِهَا الحُلْوِ وَرَائِحَتِهَا الزَّكِيَّةِ كَالمِسْكِ وَالعَنْبَرِ."},
                            {"q": "5. مَا أَشْهَرُ ثَمَرَةٍ تَقُومُ بِزِرَاعَتِهَا دَوْلَةُ الإِمَارَاتِ؟", "so": "Af-Soomaali: Sheeg midhaha ugu caansan ee lagu beero dalka Imaaraadka.", "type": "short", "ans": "التَّمْرُ (النَّخِيلُ)"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 5",
                "title": "ورقة عمل 5: قصة خويلد والبطاطا",
                "source_ref": "WORK SHEET قصة خويلد والبطاطا.1 docx.pdf",
                "sections": [
                    {
                        "heading": "أَوَّلًا: اِقْرَأِ الفِقْرَةَ ثُمَّ أَجِبْ",
                        "passage": "لَقَدْ كَانَ خُوَيْلِدٌ الخُلْدُ يَعِيشُ مُرْتَاحًا تَحْتَ مَنْزِلِ عَائِلَةِ السَّيِّدِ أَبَاظَةَ الَّذِي يَزْرَعُ البَطَاطَا، يَتَغَذَّى عَلَى ثِمَارِهَا الَّتِي تَمُدُّهُ بِالطَّاقَةِ، وَفِي أَحَدِ الأَيَّامِ خَرَجَ خُوَيْلِدٌ مِنْ جُحْرِهِ فَلَمْ يَجِدْ أَحَدًا، فَقَدْ غَادَرَتْ عَائِلَةُ السَّيِّدِ أَبَاظَةَ، وَلَمْ يَبْقَ أَحَدٌ غَيْرُهُ.",
                        "questions": [
                            {"q": "1. اسْتَخْرِجْ مِنَ الفِقْرَةِ: مَعْنَى «حُفْرَةٍ تَعِيشُ بِهَا بَعْضُ الحَيَوَانَاتِ»:", "so": "Af-Soomaali: Ka soo saar qoraalka ereyga macnihiisu yahay 'godka xooluhu ku nool yihiin'.", "type": "fill", "ans": "جُحْرٍ"},
                            {"q": "2. ضِدُّ كَلِمَةِ «فَوْقَ»:", "so": "Af-Soomaali: Ka soo saar liddi-ga ereyga «فوق» (kor).", "type": "fill", "ans": "تَحْتَ"},
                            {"q": "3. اسْمًا مِنَ الفِقْرَةِ:", "so": "Af-Soomaali: Ka soo saar hal magac.", "type": "fill", "ans": "خُوَيْلِدٌ / الخُلْدُ / البَطَاطَا"},
                            {"q": "4. حَرْفًا مِنَ الفِقْرَةِ:", "so": "Af-Soomaali: Ka soo saar hal xaraf.", "type": "fill", "ans": "عَلَى / فِي / مِنْ"},
                        ],
                    },
                    {
                        "heading": "ثَانِيًا: حَوِّطِ الإِجَابَةَ الصَّحِيحَةَ وَضَعْ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. ضِدُّ كَلِمَةِ «قَلِيلًا»:", "so": "Af-Soomaali: Dooro liddiga ereyga «قليلاً» (yar).", "type": "mcq", "options": ["حَيَاة", "وَفِيرًا", "الخُلْد"], "ans": "وَفِيرًا"},
                            {"q": "2. نَوْعُ النَّصِّ فِي قِصَّةِ خُوَيْلِد:", "so": "Af-Soomaali: Dooro nooca sheekada (dhab, taariikhi, ama khayaali).", "type": "mcq", "options": ["خَيَالِيَّة", "تَارِيخِيَّة", "حَقِيقِيَّة"], "ans": "خَيَالِيَّة"},
                            {"q": "3. فِي دَوْلَةِ الإِمَارَاتِ تُسَمَّى البَطَاطَا بِالـ ............", "so": "Af-Soomaali: Dooro magaca bataatiga looga yaqaan Imaaraadka.", "type": "mcq", "options": ["بُطَاط", "بَطَاطِس", "بَطَاطَا"], "ans": "بَطَاطَا"},
                            {"q": "4. مَعْنَى كَلِمَةِ «خَرِيرُ المَاءِ»:", "so": "Af-Soomaali: Dooro macnaha «خرير الماء».", "type": "mcq", "options": ["صَوْتٌ يَحْدُثُ مِنْ جَرَيَانِ المَاءِ", "صَوْتٌ يَحْدُثُ مِنْ شِدَّةِ العَوَاصِفِ", "صَوْتٌ يَحْدُثُ مِنْ ضَعْفِ المَاءِ"], "ans": "صَوْتٌ يَحْدُثُ مِنْ جَرَيَانِ المَاءِ"},
                            {"q": "5. ضَعْ (✔) أَوْ (✖): كَانَ خُوَيْلِدٌ يَعِيشُ فِي عُشٍّ فَوْقَ الشَّجَرَةِ.", "so": "Af-Soomaali: Sax ama Qalad — Khuwailid ma buul geed saaran buu ku noolaa?", "type": "tf", "ans": "✖"},
                            {"q": "6. ضَعْ (✔) أَوْ (✖): كَانَتْ ثَمَرَةُ البَطَاطَا تَمُدُّ خُوَيْلِدًا بِالطَّاقَةِ.", "so": "Af-Soomaali: Sax ama Qalad — Bataatigu tamar ma siinayay Khuwailid?", "type": "tf", "ans": "✔"},
                            {"q": "7. ضَعْ (✔) أَوْ (✖): أَصْبَحَ الخُلْدُ خُوَيْلِدٌ مُزَارِعًا نَشِيطًا.", "so": "Af-Soomaali: Sax ama Qalad — Khuwailid ma noqday beeraley firfircoon?", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "ثَالِثًا: أَجِبْ عَنِ الأَسْئِلَةِ الآتِيَةِ",
                        "questions": [
                            {"q": "1. أَيْنَ يَعِيشُ خُوَيْلِدٌ؟", "so": "Af-Soomaali: Qor meesha uu Khuwailid ku nool yahay.", "type": "short", "ans": "فِي جُحْرِهِ تَحْتَ مَنْزِلِ عَائِلَةِ السَّيِّدِ أَبَاظَةَ."},
                            {"q": "2. عَلَى مَاذَا كَانَ يَتَغَذَّى الخُلْدُ خُوَيْلِدٌ؟", "so": "Af-Soomaali: Qor waxa uu Khuwailid cuni jiray.", "type": "short", "ans": "عَلَى حَبَّاتِ البَطَاطَا الَّتِي تَمُدُّهُ بِالطَّاقَةِ."},
                            {"q": "3. مَا المُشْكِلَةُ الَّتِي وَاجَهَتِ الخُلْدَ؟", "so": "Af-Soomaali: Qor dhibaatadii la kulantay Khuwailid.", "type": "short", "ans": "غَادَرَتْ عَائِلَةُ السَّيِّدِ أَبَاظَةَ الَّتِي تَزْرَعُ البَطَاطَا."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 6",
                "title": "ورقة عمل 6: تدريبات الاختبار (الفعل الماضي والمضارع، التنوين، حروف العطف، بيت وسط العاصفة)",
                "source_ref": "دروس اختبار الفصل الأول (التنوين، حروف العطف، بيت وسط العاصفة، نشيد اسأل اسأل)",
                "sections": [
                    {
                        "heading": "أَوَّلًا: الفِعْلُ المَاضِي وَالفِعْلُ المُضَارِعُ وَأَنْوَاعُ التَّنْوِينِ",
                        "questions": [
                            {"q": "1. حَوِّلِ الفِعْلَ المَاضِيَ إِلَى فِعْلٍ مُضَارِعٍ: (ذَهَبَ ← ..........) ، (شَرِبَ ← ..........) ، (كَتَبَ ← ..........)", "so": "Af-Soomaali: U beddel falalka tegtada ah (Past) fal joogto ah (Present).", "type": "fill", "ans": "يَذْهَبُ / يَشْرَبُ / يَكْتُبُ"},
                            {"q": "2. نَوِّنْ كَلِمَةَ «بَحْر» بِأَنْوَاعِ التَّنْوِينِ الثَّلَاثَةِ: تَنْوِينُ الفَتْحِ (..........) ، تَنْوِينُ الضَّمِّ (..........) ، تَنْوِينُ الكَسْرِ (..........)", "so": "Af-Soomaali: Ku qor ereyga «بحر» saddexda tanwiin (Fath, Damm, Kasr).", "type": "fill", "ans": "بَحْرًا / بَحْرٌ / بَحْرٍ"},
                            {"q": "3. نَوِّنْ كَلِمَةَ «نَحْلَة» بِتَنْوِينِ الفَتْحِ مَعَ مُرَاعَاةِ التَّاءِ المَرْبُوطَةِ: .......... (لِمَاذَا لَا نُضِيفُ أَلِفًا؟)", "so": "Af-Soomaali: Ku qor «نحلة» tanwiin fathah (xasuuso: Alif laguma daro Taa Marbuudah).", "type": "fill", "ans": "نَحْلَةً (لِأَنَّ التَّاءَ المَرْبُوطَةَ لَا تُزَادُ بَعْدَهَا أَلِفٌ فِي تَنْوِينِ الفَتْحِ)."},
                        ],
                    },
                    {
                        "heading": "ثَانِيًا: حُرُوفُ العَطْفِ وَقِصَّةُ بَيْتٍ وَسْطَ العَاصِفَةِ وَنَشِيدُ اسْأَلْ اسْأَلْ",
                        "questions": [
                            {"q": "1. أَكْمِلْ بِحَرْفِ عَطْفٍ مُنَاسِبٍ (وَ - فَ - ثُمَّ): «دَخَلَ المُعَلِّمُ .......... التَّلَامِيذُ»، «زَرَعَ الفَلَّاحُ الحَبَّ .......... حَصَدَهُ».", "so": "Af-Soomaali: Ku buuxi xuruufta xidhiidhinta (و، ف، ثم) meelaha bannaan.", "type": "fill", "ans": "دَخَلَ المُعَلِّمُ فَالـتَّلَامِيذُ (أو وَالتَّلَامِيذُ) / زَرَعَ الفَلَّاحُ الحَبَّ ثُمَّ حَصَدَهُ."},
                            {"q": "2. مَا مَعْنَى كَلِمَةِ «هَزَمَ» فِي الجُمْلَةِ: «هَزَمَ الطَّالِبُ الكَسَلَ»؟", "so": "Af-Soomaali: Qor macnaha ereyga «هزم» (ka adkaaday).", "type": "short", "ans": "تَغَلَّبَ عَلَى (وَفَازَ عَلَيْهِ)."},
                            {"q": "3. مَا مَعْنَى كَلِمَةِ «هَزِيمِ الرَّعْدِ»؟", "so": "Af-Soomaali: Qor macnaha «هزيم الرعد» (codka onkodka).", "type": "short", "ans": "صَوْتُ الرَّعْدِ القَوِيُّ."},
                            {"q": "4. فِي نَشِيدِ «اسْأَلْ اسْأَلْ»: بِمَاذَا تَتَعَلَّمُ وَتَعْرِفُ كُلَّ جَدِيدٍ؟", "so": "Af-Soomaali: Qor sida gabayga 'Is-al Is-al' ku sheegay in wax lagu barto.", "type": "short", "ans": "بِالسُّؤَالِ وَالبَحْثِ وَالقِرَاءَةِ وَالعِلْمِ."},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 2: ISLAMIC EDUCATION A
    # =========================================================================
    {
        "id": "t1_islamic",
        "num": 2,
        "name": "التربية الإسلامية — المسار (أ)  |  Islamic Education A",
        "subtitle": "Term 1 Half-Yearly — All School Worksheets & Revision (آية الكرسي، الإيمان بالرسل، أحب الخير لأخي، الطهارة ونواقض الوضوء، أنا أصلي، علي بن أبي طالب)",
        "rtl": True,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "ورقة عمل 1: درس آية الكرسي (القرآن الكريم)",
                "source_ref": "ورقة عمل آية الكرسي.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: ضَعْ عَلَامَةَ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. آيَةُ الكُرْسِيِّ سَبَبٌ فِي دُخُولِ الجَنَّةِ.", "so": "Af-Soomaali: Sax ama Qalad — Aayatul Kursi ma waxay sabab u tahay gelitaanka Jannada?", "type": "tf", "ans": "✔"},
                            {"q": "2. آيَةُ الكُرْسِيِّ أَعْظَمُ آيَةٍ فِي القُرْآنِ الكَرِيمِ.", "so": "Af-Soomaali: Sax ama Qalad — Aayatul Kursi ma aayadda ugu weyn Qur'aanka baa?", "type": "tf", "ans": "✔"},
                            {"q": "3. اللهُ يَحْفَظُ الأَرْضَ فَقَطْ.", "so": "Af-Soomaali: Sax ama Qalad — Alle ma dhulka kaliya buu ilaaliyaa (mise samooyinka iyo dhulka labadaba)?", "type": "tf", "ans": "✖"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث: مَعَانِي المُفْرَدَاتِ وَأَسْمَاءُ اللهِ الحُسْنَى",
                        "table": {
                            "headers": ["الكَلِمَةُ فِي الآيَةِ", "المَعْنَى المُنَاسِبُ (اخْتَرْ)"],
                            "rows": [
                                ["1. الحَيُّ", "أ- النُّعَاسُ"],
                                ["2. القَيُّومُ", "ب- الَّذِي لَا يَمُوتُ"],
                                ["3. سِنَةٌ", "ج- المُدَبِّرُ لِكُلِّ شَيْءٍ"],
                                ["4. يَشْفَعُ", "د- يَطْلُبُ العَفْوَ وَالمَغْفِرَةَ مِنَ اللهِ لِغَيْرِهِ"],
                                ["5. لَا يَؤُودُهُ", "هـ- لَا يَتْعَبُهُ وَلَا يُعْجِزُهُ"],
                            ],
                        },
                        "questions": [
                            {"q": "1. صِلْ كُلَّ كَلِمَةٍ بِمَعْنَاهَا الصَّحِيحِ (1 إِلَى 5):", "so": "Af-Soomaali: U qor macnaha saxda ah mid kasta oo ka mid ah shanta erey ee shaxda sare.", "type": "lines", "lines": 2, "ans": "1-ب (الذي لا يموت) | 2-ج (المدبر لكل شيء) | 3-أ (النعاس) | 4-د (يطلب العفو والمغفرة) | 5-هـ (لا يتعبه ولا يعجزه)"},
                            {"q": "2. عَدِّدْ أَسْمَاءَ اللهِ الحُسْنَى المَذْكُورَةَ فِي آيَةِ الكُرْسِيِّ (5 أَسْمَاءٍ):", "so": "Af-Soomaali: Qor 5 ka mid ah magacyada Alle ee ku xusan Aayatul Kursi.", "type": "lines", "lines": 2, "ans": "اللهُ، الحَيُّ، القَيُّومُ، العَلِيُّ، العَظِيمُ"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "ورقة عمل 2: درس الإيمان بالرسل عليهم السلام",
                "source_ref": "ورقة عمل درس الإيمان بالرسل.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: صِلْ بَيْنَ كُلِّ عِبَارَةٍ وَالرَّقْمِ المُنَاسِبِ (4 / 5 / 25)",
                        "questions": [
                            {"q": "1. الإِيمَانُ بِالرُّسُلِ هُوَ الرُّكْنُ ............ مِن أَرْكَانِ الإِيمَانِ.", "so": "Af-Soomaali: Qor tirada tiirka iimaanka ee Rusuusha lagu rumeeyo (4, 5, ama 25).", "type": "fill", "ans": "4 (الرَّابِع)"},
                            {"q": "2. عَدَدُ أُولِي العَزْمِ مِنَ الرُّسُلِ: ............", "so": "Af-Soomaali: Qor tirada Rusuusha Ulul-Cazmiga ah.", "type": "fill", "ans": "5"},
                            {"q": "3. عَدَدُ الرُّسُلِ المَذْكُورِينَ فِي القُرْآنِ الكَرِيمِ: ............", "so": "Af-Soomaali: Qor tirada Rusuusha lagu sheegay Qur'aanka Kariimka.", "type": "fill", "ans": "25"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني: ضَعْ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. أَرْسَلَ اللهُ سُبْحَانَهُ الرُّسُلَ لِيَدْعُوا النَّاسَ إِلَى عِبَادَةِ اللهِ وَحْدَهُ.", "so": "Af-Soomaali: Sax ama Qalad — Alle ma wuxuu u soo diray Rusuusha inay dadka ugu yeedhaan cibaadada Alle kaligiis?", "type": "tf", "ans": "✔"},
                            {"q": "2. نَجَّى اللهُ تَعَالَى سَيِّدَنَا إِبْرَاهِيمَ وَمَنْ آمَنَ مَعَهُ مِنَ الغَرَقِ.", "so": "Af-Soomaali: Sax ama Qalad — Alle ma Nabi Ibraahim baa laga badbaadiyay qarqidda (mise Nabi Nuux)?", "type": "tf", "ans": "✖"},
                            {"q": "3. أَمَرَ اللهُ سَيِّدَنَا نُوحًا عَلَيْهِ السَّلَامُ أَنْ يَحْمِلَ مَعَهُ فِي السَّفِينَةِ مِنْ كُلٍّ زَوْجَيْنِ اثْنَيْنِ.", "so": "Af-Soomaali: Sax ama Qalad — Nabi Nuux ma waxaa la faray inuu doonta ku qaado lammaane kasta labo-labo?", "type": "tf", "ans": "✔"},
                            {"q": "4. خَاتَمُ الأَنْبِيَاءِ هُوَ سَيِّدُنَا نُوحٌ عَلَيْهِ السَّلَامُ.", "so": "Af-Soomaali: Sax ama Qalad — Nabiga ugu dambeeyay ma Nabi Nuux baa?", "type": "tf", "ans": "✖"},
                            {"q": "5. مِنْ صِفَاتِ الرُّسُلِ عَلَيْهِمُ السَّلَامُ: الحِكْمَةُ (وَالصِّدْقُ وَالأَمَانَةُ).", "so": "Af-Soomaali: Sax ama Qalad — Xikmaddu ma ka mid tahay sifooyinka Rusuusha?", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: أَجِبْ",
                        "questions": [
                            {"q": "1. اكْتُبْ أَسْمَاءَ أُولِي العَزْمِ مِنَ الرُّسُلِ الخَمْسَةِ:", "so": "Af-Soomaali: Qor magacyada shanta Rasuul ee Ulul-Cazmiga ah.", "type": "lines", "lines": 2, "ans": "نُوحٌ، إِبْرَاهِيمُ، مُوسَى، عِيسَى، مُحَمَّدٌ (عَلَيْهِمُ الصَّلَاةُ وَالسَّلَامُ)."},
                            {"q": "2. تَخَيَّلْ لَوْ أَنَّ اللهَ تَعَالَى لَمْ يُرْسِلْ لَنَا رُسُلًا، كَيْفَ سَتَكُونُ حَيَاةُ النَّاسِ؟", "so": "Af-Soomaali: Qor sida nolosha dadku noqon lahayd haddii Alle uusan soo diri lahayn Rusuul.", "type": "lines", "lines": 2, "ans": "سَتَكُونُ حَيَاةُ النَّاسِ فِي ضَلَالٍ وَجَهْلٍ وَلَا يَعْرِفُونَ طَرِيقَ الخَيْرِ وَعِبَادَةِ اللهِ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 3",
                "title": "ورقة عمل 3: درس أحب الخير لأخي",
                "source_ref": "ورقة عمل درس أحب الخير لأخي 2.pdf",
                "sections": [
                    {
                        "heading": "الحَدِيثُ الشَّرِيفُ: عَنْ أَنَسِ بْنِ مَالِكٍ رَضِيَ اللهُ عَنْهُ عَنِ النَّبِيِّ ﷺ قَالَ: «لَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ»",
                        "questions": [
                            {"q": "1. صَنِّفْ: حَزِنَ يَاسِرٌ لَمَّا رَأَى مَنْزِلَ صَدِيقِهِ أَجْمَلَ مِنْ مَنْزِلِهِ. (مُحِبٌّ لِأَخِيهِ / غَيْرُ مُحِبٍّ لِأَخِيهِ)", "so": "Af-Soomaali: Kala saar dhaqankan — Yaasir wuu murugooday markuu arkay guri saaxiibkii ka qurux badan. Miyaa mid jecel walaalkiis mise mid aan jeclayn?", "type": "fill", "ans": "غَيْرُ مُحِبٍّ لِأَخِيهِ"},
                            {"q": "2. صَنِّفْ: فَرِحَ رَاشِدٌ عِنْدَمَا سَاعَدَ زَمِيلَهُ فِي حَلِّ المَسَائِلِ الصَّعْبَةِ. (مُحِبٌّ لِأَخِيهِ / غَيْرُ مُحِبٍّ لِأَخِيهِ)", "so": "Af-Soomaali: Kala saar dhaqankan — Raashid wuu farxay markuu caawiyay saaxiibkii.", "type": "fill", "ans": "مُحِبٌّ لِأَخِيهِ"},
                            {"q": "3. ضَعْ (✔) أَوْ (✖): وَقَعَ صَدِيقُهُ عَلَى الأَرْضِ فَضَحِكُوا وَسَخِرُوا مِنْهُ.", "so": "Af-Soomaali: Sax ama Qalad — Ma sax baa in lagu qoslo saaxiib dhulka ku dhacay?", "type": "tf", "ans": "✖"},
                            {"q": "4. ضَعْ (✔) أَوْ (✖): شَاهَدَ زَمِيلَهُ يُخْطِئُ فِي الوُضُوءِ فَعَلَّمَهُ الوُضُوءَ الصَّحِيحَ.", "so": "Af-Soomaali: Sax ama Qalad — Ma sax baa inaad barto saaxiibkaa waysada saxda ah?", "type": "tf", "ans": "✔"},
                            {"q": "5. ضَعْ (✔) أَوْ (✖): أُحِبُّ لِصَدِيقِي الشَّرَّ.", "so": "Af-Soomaali: Sax ama Qalad — Ma sax baa 'Waxaan saaxiibkay la jecelahay xumaan'?", "type": "tf", "ans": "✖"},
                            {"q": "6. أَكْمِلِ الفَرَاغَ: أَنَا أُحِبُّ لِزَمِيلِي مَا أُحِبُّ لِـ .................... .", "so": "Af-Soomaali: Buuxi ereyga ka maqan (naftayda).", "type": "fill", "ans": "نَفْسِي"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 4",
                "title": "ورقة عمل 4: الطهارة ونواقض الوضوء",
                "source_ref": "ورقة عمل الطهارة ونواقض الوضوء -.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: اخْتَرِ الإِجَابَةَ الصَّحِيحَةَ",
                        "questions": [
                            {"q": "1. عِنْدَ دُخُولِ الخَلَاءِ نَدْخُلُ بِالرِّجْلِ ............", "so": "Af-Soomaali: Dooro lugta lagu galo musqusha.", "type": "mcq", "options": ["أ- اليُمْنَى", "ب- اليُسْرَى", "ج- اليُمْنَى أَوِ اليُسْرَى لَا فَرْقَ"], "ans": "ب- اليُسْرَى"},
                            {"q": "2. مِنْ آدَابِ قَضَاءِ الحَاجَةِ ............", "so": "Af-Soomaali: Dooro mid ka mid ah asluubta musqusha.", "type": "mcq", "options": ["أ- يَسْتَتِرُ مِنَ النَّاسِ", "ب- الِاسْتِحْمَامُ", "ج- الوُضُوءُ"], "ans": "أ- يَسْتَتِرُ مِنَ النَّاسِ"},
                            {"q": "3. مِنْ مُبْطِلَاتِ الوُضُوءِ ............", "so": "Af-Soomaali: Dooro waxa jebiya waysada.", "type": "mcq", "options": ["أ- السَّهَرُ", "ب- البُكَاءُ", "ج- النَّوْمُ العَمِيقُ"], "ans": "ج- النَّوْمُ العَمِيقُ"},
                            {"q": "4. نَقُولُ بَعْدَ الخُرُوجِ مِنَ الخَلَاءِ ............", "so": "Af-Soomaali: Dooro ducada la dhaho marka musqusha laga soo baxo.", "type": "mcq", "options": ["أ- سُبْحَانَ اللهِ", "ب- غُفْرَانَكَ", "ج- الحَمْدُ لِلَّهِ"], "ans": "ب- غُفْرَانَكَ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث: نَوَاقِضُ الوُضُوءِ وَدُعَاءُ الدُّخُولِ",
                        "questions": [
                            {"q": "1. اذْكُرْ ثَلَاثَةً مِنْ نَوَاقِضِ الوُضُوءِ (مُبْطِلَاتِهِ):", "so": "Af-Soomaali: Qor saddex waxyaabood oo jabiya waysada.", "type": "lines", "lines": 2, "ans": "1- البَوْلُ أَوِ الغَائِطُ أَوِ الرِّيحُ  2- النَّوْمُ العَمِيقُ  3- الإِغْمَاءُ"},
                            {"q": "2. اكْتُبْ دُعَاءَ دُخُولِ الخَلَاءِ:", "so": "Af-Soomaali: Qor ducada marka musqusha la gelayo.", "type": "lines", "lines": 2, "ans": "بِسْمِ اللهِ، اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الخُبُثِ وَالخَبَائِثِ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 5",
                "title": "ورقة عمل 5: علي بن أبي طالب رَضِيَ اللهُ عَنْهُ",
                "source_ref": "2ورقة عمل درس علي بن أبي طالب.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: ضَعْ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. عَلِيُّ بْنُ أَبِي طَالِبٍ رَضِيَ اللهُ عَنْهُ أَوَّلُ مَنْ أَسْلَمَ مِنَ الرِّجَالِ.", "so": "Af-Soomaali: Sax ama Qalad — Cali bin Abii Taalib ma ragga ayuu ugu horreeyay oo islaamay (mise wiilasha/dhalinyarada)?", "type": "tf", "ans": "✖ (أَوَّلُ مَنْ أَسْلَمَ مِنَ الصِّبْيَانِ / الفِتْيَانِ)"},
                            {"q": "2. تَعَلَّمَ عَلِيُّ بْنُ أَبِي طَالِبٍ القِرَاءَةَ وَالكِتَابَةَ وَهُوَ صَغِيرٌ.", "so": "Af-Soomaali: Sax ama Qalad — Ma wuxuu bartay akhriska iyo qoraalka isagoo yar?", "type": "tf", "ans": "✔"},
                            {"q": "3. مِنْ صِفَاتِ عَلِيِّ بْنِ أَبِي طَالِبٍ القَسْوَةُ وَالخَوْفُ.", "so": "Af-Soomaali: Sax ama Qalad — Ma naxariis-darro iyo cabsi baa sifooyinkiisa ahaa?", "type": "tf", "ans": "✖"},
                            {"q": "4. عَاشَ عَلِيُّ بْنُ أَبِي طَالِبٍ فِي بَيْتِ النَّبِيِّ ﷺ مُنْذُ صِغَرِهِ.", "so": "Af-Soomaali: Sax ama Qalad — Ma wuxuu ku koray guriga Nabiga ﷺ isagoo yar?", "type": "tf", "ans": "✔"},
                            {"q": "5. عَلِيُّ بْنُ أَبِي طَالِبٍ هُوَ أَحَدُ العَشَرَةِ المُبَشَّرِينَ بِالجَنَّةِ.", "so": "Af-Soomaali: Sax ama Qalad — Ma ka mid yahay tobankii Jannada loogu bishaareeyay?", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث: اخْتَرْ وَأَجِبْ",
                        "questions": [
                            {"q": "1. تَزَوَّجَ عَلِيُّ بْنُ أَبِي طَالِبٍ بِالسَّيِّدَةِ ............ بِنْتِ النَّبِيِّ ﷺ رَضِيَ اللهُ عَنْهَا.", "so": "Af-Soomaali: Dooro magaca xaaskii Cali bin Abii Taalib (gabadhii Nabiga ﷺ).", "type": "mcq", "options": ["رُقَيَّة", "زَيْنَب", "فَاطِمَة"], "ans": "فَاطِمَة"},
                            {"q": "2. عَلِيُّ بْنُ أَبِي طَالِبٍ هُوَ ............ النَّبِيِّ ﷺ.", "so": "Af-Soomaali: Dooro xidhiidhka qaraabo ee Cali iyo Nabiga ﷺ.", "type": "mcq", "options": ["ابْنُ خَالِ", "ابْنُ عَمِّ", "ابْنُ خَالَةِ"], "ans": "ابْنُ عَمِّ"},
                            {"q": "3. لِمَاذَا طَلَبَ النَّبِيُّ ﷺ مِنْ عَلِيِّ بْنِ أَبِي طَالِبٍ أَنْ يَبْقَى فِي مَكَّةَ لَيْلَةَ الهِجْرَةِ؟", "so": "Af-Soomaali: Qor sababta Nabigu ﷺ uga codsaday Cali inuu Makkah ku hadho habeenkii Hijrada.", "type": "lines", "lines": 2, "ans": "لِيُؤَدِّيَ الأَمَانَاتِ إِلَى أَصْحَابِهَا."},
                            {"q": "4. اذْكُرْ بَعْضًا مِنْ أَبْنَاءِ عَلِيِّ بْنِ أَبِي طَالِبٍ رَضِيَ اللهُ عَنْهُ (3 أَبْنَاء):", "so": "Af-Soomaali: Qor saddex ka mid ah wiilasha Cali bin Abii Taalib.", "type": "fill", "ans": "1- الحَسَنُ  2- الحُسَيْنُ  3- المُحْسِنُ (أو عَبْدُ اللهِ / العَبَّاسُ)"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 6",
                "title": "ورقة عمل 6: مراجعة منتصف العام الشاملة + درس أنا أصلي",
                "source_ref": "مراجعة التربية الإسلامية الصف الثاني الفصل الاول 2026 2027 .pdf",
                "sections": [
                    {
                        "heading": "أَوَّلًا: دَرْسُ أَنَا أُصَلِّي — ضَعْ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. عِنْدَمَا أَسْجُدُ أَقُولُ: سُبْحَانَ رَبِّيَ الأَعْلَى مَرَّتَيْنِ.", "so": "Af-Soomaali: Sax ama Qalad — Sujuudda ma laba jeer baa la yidhaahdaa 'Subhaana Rabbiyal A'laa' (mise saddex)?", "type": "tf", "ans": "✖ (ثَلَاثَ مَرَّاتٍ)"},
                            {"q": "2. دُعَاءُ الِاسْتِفْتَاحِ يَكُونُ فِي نِهَايَةِ الصَّلَاةِ.", "so": "Af-Soomaali: Sax ama Qalad — Ducada furitaanku ma dhammaadka salaadda bay ku jirtaa?", "type": "tf", "ans": "✖"},
                            {"q": "3. صَلَاةُ الفَجْرِ ثَلَاثُ رَكَعَاتٍ.", "so": "Af-Soomaali: Sax ama Qalad — Salaadda Subax ma saddex rakco baa?", "type": "tf", "ans": "✖ (رَكْعَتَانِ)"},
                            {"q": "4. يَسْتَقْبِلُ المُسْلِمُ القِبْلَةَ أَثْنَاءَ الصَّلَاةِ وَلَا يَلْتَفِتُ.", "so": "Af-Soomaali: Sax ama Qalad — Qofka tukanaaya Qiblada buu u jeestaa mana soo jeedsado.", "type": "tf", "ans": "✔"},
                            {"q": "5. أَدْعُو فِي سُجُودِي أَنْ يَحْفَظَ اللهُ بَلَدِي.", "so": "Af-Soomaali: Sax ama Qalad — Sujuudda dhexdeeda waan u duceyn karnaa dalkeenna.", "type": "tf", "ans": "✔"},
                            {"q": "6. يَجِبُ قِرَاءَةُ سُورَةِ النَّاسِ فِي كُلِّ رَكْعَةٍ مِنَ الصَّلَاةِ.", "so": "Af-Soomaali: Sax ama Qalad — Ma waajib baa in Suuratul Naas lagu akhriyo rakco kasta (mise Al-Faatixa)?", "type": "tf", "ans": "✖ (سُورَةُ الفَاتِحَةِ)"},
                        ],
                    },
                    {
                        "heading": "ثَانِيًا: أَكْمِلِ الفَرَاغَاتِ بِمَا يُنَاسِبُهَا + فَوَائِدُ آيَةِ الكُرْسِيِّ",
                        "word_bank": ["تَكْبِيرَةُ الإِحْرَامِ", "السَّلَامُ", "الفَاتِحَةُ", "الصَّلَاةُ الإِبْرَاهِيمِيَّةُ", "ثَلَاثَ", "أَسْجُدُ"],
                        "questions": [
                            {"q": "1. نَقْرَأُ فِي الرَّكْعَةِ الأُولَى سُورَةَ ............ وَسُورَةً قَصِيرَةً أَوْ بَعْضًا مِنْ آيَاتِ القُرْآنِ الكَرِيمِ.", "so": "Af-Soomaali: Buuxi suuradda la akhriyo rakcada koowaad.", "type": "fill", "ans": "الفَاتِحَةِ"},
                            {"q": "2. تَبْدَأُ الصَّلَاةُ بِـ ............ وَتَنْتَهِي بِـ ............ .", "so": "Af-Soomaali: Buuxi waxa salaaddu ku bilaabato iyo waxay ku dhammaato.", "type": "fill", "ans": "تَكْبِيرَةِ الإِحْرَامِ / السَّلَامِ"},
                            {"q": "3. فِي الجُلُوسِ الأَخِيرِ أَقْرَأُ التَّشَهُّدَ وَ ............ .", "so": "Af-Soomaali: Buuxi waxa la akhriyo Attaxiyaadka dambe ka dib.", "type": "fill", "ans": "الصَّلَاةَ الإِبْرَاهِيمِيَّةَ"},
                            {"q": "4. عِنْدَمَا أَرْكَعُ أَقُولُ: سُبْحَانَ رَبِّيَ العَظِيمِ ............ مَرَّاتٍ، وَعِنْدَمَا ............ أَقُولُ: سُبْحَانَ رَبِّيَ الأَعْلَى ثَلَاثَ مَرَّاتٍ.", "so": "Af-Soomaali: Buuxi tirada rukuucda iyo xaaladda lagu dhaho 'Subhaana Rabbiyal A'laa'.", "type": "fill", "ans": "ثَلَاثَ / أَسْجُدُ"},
                            {"q": "5. مَا فَائِدَةُ قِرَاءَةِ آيَةِ الكُرْسِيِّ قَبْلَ النَّوْمِ وَبَعْدَ كُلِّ صَلَاةٍ؟", "so": "Af-Soomaali: Qor faa'iidada akhrinta Aayatul Kursi hurdada ka hor iyo salaad kasta ka dib.", "type": "lines", "lines": 2, "ans": "تَحْفَظُنَا مِنَ الأَحْلَامِ المُزْعِجَةِ، وَقِرَاءَتُهَا بَعْدَ كُلِّ صَلَاةٍ سَبَبٌ لِدُخُولِ الجَنَّةِ."},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 3: UAE SOCIAL STUDIES A
    # =========================================================================
    {
        "id": "t1_sst",
        "num": 3,
        "name": "الدراسات الاجتماعية — المسار (أ)  |  UAE Social Studies A",
        "subtitle": "Term 1 Half-Yearly — All School Worksheets & Revision Booklet (كوكبنا الأرضي، المهن والتعليم قديماً، اتحاد بلادي، المياه وهويتي الوطنية)",
        "rtl": True,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "ورقة عمل 1: كوكبنا الأرضي (الحركة اليومية والسنوية)",
                "source_ref": "ورقة عمل كوكبنا الأرضي.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول والثاني: مكونات الأرض وصح أم خطأ",
                        "questions": [
                            {"q": "1. صِلْ مَا تَرَاهُ عَلَى الكُرَةِ الأَرْضِيَّةِ: اللَّوْنُ الأَزْرَقُ يُمَثِّلُ (..........) ، وَاللَّوْنُ الأَخْضَرُ وَالبُنِّيُّ يُمَثِّلُ (..........) ، وَالْغِلَافُ الَّذِي يَتَنَفَّسُ مِنْهُ الإِنْسَانُ يُسَمَّى (..........). [اليَابِسَة - المَاء - الهَوَاء]", "so": "Af-Soomaali: Buuxi saddexda qaybood ee dhulka (Biyaha, Dhulka qalalan, iyo Hawada).", "type": "fill", "ans": "اللَّوْنُ الأَزْرَقُ: المَاءُ | الأَخْضَرُ وَالبُنِّيُّ: اليَابِسَةُ | الغِلَافُ: الهَوَاءُ"},
                            {"q": "2. ضَعْ (✔) أَوْ (✖): تَدُورُ الأَرْضُ حَوْلَ نَفْسِهَا كُلَّ 24 سَاعَةٍ فَيَحْدُثُ اللَّيْلُ وَالنَّهَارُ.", "so": "Af-Soomaali: Sax ama Qalad — Dhulku wuxuu isku wareegaa 24 saacadoodba mar, taasoo keenta habeenka iyo maalinta.", "type": "tf", "ans": "✔"},
                            {"q": "3. ضَعْ (✔) أَوْ (✖): الكَائِنَاتُ الحَيَّةُ لَا تَعِيشُ عَلَى كَوْكَبِ الأَرْضِ.", "so": "Af-Soomaali: Sax ama Qalad — Nooluhu kuma noola meeraha Dhulka.", "type": "tf", "ans": "✖"},
                            {"q": "4. ضَعْ (✔) أَوْ (✖): يُسَمَّى كَوْكَبُ الأَرْضِ بِالكَوْكَبِ الأَصْفَرِ.", "so": "Af-Soomaali: Sax ama Qalad — Meeraha Dhulka waxaa loo yaqaan Meeraha Jaallaha ah (mise Meeraha Buluugga ah)?", "type": "tf", "ans": "✖"},
                            {"q": "5. ضَعْ (✔) أَوْ (✖): كَوْكَبُ الأَرْضِ دَائِرِيُّ الشَّكْلِ (كُرَوِيٌّ).", "so": "Af-Soomaali: Sax ama Qalad — Meeraha Dhulku waa qaab wareegsan/kubbad oo kale.", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: اخْتَرِ الإِجَابَةَ الصَّحِيحَةَ",
                        "questions": [
                            {"q": "1. دَوَرَانُ الأَرْضِ حَوْلَ الشَّمْسِ يَنْتُجُ عَنْهُ ............", "so": "Af-Soomaali: Dooro waxa ka dhasha wareegga Dhulka ee Qorraxda.", "type": "mcq", "options": ["أ- اللَّيْلُ وَالنَّهَارُ", "ب- الفُصُولُ الأَرْبَعَةُ", "ج- كُسُوفُ الشَّمْسِ"], "ans": "ب- الفُصُولُ الأَرْبَعَةُ"},
                            {"q": "2. دَوَرَانُ الأَرْضِ حَوْلَ نَفْسِهَا يَنْتُجُ عَنْهُ ............", "so": "Af-Soomaali: Dooro waxa ka dhasha wareegga Dhulka ee naftiisa.", "type": "mcq", "options": ["أ- خُسُوفُ القَمَرِ", "ب- الفُصُولُ الأَرْبَعَةُ", "ج- اللَّيْلُ وَالنَّهَارُ"], "ans": "ج- اللَّيْلُ وَالنَّهَارُ"},
                            {"q": "3. يُسَمَّى كَوْكَبُ الأَرْضِ بِالكَوْكَبِ ............", "so": "Af-Soomaali: Dooro magaca midabka ee Meeraha Dhulka loo yaqaan.", "type": "mcq", "options": ["أ- الأَصْفَرِ", "ب- الأَزْرَقِ", "ج- الأَخْضَرِ"], "ans": "ب- الأَزْرَقِ"},
                            {"q": "4. يُمَثِّلُ اللَّوْنُ الأَزْرَقُ فِي الكُرَةِ الأَرْضِيَّةِ ............ وَاللَّوْنُ الأَخْضَرُ يُمَثِّلُ ............", "so": "Af-Soomaali: Qor waxa midabka buluugga ah iyo kan cagaaran ku matalaan dhulka.", "type": "fill", "ans": "اللَّوْنُ الأَزْرَقُ: المَاءُ | اللَّوْنُ الأَخْضَرُ: اليَابِسَةُ"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 2",
                "title": "ورقة عمل 2: المهن والتعليم قديماً",
                "source_ref": "ورق عمل المهن والتعليم قديما.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول: ضَعْ (✔) أَوْ (✖)",
                        "questions": [
                            {"q": "1. كَانَ المُطَوَّعُ يُعَلِّمُ الأَوْلَادَ القُرْآنَ فِي الكُتَّابِ.", "so": "Af-Soomaali: Sax ama Qalad — Macallinka (المطوع) wuxuu wiilasha Qur'aanka ku bari jiray dugsiga qadiimka ah (الكتاب).", "type": "tf", "ans": "✔"},
                            {"q": "2. المُطَوَّعَةُ تُعَلِّمُ البَنَاتِ الأَخْلَاقَ وَالقُرْآنَ فِي بَيْتِهَا.", "so": "Af-Soomaali: Sax ama Qalad — Macallimadda (المطوعة) waxay hablaha Qur'aanka iyo akhlaaqda ku bari jirtay gurigeeda.", "type": "tf", "ans": "✔"},
                            {"q": "3. صَيْدُ السَّمَكِ هُوَ المِهْنَةُ الأَسَاسِيَّةُ لِأَهْلِ الجِبَالِ.", "so": "Af-Soomaali: Sax ama Qalad — Kalluumaysigu ma wuxuu ahaa shaqada koowaad ee dadka buuraha deggan?", "type": "tf", "ans": "✖"},
                            {"q": "4. أَهْلُ المَنَاطِقِ الدَّاخِلِيَّةِ يَشْتَهِرُونَ بِالزِّرَاعَةِ وَالرَّعْيِ.", "so": "Af-Soomaali: Sax ama Qalad — Dadka dhulka gudaha deggan waxay caan ku ahaayeen beeraha iyo xoolo-dhaqashada.", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثاني والثالث والرابع: صِلْ وَفَكِّرْ ثُمَّ أَجِبْ",
                        "table": {
                            "headers": ["العَمُود (أ)", "العَمُود (ب) — المِهْنَةُ القَدِيمَةُ"],
                            "rows": [
                                ["1. أَهْلُ الجِبَالِ", "أ- الغَوْصُ وَالصَّيْدُ"],
                                ["2. أَهْلُ الدَّاخِلِ", "ب- صِنَاعَةُ الفَخَّارِ"],
                                ["3. أَهْلُ السَّاحِلِ", "ج- الزِّرَاعَةُ وَالرَّعْيُ"],
                            ],
                        },
                        "questions": [
                            {"q": "1. صِلْ كُلَّ بِيئَةٍ بِمِهْنَتِهَا المُنَاسِبَةِ (أَهْلُ الجِبَالِ / الدَّاخِلِ / السَّاحِلِ):", "so": "Af-Soomaali: Isku beeg deegaan kasta iyo shaqada ay dadkiisu qaban jireen waagii hore.", "type": "fill", "ans": "أَهْلُ الجِبَالِ ← صِنَاعَةُ الفَخَّارِ | أَهْلُ الدَّاخِلِ ← الزِّرَاعَةُ وَالرَّعْيُ | أَهْلُ السَّاحِلِ ← الغَوْصُ وَالصَّيْدُ"},
                            {"q": "2. تَخَيَّلْ أَنَّكَ تَعِيشُ فِي المَنَاطِقِ الدَّاخِلِيَّةِ، مَا هِيَ المِهَنُ الَّتِي سَتُمَارِسُهَا لِتَأْمِينِ غِذَائِكَ كَمَا فَعَلَ الأَجْدَادُ؟", "so": "Af-Soomaali: Qor labada shaqo ee dadka dhulka gudaha ku nool ay qaban jireen.", "type": "lines", "lines": 2, "ans": "الزِّرَاعَةُ وَالرَّعْيُ (تَرْبِيَةُ الحَيَوَانَاتِ)."},
                            {"q": "3. لَوْ كُنْتَ تَعِيشُ قَدِيمًا فِي قَرْيَةٍ بِجِوَارِ البَحْرِ، أَيَّ الأَدَوَاتِ سَتَخْتَارُ؟ (الشَّبَكَةُ وَالقَارِبُ / الفَأْسُ وَالمِحْرَاثُ) وَلِمَاذَا؟", "so": "Af-Soomaali: Dooro qalabka dadka badda ku ag nool adeegsadaan iyo sababta.", "type": "lines", "lines": 2, "ans": "أَخْتَارُ الشَّبَكَةَ وَالقَارِبَ؛ لِأَنَّنِي سَأَعْمَلُ فِي مِهْنَةِ الصَّيْدِ الَّتِي تَحْتَاجُ إِلَى الشَّبَكَةِ وَالقَارِبِ."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 3",
                "title": "ورقة عمل 3: اتحاد بلادي والخطوات التاريخية",
                "source_ref": "ورقة عمل إتحاد بلادي.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول والثاني: صَحْ أَمْ خَطَأْ وَتَصْنِيفُ الإِنْجَازَاتِ",
                        "questions": [
                            {"q": "1. ضَعْ (✔) أَوْ (✖): الشَّيْخُ زَايِد بْنُ سُلْطَان آل نَهْيَان أَوَّلُ مَنْ فَكَّرَ فِي الِاتِّحَادِ.", "so": "Af-Soomaali: Sax ama Qalad — Sheekh Zaayid ma wuxuu ahaa qofkii ugu horreeyay ee ku fakaray midowga Imaaraadka?", "type": "tf", "ans": "✔"},
                            {"q": "2. ضَعْ (✔) أَوْ (✖): اجْتِمَاعُ عَرْقُوبِ السَّدِيرَةِ هُوَ ثَانِي خُطُوَاتِ قِيَامِ الِاتِّحَادِ.", "so": "Af-Soomaali: Sax ama Qalad — Shirkii Arquub Al-Sadiirah ma tallaabadii labaad buu ahaa (mise tii koowaad)?", "type": "tf", "ans": "✖"},
                            {"q": "3. ضَعْ (✔) أَوْ (✖): الشَّيْخُ مُحَمَّد بْنُ رَاشِد آل مَكْتُوم هُوَ حَاكِمُ دُبَيّ.", "so": "Af-Soomaali: Sax ama Qalad — Sheekh Maxamed bin Raashid waa xaakimka Dubai.", "type": "tf", "ans": "✔"},
                            {"q": "4. ضَعْ (✔) أَوْ (✖): المَدَارِسُ مِنَ الخِدْمَاتِ الصِّحِّيَّةِ.", "so": "Af-Soomaali: Sax ama Qalad — Iskuulladu ma waxay ka tirsan yihiin adeegyada caafimaadka (mise waxbarashada)?", "type": "tf", "ans": "✖"},
                            {"q": "5. صَنِّفِ الإِنْجَازَاتِ التَّالِيَةَ (تَعْلِيمِيَّة / صِحِّيَّة / عُمْرَانِيَّة / عَسْكَرِيَّة): بِنَاءُ المَدَارِسِ وَالجَامِعَاتِ - إِنْشَاءُ المُسْتَشْفَيَاتِ - تَعْبِيدُ الطُّرُقِ وَبِنَاءُ الجُسُورِ - تَأْسِيسُ القُوَّاتِ المُسَلَّحَةِ.", "so": "Af-Soomaali: U kala saar afarta guulood: Waxbarasho, Caafimaad, Dhisme/Waddooyin, iyo Ciidan.", "type": "lines", "lines": 2, "ans": "تَعْلِيمِيَّة: بِنَاءُ المَدَارِسِ وَالجَامِعَاتِ | صِحِّيَّة: إِنْشَاءُ المُسْتَشْفَيَاتِ | عُمْرَانِيَّة: تَعْبِيدُ الطُّرُقِ وَبِنَاءُ الجُسُورِ | عَسْكَرِيَّة: تَأْسِيسُ القُوَّاتِ المُسَلَّحَةِ"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: تَرْتِيبُ خُطُوَاتِ قِيَامِ الِاتِّحَادِ وَأَكْمِلِ الفَرَاغَ",
                        "questions": [
                            {"q": "1. رَتِّبْ خُطُوَاتِ قِيَامِ الِاتِّحَادِ (1 إِلَى 4): [ قِيَامُ الِاتِّحَادِ  |  اجْتِمَاعُ دُبَيّ الأَوَّلُ  |  اجْتِمَاعُ عَرْقُوبِ السَّدِيرَةِ  |  اجْتِمَاعُ دُبَيّ الثَّانِي ]", "so": "Af-Soomaali: Sida ay u kala horreeyeen u qor 1 ilaa 4 tallaabooyinka midowga Imaaraadka.", "type": "lines", "lines": 2, "ans": "1- اجْتِمَاعُ عَرْقُوبِ السَّدِيرَةِ  2- اجْتِمَاعُ دُبَيّ الأَوَّلُ  3- اجْتِمَاعُ دُبَيّ الثَّانِي  4- قِيَامُ الِاتِّحَادِ (2 ديسمبر 1971)"},
                            {"q": "2. أَكْمِلْ بِـ (عَلَمَ / السِّلَاحِ): «إِذَا كُنْتَ تَعْمَلُ ضَابِطًا فِي القُوَّاتِ المُسَلَّحَةِ لِحِمَايَةِ وَطَنِكَ الغَالِي فَأَنْتَ بِحَاجَةٍ إِلَى ............ كَيْ تَرْفَعَ ............ بِلَادِكَ.»", "so": "Af-Soomaali: Buuxi labada erey ee meelaha bannaan (hubka iyo calanka).", "type": "fill", "ans": "السِّلَاحِ / عَلَمَ"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 4",
                "title": "ورقة عمل 4: بوكليت نصف العام (الهوية الوطنية والتراث والمياه)",
                "source_ref": "بوكليت نصف العام.pdf + حل بوكليت نصف العام.pdf",
                "sections": [
                    {
                        "heading": "السؤال الأول والثاني: المَفَاهِيمُ التُّرَاثِيَّةُ وَالمِهَنُ القَدِيمَةُ",
                        "word_bank": ["السَّنَع", "الصَّقْلَة", "التَّرَابُط"],
                        "questions": [
                            {"q": "1. لُعْبَةٌ تُرَاثِيَّةٌ قَدِيمَةٌ كَانَ يَلْعَبُهَا الأَطْفَالُ: ............", "so": "Af-Soomaali: Dooro magaca ciyaar dhaqameedka carruurta (صقلة).", "type": "fill", "ans": "الصَّقْلَة"},
                            {"q": "2. التَّعَاوُنُ بَيْنَ أَفْرَادِ المُجْتَمَعِ: ............", "so": "Af-Soomaali: Dooro ereyga macnihiisu yahay iskaashiga bulshada (الترابط).", "type": "fill", "ans": "التَّرَابُط"},
                            {"q": "3. السُّلُوكُ وَالآدَابُ الحَسَنَةُ الَّتِي نَلْتَزِمُ بِهَا: ............", "so": "Af-Soomaali: Dooro ereyga macnihiisu yahay dhaqanka iyo asluubta wanaagsan (السنع).", "type": "fill", "ans": "السَّنَع"},
                            {"q": "4. ضَعْ (✔) أَوْ (✖): كَانَتِ النِّسَاءُ قَدِيمًا يَصْنَعْنَ التَّلِّي.", "so": "Af-Soomaali: Sax ama Qalad — Haweenku waagii hore waxay samayn jireen dharka 'Talli'.", "type": "tf", "ans": "✔"},
                            {"q": "5. ضَعْ (✔) أَوْ (✖): الصَّقْلَةُ مِنَ الأَلْعَابِ الحَدِيثَةِ.", "so": "Af-Soomaali: Sax ama Qalad — 'Al-Saqlah' ma ciyaar casri ah baa?", "type": "tf", "ans": "✖"},
                            {"q": "6. ضَعْ (✔) أَوْ (✖): صِنَاعَةُ الخُوصِ مِنَ المِهَنِ الحَدِيثَةِ.", "so": "Af-Soomaali: Sax ama Qalad — Farsamada caleenta timirta (الخوص) ma shaqo casri ah baa?", "type": "tf", "ans": "✖"},
                            {"q": "7. ضَعْ (✔) أَوْ (✖): الغَوْصُ عَلَى اللُّؤْلُؤِ مِنَ المِهَنِ القَدِيمَةِ.", "so": "Af-Soomaali: Sax ama Qalad — Quusidda luulka waxay ahayd shaqo qadiimi ah.", "type": "tf", "ans": "✔"},
                        ],
                    },
                    {
                        "heading": "السؤال الثالث والرابع: تَصْنِيفُ أَنْوَاعِ المِيَاهِ وَأَكْمِلِ العِبَارَاتِ",
                        "word_bank": ["الفَضَاء", "عَرْقُوب السَّدِيرَة", "صِنَاعَة السُّفُن", "مُحَمَّد بْن رَاشِد", "المِيَاه"],
                        "questions": [
                            {"q": "1. صَنِّفْ أَنْوَاعَ المِيَاهِ فِي الإِمَارَاتِ إِلَى (مِيَاهٍ سَطْحِيَّةٍ) وَ (مِيَاهٍ جَوْفِيَّةٍ): [البِحَار - الأَنْهَار - الأَوْدِيَة - الآبَار - العُيُون وَاليَنَابِيع]", "so": "Af-Soomaali: U kala saar ilaha biyaha: Biyaha dusha sare (سطحية) iyo Biyaha dhulka hoostiisa (جوفية).", "type": "lines", "lines": 2, "ans": "مِيَاهٌ سَطْحِيَّةٌ: البِحَارُ، الأَنْهَارُ، الأَوْدِيَةُ | مِيَاهٌ جَوْفِيَّةٌ: الآبَارُ، العُيُونُ وَاليَنَابِيعُ"},
                            {"q": "2. أَوَّلُ اجْتِمَاعٍ لِقِيَامِ الِاتِّحَادِ كَانَ فِي مَنْطِقَةِ ............", "so": "Af-Soomaali: Buuxi meesha uu ka dhacay shirkii 1aad ee midowga.", "type": "fill", "ans": "عَرْقُوب السَّدِيرَة"},
                            {"q": "3. نَائِبُ رَئِيسِ الدَّوْلَةِ الحَالِي الشَّيْخُ ............", "so": "Af-Soomaali: Buuxi magaca Madaxweyne Ku-xigeenka hadda.", "type": "fill", "ans": "مُحَمَّد بْن رَاشِد"},
                            {"q": "4. المَكَانُ الَّذِي تُوجَدُ فِيهِ الأَرْضُ وَالشَّمْسُ وَالقَمَرُ ............", "so": "Af-Soomaali: Buuxi halka ay ku yaallaan dhulka, qorraxda iyo dayaxu (Hawada Sare).", "type": "fill", "ans": "الفَضَاء"},
                            {"q": "5. مِنَ المِهَنِ القَدِيمَةِ لِلْأَجْدَادِ ............", "so": "Af-Soomaali: Buuxi shaqo qadiimi ah.", "type": "fill", "ans": "صِنَاعَة السُّفُن"},
                            {"q": "6. أُغْلِقُ صُنْبُورَ المَاءِ لِأُسَاهِمَ فِي تَوْفِيرِ ............", "so": "Af-Soomaali: Buuxi waxa la badbaadiyo marka qasabadda la xidho.", "type": "fill", "ans": "المِيَاه"},
                        ],
                    },
                ],
            },
        ],
    },

    # =========================================================================
    # SUBJECT 4: ENGLISH
    # =========================================================================
    {
        "id": "t1_english",
        "num": 4,
        "name": "English  |  اللغة الإنجليزية",
        "subtitle": "Term 1 Half-Yearly — All 8 School Worksheets (Reading Comp. 1 & 2, Grateful Gull, Singular/Plural, Countable/Uncountable, Pronouns, Sentence Completion, Revision WS)",
        "rtl": False,
        "worksheets": [
            {
                "code": "WS 1",
                "title": "Worksheet 1: Reading Comprehension 01 (The Wise Bird)",
                "source_ref": "READING COMPREHENSION WORKSHEET 01 .pdf",
                "sections": [
                    {
                        "heading": "Read the passage carefully and answer the questions below",
                        "passage": "<b>The Wise Bird</b><br>One day, a tired man was resting under a tree when he heard a bird singing sweetly. He was so pleased with the song that the next night he set a trap for it and caught it. “Now that I have caught you,” he cried, “you will always sing to me.” “We birds never sing in a cage,” said the bird. “But let me go free, and I’ll tell you three things which will be of great use to you.” The man set the bird free, and it flew up to a branch of a tree and said: “Never believe a captive’s promise; that’s one thing. Then again: Keep what you have. And the third piece of advice is: Do not feel sad about what is lost forever.” Saying this, the bird flew away happily.",
                        "questions": [
                            {"q": "1. Why did the man catch the bird?", "so": "Af-Soomaali: Dooro sababta ninku shimbirta u qabtay.", "type": "mcq", "options": ["a) He wanted to eat it.", "b) He liked its sweet song and wanted it to sing for him.", "c) He wanted to sell it.", "d) He was afraid of it."], "ans": "b) He liked its sweet song and wanted it to sing for him."},
                            {"q": "2. How did the bird escape?", "so": "Af-Soomaali: Dooro sidii ay shimbirtu ku baxsaday.", "type": "mcq", "options": ["a) It broke the cage and flew away.", "b) It ran away when the man slept.", "c) It asked the man to set it free and promised advice.", "d) It flew away when the trap opened."], "ans": "c) It asked the man to set it free and promised advice."},
                            {"q": "3. What was the first thing the bird told the man?", "so": "Af-Soomaali: Dooro waanadii koowaad ee shimbirtu u sheegtay.", "type": "mcq", "options": ["a) Never believe a captive's promise", "b) Keep what you have", "c) Do not feel sad", "d) Always trust everyone"], "ans": "a) Never believe a captive's promise"},
                            {"q": "4. What did the bird do after giving advice?", "so": "Af-Soomaali: Dooro waxa shimbirtu samaysay markay talada bixisay.", "type": "mcq", "options": ["a) It stayed with the man", "b) It flew away happily", "c) It went back into the cage", "d) It cried"], "ans": "b) It flew away happily"},
                            {"q": "5. Where was the man resting when he heard the bird?", "so": "Af-Soomaali: Qor meesha ninku ku nasanayay markuu maqlay shimbirta.", "type": "lines", "lines": 2, "ans": "The man was resting under a tree."},
                            {"q": "6. What did the bird say about birds in cages?", "so": "Af-Soomaali: Qor waxay shimbirtu tidhi oo ku saabsan shimbiraha qafiska ku jira.", "type": "lines", "lines": 2, "ans": "The bird said that birds never sing in a cage."},
                            {"q": "7. Why is it important to respect the freedom of animals and birds?", "so": "Af-Soomaali: Qor sababta ay muhiim u tahay in la ixtiraamo xorriyadda xayawaanka iyo shimbiraha.", "type": "lines", "lines": 2, "ans": "Because animals and birds feel happy and safe when they are free in nature."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 2",
                "title": "Worksheet 2: Lesson 1 — The Grateful Gull (Story Chart)",
                "source_ref": "LESSON1 - GRATEFUL GULL WORKSHEET.pdf",
                "sections": [
                    {
                        "heading": "Activity: Read the story 'The Grateful Gull' and complete the story chart",
                        "questions": [
                            {"q": "1. Who is the story about?", "so": "Af-Soomaali: Qor cidda ay sheekadu ku saabsan tahay.", "type": "short", "ans": "Betty, her Mother, Father, and a little gull."},
                            {"q": "2. What happened first? (To the gull)", "so": "Af-Soomaali: Qor waxa markii hore ku dhacay shimbirta (gull).", "type": "lines", "lines": 2, "ans": "The gull's wings were covered with oil from a ship, so she could not fly."},
                            {"q": "3. Who helped whom first?", "so": "Af-Soomaali: Qor cidda markii hore caawisay cidda kale.", "type": "short", "ans": "Betty and her mother helped the gull by cleaning the oil off her wings."},
                            {"q": "4. What happened next? (With Betty's father)", "so": "Af-Soomaali: Qor waxa xigay ee dhacay markii dambana (aabaha).", "type": "lines", "lines": 2, "ans": "Betty's father's boat got lost in the thick fog at sea."},
                            {"q": "5. Who helped whom next?", "so": "Af-Soomaali: Qor cidda caawisay aabaha.", "type": "short", "ans": "The gull helped Betty's father by screeching loudly and guiding his boat safely to shore."},
                            {"q": "6. Complete the moral: From Betty and her mother we learned __________; from the gull we learned __________.", "so": "Af-Soomaali: Buuxi casharka aan ka barannay Betty/hooyadeed iyo shimbirta.", "type": "lines", "lines": 2, "ans": "From Betty and her mother we learned kindness; from the gull we learned to be grateful."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 3",
                "title": "Worksheet 3: Common Nouns — Singular and Plural",
                "source_ref": "Common Nouns-Singular and Plural-WORKSHEET.pdf",
                "sections": [
                    {
                        "heading": "Write the singular and plural forms in the table below",
                        "table": {
                            "headers": ["No.", "Singular (One)", "Plural (More than one)"],
                            "rows": [
                                ["1.", "a cat", "a) three ______________"],
                                ["2.", "a ______________ (car)", "b) four ______________"],
                                ["3.", "a ______________ (book)", "c) many ______________"],
                                ["4.", "a ______________ (bus)", "d) two ______________"],
                                ["5.", "a box", "e) three ______________"],
                                ["6.", "a ______________ (chair)", "f) two ______________"],
                                ["7.", "a ______________ (tree)", "g) many ______________"],
                                ["8.", "a ______________ (cup)", "h) three ______________"],
                            ],
                        },
                        "questions": [
                            {"q": "Write the missing singular and plural words for rows 1 to 8 above (remember -es for bus/box):", "so": "Af-Soomaali: Qor kalmada keliga ah (singular) iyo wadarteeda (plural) sadar kasta oo 1 ilaa 8 ah.", "type": "lines", "lines": 3, "ans": "1. a cat -> cats | 2. a car -> cars | 3. a book -> books | 4. a bus -> buses | 5. a box -> boxes | 6. a chair -> chairs | 7. a tree -> trees | 8. a cup -> cups"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 4",
                "title": "Worksheet 4: Grammar — Countable and Uncountable Nouns",
                "source_ref": "COUNTABLE AND UNCOUNTABLE NOUNS WORKSHEET.pdf",
                "sections": [
                    {
                        "heading": "I. Circle the Correct Word",
                        "questions": [
                            {"q": "1. I have two ( apple / apples ) in my bag.", "so": "Af-Soomaali: Goobo geli ereyga saxda ah.", "type": "mcq", "options": ["apple", "apples"], "ans": "apples"},
                            {"q": "2. She drinks ( milk / milks ) every morning.", "so": "Af-Soomaali: Goobo geli ereyga saxda ah.", "type": "mcq", "options": ["milk", "milks"], "ans": "milk"},
                            {"q": "3. He has three ( pen / pens ) on his desk.", "so": "Af-Soomaali: Goobo geli ereyga saxda ah.", "type": "mcq", "options": ["pen", "pens"], "ans": "pens"},
                            {"q": "4. There is ( sand / sands ) on the beach.", "so": "Af-Soomaali: Goobo geli ereyga saxda ah.", "type": "mcq", "options": ["sand", "sands"], "ans": "sand"},
                            {"q": "5. I eat ( rice / rices ) for lunch.", "so": "Af-Soomaali: Goobo geli ereyga saxda ah.", "type": "mcq", "options": ["rice", "rices"], "ans": "rice"},
                        ],
                    },
                    {
                        "heading": "II. Sort the Words Into the Correct Column",
                        "word_bank": ["egg", "juice", "chair", "sugar", "flower", "water", "ball", "air", "book", "rice", "cat", "milk", "pen", "sand", "apple"],
                        "table": {
                            "headers": ["Countable Nouns (✔)", "Uncountable Nouns (✖)"],
                            "rows": [["", ""], ["", ""], ["", ""], ["", ""]],
                        },
                        "questions": [
                            {"q": "Write each word from the box into the Countable or Uncountable column above:", "so": "Af-Soomaali: U kala saar ereyada sanduuqa ku yaalla kuwa la tirin karo (Countable) iyo kuwa aan la tirin karin (Uncountable).", "type": "lines", "lines": 2, "ans": "Countable: egg, chair, flower, ball, book, cat, pen, apple | Uncountable: juice, sugar, water, air, rice, milk, sand"},
                        ],
                    },
                    {
                        "heading": "III. Fill in the Blanks & IV. Correct the Mistake",
                        "word_bank": ["books", "water", "flowers", "sugar", "eggs", "milk", "balls", "rice"],
                        "questions": [
                            {"q": "1. I have four __________ in my bag.   |   2. She poured __________ into the glass.", "so": "Af-Soomaali: Ka soo qaado ereyada saxda ah sanduuqa sare oo ku buuxi meelaha bannaan.", "type": "fill", "ans": "1. books | 2. water"},
                            {"q": "3. There are three __________ in the garden.   |   4. He added __________ to the tea.", "so": "Af-Soomaali: Ka soo qaado ereyada saxda ah sanduuqa sare oo ku buuxi meelaha bannaan.", "type": "fill", "ans": "3. flowers | 4. sugar"},
                            {"q": "5. I can see two __________ on the table.   |   6. The baby drinks __________ every morning.", "so": "Af-Soomaali: Ka soo qaado ereyada saxda ah sanduuqa sare oo ku buuxi meelaha bannaan.", "type": "fill", "ans": "5. eggs | 6. milk"},
                            {"q": "7. We kicked the __________ in the playground.   |   8. Mother cooked __________ for dinner.", "so": "Af-Soomaali: Ka soo qaado ereyada saxda ah sanduuqa sare oo ku buuxi meelaha bannaan.", "type": "fill", "ans": "7. balls | 8. rice"},
                            {"q": "9. Correct the mistakes: (a) I drink two milks every day.  (b) She has three rices for lunch.  (c) I have one sugars in my tea.", "so": "Af-Soomaali: Sax khaladaadka ku jira saddexdan jumladood oo dib u qor iyagoo sax ah.", "type": "lines", "lines": 3, "ans": "(a) I drink milk every day. (b) She has rice for lunch. (c) I have one spoon of sugar in my tea (or I have sugar in my tea)."},
                        ],
                    },
                ],
            },
            {
                "code": "WS 5",
                "title": "Worksheet 5: Reading Comprehension 02 (Freddie Frog & Betty Bee)",
                "source_ref": "READING -WORKSHEET 2.pdf",
                "sections": [
                    {
                        "heading": "A. Read this passage and answer the questions",
                        "passage": "Freddie Frog was very lazy. He hated to jump and swim like the other frogs. At night, when all the frogs met and croaked together, Freddie would shout, “BE QUIET.” During the day, he would sit on his lily pad with his eyes closed and tongue sticking out. If an insect sat on his tongue by mistake, he would swallow it. One day, naughty Betty Bee played a trick on him. She sat on Freddie’s tongue. Sleepy Freddie thought Betty Bee was a big tasty fly and quickly closed his mouth. “AAAAH!” shouted Freddie, as Betty Bee stung him and flew away. Freddie learnt his lesson.",
                        "questions": [
                            {"q": "1. Complete the last line of the story on your own: He ______________________________.", "so": "Af-Soomaali: Dhammaystir jumladda u dambaysa sheekada adigoo qoraya wuxuu Freddie bartay.", "type": "lines", "lines": 2, "ans": "He stopped being lazy and became active like the other frogs."},
                            {"q": "2. Why did Freddie shout at the other frogs?", "so": "Af-Soomaali: Qor sababta uu Freddie ugu qayliyay rahyada kale.", "type": "lines", "lines": 2, "ans": "He shouted at them because they were croaking together at night and disturbing him."},
                            {"q": "3. Write what the other frogs in the pond do in a day (unlike lazy Freddie):", "so": "Af-Soomaali: Qor waxa ay rahyada kale sameeyaan maalintii/habeenkii.", "type": "lines", "lines": 2, "ans": "They jump, swim, and meet at night to croak together."},
                            {"q": "4. Write the opposites of these words from the passage: a. hate × ______  b. quiet × ______  c. big × ______", "so": "Af-Soomaali: Qor liddiga saddexdan erey (hate, quiet, big).", "type": "fill", "ans": "a. love / like  b. loud / noisy  c. small / little"},
                            {"q": "5. Name 3 animals and the sounds they make (e.g., frogs croak, bees buzz):", "so": "Af-Soomaali: Qor 3 xayawaan iyo codadka ay sameeyaan.", "type": "lines", "lines": 2, "ans": "Dogs bark, cats meow, lions roar (or ducks quack, cows moo)."},
                            {"q": "6. Instead of shouting 'BE QUIET', how can you say the same thing in a nice and gentle way?", "so": "Af-Soomaali: Qor qaab edeb iyo naxariis leh oo lagu dhaho 'Aamus' (tusaale: Fadlan codka hoos u dhig).", "type": "lines", "lines": 2, "ans": "Please be quiet / Could you please speak softly?"},
                        ],
                    }
                ],
            },
            {
                "code": "WS 6",
                "title": "Worksheet 6: Pronouns Worksheet (Subject & Object Pronouns)",
                "source_ref": "G 02 PRONOUN WORKSHEET.pdf",
                "sections": [
                    {
                        "heading": "A. Complete the sentences with the correct word from the box",
                        "word_bank": ["They", "You", "We", "It", "She"],
                        "questions": [
                            {"q": "1. Varun and I are out in the park. __________ are playing with friends.", "so": "Af-Soomaali: Ku buuxi magac-u-yaalka saxda ah (annaga).", "type": "fill", "ans": "We"},
                            {"q": "2. Sumi is in Nagpur this week. __________ is visiting her grandparents.", "so": "Af-Soomaali: Ku buuxi magac-u-yaalka saxda ah (iyada).", "type": "fill", "ans": "She"},
                            {"q": "3. Listen carefully, children. __________ must all come to school on Saturday.", "so": "Af-Soomaali: Ku buuxi magac-u-yaalka saxda ah (idinka).", "type": "fill", "ans": "You"},
                            {"q": "4. The sun is high in the sky. __________ is shining brightly.", "so": "Af-Soomaali: Ku buuxi magac-u-yaalka saxda ah (shidda/wax).", "type": "fill", "ans": "It"},
                            {"q": "5. My parents are in the kitchen. __________ are making dosas.", "so": "Af-Soomaali: Ku buuxi magac-u-yaalka saxda ah (iyaga).", "type": "fill", "ans": "They"},
                        ],
                    },
                    {
                        "heading": "B. Choose the correct word to complete each sentence",
                        "questions": [
                            {"q": "1. I am hurt. Will you take __________ to the hospital? ( I / me )", "so": "Af-Soomaali: Dooro ereyga saxda ah.", "type": "mcq", "options": ["I", "me"], "ans": "me"},
                            {"q": "2. Neeta and Sameera need some help. Please help __________. ( them / they )", "so": "Af-Soomaali: Dooro ereyga saxda ah.", "type": "mcq", "options": ["them", "they"], "ans": "them"},
                            {"q": "3. Rahul is hungry. I will make __________ a sandwich. ( him / he )", "so": "Af-Soomaali: Dooro ereyga saxda ah.", "type": "mcq", "options": ["him", "he"], "ans": "him"},
                            {"q": "4. Our teacher has asked __________ to stay after class today. ( we / us )", "so": "Af-Soomaali: Dooro ereyga saxda ah.", "type": "mcq", "options": ["we", "us"], "ans": "us"},
                            {"q": "5. Anika is a new student. We should talk to __________. ( her / she )", "so": "Af-Soomaali: Dooro ereyga saxda ah.", "type": "mcq", "options": ["her", "she"], "ans": "her"},
                            {"q": "6. I missed the bus. Will you please take __________ to school? ( I / me )", "so": "Af-Soomaali: Dooro ereyga saxda ah.", "type": "mcq", "options": ["I", "me"], "ans": "me"},
                        ],
                    },
                ],
            },
            {
                "code": "WS 7",
                "title": "Worksheet 7: Sentence Completion (My Best Friend)",
                "source_ref": "Sentence Completion Worksheet.pdf",
                "sections": [
                    {
                        "heading": "Write about your best friend by completing these sentences",
                        "questions": [
                            {"q": "1. What is the name of your best friend?  My best friend's name is __________.", "so": "Af-Soomaali: Qor magaca saaxiibkaa ugu dhow.", "type": "short", "ans": "My best friend's name is Ali. (Accept any valid name)"},
                            {"q": "2. Where do you meet your best friend?  I meet my best friend __________.", "so": "Af-Soomaali: Qor meesha aad kula kulanto saaxiibkaa.", "type": "short", "ans": "I meet my best friend at school."},
                            {"q": "3. What is your best friend good at?  My best friend is good at __________.", "so": "Af-Soomaali: Qor waxa uu saaxiibkaa ku fiican yahay.", "type": "short", "ans": "My best friend is good at football / drawing."},
                            {"q": "4. What do you like to do together?  We like to __________.", "so": "Af-Soomaali: Qor waxa aad wada samaysaan.", "type": "short", "ans": "We like to play and read books together."},
                            {"q": "5. Why is your best friend special to you?  My best friend is special because __________.", "so": "Af-Soomaali: Qor sababta uu saaxiibkaa muhiim kuugu yahay.", "type": "short", "ans": "My best friend is special because he/she is kind and helpful."},
                        ],
                    }
                ],
            },
            {
                "code": "WS 8",
                "title": "Worksheet 8: Half-Yearly Examination Revision Worksheet (Reading, Grammar, Writing, Literature)",
                "source_ref": "G 02 ENG HY REVISION WORKSHEET 2026-27 (2).pdf",
                "sections": [
                    {
                        "heading": "Section A — Reading Comprehension (Meera's Tiny Seed)",
                        "passage": "One morning, Meera found a small seed in her garden. She wondered what kind of plant it would become. She dug a little hole in the soil and carefully placed the seed inside. Then, she covered it with soil and gave it some water. Every morning, Meera checked the spot before going to school. For many days, nothing happened. Meera did not give up. She continued to water the soil and made sure the seed received enough sunlight. After a week, a tiny green shoot appeared. Meera was very excited. Soon, the little shoot had become a healthy plant with bright green leaves. Meera smiled proudly and said, “With patience and care, even a tiny seed can grow into something beautiful.”",
                        "questions": [
                            {"q": "1. Where did Meera find the seed?", "so": "Af-Soomaali: Dooro meesha Meera ka heshay iniinta.", "type": "mcq", "options": ["A. in her classroom", "B. in her garden", "C. near the park", "D. on the road"], "ans": "B. in her garden"},
                            {"q": "2. What did Meera do first after finding the seed?", "so": "Af-Soomaali: Dooro waxa ay Meera marka hore samaysay.", "type": "mcq", "options": ["A. She threw it away.", "B. She gave it to her friend.", "C. She planted it in the soil.", "D. She took it to school."], "ans": "C. She planted it in the soil."},
                            {"q": "3. Why did Meera continue to water the soil?", "so": "Af-Soomaali: Dooro sababta ay waraabinta u sii waday.", "type": "mcq", "options": ["A. She wanted the seed to grow.", "B. She wanted to make mud.", "C. She wanted to clean the garden.", "D. She wanted to find another seed."], "ans": "A. She wanted the seed to grow."},
                            {"q": "4. What appeared after a week?", "so": "Af-Soomaali: Dooro waxa soo baxay toddobaad ka dib.", "type": "mcq", "options": ["A. a flower", "B. a fruit", "C. a tiny green shoot", "D. a large tree"], "ans": "C. a tiny green shoot"},
                            {"q": "5. Which quality does Meera show in the story?", "so": "Af-Soomaali: Dooro dabeecadda wanaagsan ee Meera muujisay (dulqaad).", "type": "mcq", "options": ["A. laziness", "B. patience", "C. anger", "D. carelessness"], "ans": "B. patience"},
                            {"q": "6. What do seeds need to grow?", "so": "Af-Soomaali: Dooro waxa iniintu u baahan tahay si ay u korto.", "type": "mcq", "options": ["A. water and sunlight", "B. toys and books", "C. sand and stones", "D. food and clothes"], "ans": "A. water and sunlight"},
                            {"q": "7. What happened to the little shoot?", "so": "Af-Soomaali: Dooro waxa ku dhacay geedkii yaraa.", "type": "mcq", "options": ["A. It disappeared", "B. It became a healthy plant", "C. It was taken to school", "D. It turned into a flower immediately"], "ans": "B. It became a healthy plant"},
                            {"q": "8. What is the main lesson of the story?", "so": "Af-Soomaali: Dooro casharka ugu weyn ee sheekadan.", "type": "mcq", "options": ["A. Plants do not need care", "B. We should give up when things take time", "C. Patience and care can help things grow", "D. Seeds should be kept inside a box"], "ans": "C. Patience and care can help things grow"},
                            {"q": "9. What did Meera do to help the seed grow?", "so": "Af-Soomaali: Qor waxay Meera samaysay si iniintu u korto.", "type": "lines", "lines": 2, "ans": "She planted the seed in soil, watered it every day, and gave it enough sunlight."},
                            {"q": "10. Why do you think Meera felt proud when she saw the plant?", "so": "Af-Soomaali: Qor sababta ay Meera u faantay markay aragtay geedka.", "type": "lines", "lines": 2, "ans": "Because her patience and hard work helped the tiny seed grow into a healthy plant."},
                        ],
                    },
                    {
                        "heading": "Section B — Grammar & Writing (Pronouns, Articles, Countable, Prepositions, School Bag)",
                        "word_bank": ["above", "on", "in", "behind", "under"],
                        "questions": [
                            {"q": "11. Use the correct pronoun: a) Mother gave the pencils to ____ (we/us). b) ____ are reading a story (They/Them). c) Ahmed has a bike; ____ rides it daily (He/Him). d) The cat is sleeping; ____ is on the mat (Me/It).", "so": "Af-Soomaali: Ku buuxi magac-u-yaalka saxda ah afarta meelood ee bannaan.", "type": "fill", "ans": "a) us  b) They  c) He  d) It"},
                            {"q": "12. Complete with a, an, or the: a) He has ___ cat.  b) ___ sun is bright.  c) Riya has ___ umbrella.  d) Father bought ___ new car.", "so": "Af-Soomaali: Ku buuxi (a, an, ama the) afarta meelood.", "type": "fill", "ans": "a) a  b) The  c) an  d) a"},
                            {"q": "13. Which sentence is correct?", "so": "Af-Soomaali: Dooro jumladda naxwe ahaan saxda ah.", "type": "mcq", "options": ["A. The flowers are beautiful.", "B. The flowers beautiful are.", "C. Beautiful the flowers are.", "D. The flowers is beautiful."], "ans": "A. The flowers are beautiful."},
                            {"q": "14. Write Countable (C) or Uncountable (U): a) three apples ____  b) some rice ____  c) some water ____  d) some sugar ____", "so": "Af-Soomaali: Ku qor (C) haddii la tirin karo ama (U) haddii aan la tirin karin.", "type": "fill", "ans": "a) C  b) U  c) U  d) U"},
                            {"q": "15. Complete with (above, on, in, behind, under): a) Bird flying ____ the tree. b) Cat ____ the box. c) Apple ____ the box. d) Dog sleeping ____ the table.", "so": "Af-Soomaali: Ku buuxi ereyada booska sheega (above, in, on, under).", "type": "fill", "ans": "a) above  b) in  c) on  d) under"},
                            {"q": "16. Describe your school bag (write 4 sentences about its colour/size, material, what you keep inside, and how you keep it clean):", "so": "Af-Soomaali: Qor 4 jumladood oo ku saabsan shandaddaada dugsiga (midabka, waxa ku jira, iyo sidaad u nadiifiso).", "type": "lines", "lines": 4, "ans": "My school bag is blue and big. It is made of strong cloth. I keep my books and lunchbox inside it. I keep it clean and neat every week."},
                        ],
                    },
                    {
                        "heading": "Section C — Literature (Grateful Gull, Fairy, Cuckoo Bird, No One Can See Me)",
                        "word_bank": ["brightly", "whispered", "curious", "wings"],
                        "questions": [
                            {"q": "17. What happened to the gull? Why was she unable to fly?", "so": "Af-Soomaali: Qor waxa ku dhacay shimbirta iyo sababta ay u duuli kari wayday.", "type": "lines", "lines": 2, "ans": "The gull was covered in oil from a ship, so she could not fly."},
                            {"q": "18. What does the speaker want to know about the flowers? (If I Could Be a Fairy Now)", "so": "Af-Soomaali: Qor waxa gabayaagu rabo inuu ogaado oo ubaxyadu ka hadlaan.", "type": "short", "ans": "The speaker wants to know what the flowers find to talk about."},
                            {"q": "19. Complete using the word bank: a) The butterfly opened its ______.  b) The girl ______ secrets to her friend.  c) The sun was shining ______ in the sky.  d) The ______ child checked the box.", "so": "Af-Soomaali: Ka soo qaado ereyada sanduuqa sare oo ku buuxi afarta jumladood.", "type": "fill", "ans": "a) wings  b) whispered  c) brightly  d) curious"},
                            {"q": "20. Poem 'Have You Seen the Cuckoo Bird': \"The cuckoo on our champak tree / Is hidden from our sight / Because the leaves are thick and close / But how he sings at night!\"  (i) Which two words rhyme?  (ii) How does the speaker know the Cuckoo is there?", "so": "Af-Soomaali: (i) Qor labada erey ee isku qaafiyadda ah (ii) Qor sida uu ku ogaaday in shimbirtu geedka saaran tahay.", "type": "lines", "lines": 2, "ans": "(i) sight and night  (ii) Because he often hears him singing from the champak tree."},
                            {"q": "21. Story 'No One Can See Me': In a lovely garden, a small green cricket hopped happily in the green grass, while the mouse was afraid and hiding from a cat.  (a) Where did the cricket live?  (b) Why was the mouse afraid?  (c) Why was the cricket sure no one could find him?", "so": "Af-Soomaali: Qor meesha cricket-ku ku noolaa, sababta jiirku u cabsanayay, iyo sababta cricket-ku u aaminsanaa inaan la arkayn.", "type": "lines", "lines": 3, "ans": "(a) In a lovely garden.  (b) Because a cat had come into the garden.  (c) Because he was as green as the green grass around him."},
                            {"q": "22. \"Mother will know what to do.\" — (i) Who said these words?  (ii) What did Mother do?", "so": "Af-Soomaali: Qor qofka hadalkan yidhi iyo waxa hooyadu samaysay.", "type": "lines", "lines": 2, "ans": "(i) Betty said these words.  (ii) She worked hard to clean the oil off the gull's wings."},
                        ],
                    },
                ],
            },
        ],
    },
]
