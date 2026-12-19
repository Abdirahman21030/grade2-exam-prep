# -*- coding: utf-8 -*-
"""
January 2027 Monthly Test — Days 5 to 8 (Official Syllabus 100% Aligned)
5. Computer Science (Wed 20/01/27): Chapter 3: Tux Paint ONLY
6. Islamic Education A (Thu 21/01/27): سورة القدر + السيدة فاطمة رضي الله عنها
7. English (Fri 22/01/27): Unseen Passage, Prepositions of Time, Conjunctions, Describe a Process, Bumoni's Banana Trees
8. Science (Mon 25/01/27): Chapter 9: Air + Chapter 13: Rocks of the Earth
"""

TERM2_SUBJECTS_PART2 = [
    # =========================================================================
    # DAY 5 — WED 20/01/27: COMPUTER SCIENCE (TUX PAINT ONLY)
    # =========================================================================
    {
        "id": "cs",
        "term": "term2",
        "title": "Computer Science",
        "subtitle": "Chapter 3: Tux Paint",
        "part": "en",
        "examDate": "Wed 20/01/27",
        "examDateShort": "20 Jan",
        "examDay": "Day 5 • Wed 20 Jan",
        "examOrder": 5,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#0284C7",
        "softBg": "#F0F9FF",
        "border": "#BAE6FD",
        "image": "images/img_cs.svg",
        "sticker": {"icon": "🐧", "title": "Tux Paint Master"},
        "syllabusPills": ["Chapter 3: Tux Paint", "Tools & Magic Effects"],
        "labType": "tux_window",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="6" width="28" height="20" rx="4" fill="#0284C7"/><rect x="14" y="26" width="8" height="4" fill="#0369A1"/><rect x="10" y="30" width="16" height="2.5" rx="1" fill="#0284C7"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Tux Paint Interface (5 Main Parts) <button class="play-btn" onclick="speakKey('jan27_cs_parts')">🔊 Listen</button></h3>
            <ul>
              <li><strong>What is Tux Paint?</strong> A <em>free drawing software</em> for kids with <strong>Tux the Penguin</strong> mascot and fun <strong>sound effects</strong>! <span class="so-hint">🇸🇴 Barnaamij sawir-gacmeed oo bilaash ah</span></li>
              <li><strong>Toolbar (Left):</strong> Holds tools like Paint, Stamp, Lines, Shapes, Text, Fill, Magic, Eraser, Undo/Redo, Save &amp; Quit.</li>
              <li><strong>Drawing Canvas (Center):</strong> The big blank area where we draw. <span class="so-hint">🇸🇴 Meesha lagu sawiro</span></li>
              <li><strong>Selector / Brushes (Right):</strong> Shows brush shapes, stamps, or Magic effects for the selected tool.</li>
              <li><strong>Colors Palette (Bottom) &amp; Help Area:</strong> Pick colors and read helpful tips from Tux!</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Favorite Tools &amp; Magic Effects <button class="play-btn" onclick="speakKey('jan27_cs_tools')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Paint Tool:</strong> Freehand drawing with different brush shapes.</li>
              <li><strong>Stamp Tool:</strong> Adds ready-made sticker pictures (like animals, trees &amp; ducks!).</li>
              <li><strong>Shapes Tool:</strong> Draws geometric shapes with a unique <strong>Rotation</strong> feature! <span class="so-hint">🇸🇴 Qalabka qaababka oo la wareejin karo</span></li>
              <li><strong>Lines Tool:</strong> Draws straight lines using the same brush shapes as Paint.</li>
              <li><strong>Magic Tool:</strong> Special effects like <em>Real Rainbow, Grass, Bricks, Drip, Edges, Flower</em> &amp; <em>Foam</em>!</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Is Tux Paint hardware or software?", "a": "Software (a free drawing program)", "speak": "Software, a free drawing program", "so": "Tux Paint waa barnaamij (software), ma aha qalab la taabto."},
            {"q": "Who is the cute mascot of Tux Paint?", "a": "Tux the Penguin", "speak": "Tux the Penguin", "so": "Astaanta Tux Paint waa penguin-ka Tux."},
            {"q": "What plays whenever we select any tool in Tux Paint?", "a": "Sound effects", "speak": "Sound effects", "so": "Codad xiiso leh ayaa dhaca markaad qalab doorato."},
            {"q": "Where is the big blank area where you draw?", "a": "Drawing Canvas (center)", "speak": "Drawing Canvas", "so": "Dhexdhexaadka shaashadda ee lagu sawiro."},
            {"q": "Which side panel holds Paint, Stamp, Shapes & Magic?", "a": "Toolbar (left side)", "speak": "Toolbar", "so": "Dhinaca bidix ee qalabku ku yaal."},
            {"q": "Which right-side panel shows brushes & stickers?", "a": "Selector / Brushes (Sub-toolbox)", "speak": "Selector", "so": "Dhinaca midig ee lagu dooro burushka."},
            {"q": "Which bar lets you pick red, blue, green or yellow?", "a": "Colors Palette (bottom)", "speak": "Colors Palette", "so": "Baarka midabbada ee hoose."},
            {"q": "What is the unique feature of the Shapes tool?", "a": "Rotation", "speak": "Rotation", "so": "Shapes tool-ku wuxuu kuu oggol yahay inaad qaabka wareejiso."},
            {"q": "Which tool adds ready-made stickers like a duck?", "a": "Stamp tool", "speak": "Stamp tool", "so": "Qalabka dhajiya sawirrada diyaarsan."},
            {"q": "Which tool draws straight lines?", "a": "Lines tool", "speak": "Lines tool", "so": "Qalabka xariiqmaha toosan lagu jiido."},
            {"q": "Which Magic effect draws a bright arch of colors?", "a": "Real Rainbow effect", "speak": "Real Rainbow effect", "so": "Qaanso-roobaadka midabbada leh."},
            {"q": "Which button fixes your last mistake?", "a": "Undo button", "speak": "Undo button", "so": "Badhanka dib ugu noqoshada khaladkii u dambeeyay."},
        ],
        "memoryPairs": [
            {"a": "Tux Paint Mascot", "b": "Tux the Penguin"},
            {"a": "Center Blank Area", "b": "Drawing Canvas"},
            {"a": "Ready-made Stickers", "b": "Stamp Tool"},
            {"a": "Unique Shapes Feature", "b": "Rotation"},
            {"a": "Rainbow Arch Effect", "b": "Real Rainbow (Magic)"},
            {"a": "Pick Drawing Colors", "b": "Colors Palette"},
        ],
        "builderItems": [
            {"prompt": "Order the steps to start a rainbow drawing 🇸🇴 Tallaabooyinka sawiridda qaanso-roobaadka:", "tokens": ["Open Tux Paint", "Click Magic", "Pick Real Rainbow", "Drag on Canvas"], "answer": ["Open Tux Paint", "Click Magic", "Pick Real Rainbow", "Drag on Canvas"]},
            {"prompt": "Build the Shapes tool fact 🇸🇴 Qaabka la wareejin karo:", "tokens": ["Shapes tool", "has a unique", "Rotation", "feature."], "answer": ["Shapes tool", "has a unique", "Rotation", "feature."]},
            {"prompt": "Order the window parts from LEFT to RIGHT 🇸🇴 Bidix ilaa midig:", "tokens": ["Toolbar", "Drawing Canvas", "Selector"], "answer": ["Toolbar", "Drawing Canvas", "Selector"]},
            {"prompt": "Build the Tux Paint definition 🇸🇴 Waa maxay Tux Paint?", "tokens": ["Tux Paint", "is a free", "drawing", "software."], "answer": ["Tux Paint", "is a free", "drawing", "software."]},
        ],
        "worksheets": [
            {
                "title": "WS 1: Tux Paint Window & Tools",
                "subtitle": "From School Worksheet Ch. 3",
                "items": [
                    {"type": "mcq", "q": "1. True or False: Tux Paint is a hardware.", "so": "Software mise Hardware?", "opts": ["True", "False"], "ans": 1},
                    {"type": "mcq", "q": "2. True or False: Sound effects are played when we select any tool.", "so": "Codad ma dhacaan markaad qalab doorato?", "opts": ["True", "False"], "ans": 0},
                    {"type": "mcq", "q": "3. The unique feature of the Shapes tool is:", "so": "Astaanta gaarka ah ee Shapes", "opts": ["Rotation", "Sound", "Erasing"], "ans": 0},
                    {"type": "fill", "q": "4. The big blank area where we draw is called the Drawing ______.", "so": "Meesha lagu sawiro", "answers": ["Canvas", "canvas"]},
                    {"type": "fill", "q": "5. Where do we pick colors in Tux Paint? ______ Palette.", "so": "Baarka midabbada", "answers": ["Colors", "Color", "colors"]},
                    {"type": "write", "q": "6. Name the 5 main parts of the Tux Paint window:", "so": "Qor 5-ta qaybood ee daaqadda Tux Paint", "model": "Toolbar, Drawing Canvas, Selector (Brushes), Colors Palette, and Help Area."},
                ],
            },
            {
                "title": "WS 2: Stamps, Lines & Magic Effects",
                "subtitle": "Practice & Identification",
                "items": [
                    {"type": "mcq", "q": "1. Which tool adds ready-made stickers like animals or ducks?", "so": "Stikers diyaarsan", "opts": ["Text tool", "Stamp tool", "Eraser"], "ans": 1},
                    {"type": "mcq", "q": "2. Which tool draws a house made of squares, triangles and circles?", "so": "Qaababka joomatariga ah", "opts": ["Paint tool", "Shapes tool", "Fill tool"], "ans": 1},
                    {"type": "mcq", "q": "3. Which Magic effect draws a bright arch of rainbow colors?", "so": "Qaanso-roobaad", "opts": ["Real Rainbow", "Edges effect", "Drip effect"], "ans": 0},
                    {"type": "mcq", "q": "4. True or False: The Lines tool uses the same brush shapes as the Paint tool.", "so": "Sax mise Qalad?", "opts": ["True", "False"], "ans": 0},
                    {"type": "fill", "q": "5. Which Magic effect helps you draw green lawn blades? ______ effect.", "so": "Cawska cagaaran", "answers": ["Grass", "grass"]},
                    {"type": "write", "q": "6. Name any three Magic Tool effects in Tux Paint:", "so": "Qor 3 Magic effects", "model": "Real Rainbow, Grass, Bricks (also Drip, Edges, Flower, Foam)."},
                ],
            },
        ],
        "practice": [
            {"q": "Tux Paint is a type of:", "opts": ["Hardware", "Drawing software", "Keyboard key"], "ans": 1, "exp": "Tux Paint is free drawing software for kids."},
            {"q": "The mascot of Tux Paint is a:", "opts": ["Lion", "Penguin (Tux)", "Cat"], "ans": 1, "exp": "Tux is the friendly penguin mascot."},
            {"q": "Where do you click tools like Paint and Magic?", "opts": ["Toolbar (left)", "Help Area", "Title bar"], "ans": 0, "exp": "All tools live on the left Toolbar."},
            {"q": "The blank white drawing area in the center is called:", "opts": ["Selector", "Drawing Canvas", "Quit"], "ans": 1, "exp": "Drawing Canvas is the center art space."},
            {"q": "Which tool has the unique Rotation feature?", "opts": ["Shapes tool", "Fill tool", "Eraser"], "ans": 0, "exp": "Shapes can be rotated before clicking!"},
            {"q": "Which tool pastes ready-made stickers?", "opts": ["Lines", "Stamp", "New"], "ans": 1, "exp": "Stamp tool adds stickers like animals."},
            {"q": "Which button types words onto your drawing?", "opts": ["Text tool", "Magic tool", "Bricks"], "ans": 0, "exp": "Text tool adds letters and words."},
            {"q": "Which Magic effect creates red wall patterns?", "opts": ["Bricks", "Rainbow", "Foam"], "ans": 0, "exp": "Bricks draws red brick wall texture."},
            {"q": "What helps undo your last drawing mistake?", "opts": ["Quit", "Undo", "Open"], "ans": 1, "exp": "Undo reverses your last step."},
            {"q": "Where do you read tips on how to use a selected tool?", "opts": ["Help Area (bottom)", "Canvas", "Monitor stand"], "ans": 0, "exp": "Tux gives instructions in the bottom Help Area."},
        ],
        "writtenExam": {
            "title": "January 2027 Monthly Test — Computer Science (Tux Paint)",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "Section A: Multiple Choice (8 marks)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. The penguin mascot in Tux Paint is named:", "opts": ["Max", "Tux", "Pippa"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "2. Which tool adds ready-made stickers?", "opts": ["Stamp tool", "Text tool", "Save tool"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "3. Which Magic effect draws a colorful arch in the sky?", "opts": ["Drip", "Real Rainbow", "Bricks"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "4. True or False: Sound effects play when we select tools.", "opts": ["True", "False"], "ans": 0},
                    ],
                },
                {
                    "title": "Section B: Fill in the Blanks (6 marks)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. The big center area where you draw is the Drawing ______.", "answers": ["Canvas", "canvas"]},
                        {"type": "fill", "marks": 2, "q": "6. The unique feature of the Shapes tool is ______.", "answers": ["Rotation", "rotation"]},
                        {"type": "fill", "marks": 2, "q": "7. All main tools like Paint and Magic are on the left ______.", "answers": ["Toolbar", "toolbar"]},
                    ],
                },
                {
                    "title": "Section C: Short Answers (6 marks)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. Name any 4 parts of the Tux Paint window:", "model": "Toolbar, Drawing Canvas, Selector (Brushes), Colors Palette, and Help Area."},
                        {"type": "write", "marks": 3, "q": "9. Explain the difference between the Paint tool and the Stamp tool:", "model": "Paint tool is for freehand drawing with brushes. Stamp tool places ready-made sticker pictures on the canvas."},
                    ],
                },
            ],
        },
    },

    # =========================================================================
    # DAY 6 — THU 21/01/27: ISLAMIC EDUCATION A
    # =========================================================================
    {
        "id": "islamic",
        "term": "term2",
        "title": "التربية الإسلامية (المسار أ)",
        "subtitle": "درس سورة القدر + درس السيدة فاطمة رضي الله عنها",
        "part": "ar",
        "examDate": "Thu 21/01/27",
        "examDateShort": "21 Jan",
        "examDay": "Day 6 • Thu 21 Jan",
        "examOrder": 6,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#059669",
        "softBg": "#ECFDF5",
        "border": "#A7F3D0",
        "image": "images/img_islamic.svg",
        "sticker": {"icon": "🌙", "title": "Golden Lantern Star"},
        "syllabusPills": ["سورة القدر", "السيدة فاطمة رضي الله عنها"],
        "labType": "islamic_tasbih",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="15" fill="#059669"/><path d="M21 9a9 9 0 1 0 6 15 7 7 0 1 1-6-15z" fill="#FEF08A"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card rtl">
            <h3>1. سُورَةُ القَدْرِ <button class="play-btn" onclick="speakKey('jan27_isl_qadr')">🔊 استمع للسورة</button></h3>
            <p style="font-size:1.15rem;font-weight:700;background:#F0FDF4;padding:10px;border-radius:12px;border:1px solid #BBF7D0;">
              إِنَّا أَنزَلْنَاهُ فِي لَيْلَةِ الْقَدْرِ ﴿١﴾ وَمَا أَدْرَاكَ مَا لَيْلَةُ الْقَدْرِ ﴿٢﴾ لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ ﴿٣﴾ تَنَزَّلُ الْمَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِم مِّن كُلِّ أَمْرٍ ﴿٤﴾ سَلَامٌ هِيَ حَتَّىٰ مَطْلَعِ الْفَجْرِ ﴿٥﴾
            </p>
            <ul>
              <li><strong>فِي شَهْرِ رَمَضَانَ:</strong> فِي اللَّيَالِي الفَرْدِيَّةِ مِنَ العَشْرِ الأَوَاخِرِ (21، 23، 25، 27، 29). <span class="so-hint">🇸🇴 Tobanka habeen ee dambe ee Ramadaan</span></li>
              <li><strong>«الرُّوحُ»:</strong> سَيِّدُنَا جِبْرِيلُ عَلَيْهِ السَّلَامُ. <span class="so-hint">🇸🇴 Malag Jibriil (CS)</span></li>
              <li><strong>خَيْرٌ مِنْ:</strong> أَلْفِ شَهْرٍ! <span class="so-hint">🇸🇴 Ka khayr badan kun bilood</span></li>
            </ul>
          </div>
          <div class="note-card rtl">
            <h3>2. السَّيِّدَةُ فَاطِمَةُ رَضِيَ اللهُ عَنْهَا <button class="play-btn" onclick="speakKey('jan27_isl_fatima')">🔊 استمع</button></h3>
            <ul>
              <li><strong>نَسَبُهَا:</strong> أَصْغَرُ بَنَاتِ النَّبِيِّ ﷺ، وَأُمُّهَا السَّيِّدَةُ <strong>خَدِيجَةُ</strong> رَضِيَ اللهُ عَنْهَا. <span class="so-hint">🇸🇴 Gabadha ugu yar Nabiga ﷺ, hooyadeed Khadiijah</span></li>
              <li><strong>زَوْجُهَا:</strong> الإِمَامُ <strong>عَلِيُّ بْنُ أَبِي طَالِبٍ</strong> رَضِيَ اللهُ عَنْهُ. <span class="so-hint">🇸🇴 Waxaa guursaday Cali bin Abii Taalib</span></li>
              <li><strong>صِفَاتُهَا:</strong> طَاعَةُ الوَالِدَيْنِ، الصَّبْرُ، الكَرَمُ، حُبُّ الفُقَرَاءِ وَالمَسَاكِينِ.</li>
              <li><strong>بِشَارَتُهَا:</strong> بَشَّرَهَا النَّبِيُّ ﷺ بِالجَنَّةِ وَعَلَّمَهَا تَسْبِيحَ النَّوْمِ: سُبْحَانَ اللهِ (33)، الحَمْدُ لِلَّهِ (33)، اللهُ أَكْبَرُ (34).</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "فِي أَيِّ شَهْرٍ تَكُونُ لَيْلَةُ القَدْرِ؟", "a": "شَهْرُ رَمَضَانَ", "speak": "شهر رمضان", "so": "Bisha barakaysan ee Ramadaan."},
            {"q": "لَيْلَةُ القَدْرِ خَيْرٌ مِنْ كَمْ شَهْرًا؟", "a": "أَلْفِ شَهْرٍ", "speak": "ألف شهر", "so": "Ka khayr badan kun bilood."},
            {"q": "مَا المَقْصُودُ بِـ «الرُّوحُ» فِي سُورَةِ القَدْرِ؟", "a": "سَيِّدُنَا جِبْرِيلُ عَلَيْهِ السَّلَامُ", "speak": "سيدنا جبريل عليه السلام", "so": "Malag Jibriil (CS)."},
            {"q": "مَتَى نَلْتَمِسُ لَيْلَةَ القَدْرِ؟", "a": "اللَّيَالِي الفَرْدِيَّةُ مِنَ العَشْرِ الأَوَاخِرِ (21، 23، 25، 27، 29)", "speak": "الليالي الفردية من العشر الأواخر", "so": "Habeennada kisiga ah ee tobanka dambe."},
            {"q": "مَاذَا أَنْزَلَ اللهُ فِي لَيْلَةِ القَدْرِ؟", "a": "القُرْآنَ الكَرِيمَ", "speak": "القرآن الكريم", "so": "Kitaabka Qur'aanka Kariimka."},
            {"q": "مَنْ هِيَ أُمُّ السَّيِّدَةِ فَاطِمَةَ رَضِيَ اللهُ عَنْهَا؟", "a": "السَّيِّدَةُ خَدِيجَةُ رَضِيَ اللهُ عَنْهَا", "speak": "السيدة خديجة رضي الله عنها", "so": "Hooyadeed waa Sayidatu Khadiijah (RA)."},
            {"q": "مَا صِلَةُ قَرَابَةِ السَّيِّدَةِ فَاطِمَةَ بِالنَّبِيِّ ﷺ؟", "a": "أَصْغَرُ بَنَاتِهِ ﷺ", "speak": "أصغر بنات النبي صلى الله عليه وسلم", "so": "Gabadha ugu yar hablaha Nabiga ﷺ."},
            {"q": "مَنْ زَوْجُ السَّيِّدَةِ فَاطِمَةَ رَضِيَ اللهُ عَنْهَا؟", "a": "عَلِيُّ بْنُ أَبِي طَالِبٍ رَضِيَ اللهُ عَنْهُ", "speak": "علي بن أبي طالب رضي الله عنه", "so": "Saygeedu waa Cali bin Abii Taalib (RA)."},
            {"q": "مَا بِشَارَةُ النَّبِيِّ ﷺ لِلسَّيِّدَةِ فَاطِمَةَ؟", "a": "بَشَّرَهَا بِالجَنَّةِ", "speak": "بشرها بالجنة", "so": "Wuxuu ugu bishaareeyay Jannada."},
            {"q": "كَمْ مَرَّةً نَقُولُ «سُبْحَانَ اللهِ» قَبْلَ النَّوْمِ؟", "a": "33 مَرَّةً", "speak": "ثلاثا وثلاثين مرة", "so": "Saddex iyo soddon jeer."},
            {"q": "كَمْ مَرَّةً نَقُولُ «الحَمْدُ لِلَّهِ» قَبْلَ النَّوْمِ؟", "a": "33 مَرَّةً", "speak": "ثلاثا وثلاثين مرة", "so": "Saddex iyo soddon jeer."},
            {"q": "كَمْ مَرَّةً نَقُولُ «اللهُ أَكْبَرُ» قَبْلَ النَّوْمِ؟", "a": "34 مَرَّةً", "speak": "أربعا وثلاثين مرة", "so": "Afar iyo soddon jeer (wadarta = 100!)."},
        ],
        "memoryPairs": [
            {"a": "لَيْلَةُ القَدْرِ خَيْرٌ مِنْ", "b": "أَلْفِ شَهْرٍ"},
            {"a": "الرُّوحُ فِي سُورَةِ القَدْرِ", "b": "جِبْرِيلُ عَلَيْهِ السَّلَامُ"},
            {"a": "أُمُّ السَّيِّدَةِ فَاطِمَةَ", "b": "خَدِيجَةُ رَضِيَ اللهُ عَنْهَا"},
            {"a": "زَوْجُ السَّيِّدَةِ فَاطِمَةَ", "b": "عَلِيُّ بْنُ أَبِي طَالِبٍ"},
            {"a": "سُبْحَانَ اللهِ", "b": "33 مَرَّةً"},
            {"a": "اللهُ أَكْبَرُ", "b": "34 مَرَّةً"},
        ],
        "builderItems": [
            {"prompt": "رَتِّبْ آيَاتِ سُورَةِ القَدْرِ 🇸🇴 Isku xidh aayadaha:", "tokens": ["إِنَّا أَنزَلْنَاهُ", "فِي", "لَيْلَةِ", "الْقَدْرِ"], "answer": ["إِنَّا أَنزَلْنَاهُ", "فِي", "لَيْلَةِ", "الْقَدْرِ"]},
            {"prompt": "رَتِّبْ الآيَةَ الثَّالِثَةَ 🇸🇴 Kun bilood ka khayr badan:", "tokens": ["لَيْلَةُ الْقَدْرِ", "خَيْرٌ مِّنْ", "أَلْفِ", "شَهْرٍ"], "answer": ["لَيْلَةُ الْقَدْرِ", "خَيْرٌ مِّنْ", "أَلْفِ", "شَهْرٍ"]},
            {"prompt": "رَتِّبْ ذِكْرَ النَّوْمِ (التَّسْبِيحُ) 🇸🇴 Tasbiixda hurdada:", "tokens": ["سُبْحَانَ اللهِ (33)", "الحَمْدُ لِلَّهِ (33)", "اللهُ أَكْبَرُ (34)"], "answer": ["سُبْحَانَ اللهِ (33)", "الحَمْدُ لِلَّهِ (33)", "اللهُ أَكْبَرُ (34)"]},
            {"prompt": "رَتِّبْ الجُمْلَةَ 🇸🇴 Faadimah gabadha Nabiga ﷺ:", "tokens": ["فَاطِمَةُ", "أَصْغَرُ", "بَنَاتِ", "النَّبِيِّ ﷺ"], "answer": ["فَاطِمَةُ", "أَصْغَرُ", "بَنَاتِ", "النَّبِيِّ ﷺ"]},
        ],
        "worksheets": [
            {
                "title": "ورقة عمل 1: سورة القدر",
                "subtitle": "من أوراق عمل المدرسة الرسمية",
                "items": [
                    {"type": "mcq", "q": "1. لَيْلَةُ القَدْرِ تَكُونُ فِي شَهْرِ:", "so": "Bisha Laylatul Qadrigu ku jirto", "opts": ["رَمَضَان", "شَوَّال", "مُحَرَّم"], "ans": 0},
                    {"type": "mcq", "q": "2. لَيْلَةُ القَدْرِ خَيْرٌ مِنْ:", "so": "Inta ay ka khayr badan tahay", "opts": ["أَلْفِ يَوْمٍ", "أَلْفِ شَهْرٍ", "أَلْفِ سَنَةٍ"], "ans": 1},
                    {"type": "fill", "q": "3. أَنْزَلَ اللهُ القُرْآنَ الكَرِيمَ فِي لَيْلَةِ ............ .", "so": "Magaca habeenka", "answers": ["القدر", "القَدْر"]},
                    {"type": "fill", "q": "4. المَقْصُودُ بِـ «الرُّوحُ» هُوَ المَلَكُ ............ عَلَيْهِ السَّلَامُ.", "so": "Malag Jibriil", "answers": ["جبريل", "جِبْرِيل", "سيدنا جبريل"]},
                    {"type": "mcq", "q": "5. أَسْتَطِيعُ إِحْيَاءَ لَيْلَةِ القَدْرِ بِاللَّعِبِ وَإِضَاعَةِ الوَقْتِ:", "so": "Sax mise Qalad?", "opts": ["✔ صَحّ", "✖ خَطَأ"], "ans": 1},
                    {"type": "write", "q": "6. اذْكُرِ اللَّيَالِيَ الفَرْدِيَّةَ فِي العَشْرِ الأَوَاخِرِ مِنْ رَمَضَانَ وَعَمَلَيْنِ صَالِحَيْنِ:", "so": "21-23-25-27-29 + laba camal wanaagsan", "model": "الليالي الفردية: 21، 23، 25، 27، 29. عملان صالحان: الدعاء والصلاة وقراءة القرآن."},
                ],
            },
            {
                "title": "ورقة عمل 2: السيدة فاطمة رضي الله عنها",
                "subtitle": "من أوراق عمل المدرسة الرسمية",
                "items": [
                    {"type": "mcq", "q": "1. أُمُّ السَّيِّدَةِ فَاطِمَةَ رَضِيَ اللهُ عَنْهَا هِيَ:", "so": "Hooyadeed", "opts": ["خَدِيجَةُ", "حَلِيمَةُ", "عَائِشَةُ"], "ans": 0},
                    {"type": "mcq", "q": "2. أَصْغَرُ بَنَاتِ النَّبِيِّ ﷺ هِيَ:", "so": "Gabadha ugu yar Nabiga ﷺ", "opts": ["رُقَيَّةُ", "زَيْنَبُ", "فَاطِمَةُ"], "ans": 2},
                    {"type": "mcq", "q": "3. عُمَرُ بْنُ الخَطَّابِ رَضِيَ اللهُ عَنْهُ هُوَ زَوْجُ السَّيِّدَةِ فَاطِمَةَ:", "so": "Sax mise Qalad? (Zowjkeedu waa Cali)", "opts": ["✔ صَحّ", "✖ خَطَأ"], "ans": 1},
                    {"type": "mcq", "q": "4. بَشَّرَ الرَّسُولُ ﷺ السَّيِّدَةَ فَاطِمَةَ بِالجَنَّةِ:", "so": "Sax mise Qalad?", "opts": ["✔ صَحّ", "✖ خَطَأ"], "ans": 0},
                    {"type": "fill", "q": "5. زَوْجُ السَّيِّدَةِ فَاطِمَةَ هُوَ ............ بْنُ أَبِي طَالِبٍ.", "so": "Magaca saygeeda", "answers": ["علي", "عَلِي", "عليّ"]},
                    {"type": "write", "q": "6. مَا الذِّكْرُ الَّذِي عَلَّمَهُ النَّبِيُّ ﷺ لِلسَّيِّدَةِ فَاطِمَةَ بَدَلًا مِنْ خَادِمٍ؟", "so": "Tasbiixda hurdada 33 / 33 / 34", "model": "سُبْحَانَ اللهِ (33 مَرَّةً)، الحَمْدُ لِلَّهِ (33 مَرَّةً)، اللهُ أَكْبَرُ (34 مَرَّةً)."},
                ],
            },
        ],
        "practice": [
            {"q": "لَيْلَةُ القَدْرِ خَيْرٌ مِنْ:", "opts": ["مِائَةِ شَهْرٍ", "أَلْفِ شَهْرٍ", "أَلْفِ سَنَةٍ"], "ans": 1, "exp": "﴿لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ﴾."},
            {"q": "تَكُونُ لَيْلَةُ القَدْرِ فِي:", "opts": ["شَهْرِ رَمَضَانَ", "شَهْرِ شَوَّالَ", "شَهْرِ مُحَرَّمَ"], "ans": 0, "exp": "في العشر الأواخر من رمضان."},
            {"q": "المَقْصُودُ بِـ «الرُّوحُ» فِي سُورَةِ القَدْرِ:", "opts": ["جِبْرِيلُ عَلَيْهِ السَّلَامُ", "مِيكَائِيلُ", "الهَوَاءُ"], "ans": 0, "exp": "سيدنا جبريل عليه السلام."},
            {"q": "أَيُّ لَيْلَةٍ هِيَ مِنَ اللَّيَالِي الفَرْدِيَّةِ؟", "opts": ["22", "24", "27"], "ans": 2, "exp": "21، 23، 25، 27، 29."},
            {"q": "تَسْتَمِرُّ لَيْلَةُ القَدْرِ بِالسَّلَامِ حَتَّى:", "opts": ["الظُّهْرِ", "مَطْلَعِ الفَجْرِ", "العَصْرِ"], "ans": 1, "exp": "﴿سَلَامٌ هِيَ حَتَّىٰ مَطْلَعِ الْفَجْرِ﴾."},
            {"q": "أُمُّ السَّيِّدَةِ فَاطِمَةَ هِيَ:", "opts": ["السَّيِّدَةُ خَدِيجَةُ", "السَّيِّدَةُ حَفْصَةُ", "السَّيِّدَةُ أُمُّ سَلَمَةَ"], "ans": 0, "exp": "السيدة خديجة رضي الله عنها."},
            {"q": "صِلَةُ قَرَابَةِ فَاطِمَةَ بِالنَّبِيِّ ﷺ:", "opts": ["أُخْتُهُ", "بِنْتُهُ الصُّغْرَى", "عَمَّتُهُ"], "ans": 1, "exp": "أصغر بنات النبي ﷺ."},
            {"q": "زَوْجُ السَّيِّدَةِ فَاطِمَةَ:", "opts": ["عَلِيُّ بْنُ أَبِي طَالِبٍ", "أَبُو بَكْرٍ", "عُثْمَانُ"], "ans": 0, "exp": "الإمام علي بن أبي طالب رضي الله عنه."},
            {"q": "بِأَيِّ شَيْءٍ بَشَّرَهَا النَّبِيُّ ﷺ؟", "opts": ["بِالسَّفَرِ", "بِالجَنَّةِ", "بِالتِّجَارَةِ"], "ans": 1, "exp": "بشرها النبي ﷺ بالجنة."},
            {"q": "عَدَدُ مَرَّاتِ «اللهُ أَكْبَرُ» فِي تَسْبِيحِ فَاطِمَةَ:", "opts": ["30", "33", "34"], "ans": 2, "exp": "سبحان الله 33، الحمد لله 33، الله أكبر 34."},
        ],
        "writtenExam": {
            "title": "الاختبار الشهري (يناير 2027) — التربية الإسلامية",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "القسم الأول: اختر الإجابة الصحيحة (8 درجات)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. لَيْلَةُ القَدْرِ خَيْرٌ مِنْ:", "opts": ["أَلْفِ شَهْرٍ", "أَلْفِ يَوْمٍ", "عَشَرَةِ أَشْهُرٍ"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "2. أُمُّ السَّيِّدَةِ فَاطِمَةَ رَضِيَ اللهُ عَنْهَا:", "opts": ["خَدِيجَةُ", "عَائِشَةُ", "حَلِيمَةُ"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "3. «الرُّوحُ» فِي سُورَةِ القَدْرِ هُوَ:", "opts": ["جِبْرِيلُ عَلَيْهِ السَّلَامُ", "مُحَمَّدٌ ﷺ", "إِبْرَاهِيمُ"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "4. السَّيِّدَةُ فَاطِمَةُ هِيَ:", "opts": ["أُخْتُ النَّبِيِّ", "أَصْغَرُ بَنَاتِ النَّبِيِّ ﷺ", "خَالَةُ النَّبِيِّ"], "ans": 1},
                    ],
                },
                {
                    "title": "القسم الثاني: أكمل الفراغ (6 درجات)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. نَزَلَ القُرْآنُ الكَرِيمُ فِي شَهْرِ:", "answers": ["رمضان", "رَمَضَان"]},
                        {"type": "fill", "marks": 2, "q": "6. زَوْجُ السَّيِّدَةِ فَاطِمَةَ هُوَ ............ بْنُ أَبِي طَالِبٍ.", "answers": ["علي", "عَلِي", "عليّ"]},
                        {"type": "fill", "marks": 2, "q": "7. نَقُولُ «اللهُ أَكْبَرُ» قَبْلَ النَّوْمِ ............ مَرَّةً.", "answers": ["34", "أربع وثلاثين", "أربعا وثلاثين"]},
                    ],
                },
                {
                    "title": "القسم الثالث: أسئلة كتابية (6 درجات)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. اذْكُرْ عَمَلَيْنِ صَالِحَيْنِ تَحْرِصُ عَلَيْهِمَا فِي لَيْلَةِ القَدْرِ:", "model": "1- الصلاة والدعاء. 2- قراءة القرآن الكريم والاستغفار."},
                        {"type": "write", "marks": 3, "q": "9. اذْكُرْ صِفَتَيْنِ مِنْ صِفَاتِ السَّيِّدَةِ فَاطِمَةَ وَالتَّسْبِيحَ الَّذِي عَلَّمَهَا النَّبِيُّ ﷺ:", "model": "طاعة الوالدين والكرم. التسبيح: سبحان الله 33، الحمد لله 33، الله أكبر 34."},
                    ],
                },
            ],
        },
    },

    # =========================================================================
    # DAY 7 — FRI 22/01/27: ENGLISH (OFFICIAL JAN 2027 SYLLABUS)
    # =========================================================================
    {
        "id": "english",
        "term": "term2",
        "title": "English",
        "subtitle": "Unseen Passage • Prepositions of Time • Conjunctions • Describe a Process • Bumoni's Banana Trees",
        "part": "en",
        "examDate": "Fri 22/01/27",
        "examDateShort": "22 Jan",
        "examDay": "Day 7 • Fri 22 Jan",
        "examOrder": 7,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#EA580C",
        "softBg": "#FFF7ED",
        "border": "#FED7AA",
        "image": "images/img_english.svg",
        "sticker": {"icon": "🍌", "title": "Storybook Explorer"},
        "syllabusPills": ["Unseen Passage", "AT / ON / IN Time", "Conjunctions", "Describe a Process", "Bumoni's Banana Trees"],
        "labType": "english_grammar",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="15" fill="#EA580C"/><path d="M11 12h14v12a2 2 0 0 1-2 2H13a2 2 0 0 1-2-2V12zm7 0v14" stroke="#fff" stroke-width="2" fill="none"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Prepositions of Time &amp; Conjunctions <button class="play-btn" onclick="speakKey('jan27_en_grammar')">🔊 Listen</button></h3>
            <ul>
              <li><strong>AT</strong> = exact clock time, noon, night (<em>at 7 o'clock, at night</em>). <span class="so-hint">🇸🇴 Waqti saacad sax ah / habeen</span></li>
              <li><strong>ON</strong> = days &amp; dates (<em>on Monday, on 14th January</em>). <span class="so-hint">🇸🇴 Maalmaha iyo taariikhaha</span></li>
              <li><strong>IN</strong> = months, years, seasons, morning/afternoon/evening (<em>in January, in the morning</em>).</li>
              <li><strong>Conjunctions (Joining words):</strong> <strong>and</strong> (adds), <strong>but</strong> (opposite), <strong>or</strong> (choice), <strong>because</strong> (reason), <strong>so</strong> (result). <span class="so-hint">🇸🇴 Ereyada isku xidha jumladaha</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Describe a Process &amp; Bumoni's Banana Trees <button class="play-btn" onclick="speakKey('jan27_en_bumoni')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Sequence words for a Process:</strong> <em>First, &rarr; Next, &rarr; Then, &rarr; After that, &rarr; Finally,</em> <span class="so-hint">🇸🇴 Tallaabooyinka wax-samaynta</span></li>
              <li><strong>Bumoni's Banana Trees:</strong> Village near a river &amp; national park. <span class="so-hint">🇸🇴 Tuulo webi iyo beer u dhow</span></li>
              <li><strong>Banana parts:</strong> <em>stems</em> (boat &amp; bowls), <em>blossoms</em> (curry), <em>leaves</em> (plates), <em>bananas</em> (food).</li>
              <li><strong>Clever solution:</strong> Plant <strong>citronella grass</strong> around banana trees instead of unsafe fire torches!</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Preposition of Time: ___ 8 o'clock / ___ night", "a": "at", "speak": "at 8 o'clock, at night", "so": "Saacadaha saxda ah iyo habeenkii waxay qaataan 'at'."},
            {"q": "Preposition of Time: ___ Monday / ___ Friday", "a": "on", "speak": "on Monday, on Friday", "so": "Maalmaha toddobaadku waxay qaataan 'on'."},
            {"q": "Preposition of Time: ___ January / ___ the morning", "a": "in", "speak": "in January, in the morning", "so": "Bilaha, xilliyada, iyo subaxa waxay qaataan 'in'."},
            {"q": "Conjunction that joins TWO similar ideas:", "a": "and", "speak": "and", "so": "'and' (iyo) waxay isku dartaa laba fikradood."},
            {"q": "Conjunction that shows a contrast / opposite:", "a": "but", "speak": "but", "so": "'but' (laakiin) waxay muujisaa kala duwanaansho."},
            {"q": "Conjunction that gives a choice between two things:", "a": "or", "speak": "or", "so": "'or' (ama) waxay muujisaa doorasho."},
            {"q": "Conjunction that gives a reason (why?):", "a": "because", "speak": "because", "so": "'because' (sababtoo ah) waxay sheegtaa sababta."},
            {"q": "Sequence words for describing a process:", "a": "First, Next, Then, After that, Finally", "speak": "First, next, then, after that, finally", "so": "Ereyada muujinaya sida hawshu u kala horreyso."},
            {"q": "Glossary: 'backyard' (Bumoni)", "a": "The area behind a house", "speak": "The area behind a house", "so": "Barxadda / beerta guriga gadaashiisa."},
            {"q": "Glossary: 'blossoms' (Bumoni)", "a": "Small flowers", "speak": "Small flowers", "so": "Ubaxyada yaryar ee geedka muuska."},
            {"q": "How does Bumoni's family use banana stems?", "a": "To make a boat and bowls", "speak": "To make a boat and bowls", "so": "Waxay ka sameeyaan doon iyo baaquliyo."},
            {"q": "What did the family plant to keep elephants away safely?", "a": "Citronella grass", "speak": "Citronella grass", "so": "Cawska citronella (ma aha dab khatar ah)."},
        ],
        "memoryPairs": [
            {"a": "___ 7 o'clock", "b": "at"},
            {"a": "___ Tuesday", "b": "on"},
            {"a": "___ January", "b": "in"},
            {"a": "Gives a reason", "b": "because"},
            {"a": "Banana leaves used as", "b": "plates"},
            {"a": "Safe plant vs elephants", "b": "citronella grass"},
        ],
        "builderItems": [
            {"prompt": "Order the Process: Making a Banana Sandwich 🇸🇴 Siday u kala horreeyaan:", "tokens": ["First, take bread.", "Next, slice bananas.", "Then, put them inside.", "Finally, enjoy!"], "answer": ["First, take bread.", "Next, slice bananas.", "Then, put them inside.", "Finally, enjoy!"]},
            {"prompt": "Build a Conjunction sentence 🇸🇴 Isku xidh jumladda 'because':", "tokens": ["I took an umbrella", "because", "it was", "raining."], "answer": ["I took an umbrella", "because", "it was", "raining."]},
            {"prompt": "Build a Preposition sentence 🇸🇴:", "tokens": ["Our test", "starts", "on Monday", "at 9 o'clock."], "answer": ["Our test", "starts", "on Monday", "at 9 o'clock."]},
            {"prompt": "Build a Bumoni sentence 🇸🇴:", "tokens": ["The family", "planted", "citronella", "grass."], "answer": ["The family", "planted", "citronella", "grass."]},
        ],
        "worksheets": [
            {
                "title": "WS 1: Unseen Passage & Bumoni's Banana Trees",
                "subtitle": "Reading Comprehension & Literature",
                "items": [
                    {"type": "mcq", "q": "Unseen Passage: 'Sara visits the library every Saturday morning. She loves reading animal stories because they teach her kindness.' — WHEN does Sara visit?", "so": "Goorma ayay Saara maktabadda booqataa?", "opts": ["Every Monday", "Every Saturday morning", "Every night"], "ans": 1},
                    {"type": "fill", "q": "2. Why does Sara love reading animal stories? Because they teach her ______.", "so": "Ka soo saar qoraalka", "answers": ["kindness", "Kindness"]},
                    {"type": "mcq", "q": "3. In 'Bumoni's Banana Trees', which part makes a boat and bowls?", "so": "Qaybta doonta laga sameeyo", "opts": ["Flowers", "Stems", "Seeds"], "ans": 1},
                    {"type": "fill", "q": "4. They use banana leaves as ______.", "so": "Suxuun ahaan", "answers": ["plates", "Plates"]},
                    {"type": "fill", "q": "5. They planted ______ grass to keep elephants away safely.", "so": "Magaca cawska", "answers": ["citronella", "Citronella", "citronella grass"]},
                    {"type": "write", "q": "6. Why was Bumoni sad when elephants went back without eating?", "so": "Sababtay Bumoni uga murugootay", "model": "She felt bad that they might stay hungry or enter the neighbours' fields and get into trouble."},
                ],
            },
            {
                "title": "WS 2: Grammar — Prepositions of Time & Conjunctions",
                "subtitle": "Reader p. 57–58, 78–79 & LP p. 39–40, 50–51",
                "items": [
                    {"type": "fill", "q": "1. School starts ______ 8 o'clock. (at / on / in)", "so": "Saacad = at", "answers": ["at"]},
                    {"type": "fill", "q": "2. Our English exam is ______ Friday. (at / on / in)", "so": "Maalin = on", "answers": ["on"]},
                    {"type": "fill", "q": "3. It is cool in Dubai ______ January. (at / on / in)", "so": "Bil = in", "answers": ["in"]},
                    {"type": "mcq", "q": "4. I like apples ______ bananas. (joining similar items)", "so": "Isku darka = and", "opts": ["and", "but", "because"], "ans": 0},
                    {"type": "mcq", "q": "5. Ali ran fast, ______ he missed the bus.", "so": "Kala duwanaansho = but", "opts": ["and", "but", "or"], "ans": 1},
                    {"type": "mcq", "q": "6. She wore a coat ______ it was cold.", "so": "Sabab = because", "opts": ["or", "but", "because"], "ans": 2},
                    {"type": "mcq", "q": "7. Do you want milk ______ juice?", "so": "Doorasho = or", "opts": ["or", "because", "and"], "ans": 0},
                ],
            },
            {
                "title": "WS 3: Writing — Describe a Process",
                "subtitle": "LP Pages 45–46 (First, Next, Then, After that, Finally)",
                "items": [
                    {"type": "fill", "q": "1. Complete with (First / Finally): ______, wash your hands before cooking.", "so": "Tallaabada 1aad", "answers": ["First", "first"]},
                    {"type": "fill", "q": "2. ______, eat your healthy sandwich!", "so": "Tallaabada ugu dambaysa", "answers": ["Finally", "finally"]},
                    {"type": "mcq", "q": "3. Which linker comes right at the END of a process?", "so": "Ugu dambaynta", "opts": ["First", "Finally", "Next"], "ans": 1},
                    {"type": "write", "q": "4. Describe how to plant a seed in 4 steps using First, Next, Then, Finally:", "so": "Qor 4 tallaabo oo beerista iniinta ah", "model": "First, dig a small hole in the soil. Next, put the seed inside. Then, cover it with soil and water it. Finally, keep it in sunlight and watch it grow!"},
                ],
            },
        ],
        "practice": [
            {"q": "My birthday is ___ 14th January.", "opts": ["at", "on", "in"], "ans": 1, "exp": "Use ON for dates and days."},
            {"q": "The owls fly ___ night.", "opts": ["at", "on", "in"], "ans": 0, "exp": "Use AT for night, noon, and clock times."},
            {"q": "We visit our park ___ the evening.", "opts": ["at", "on", "in"], "ans": 2, "exp": "Use IN for morning, afternoon, evening."},
            {"q": "Choose the conjunction: 'I smiled ___ I won a gold star.'", "opts": ["but", "because", "or"], "ans": 1, "exp": "because gives the reason."},
            {"q": "'The bag is small ___ heavy.'", "opts": ["and", "but", "or"], "ans": 1, "exp": "but connects opposite ideas."},
            {"q": "'Would you like tea ___ water?'", "opts": ["or", "because", "and"], "ans": 0, "exp": "or shows a choice."},
            {"q": "Which word starts a process paragraph?", "opts": ["Finally", "First", "Because"], "ans": 1, "exp": "First introduces step 1."},
            {"q": "In 'Bumoni's Banana Trees', what does 'backyard' mean?", "opts": ["Area behind a house", "Big ocean", "Tall mountain"], "ans": 0, "exp": "backyard = area behind a house."},
            {"q": "How do they cook banana blossoms?", "opts": ["Into a curry", "Into a boat", "Into shoes"], "ans": 0, "exp": "They make a curry from blossoms."},
            {"q": "Why did elephants come to Bumoni's yard?", "opts": ["To play tag", "Looking for food", "To sleep"], "ans": 1, "exp": "There wasn't enough food in the park."},
        ],
        "writtenExam": {
            "title": "January 2027 Monthly Test — English",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "Section A: Multiple Choice (8 marks)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. The test begins ___ 8:30 AM.", "opts": ["in", "on", "at"], "ans": 2},
                        {"type": "mcq", "marks": 2, "q": "2. 'He studied hard, ___ he got full marks.'", "opts": ["or", "so", "but"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "3. Which part of the banana tree is used as a plate?", "opts": ["Leaf", "Root", "Flower"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "4. We have Math ___ Monday.", "opts": ["at", "in", "on"], "ans": 2},
                    ],
                },
                {
                    "title": "Section B: Fill in the Blanks (6 marks)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. I stayed inside ______ it was raining. (and / because / or)", "answers": ["because"]},
                        {"type": "fill", "marks": 2, "q": "6. Bumoni's family planted ______ grass around the banana trees.", "answers": ["citronella", "citronella grass"]},
                        {"type": "fill", "marks": 2, "q": "7. My holiday is ______ December. (at / on / in)", "answers": ["in"]},
                    ],
                },
                {
                    "title": "Section C: Writing (6 marks)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. Describe how to make a glass of lemonade using First, Next, Then, Finally:", "model": "First, cut a lemon in half. Next, squeeze the juice into a glass of water. Then, add a spoon of sugar and stir. Finally, drink it cold!"},
                        {"type": "write", "marks": 3, "q": "9. How does each person in Bumoni's family help at home?", "model": "Mother cooks, Father catches fish, Brother makes bowls from stems, and Sister lays out the leaf plates."},
                    ],
                },
            ],
        },
    },

    # =========================================================================
    # DAY 8 — MON 25/01/27: SCIENCE
    # =========================================================================
    {
        "id": "science",
        "term": "term2",
        "title": "Science",
        "subtitle": "Ch. 9: Air + Ch. 13: Rocks of the Earth",
        "part": "en",
        "examDate": "Mon 25/01/27",
        "examDateShort": "25 Jan",
        "examDay": "Day 8 • Mon 25 Jan",
        "examOrder": 8,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#16A34A",
        "softBg": "#F0FDF4",
        "border": "#BBF7D0",
        "image": "images/img_science.svg",
        "sticker": {"icon": "💎", "title": "Crystal Scientist"},
        "syllabusPills": ["Chapter 9: Air", "Chapter 13: Rocks of the Earth"],
        "labType": "science_lab",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="15" fill="#16A34A"/><path d="M18 9l7 7-7 11-7-11 7-7z" fill="#DCFCE7"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Chapter 9: Air <button class="play-btn" onclick="speakKey('jan27_sci_air')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Properties of Air:</strong> Invisible, fills space, gives shape, <strong>has weight</strong>, needed for <strong>breathing &amp; burning</strong>! <span class="so-hint">🇸🇴 Hawadu miisaan bay leedahay waana la neefsadaa</span></li>
              <li><strong>Wind &amp; Breeze:</strong> Moving air is <em>wind</em>; gentle slow wind is a <em>breeze</em>.</li>
              <li><strong>Water vapour:</strong> Sun heats water into vapour in the air. Fish breathe air in water via <strong>gills</strong>.</li>
              <li><strong>Polluted Air:</strong> Contains dust, smoke, and germs. Planting trees keeps air clean!</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Chapter 13: Rocks of the Earth <button class="play-btn" onclick="speakKey('jan27_sci_rocks')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Hard Rocks:</strong> <em>Marble</em> (Sheikh Zayed Mosque), <em>Granite</em> (floors), <em>Red Sandstone</em> (Red Fort), <em>Slate</em> (blackboards).</li>
              <li><strong>Soft Rocks:</strong> <em>Coal</em> (black fuel), <em>Chalk</em> (writing on board).</li>
              <li><strong>Useful Minerals:</strong> <em>Diamond</em> (hardest mineral!), <em>Talc</em> (talcum powder), <em>Graphite</em> (pencil lead), <em>Silica</em> (glass &amp; mirrors), <em>China clay</em> (crockery), <em>Iron</em> (nails).</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "What is moving air called?", "a": "Wind", "speak": "Wind", "so": "Hawada dhaqaaqda waa dabayl (Wind)."},
            {"q": "What is a gentle, slow-moving wind called?", "a": "Breeze", "speak": "Breeze", "so": "Dabayl qabow oo tartiib ah."},
            {"q": "What proves that air has weight?", "a": "An inflated balloon tips a balance stick down", "speak": "An inflated balloon is heavier than a popped balloon", "so": "Buufin hawo leh ayaa ka culus mid aan lahayn."},
            {"q": "How do fish breathe air dissolved in water?", "a": "Through their gills", "speak": "Through their gills", "so": "Kalluunku wuxuu ku neefsadaa gills."},
            {"q": "What is dirty air with dust, smoke & germs called?", "a": "Polluted air", "speak": "Polluted air", "so": "Hawo wasakhaysan."},
            {"q": "Which white rock decorates Sheikh Zayed Grand Mosque?", "a": "Marble", "speak": "Marble", "so": "Dhagaxa marmarka cad."},
            {"q": "Which soft black rock is used as fuel?", "a": "Coal", "speak": "Coal", "so": "Dhuxul-dhagax."},
            {"q": "What is the hardest mineral on Earth?", "a": "Diamond", "speak": "Diamond", "so": "Macdanta ugu adag (Dheeman)."},
            {"q": "Which mineral is used in pencil lead?", "a": "Graphite", "speak": "Graphite", "so": "Qaybta madow ee qalinka qoriga."},
            {"q": "Which mineral is used to make talcum powder?", "a": "Talc", "speak": "Talc", "so": "Macdanta budada laga sameeyo."},
            {"q": "Which mineral in sand makes glass and mirrors?", "a": "Silica", "speak": "Silica", "so": "Macdanta dhalada iyo muraayadaha."},
            {"q": "Which rock builds the Red Fort in Delhi?", "a": "Red sandstone", "speak": "Red sandstone", "so": "Dhagaxa gaduudan ee Red Sandstone."},
        ],
        "memoryPairs": [
            {"a": "Moving air", "b": "Wind"},
            {"a": "Fish breathe using", "b": "Gills"},
            {"a": "Hardest mineral", "b": "Diamond"},
            {"a": "Pencil lead", "b": "Graphite"},
            {"a": "Glass & mirrors", "b": "Silica"},
            {"a": "Sheikh Zayed Mosque", "b": "White Marble"},
        ],
        "builderItems": [
            {"prompt": "Build the Air Weight experiment result 🇸🇴 Natiijada tijaabada buufinta:", "tokens": ["An inflated balloon", "proves", "that air", "has weight."], "answer": ["An inflated balloon", "proves", "that air", "has weight."]},
            {"prompt": "Build the Rocks definition 🇸🇴 Dhagaxaantu maxay ka samaysan yihiin?", "tokens": ["All rocks", "are made", "of", "minerals."], "answer": ["All rocks", "are made", "of", "minerals."]},
            {"prompt": "Build the Clean Air tip 🇸🇴 Sida hawada loo nadiifiyo:", "tokens": ["Planting trees", "helps keep", "the air", "fresh and clean."], "answer": ["Planting trees", "helps keep", "the air", "fresh and clean."]},
            {"prompt": "Build the Burning rule 🇸🇴 Shumacu muxuu u baahan yahay?", "tokens": ["A burning candle", "needs air", "to stay", "lit."], "answer": ["A burning candle", "needs air", "to stay", "lit."]},
        ],
        "worksheets": [
            {
                "title": "WS 1: Chapter 9 — Air & Weight Experiment",
                "subtitle": "Levels 1–3 + IBA Activity",
                "items": [
                    {"type": "mcq", "q": "1. Burning of a candle needs:", "so": "Shumaca gubanaya muxuu u baahan yahay?", "opts": ["water", "air", "wood"], "ans": 1},
                    {"type": "mcq", "q": "2. Air gives shape to a:", "so": "Qaabka buufinta iyo taayirka", "opts": ["cycle tube", "balloon", "Both"], "ans": 2},
                    {"type": "mcq", "q": "3. Moving air is called:", "so": "Dabayl", "opts": ["wind", "smoke", "water vapour"], "ans": 0},
                    {"type": "fill", "q": "4. Fish take in air in water through their ______.", "so": "Xubinta neefsiga kalluunka", "answers": ["gills"]},
                    {"type": "fill", "q": "5. A gentle, slow-moving wind is called a ______.", "so": "Neecaw / dabayl tartiib ah", "answers": ["breeze"]},
                    {"type": "write", "q": "6. IBA: After popping one balloon on a balanced stick, what happened and what did you conclude?", "so": "Qor waxaad aragtay iyo gabagabada", "model": "The inflated balloon side went down because it is heavier. Conclusion: Air has weight!"},
                ],
            },
            {
                "title": "WS 2: Chapter 13 — Rocks of the Earth",
                "subtitle": "Levels 1–3",
                "items": [
                    {"type": "mcq", "q": "1. The Red Fort in Delhi is made of:", "so": "Red sandstone", "opts": ["marble", "red sandstone", "coal"], "ans": 1},
                    {"type": "mcq", "q": "2. Soft, black rock used as a fuel:", "so": "Dhuxul-dhagax", "opts": ["Coal", "Granite", "Marble"], "ans": 0},
                    {"type": "mcq", "q": "3. The hardest mineral is:", "so": "Dheeman", "opts": ["talc", "diamond", "graphite"], "ans": 1},
                    {"type": "mcq", "q": "4. Sheikh Zayed Grand Mosque is decorated with white:", "so": "Marmar cad", "opts": ["chalk", "marble", "coal"], "ans": 1},
                    {"type": "fill", "q": "5. The lead of pencils is made of ______.", "so": "Graphite", "answers": ["graphite"]},
                    {"type": "fill", "q": "6. Crockery is made of ______ clay.", "so": "China clay", "answers": ["China", "china clay"]},
                    {"type": "write", "q": "7. Why is diamond better for jewellery than an ordinary rock?", "so": "Sababta dheemanku u fiican yahay", "model": "Diamond is very hard, rare, and shiny when cut and polished."},
                ],
            },
            {
                "title": "WS 3: Useful Minerals IBA Table",
                "subtitle": "Hard vs Soft Minerals",
                "items": [
                    {"type": "mcq", "q": "1. Talc is a ______ mineral used for talcum powder.", "so": "Jilicsan mise adag?", "opts": ["Hard", "Soft"], "ans": 1},
                    {"type": "mcq", "q": "2. Graphite is a ______ mineral used in pencils.", "so": "Jilicsan mise adag?", "opts": ["Hard", "Soft"], "ans": 1},
                    {"type": "fill", "q": "3. ______ is found in sand and makes glass and mirrors.", "so": "Macdanta dhalada", "answers": ["Silica", "silica"]},
                    {"type": "fill", "q": "4. Nails are made of the metal ______.", "so": "Bir", "answers": ["iron", "Iron"]},
                    {"type": "write", "q": "5. Conclusion: ______ can be hard or soft. Their hardness decides how we use them in daily life.", "so": "Ereyga u horreeya (Minerals)", "model": "Minerals can be hard or soft. Their hardness decides how we use them in daily life."},
                ],
            },
        ],
        "practice": [
            {"q": "Which gas/thing is needed for burning?", "opts": ["Air", "Sand", "Stone"], "ans": 0, "exp": "A candle needs air to burn."},
            {"q": "Moving air is called:", "opts": ["Rock", "Wind", "Chalk"], "ans": 1, "exp": "Wind is moving air."},
            {"q": "Gentle wind is called a:", "opts": ["Breeze", "Storm", "Smoke"], "ans": 0, "exp": "A breeze is gentle slow wind."},
            {"q": "Fish breathe air in water using:", "opts": ["Lungs", "Gills", "Wings"], "ans": 1, "exp": "Fish use gills."},
            {"q": "All rocks are made of:", "opts": ["Minerals", "Plastic", "Paper"], "ans": 0, "exp": "Rocks are made of minerals."},
            {"q": "Which rock is used to make blackboards?", "opts": ["Slate", "Coal", "Talc"], "ans": 0, "exp": "Slate makes blackboards."},
            {"q": "Which rock is white and decorates Sheikh Zayed Grand Mosque?", "opts": ["Marble", "Coal", "Sandstone"], "ans": 0, "exp": "White marble!"},
            {"q": "Which mineral is the hardest?", "opts": ["Talc", "Diamond", "Chalk"], "ans": 1, "exp": "Diamond is the hardest mineral."},
            {"q": "Which mineral is used to make glass and mirrors?", "opts": ["Silica", "Iron", "Coal"], "ans": 0, "exp": "Silica is in sand and makes glass."},
            {"q": "Why does the UAE plant more trees?", "opts": ["To keep the air clean", "To make smoke", "To pollute wind"], "ans": 0, "exp": "Trees clean the air!"},
        ],
        "writtenExam": {
            "title": "January 2027 Monthly Test — Science",
            "totalMarks": 20,
            "sections": [
                {
                    "title": "Section A: Multiple Choice (8 marks)",
                    "items": [
                        {"type": "mcq", "marks": 2, "q": "1. Dirty air containing smoke, dust and germs is:", "opts": ["Fresh air", "Polluted air", "Breeze"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "2. The hardest mineral is:", "opts": ["Talc", "Diamond", "Graphite"], "ans": 1},
                        {"type": "mcq", "marks": 2, "q": "3. Which soft black rock is used as fuel?", "opts": ["Coal", "Marble", "Granite"], "ans": 0},
                        {"type": "mcq", "marks": 2, "q": "4. Fish breathe in water using:", "opts": ["Gills", "Nose", "Feathers"], "ans": 0},
                    ],
                },
                {
                    "title": "Section B: Fill in the Blanks (6 marks)",
                    "items": [
                        {"type": "fill", "marks": 2, "q": "5. An inflated balloon proves that air has ______.", "answers": ["weight", "Weight"]},
                        {"type": "fill", "marks": 2, "q": "6. Pencil lead is made of the mineral ______.", "answers": ["graphite", "Graphite"]},
                        {"type": "fill", "marks": 2, "q": "7. Sheikh Zayed Grand Mosque is decorated with white ______.", "answers": ["marble", "Marble"]},
                    ],
                },
                {
                    "title": "Section C: Short Answers (6 marks)",
                    "items": [
                        {"type": "write", "marks": 3, "q": "8. Write two ways to keep the air around us clean and fresh:", "model": "1. Plant more trees. 2. Avoid burning waste and reduce smoke from cars."},
                        {"type": "write", "marks": 3, "q": "9. Why is chalk useful for teachers even though it is a soft rock?", "model": "Chalk is soft, so it rubs off easily to write clearly on blackboards."},
                    ],
                },
            ],
        },
    },
]
