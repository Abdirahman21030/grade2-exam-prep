"""
Term-1 (Half-Yearly Exam) complete curriculum data for Grade 2 (Arabs Track A & French).
"""

TERM1_DATE_SHEET = [
    {"date": "28/09/26", "day": "Monday", "subject": "Mathematics (Ch. 1–4)", "id": "math"},
    {"date": "02/10/26", "day": "Friday", "subject": "Arabic (A) — اللغة العربية", "id": "arabic"},
    {"date": "06/10/26", "day": "Tuesday", "subject": "Science (Ch. 2, 3, 6)", "id": "science"},
    {"date": "08/10/26", "day": "Thursday", "subject": "Computer Science (Ch. 1, 3, 4)", "id": "cs"},
    {"date": "12/10/26", "day": "Monday", "subject": "English (HYE)", "id": "english"},
    {"date": "14/10/26", "day": "Wednesday", "subject": "UAE SST (A) — الدراسات الاجتماعية", "id": "sst"},
    {"date": "16/10/26", "day": "Friday", "subject": "Islamic Education (A) — التربية الإسلامية", "id": "islamic"},
    {"date": "Term 1", "day": "HYE", "subject": "French (Leçons 2–5)", "id": "french"},
]

TERM1_NOTE_CLIPS = [
    {"key": "t1_fr_salut", "voice": "fr-FR-DeniseNeural", "text": "Bonjour! Bonsoir! Salut! Au revoir! Comment tu t'appelles? Je m'appelle Ali. Comment ça va? Ça va bien, merci."},
    {"key": "t1_fr_nums", "voice": "fr-FR-DeniseNeural", "text": "Onze, douze, treize, quatorze, quinze, seize, dix-sept, dix-huit, dix-neuf, vingt."},
    {"key": "t1_fr_animaux", "voice": "fr-FR-DeniseNeural", "text": "Un chat, un chien, une vache, un lapin, un cheval. Un lion, un tigre, un éléphant, une girafe, un crocodile."},
    {"key": "t1_fr_genre", "voice": "fr-FR-DeniseNeural", "text": "Masculin: un stylo, le garçon, ce livre, mon crayon. Féminin: une fille, la gomme, cette trousse, ma table."},
    {"key": "t1_isl_kursi", "voice": "ar-AE-FatimaNeural", "text": "اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ. لَا تَأْخُذُهُ سِنَةٌ وَلَا نَوْمٌ. لَهُ مَا فِي السَّمَاوَاتِ وَمَا فِي الْأَرْضِ. مَن ذَا الَّذِي يَشْفَعُ عِندَهُ إِلَّا بِإِذْنِهِ. يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ وَلَا يُحِيطُونَ بِشَيْءٍ مِّنْ عِلْمِهِ إِلَّا بِمَا شَاءَ. وَسِعَ كُرْسِيُّهُ السَّمَاوَاتِ وَالْأَرْضَ وَلَا يَئُودُهُ حِفْظُهُمَا وَهُوَ الْعَلِيُّ الْعَظِيمُ."},
    {"key": "t1_ar_atf", "voice": "ar-AE-FatimaNeural", "text": "حروف العطف: الواو للجمع والمشاركة، ثم للترتيب، أو للتخيير."},
    {"key": "t1_ar_tanween", "voice": "ar-AE-FatimaNeural", "text": "أنواع التنوين: تنوين الفتح، تنوين الضم، تنوين الكسر."},
]

TERM1_SUBJECTS = [
    {
        "id": "math",
        "term": "term1",
        "title": "Mathematics",
        "subtitle": "Ch. 1–4: Place Value, Addition & Subtraction",
        "part": "en",
        "examDate": "Mon 28/09/26",
        "examOrder": 1,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#2563EB",
        "softBg": "#EFF6FF",
        "border": "#BFDBFE",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="4" width="12" height="12" rx="3" fill="#2563EB"/><rect x="20" y="4" width="12" height="12" rx="3" fill="#60A5FA"/><rect x="4" y="20" width="12" height="12" rx="3" fill="#60A5FA"/><rect x="20" y="20" width="12" height="12" rx="3" fill="#1D4ED8"/><path d="M8 10h4M10 8v4M24 10h4M8 24h4M24 25h4M24 27h4" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>Unit 1: Place Value &amp; 3-Digit Numbers</h3>
            <ul>
              <li><strong>Expanded Form:</strong> <code>246 = 200 + 40 + 6</code> &bull; <code>701 = 700 + 0 + 1</code>. <span class="so-hint">🇸🇴 Kala-furidda tirada (boqol, toban, kow)</span></li>
              <li><strong>Face Value vs Place Value:</strong> In <code>462</code>, face value of <code>6</code> is <code>6</code>; place value is <code>60</code>. <span class="so-hint">🇸🇴 Qiimaha muuqda iyo qiimaha booska</span></li>
              <li><strong>Even &amp; Odd:</strong> Even ends in <code>0,2,4,6,8</code> (e.g. 428); Odd ends in <code>1,3,5,7,9</code> (e.g. 315). <span class="so-hint">🇸🇴 Dhaban &amp; Kisi</span></li>
              <li><strong>Order:</strong> Ascending (small &rarr; big) &bull; Descending (big &rarr; small).</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>Unit 2 &amp; 3: Addition &amp; Subtraction</h3>
            <ul>
              <li><strong>Addition with Regrouping:</strong> Always carry over! E.g. <code>68 + 27 = 95</code> (8+7=15, carry 1). <span class="so-hint">🇸🇴 Kudaridda (1-ka la qaado ha illaabin)</span></li>
              <li><strong>Subtraction Facts:</strong> <code>56 - 56 = 0</code> &bull; <code>75 - 0 = 75</code> &bull; <code>98 = 8 tens + 18 ones</code>.</li>
              <li><strong>Borrowing (Regrouping):</strong> In <code>63 - 45 = 18</code>, borrow 1 ten so 3 becomes 13. <span class="so-hint">🇸🇴 Ka-jaridda (amaahasho toban)</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>Unit 4: Bigger 3-Digit Numbers</h3>
            <ul>
              <li><strong>3-Digit Addition:</strong> <code>245 + 179 = 424</code> &bull; <code>356 + 243 = 599</code>.</li>
              <li><strong>3-Digit Subtraction:</strong> <code>625 - 287 = 338</code> &bull; <code>695 - 352 = 343</code>.</li>
              <li><strong>Missing Number:</strong> <code>425 + ___ = 678</code> &rarr; subtract <code>678 - 425 = 253</code>! <span class="so-hint">🇸🇴 Tirada maqan ka-jaris ku hel</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Write 583 in expanded form.", "a": "500 + 80 + 3", "so": "583 marka la kala furo waa 500 + 80 + 3.", "speak": "583 in expanded form is 500 plus 80 plus 3."},
            {"q": "In 735, what is the face value and place value of 7?", "a": "Face value: 7 • Place value: 700", "so": "Tirada 7 qiimaheeda muuqda waa 7, qiimaha booskeeduna waa 700 (Boqol).", "speak": "In 735, face value of 7 is 7, and place value is 700."},
            {"q": "Which number is even and which is odd: 428 and 315?", "a": "428 is even • 315 is odd", "so": "428 waa dhaban (waxay ku dhammaatay 8), 315 waa kisi (waxay ku dhammaatay 5).", "speak": "428 is even, and 315 is odd."},
            {"q": "What is Ascending order vs Descending order?", "a": "Ascending: smallest to greatest • Descending: greatest to smallest", "so": "Ascending = yar ilaa weyn • Descending = weyn ilaa yar.", "speak": "Ascending is smallest to greatest. Descending is greatest to smallest."},
            {"q": "What is 56 − 56 and 75 − 0?", "a": "56 − 56 = 0 • 75 − 0 = 75", "so": "Tiro isku mid ah oo la kala jaro waa 0; tiro eber laga jaro waa isla iyadii.", "speak": "56 minus 56 is 0. 75 minus 0 is 75."},
            {"q": "98 = 8 tens + ___ ones", "a": "18 ones", "so": "98 waa 9 toban + 8 kow; haddii hal toban la jebiyo waxay noqotaa 8 toban + 18 kow.", "speak": "98 equals 8 tens plus 18 ones."},
            {"q": "Sara solved 68 + 27 = 85. What mistake did she make?", "a": "She forgot to add the carry over (correct answer: 95).", "so": "Waxay illowday inay ku darto 1-kii toban ee ka soo haray 8 + 7 = 15. Jawaabta saxda ah waa 95.", "speak": "Sara forgot to add the carry over. The correct answer is 95."},
            {"q": "Rahul solved 63 − 45 = 28. What mistake did he make?", "a": "He didn't do regrouping/borrowing (correct answer: 18).", "so": "Ma uusan amaahan toban (regrouping). Jawaabta saxda ah waa 18.", "speak": "Rahul did not regroup. The correct answer is 18."},
            {"q": "A library has 245 storybooks and 179 science books. Total books?", "a": "424 books", "so": "245 + 179 = 424 buug guud ahaan.", "speak": "245 plus 179 equals 424 books."},
            {"q": "A shop had 625 pencils and sold 287. How many are left?", "a": "338 pencils", "so": "625 laga jaray 287 waa 338 qalin.", "speak": "625 minus 287 equals 338 pencils."}
        ],
        "worksheets": [
            {
                "title": "Worksheet 1: Place Value & 3-Digit Numbers (Unit 1)",
                "subtitle": "From Revision Booklet Ch. 1 — Type your answers cleanly",
                "items": [
                    {"type": "fill", "q": "1. Write 246 in expanded form (e.g. 100 + 20 + 3):", "answers": ["200+40+6", "200 + 40 + 6"], "exp": "246 = 200 + 40 + 6"},
                    {"type": "fill", "q": "2. Write 701 in expanded form:", "answers": ["700+0+1", "700 + 0 + 1", "700+1", "700 + 1"], "exp": "701 = 700 + 0 + 1"},
                    {"type": "fill", "q": "3. What comes after 678?", "answers": ["679"], "exp": "679 comes right after 678."},
                    {"type": "fill", "q": "4. What comes before 720?", "answers": ["719"], "exp": "719 comes before 720."},
                    {"type": "fill", "q": "5. In 462, what is the place value of 6?", "answers": ["60"], "exp": "6 is in the tens place = 60."},
                    {"type": "fill", "q": "6. I am a 3-digit number. Hundreds = 5, Tens = 2, Ones = 8. Who am I?", "answers": ["528"], "exp": "528."},
                    {"type": "mcq", "q": "7. Arrange 315, 351, 513, 531 in ascending order:", "opts": ["531, 513, 351, 315", "315, 351, 513, 531", "351, 315, 531, 513"], "ans": 1, "exp": "Ascending = smallest to greatest: 315, 351, 513, 531."}
                ]
            },
            {
                "title": "Worksheet 2: Addition & Subtraction (Units 2 & 3)",
                "subtitle": "Missing numbers, regrouping, and word problems",
                "items": [
                    {"type": "fill", "q": "1. Complete: 25 + ____ = 40", "answers": ["15"], "exp": "40 - 25 = 15."},
                    {"type": "fill", "q": "2. Complete: ____ + 15 = 35", "answers": ["20"], "exp": "35 - 15 = 20."},
                    {"type": "fill", "q": "3. Solve: 38 + 16 = ____", "answers": ["54"], "exp": "38 + 16 = 54."},
                    {"type": "fill", "q": "4. Solve: 45 + 26 = ____", "answers": ["71"], "exp": "45 + 26 = 71."},
                    {"type": "fill", "q": "5. Solve: 87 − 49 = ____", "answers": ["38"], "exp": "87 - 49 = 38."},
                    {"type": "fill", "q": "6. There were 75 students in school and 39 went on a trip. How many stayed?", "answers": ["36", "36 students"], "exp": "75 - 39 = 36 students."},
                    {"type": "write", "q": "7. Rahul solved 63 − 45 = 28. Is he correct? Write the right answer and explain his mistake.", "model": "No, Rahul is wrong. The correct answer is 18. He forgot to regroup (borrow 1 ten).", "marks": 2}
                ]
            },
            {
                "title": "Worksheet 3: Bigger 3-Digit Numbers (Unit 4)",
                "subtitle": "Adding and subtracting 3-digit numbers",
                "items": [
                    {"type": "fill", "q": "1. What is the sum of 125 + 214?", "answers": ["339"], "exp": "125 + 214 = 339."},
                    {"type": "fill", "q": "2. What is the difference between 486 and 253?", "answers": ["233"], "exp": "486 - 253 = 233."},
                    {"type": "fill", "q": "3. Find the missing number: 425 + ____ = 678", "answers": ["253"], "exp": "678 - 425 = 253."},
                    {"type": "fill", "q": "4. Solve: 325 + ____ = 400", "answers": ["75"], "exp": "400 - 325 = 75."},
                    {"type": "fill", "q": "5. Solve: 695 − 352 = ____", "answers": ["343"], "exp": "695 - 352 = 343."},
                    {"type": "mcq", "q": "6. Ali says 345 + 216 = 551. Riya says 345 + 216 = 561. Who is correct?", "opts": ["Ali", "Riya"], "ans": 1, "exp": "Riya is right (561). Ali forgot the carry over!"}
                ]
            }
        ],
        "practice": [
            {"q": "Which number is greater: 45 + 18 or 36 + 19?", "opts": ["45 + 18 (63)", "36 + 19 (55)", "Both are equal"], "ans": 0, "exp": "45 + 18 = 63 which is greater than 55."},
            {"q": "What comes between 34 and 36?", "opts": ["33", "35", "37"], "ans": 1, "exp": "35 comes between 34 and 36."},
            {"q": "Which sign makes 456 ___ 123 = 333 correct?", "opts": ["+", "−", "×"], "ans": 1, "exp": "456 − 123 = 333."},
            {"q": "In 345 + 126, the digit 3 is in the ______ place.", "opts": ["Ones", "Tens", "Hundreds"], "ans": 2, "exp": "3 is in the Hundreds place (300)."},
            {"q": "Find 50 − 10:", "opts": ["30", "40", "60"], "ans": 1, "exp": "50 − 10 = 40."},
            {"q": "What is 200 + 300?", "opts": ["400", "500", "600"], "ans": 1, "exp": "200 + 300 = 500."},
            {"q": "When I add 25 to my number, I get 65. What is my number?", "opts": ["35", "40", "45"], "ans": 1, "exp": "40 + 25 = 65."},
            {"q": "Which number is even?", "opts": ["315", "428", "531"], "ans": 1, "exp": "428 ends in 8, so it is even."},
            {"q": "A fruit shop had 56 apples and sold 23. How many left?", "opts": ["33", "34", "23"], "ans": 0, "exp": "56 − 23 = 33 apples."},
            {"q": "When we take away one number from another, we use ______.", "opts": ["Addition", "Subtraction", "Multiplication"], "ans": 1, "exp": "Taking away uses Subtraction."}
        ],
        "writtenExam": {
            "title": "Term 1 Half-Yearly Mathematics Written Test",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "Section A: Multiple Choice (4 Marks — 1 mark each)",
                    "items": [
                        {"type": "mcq", "q": "1. What is 75 − 32?", "opts": ["43", "53", "33"], "ans": 0, "marks": 1, "exp": "75 − 32 = 43."},
                        {"type": "mcq", "q": "2. Which is the smallest 3-digit number: 315, 351, 513, 531?", "opts": ["315", "351", "513"], "ans": 0, "marks": 1, "exp": "315 is the smallest."},
                        {"type": "mcq", "q": "3. Ali says 839 > 342 because 8 > 3 in the hundreds place. Do you agree?", "opts": ["Yes", "No"], "ans": 0, "marks": 1, "exp": "Yes, compare the hundreds digit first: 8 > 3."},
                        {"type": "mcq", "q": "4. What is 650 − 200?", "opts": ["350", "450", "550"], "ans": 1, "marks": 1, "exp": "650 − 200 = 450."}
                    ]
                },
                {
                    "heading": "Section B: Calculate & Type Your Answers (10 Marks — 2 marks each)",
                    "items": [
                        {"type": "fill", "q": "5. Write 583 in expanded form:", "answers": ["500+80+3", "500 + 80 + 3"], "marks": 2, "exp": "500 + 80 + 3."},
                        {"type": "fill", "q": "6. Complete: ____ + 24 = 54", "answers": ["30"], "marks": 2, "exp": "54 − 24 = 30."},
                        {"type": "fill", "q": "7. Solve: 356 + 243 = ____", "answers": ["599"], "marks": 2, "exp": "356 + 243 = 599."},
                        {"type": "fill", "q": "8. Solve: 58 − 27 = ____", "answers": ["31"], "marks": 2, "exp": "58 − 27 = 31."},
                        {"type": "fill", "q": "9. In 735, what is the place value of 7?", "answers": ["700"], "marks": 2, "exp": "7 is in hundreds place = 700."}
                    ]
                },
                {
                    "heading": "Section C: Written Word Problems (6 Marks — 3 marks each)",
                    "items": [
                        {"type": "write", "q": "10. A school library has 245 storybooks and 179 science books. How many books altogether? (Show working)", "model": "245 + 179 = 424 books altogether.", "marks": 3},
                        {"type": "write", "q": "11. A shop had 625 pencils and sold 287 pencils. How many pencils are left? (Show working)", "model": "625 - 287 = 338 pencils left.", "marks": 3}
                    ]
                }
            ]
        }
    },
    {
        "id": "french",
        "term": "term1",
        "title": "French (2nd Lang)",
        "subtitle": "Salutations, Nombres 11–20, Animaux, Genre & Pluriel",
        "part": "en",
        "examDate": "Term 1 HYE",
        "examOrder": 8,
        "rtl": False,
        "lang": "fr-FR",
        "voice": "fr-FR-DeniseNeural",
        "color": "#E11D48",
        "softBg": "#FFF1F2",
        "border": "#FECDD3",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="6" width="9" height="24" rx="2" fill="#2563EB"/><rect x="13" y="6" width="10" height="24" fill="#F8FAFC" stroke="#CBD5E1"/><rect x="23" y="6" width="9" height="24" rx="2" fill="#E11D48"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Les salutations <button class="mini-speak" onclick="playClip('t1_fr_salut')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Bonjour</strong> (Good morning) <span class="so-hint">🇸🇴 Subax wanaagsan</span> &bull; <strong>Bonsoir</strong> (Good evening) &bull; <strong>Salut</strong> (Hi) &bull; <strong>Au revoir</strong> (Goodbye) &bull; <strong>Bonne journée</strong> (Have a nice day).</li>
              <li><strong>Comment tu t'appelles ?</strong> &rarr; <em>Je m'appelle Ali.</em> <span class="so-hint">🇸🇴 Magacaa? Magacaygu waa Cali</span></li>
              <li><strong>Comment ça va ?</strong> &rarr; <em>Ça va très bien, merci!</em> <span class="so-hint">🇸🇴 Sidee tahay? Waan fiicanahay</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Les nombres de 11 à 20 <button class="mini-speak" onclick="playClip('t1_fr_nums')">🔊 Listen</button></h3>
            <p><strong>11:</strong> onze &bull; <strong>12:</strong> douze &bull; <strong>13:</strong> treize &bull; <strong>14:</strong> quatorze &bull; <strong>15:</strong> quinze &bull; <strong>16:</strong> seize &bull; <strong>17:</strong> dix-sept &bull; <strong>18:</strong> dix-huit &bull; <strong>19:</strong> dix-neuf &bull; <strong>20:</strong> vingt. <span class="so-hint">🇸🇴 Tirooyinka 11 ilaa 20 Faransiis</span></p>
          </div>
          <div class="note-card">
            <h3>3. Les animaux <button class="mini-speak" onclick="playClip('t1_fr_animaux')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Domestiques (Farm/Pets):</strong> <em>un chat</em> (bisad), <em>un chien</em> (ey), <em>une vache</em> (sac), <em>un lapin</em> (bakayle), <em>un cheval</em> (faras). <span class="so-hint">🇸🇴 Xayawaanka guriga/beeraha</span></li>
              <li><strong>Sauvages (Wild):</strong> <em>un lion</em> (libaax), <em>un tigre</em> (shabeel), <em>un éléphant</em> (maroodi), <em>une girafe</em> (geri), <em>un crocodile</em> (yaxaas). <span class="so-hint">🇸🇴 Xayawaanka duurjoogta</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>4. Genre &amp; Singulier / Pluriel <button class="mini-speak" onclick="playClip('t1_fr_genre')">🔊 Listen</button></h3>
            <ul>
              <li><strong>Masculin:</strong> <code>un, le, ce, mon</code> (<em>un stylo, le garçon, ce livre, mon crayon</em>). <span class="so-hint">🇸🇴 Lab (Masculin)</span></li>
              <li><strong>Féminin:</strong> <code>une, la, cette, ma</code> (<em>une fille, la gomme, cette trousse, ma table</em>). <span class="so-hint">🇸🇴 Dheddig (Féminin)</span></li>
              <li><strong>Singulier &rarr; Pluriel:</strong> <code>un stylo &rarr; des stylos</code> &bull; <code>une gomme &rarr; des gommes</code> (add <strong>des</strong> + <strong>s</strong>). <span class="so-hint">🇸🇴 Keli iyo Wadar</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Comment tu t'appelles ? — How do you answer?", "a": "Je m'appelle [name].", "so": "Comment tu t'appelles = Magacaa? • Je m'appelle... = Magacaygu waa...", "speak": "Comment tu t'appelles? Je m'appelle Ali."},
            {"q": "What do 'Bonjour', 'Au revoir', and 'Bonne journée' mean?", "a": "Bonjour = Hello/Good morning • Au revoir = Goodbye • Bonne journée = Have a nice day", "so": "Bonjour = Maalin wanaagsan • Au revoir = Nabadgelyo • Bonne journée = Maalin fiican.", "speak": "Bonjour. Au revoir. Bonne journée."},
            {"q": "Count 11 to 15 in French.", "a": "onze (11), douze (12), treize (13), quatorze (14), quinze (15)", "so": "11: onze, 12: douze, 13: treize, 14: quatorze, 15: quinze.", "speak": "Onze, douze, treize, quatorze, quinze."},
            {"q": "Count 16 to 20 in French.", "a": "seize (16), dix-sept (17), dix-huit (18), dix-neuf (19), vingt (20)", "so": "16: seize, 17: dix-sept, 18: dix-huit, 19: dix-neuf, 20: vingt.", "speak": "Seize, dix-sept, dix-huit, dix-neuf, vingt."},
            {"q": "Name 3 domestic animals (animaux domestiques).", "a": "un chat (cat), un chien (dog), une vache (cow), un lapin (rabbit), un cheval (horse)", "so": "Bisad (chat), ey (chien), sac (vache), bakayle (lapin), faras (cheval).", "speak": "Un chat, un chien, une vache, un lapin, un cheval."},
            {"q": "Name 3 wild animals (animaux sauvages).", "a": "un éléphant, un lion, un tigre, une girafe, un crocodile", "so": "Maroodi (éléphant), libaax (lion), shabeel (tigre), geri (girafe), yaxaas (crocodile).", "speak": "Un éléphant, un lion, un tigre, une girafe, un crocodile."},
            {"q": "Which articles are used for Masculin?", "a": "un, le, ce, mon (e.g., un stylo, ce livre, mon crayon)", "so": "Ereyada labka ah waxaa hor mara: un, le, ce, mon.", "speak": "Un stylo, le garçon, ce livre, mon crayon."},
            {"q": "Which articles are used for Féminin?", "a": "une, la, cette, ma (e.g., une fille, la gomme, cette trousse, ma table)", "so": "Ereyada dheddigga ah waxaa hor mara: une, la, cette, ma.", "speak": "Une fille, la gomme, cette trousse, ma table."},
            {"q": "How do you make 'un cartable' and 'une école' plural?", "a": "des cartables • des écoles", "so": "Wadarka Faransiiska: un/une waxaa lagu beddelaa 'des', dhammaadkana waxaa la raaciyaa 's'.", "speak": "Des cartables. Des écoles."},
            {"q": "What does 'les animaux de la ferme' mean?", "a": "Farm / domestic animals (les animaux domestiques)", "so": "Xayawaanka beeraha / guriga lagu dhaqdo.", "speak": "Les animaux de la ferme."}
        ],
        "worksheets": [
            {
                "title": "Fiche 1: Salutations & Les nombres (11–20)",
                "subtitle": "From French Booklet & Révision Générale",
                "items": [
                    {"type": "mcq", "q": "1. What means 'Have a nice day' in French?", "opts": ["Bonjour", "Bonne soirée", "Bonne journée"], "ans": 2, "exp": "Bonne journée = Have a nice day."},
                    {"type": "mcq", "q": "2. What means 'Goodbye' in French?", "opts": ["Au revoir", "Salut", "Enchanté"], "ans": 0, "exp": "Au revoir = Goodbye."},
                    {"type": "fill", "q": "3. Écrivez en lettres: 11 = ____", "answers": ["onze"], "exp": "11 = onze."},
                    {"type": "fill", "q": "4. Écrivez en lettres: 16 = ____", "answers": ["seize"], "exp": "16 = seize."},
                    {"type": "fill", "q": "5. Écrivez en lettres: 18 = ____", "answers": ["dix-huit", "dix huit"], "exp": "18 = dix-huit."},
                    {"type": "fill", "q": "6. Écrivez en lettres: 20 = ____", "answers": ["vingt"], "exp": "20 = vingt."},
                    {"type": "fill", "q": "7. Quel nombre vient APRÈS seize (16)?", "answers": ["dix-sept", "17"], "exp": "Après seize (16) vient dix-sept (17)."}
                ]
            },
            {
                "title": "Fiche 2: Animaux, Genre (M/F) & Singulier/Pluriel",
                "subtitle": "Complete with masculine, feminine, singular, or plural",
                "items": [
                    {"type": "mcq", "q": "1. 'Ma trousse' est:", "opts": ["Masculin", "Féminin"], "ans": 1, "exp": "'Ma' is feminine → Féminin."},
                    {"type": "mcq", "q": "2. 'Mon stylo' est:", "opts": ["Masculin", "Féminin"], "ans": 0, "exp": "'Mon' is masculine → Masculin."},
                    {"type": "mcq", "q": "3. 'Des filles' est:", "opts": ["Singulier", "Pluriel"], "ans": 1, "exp": "'Des' + 's' = Pluriel."},
                    {"type": "mcq", "q": "4. 'Une table' est:", "opts": ["Singulier", "Pluriel"], "ans": 0, "exp": "'Une' (one) = Singulier."},
                    {"type": "fill", "q": "5. Complétez le mot (monkey): un s_ng_ → un ____", "answers": ["singe"], "exp": "un singe."},
                    {"type": "fill", "q": "6. Complétez le mot (cow): une v_ch_ → une ____", "answers": ["vache"], "exp": "une vache."},
                    {"type": "fill", "q": "7. Complétez le mot (horse): un ch_v_l → un ____", "answers": ["cheval"], "exp": "un cheval."}
                ]
            },
            {
                "title": "Fiche 3: Compréhension Écrite (Mahra au zoo)",
                "subtitle": "Read the French passage and answer Vrai or Faux",
                "passage": "« Bonjour mes amis, comment allez-vous ? Je m'appelle Mahra. J'adore les animaux. Je vais souvent au zoo. Il y a des animaux de la ferme : le chat, le chien et le lapin. Et il y a aussi des animaux sauvages : la girafe, le crocodile et le singe… »",
                "items": [
                    {"type": "mcq", "q": "a) Mahra dit « Bonjour » à ses amis.", "opts": ["Vrai", "Faux"], "ans": 0, "exp": "Vrai! She starts with 'Bonjour mes amis'."},
                    {"type": "mcq", "q": "b) Mahra voit dix animaux au zoo.", "opts": ["Vrai", "Faux"], "ans": 1, "exp": "Faux! She names six animals."},
                    {"type": "mcq", "q": "c) Les animaux de la ferme = les animaux domestiques.", "opts": ["Vrai", "Faux"], "ans": 0, "exp": "Vrai!"},
                    {"type": "mcq", "q": "d) Mahra voit un tigre au zoo.", "opts": ["Vrai", "Faux"], "ans": 1, "exp": "Faux! She saw a giraffe, crocodile, and monkey."},
                    {"type": "mcq", "q": "e) Le chat, le chien et le lapin sont des animaux de la ferme.", "opts": ["Vrai", "Faux"], "ans": 0, "exp": "Vrai!"}
                ]
            }
        ],
        "practice": [
            {"q": "Comment répondre à 'Comment ça va ?'", "opts": ["Je m'appelle Ali", "Ça va très bien", "Au revoir"], "ans": 1, "exp": "Ça va très bien!"},
            {"q": "14 en français:", "opts": ["douze", "quatorze", "quinze"], "ans": 1, "exp": "14 = quatorze."},
            {"q": "17 en français:", "opts": ["dix-sept", "dix-huit", "seize"], "ans": 0, "exp": "17 = dix-sept."},
            {"q": "Which animal is wild (sauvage)?", "opts": ["un lapin", "un chat", "un tigre"], "ans": 2, "exp": "un tigre is wild."},
            {"q": "Which animal is 'a rabbit'?", "opts": ["un lapin", "une vache", "un chien"], "ans": 0, "exp": "un lapin = a rabbit."},
            {"q": "Cette classe est:", "opts": ["Masculin", "Féminin"], "ans": 1, "exp": "'Cette' = Féminin."},
            {"q": "Le livre est:", "opts": ["Masculin", "Féminin"], "ans": 0, "exp": "'Le' = Masculin."},
            {"q": "Plural of 'une gomme':", "opts": ["un gommes", "des gommes", "la gommes"], "ans": 1, "exp": "des gommes."},
            {"q": "Before (avant) douze (12) is:", "opts": ["onze (11)", "treize (13)", "dix (10)"], "ans": 0, "exp": "Onze (11) comes before douze (12)."},
            {"q": "What does 'Un crocodile' mean?", "opts": ["A giraffe", "A crocodile", "A lion"], "ans": 1, "exp": "Un crocodile = A crocodile."}
        ],
        "writtenExam": {
            "title": "Term 1 French Written Exam (Leçons 2–5)",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "Section A: Choisissez la bonne réponse (6 Marks — 1.5 marks each)",
                    "items": [
                        {"type": "mcq", "q": "1. 'Ce garçon' est:", "opts": ["Masculin", "Féminin"], "ans": 0, "marks": 1.5, "exp": "Ce = Masculin."},
                        {"type": "mcq", "q": "2. 'Des trousses' est:", "opts": ["Singulier", "Pluriel"], "ans": 1, "marks": 1.5, "exp": "Des + s = Pluriel."},
                        {"type": "mcq", "q": "3. Which animal is 'a cow'?", "opts": ["une vache", "une girafe", "un chat"], "ans": 0, "marks": 1.5, "exp": "une vache = a cow."},
                        {"type": "mcq", "q": "4. 'Bonjour, ça va ?' →", "opts": ["Ça va bien, merci!", "Au revoir!"], "ans": 0, "marks": 1.5, "exp": "Ça va bien, merci!"}
                    ]
                },
                {
                    "heading": "Section B: Écrivez en français (10 Marks — 2 marks each)",
                    "items": [
                        {"type": "fill", "q": "5. Écrivez 12 en lettres:", "answers": ["douze"], "marks": 2, "exp": "12 = douze."},
                        {"type": "fill", "q": "6. Écrivez 15 en lettres:", "answers": ["quinze"], "marks": 2, "exp": "15 = quinze."},
                        {"type": "fill", "q": "7. Écrivez 19 en lettres:", "answers": ["dix-neuf", "dix neuf"], "marks": 2, "exp": "19 = dix-neuf."},
                        {"type": "fill", "q": "8. Mettez au pluriel: un stylo → ____", "answers": ["des stylos"], "marks": 2, "exp": "des stylos."},
                        {"type": "fill", "q": "9. Traduisez 'a giraffe': ____", "answers": ["une girafe"], "marks": 2, "exp": "une girafe."}
                    ]
                },
                {
                    "heading": "Section C: Dialogue (4 Marks)",
                    "items": [
                        {"type": "write", "q": "10. Répondez en français: Bonjour ! Comment tu t'appelles ? Et comment ça va ?", "model": "Bonjour ! Je m'appelle [Name]. Ça va bien, merci !", "marks": 4}
                    ]
                }
            ]
        }
    },
    {
        "id": "cs",
        "term": "term1",
        "title": "Computer Science",
        "subtitle": "Ch. 1, 3, 4: Types, I/O, Typing & Scratch",
        "part": "en",
        "examDate": "Thu 08/10/26",
        "examOrder": 4,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#4F46E5",
        "softBg": "#EEF2FF",
        "border": "#C7D2FE",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="6" width="28" height="19" rx="3" fill="#4F46E5"/><rect x="7" y="9" width="22" height="13" rx="1.5" fill="#fff"/><path d="M13 28h10M18 25v3" stroke="#4F46E5" stroke-width="2.5" stroke-linecap="round"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Types of Computers &amp; IPO Cycle</h3>
            <ul>
              <li><strong>Types:</strong> Desktop (on desk), Laptop (portable on lap), Tablet PC (touchscreen), Smartphone. <span class="so-hint">🇸🇴 Noocyada kombiyuutarrada</span></li>
              <li><strong>Input:</strong> Giving data to computer (Keyboard, Mouse, Scanner, Microphone, Webcam). <span class="so-hint">🇸🇴 Qalabka wax lagu geliyo</span></li>
              <li><strong>Processing:</strong> When computer works on input (CPU).</li>
              <li><strong>Output:</strong> Result given to us (Monitor, Printer, Speaker). <span class="so-hint">🇸🇴 Qalabka natiijada soo saara</span></li>
              <li><strong>Storage:</strong> Hard disk, CD, Pen drive.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Typing &amp; Scratch 3.0</h3>
            <ul>
              <li><strong>Backspace key:</strong> Erases letters to the left. <span class="so-hint">🇸🇴 Tirtiraa xarfaha</span></li>
              <li><strong>Shift / Caps Lock:</strong> Writes capital letters. &bull; <strong>Enter key:</strong> Moves cursor to next line. &bull; <strong>Spacebar:</strong> Adds space.</li>
              <li><strong>Scratch 3.0:</strong> Used to create <strong>stories and games</strong> using <strong>blocks</strong>. <span class="so-hint">🇸🇴 Sheekooyin &amp; ciyaaro lagu sameeyo</span></li>
              <li><strong>Sprite:</strong> The character in Scratch (default is the Cat). &bull; <strong>Green flag:</strong> Starts the program.</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "List 4 types of computers.", "a": "Desktop, Laptop, Tablet PC, Smartphone", "so": "Desktop (miiska), Laptop (la qaato), Tablet (taabasho), Smartphone (taleefan).", "speak": "Desktop, laptop, tablet PC, and smartphone."},
            {"q": "What is Input? Give 3 input devices.", "a": "Giving data to a computer. Devices: Keyboard, Mouse, Scanner, Microphone, Webcam.", "so": "Gelinta xogta: Keyboard, Mouse, Scanner, Microphone, Webcam.", "speak": "Input is giving data to a computer, like keyboard, mouse, and scanner."},
            {"q": "What is Output? Give 3 output devices.", "a": "The result given by a computer. Devices: Monitor, Printer, Speaker.", "so": "Soo saaridda natiijada: Monitor, Printer, Speaker.", "speak": "Output is the result given by a computer, like monitor, printer, and speaker."},
            {"q": "What is Processing?", "a": "When the computer works on the input.", "so": "Marka kombiyuutarku ka shaqeynayo xogta la geliyay.", "speak": "Processing is when the computer works on the input."},
            {"q": "Which key erases letters while typing?", "a": "Backspace key", "so": "Furaha Backspace wuxuu tirtiraa xarfaha.", "speak": "The Backspace key erases letters."},
            {"q": "Which key moves the cursor to the next line?", "a": "Enter key", "so": "Furaha Enter wuxuu u gudbiyaa xariiqda xigta.", "speak": "The Enter key moves the cursor to the next line."},
            {"q": "Which keys are used to type capital letters?", "a": "Shift key or Caps Lock", "so": "Shift ama Caps Lock waxaa lagu qoraa xarfaha waaweyn.", "speak": "Shift key or Caps Lock writes capital letters."},
            {"q": "What is Scratch 3.0 used for?", "a": "To create stories and games using blocks.", "so": "Scratch waxaa lagu sameeyaa sheekooyin iyo ciyaaro iyadoo la adeegsanayo blocks.", "speak": "Scratch is used to create stories and games."},
            {"q": "What is a Sprite, and what is the default sprite in Scratch?", "a": "A Sprite is a character in Scratch; the default sprite is the Cat.", "so": "Sprite waa jilaaga ku jira Scratch (bisadda ayaa ah tan caadiga ah).", "speak": "A sprite is a character in Scratch. The default sprite is the cat."},
            {"q": "Which button starts a program in Scratch?", "a": "The Green Flag", "so": "Calanka Cagaaran (Green Flag) ayaa bilaaba barnaamijka Scratch.", "speak": "The green flag starts the program."}
        ],
        "worksheets": [
            {
                "title": "Worksheet 1: Types of Computers & Input/Output Devices",
                "subtitle": "From G2 ICT Booklet & Chapter 1 Worksheets",
                "items": [
                    {"type": "mcq", "q": "1. A ______ is a small computer you can carry anywhere.", "opts": ["Desktop", "Laptop", "Supercomputer"], "ans": 1, "exp": "Laptop is portable."},
                    {"type": "mcq", "q": "2. Which type of computer is operated by touching the screen with a finger or stylus?", "opts": ["Tablet PC", "Desktop", "Scanner"], "ans": 0, "exp": "Tablet PC has a touchscreen."},
                    {"type": "mcq", "q": "3. Which of these is an Output device?", "opts": ["Scanner", "Mouse", "Speaker"], "ans": 2, "exp": "Speaker outputs sound."},
                    {"type": "mcq", "q": "4. True or False: A monitor is an input device.", "opts": ["True", "False"], "ans": 1, "exp": "False! Monitor is an output device."},
                    {"type": "fill", "q": "5. A ____ is used to scan pictures and documents into the computer.", "answers": ["scanner"], "exp": "Scanner."},
                    {"type": "fill", "q": "6. When the computer works on the input, it is called ____.", "answers": ["processing"], "exp": "Processing."}
                ]
            },
            {
                "title": "Worksheet 2: Typing & Scratch 3.0",
                "subtitle": "Keyboard keys & Scratch blocks",
                "items": [
                    {"type": "fill", "q": "1. The ____ key is used to erase letters while typing.", "answers": ["backspace", "backspace key"], "exp": "Backspace key."},
                    {"type": "fill", "q": "2. The ____ flag is used to start the program in Scratch.", "answers": ["green", "green flag"], "exp": "Green flag."},
                    {"type": "fill", "q": "3. In Scratch, ____ are used to give instructions to the sprite.", "answers": ["blocks"], "exp": "Blocks."},
                    {"type": "mcq", "q": "4. True or False: The Enter key moves the cursor to the next line.", "opts": ["True", "False"], "ans": 0, "exp": "True!"},
                    {"type": "mcq", "q": "5. True or False: A desktop computer can be easily carried from place to place.", "opts": ["True", "False"], "ans": 1, "exp": "False! Desktop stays on a desk."},
                    {"type": "write", "q": "6. What is the default sprite in Scratch, and name any two typing keys.", "model": "Default sprite: Cat. Any two keys: Enter, Spacebar, Backspace, Shift.", "marks": 2}
                ]
            }
        ],
        "practice": [
            {"q": "Which key gives space between words?", "opts": ["Spacebar", "Enter", "Backspace"], "ans": 0, "exp": "Spacebar adds space."},
            {"q": "Scratch is used to create ______.", "opts": ["Food", "Stories and games", "Clothes"], "ans": 1, "exp": "Stories and games!"},
            {"q": "A keyboard is an ______ device.", "opts": ["Input", "Output", "Storage"], "ans": 0, "exp": "Keyboard inputs text."},
            {"q": "A printer is an ______ device.", "opts": ["Input", "Output", "Processing"], "ans": 1, "exp": "Printer outputs paper prints."},
            {"q": "Which device is a storage device?", "opts": ["Pen drive", "Mouse", "Monitor"], "ans": 0, "exp": "Pen drive stores data."},
            {"q": "The ______ key writes capital letters when held down.", "opts": ["Shift key", "Backspace", "Spacebar"], "ans": 0, "exp": "Shift key."},
            {"q": "Giving data and instructions to a computer is called:", "opts": ["Input", "Output", "Storage"], "ans": 0, "exp": "Input."},
            {"q": "Which device looks like a TV screen?", "opts": ["Monitor", "Scanner", "Speaker"], "ans": 0, "exp": "Monitor."},
            {"q": "A character in Scratch is called a ______.", "opts": ["Sprite", "Mouse", "Icon"], "ans": 0, "exp": "Sprite."},
            {"q": "Which program is used for simple typing in Week 9?", "opts": ["Notepad", "Tux Paint", "Calculator"], "ans": 0, "exp": "Notepad."}
        ],
        "writtenExam": {
            "title": "Term 1 Computer Science Written Exam",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "Section A: Multiple Choice & True/False (6 Marks — 1.5 marks each)",
                    "items": [
                        {"type": "mcq", "q": "1. Which device gives sound output?", "opts": ["Keyboard", "Speaker", "Mouse"], "ans": 1, "marks": 1.5, "exp": "Speaker is an output device."},
                        {"type": "mcq", "q": "2. Which key erases letters to the left?", "opts": ["Spacebar", "Backspace", "Enter"], "ans": 1, "marks": 1.5, "exp": "Backspace."},
                        {"type": "mcq", "q": "3. We use blocks to create programs in Scratch.", "opts": ["True", "False"], "ans": 0, "marks": 1.5, "exp": "True."},
                        {"type": "mcq", "q": "4. A smartphone provides computer and phone features.", "opts": ["True", "False"], "ans": 0, "marks": 1.5, "exp": "True."}
                    ]
                },
                {
                    "heading": "Section B: Fill in the Blanks (8 Marks — 2 marks each)",
                    "items": [
                        {"type": "fill", "q": "5. The ____ flag starts a Scratch program.", "answers": ["green"], "marks": 2, "exp": "Green flag."},
                        {"type": "fill", "q": "6. A ____ scans pictures into the computer.", "answers": ["scanner"], "marks": 2, "exp": "Scanner."},
                        {"type": "fill", "q": "7. The ____ key moves the cursor to the next line.", "answers": ["enter", "enter key"], "marks": 2, "exp": "Enter key."},
                        {"type": "fill", "q": "8. The result given to us by a computer is called ____.", "answers": ["output"], "marks": 2, "exp": "Output."}
                    ]
                },
                {
                    "heading": "Section C: Short Answer Questions (6 Marks — 3 marks each)",
                    "items": [
                        {"type": "write", "q": "9. Name any two types of computers and two input devices.", "model": "Types: Desktop, Laptop (or Tablet, Smartphone). Input: Keyboard, Mouse (or Scanner, Microphone).", "marks": 3},
                        {"type": "write", "q": "10. What is Scratch used for, and what is a Sprite?", "model": "Scratch is used to create stories and games. A Sprite is the character in Scratch (default is Cat).", "marks": 3}
                    ]
                }
            ]
        }
    },
    {
        "id": "english",
        "term": "term1",
        "title": "English",
        "subtitle": "Grammar, Writing & 4 Literature Lessons",
        "part": "en",
        "examDate": "Mon 12/10/26",
        "examOrder": 5,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#059669",
        "softBg": "#ECFDF5",
        "border": "#A7F3D0",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><path d="M6 9c4-2 8-2 12 1 4-3 8-3 12-1v18c-4-2-8-2-12 1-4-3-8-3-12-1V9z" fill="#10B981"/><path d="M18 10v18" stroke="#fff" stroke-width="2"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Grammar (5 Topics)</h3>
            <ul>
              <li><strong>Countable &amp; Uncountable Nouns:</strong> Countable = <em>apples</em> (C); Uncountable = <em>rice, water, sugar</em> (U). <span class="so-hint">🇸🇴 Magacyada la tirin karo &amp; kuwa aan la tirin karin</span></li>
              <li><strong>Pronouns:</strong> Subject (<em>He, They, It</em>) &amp; Object (<em>us, him</em>). <span class="so-hint">🇸🇴 Magac-u-yaal</span></li>
              <li><strong>Articles (a, an, the):</strong> <em>a</em> cat, <em>an</em> umbrella (vowels a,e,i,o,u), <em>the</em> sun.</li>
              <li><strong>Prepositions of Place:</strong> <em>above, on, in, behind, under</em>. <span class="so-hint">🇸🇴 Meel-sheegayaal (kor, dushiisa, gudaha, hoos)</span></li>
              <li><strong>Predicative Adjectives:</strong> <em>The flowers are beautiful.</em></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Literature &amp; Writing</h3>
            <ul>
              <li><strong>The Grateful Gull:</strong> Covered in oil from a ship; Betty said "Mother will know what to do" and Mother cleaned the oil off its wings! <span class="so-hint">🇸🇴 Shimbirtii badda ee saliiddu qabsatay</span></li>
              <li><strong>No One Can See Me:</strong> Green cricket felt safe in green grass; mouse hid from a cat. <span class="so-hint">🇸🇴 Ayax cagaar ah oo cawska ku dhuuntay</span></li>
              <li><strong>If I Could Be a Fairy Now:</strong> Speaker wants to know what flowers talk about.</li>
              <li><strong>Have You Seen the Cuckoo Bird:</strong> Hidden in thick champak tree leaves, sings at night (sight–night).</li>
              <li><strong>Writing:</strong> <em>Describe a Thing</em> (e.g. your school bag: color, size, material, uses).</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Countable vs Uncountable: Are 'apples' and 'water' C or U?", "a": "apples = Countable (C) • water = Uncountable (U)", "so": "Tufaaxa waa la tirin karaa (Countable), biyaha lama tirin karo (Uncountable).", "speak": "Apples are countable. Water is uncountable."},
            {"q": "When do we use 'a', 'an', and 'the'?", "a": "a + consonant sound (a cat) • an + vowel sound (an umbrella) • the + unique/specific (the sun)", "so": "'an' waxaa lagu hormariyaa xarfaha shaqallada (a,e,i,o,u), 'the' wax gaar ah sida qorraxda.", "speak": "Use a cat, an umbrella, and the sun."},
            {"q": "Name 5 Prepositions of Place.", "a": "above, on, in, behind, under", "so": "above (kor), on (dul), in (guda), behind (gadaal), under (hoos).", "speak": "Above, on, in, behind, under."},
            {"q": "What happened to the gull in 'The Grateful Gull'?", "a": "She was covered in oil from a ship and unable to fly; Betty's mother cleaned the oil.", "so": "Shimbirta baalasheeda waxaa qabsatay saliid markab ka timid, hooyadiina way u nadiifisay.", "speak": "The gull was covered in oil from a ship, and Mother cleaned her wings."},
            {"q": "In 'No One Can See Me', why did the cricket feel safe?", "a": "Because his green body blended with the green grass.", "so": "Sababtoo ah midabkiisa cagaaran wuxuu la mid ahaa cawska cagaaran.", "speak": "He felt safe because he was as green as the grass."},
            {"q": "Why was the mouse afraid in 'No One Can See Me'?", "a": "Because a cat had come into the garden.", "so": "Jiirku wuxuu ka baqayay bisad soo gashay beerta.", "speak": "The mouse was afraid of a cat."},
            {"q": "What does the speaker want to know in 'If I Could Be a Fairy Now'?", "a": "What the flowers find to talk about.", "so": "Gabayagu wuxuu rabaa inuu ogaado waxa ubaxyadu ka sheekaystaan.", "speak": "The speaker wants to know what the flowers find to talk about."},
            {"q": "How does the speaker know the Cuckoo bird is in the champak tree?", "a": "Because he often hears him singing at night (rhymes: sight–night).", "so": "Wuxuu maqlaa isagoo heesaya habeenkii inkastoo caleemuhu qariyaan.", "speak": "He hears the cuckoo bird singing at night."},
            {"q": "What does 'curious' mean?", "a": "Eager to know or learn something.", "so": "Curious = qof wax-barasho ama ogaansho jecel.", "speak": "Curious means eager to know something."},
            {"q": "Give 4 subject & object pronouns.", "a": "Subject: He, She, They, It • Object: us, him, them", "so": "Subject = He/They/It (qabta fal) • Object = us/him (lagu sameeyo).", "speak": "Subject pronouns: He, They, It. Object pronouns: us, him."}
        ],
        "worksheets": [
            {
                "title": "Worksheet 1: Reading Comprehension (Meera's Seed)",
                "subtitle": "From Half-Yearly Revision Worksheet Section A",
                "passage": "One morning, Meera found a small seed in her garden. She dug a little hole in the soil and placed the seed inside, covered it, and watered it every morning. For many days, nothing happened, but Meera did not give up. After a week, a tiny green shoot appeared and grew into a healthy plant. Meera smiled proudly and said, 'With patience and care, even a tiny seed can grow into something beautiful.'",
                "items": [
                    {"type": "mcq", "q": "1. Where did Meera find the seed?", "opts": ["In her classroom", "In her garden", "Near the park"], "ans": 1, "exp": "She found it in her garden."},
                    {"type": "mcq", "q": "2. What appeared after a week?", "opts": ["A flower", "A fruit", "A tiny green shoot"], "ans": 2, "exp": "A tiny green shoot appeared."},
                    {"type": "mcq", "q": "3. Which quality does Meera show in the story?", "opts": ["Laziness", "Patience", "Anger"], "ans": 1, "exp": "She showed patience and care."},
                    {"type": "mcq", "q": "4. What do seeds need to grow?", "opts": ["Water and sunlight", "Toys and books", "Stones"], "ans": 0, "exp": "Water and sunlight."},
                    {"type": "write", "q": "5. Why did Meera feel proud when she saw the plant?", "model": "Meera felt proud because her patience, hard work, and care helped a tiny seed grow into a beautiful plant.", "marks": 2}
                ]
            },
            {
                "title": "Worksheet 2: Grammar (Pronouns, Articles, Nouns, Prepositions)",
                "subtitle": "Section B Revision Exercises",
                "items": [
                    {"type": "fill", "q": "1. Complete with a, an, or the: Riya has ____ umbrella.", "answers": ["an"], "exp": "umbrella starts with a vowel sound → an umbrella."},
                    {"type": "fill", "q": "2. Complete with a, an, or the: ____ sun is very bright.", "answers": ["the"], "exp": "The sun (unique)."},
                    {"type": "fill", "q": "3. Pronoun: Mother gave the pencils to ____. (we / us)", "answers": ["us"], "exp": "Object pronoun: us."},
                    {"type": "fill", "q": "4. Pronoun: Ahmed has a bicycle. ____ rides it to the park. (He / Him)", "answers": ["he"], "exp": "Subject pronoun: He."},
                    {"type": "mcq", "q": "5. Is 'rice' Countable (C) or Uncountable (U)?", "opts": ["Countable (C)", "Uncountable (U)"], "ans": 1, "exp": "Rice is Uncountable (U)."},
                    {"type": "mcq", "q": "6. Which sentence is correct?", "opts": ["The flowers is beautiful.", "The flowers are beautiful.", "The flowers beautiful are."], "ans": 1, "exp": "The flowers are beautiful."},
                    {"type": "fill", "q": "7. Preposition (above / in / under): The dog is sleeping ____ the table.", "answers": ["under"], "exp": "under the table."}
                ]
            },
            {
                "title": "Worksheet 3: Literature & Writing",
                "subtitle": "Questions from the 4 lessons + Describe Your School Bag",
                "items": [
                    {"type": "fill", "q": "1. Vocabulary (brightly / whispered / wings): The butterfly opened its ____ before flying.", "answers": ["wings"], "exp": "wings."},
                    {"type": "fill", "q": "2. Vocabulary: The girl ____ secrets to her friend.", "answers": ["whispered"], "exp": "whispered."},
                    {"type": "fill", "q": "3. Write a word from 'Cuckoo Bird' that rhymes with 'sight': ____", "answers": ["night"], "exp": "sight – night."},
                    {"type": "write", "q": "4. Who said 'Mother will know what to do', and what did Mother do?", "model": "Betty said these words. Mother worked hard to clean the oil off the gull's wings.", "marks": 2},
                    {"type": "write", "q": "5. Describe your school bag in 3 sentences (colour, size, what you keep inside).", "model": "My school bag is blue and big. It is made of strong cloth. I keep my books and lunchbox inside and keep it clean.", "marks": 3}
                ]
            }
        ],
        "practice": [
            {"q": "Complete: He has ____ cat in his house.", "opts": ["a", "an", "the"], "ans": 0, "exp": "a cat."},
            {"q": "Complete: ____ are reading a story. (They / Them)", "opts": ["They", "Them"], "ans": 0, "exp": "They (subject pronoun)."},
            {"q": "Which noun is Countable?", "opts": ["water", "sugar", "three apples"], "ans": 2, "exp": "Apples can be counted."},
            {"q": "The bird is flying ____ the tree.", "opts": ["above", "in", "under"], "ans": 0, "exp": "above the tree."},
            {"q": "Why was the gull unable to fly?", "opts": ["Her wing was broken", "She was covered in oil", "It was raining"], "ans": 1, "exp": "Covered in oil from a ship."},
            {"q": "Where did the green cricket live?", "opts": ["In a forest", "In a lovely garden", "In a house"], "ans": 1, "exp": "In a lovely garden."},
            {"q": "What is the rhyming pair in 'Have You Seen the Cuckoo Bird'?", "opts": ["sight – night", "wing – tree", "bird – close"], "ans": 0, "exp": "sight – night."},
            {"q": "The ____ child wanted to know what was inside the box.", "opts": ["curious", "brightly", "wings"], "ans": 0, "exp": "curious."},
            {"q": "The cat is sleeping. ____ is on the mat.", "opts": ["Me", "It", "Us"], "ans": 1, "exp": "It is on the mat."},
            {"q": "What is the main lesson of Meera's seed story?", "opts": ["Give up quickly", "Patience and care help things grow", "Keep seeds in a box"], "ans": 1, "exp": "Patience and care."}
        ],
        "writtenExam": {
            "title": "Term 1 Half-Yearly English Written Exam",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "Section A: Grammar & Reading MCQ (6 Marks — 1.5 marks each)",
                    "items": [
                        {"type": "mcq", "q": "1. 'There is some sugar in the bowl.' Sugar is:", "opts": ["Countable (C)", "Uncountable (U)"], "ans": 1, "marks": 1.5, "exp": "Uncountable (U)."},
                        {"type": "mcq", "q": "2. 'The apple is ____ the box.' (resting on top)", "opts": ["on", "under", "behind"], "ans": 0, "marks": 1.5, "exp": "on the box."},
                        {"type": "mcq", "q": "3. Who said 'No one can ever find me here!'?", "opts": ["The mouse", "The cricket", "Betty"], "ans": 1, "marks": 1.5, "exp": "The green cricket."},
                        {"type": "mcq", "q": "4. '____ sun is shining brightly.'", "opts": ["A", "An", "The"], "ans": 2, "marks": 1.5, "exp": "The sun."}
                    ]
                },
                {
                    "heading": "Section B: Grammar & Vocabulary Fill-in (8 Marks — 2 marks each)",
                    "items": [
                        {"type": "fill", "q": "5. Complete with a/an: My father bought ____ new car.", "answers": ["a"], "marks": 2, "exp": "a new car."},
                        {"type": "fill", "q": "6. Complete with pronoun (we / us): Mother gave the pencils to ____.", "answers": ["us"], "marks": 2, "exp": "us."},
                        {"type": "fill", "q": "7. Complete with (brightly / curious): The sun was shining ____ in the sky.", "answers": ["brightly"], "marks": 2, "exp": "brightly."},
                        {"type": "fill", "q": "8. Write a rhyming word for 'sight': ____", "answers": ["night"], "marks": 2, "exp": "night."}
                    ]
                },
                {
                    "heading": "Section C: Literature & Guided Writing (6 Marks — 3 marks each)",
                    "items": [
                        {"type": "write", "q": "9. Why was the mouse afraid in 'No One Can See Me', and how does the speaker know the Cuckoo is in the tree?", "model": "The mouse was afraid because a cat came into the garden. The speaker hears the Cuckoo singing at night.", "marks": 3},
                        {"type": "write", "q": "10. Write 3 sentences describing your school bag (colour, material, and what is inside).", "model": "My school bag is blue and big. It is made of strong cloth. I put my books and lunchbox inside it.", "marks": 3}
                    ]
                }
            ]
        }
    },
    {
        "id": "science",
        "term": "term1",
        "title": "Science",
        "subtitle": "Ch. 2: Plants • Ch. 3: Wild Animals • Ch. 6: Food",
        "part": "en",
        "examDate": "Tue 06/10/26",
        "examOrder": 3,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#D97706",
        "softBg": "#FFFBEB",
        "border": "#FDE68A",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="13" fill="#F59E0B"/><path d="M12 22c2-6 10-10 12-10-1 6-5 11-12 10z" fill="#fff"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>Ch. 2: Plants Are Useful for Us</h3>
            <ul>
              <li><strong>Parts we eat:</strong> Spinach = <em>leaf</em> <span class="so-hint">🇸🇴 Caleen</span> &bull; Carrot = <em>root</em> &bull; Potato = <em>stem</em> &bull; Cauliflower = <em>flower</em>.</li>
              <li><strong>Medicinal plants:</strong> <em>Tulsi</em> (cough &amp; cold) &bull; <em>Neem</em> (skin problems). <span class="so-hint">🇸🇴 Geedo daawo ah</span></li>
              <li><strong>Spices:</strong> <em>Pepper, Cardamom, Clove</em>. &bull; <strong>Sugar cane</strong> &rarr; Sugar; <strong>Sunflower</strong> &rarr; Oil.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>Ch. 3: Wild Animals</h3>
            <ul>
              <li><strong>Herbivores (plants only):</strong> Zebra, Giraffe, Deer (flat teeth to chew leaves). <span class="so-hint">🇸🇴 Dhir-cun (ilkaha fidsan)</span></li>
              <li><strong>Carnivores (meat only):</strong> Lion, Tiger, Cheetah (sharp teeth to tear meat; lion lives in a <em>den</em>). <span class="so-hint">🇸🇴 Hilib-cun (ilko af badan)</span></li>
              <li><strong>Omnivores (both plants &amp; animals):</strong> Bear, Crow, Human. <span class="so-hint">🇸🇴 Labadaba cuna</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>Ch. 6: Food &amp; Healthy Habits</h3>
            <ul>
              <li><strong>Energy-giving food:</strong> Rice, Potato, Butter. <span class="so-hint">🇸🇴 Cunto tamar bixisa</span></li>
              <li><strong>Body-building food:</strong> Milk, Egg, Fish. <span class="so-hint">🇸🇴 Cunto jirka dhista</span></li>
              <li><strong>Protective food:</strong> Fruits &amp; Vegetables (fight diseases, give vitamins &amp; minerals). <span class="so-hint">🇸🇴 Cunto cudurrada ka hortagta</span></li>
              <li><strong>Balanced diet:</strong> Different foods in the right amount. Avoid uncovered street junk food!</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Which plant part do we eat in spinach?", "a": "Leaf", "so": "Isbinaajka waxaa laga cunaa caleenta (Leaf).", "speak": "We eat the leaf of spinach."},
            {"q": "What are Tulsi and Neem used for?", "a": "Tulsi: cough & cold • Neem: skin problems", "so": "Tulsi waxaa lagu daaweeyaa qufaca & hargabka; Neem dhibaatooyinka maqaarka.", "speak": "Tulsi helps with cough and cold. Neem helps with skin problems."},
            {"q": "What do we get from sugar cane and sunflower?", "a": "Sugar cane → Sugar • Sunflower → Oil", "so": "Qasabka sonkorta waxaa laga helaa sonkor; ubax-qorraxeedka saliid.", "speak": "We get sugar from sugar cane and oil from sunflower."},
            {"q": "What are Herbivores? Give 2 examples.", "a": "Animals that eat only plants (e.g., Zebra, Giraffe, Deer).", "so": "Xayawaanka cuna dhirta keliya, sida Dameer-farowga iyo Geriga.", "speak": "Herbivores eat only plants, like zebra and giraffe."},
            {"q": "What are Carnivores? Give 2 examples.", "a": "Animals that eat only meat/flesh (e.g., Lion, Tiger).", "so": "Xayawaanka cuna hilibka keliya, sida Libaaxa iyo Shabeelka.", "speak": "Carnivores eat only meat, like lion and tiger."},
            {"q": "What are Omnivores? Give 2 examples.", "a": "Animals that eat both plants and animals (e.g., Bear, Crow, Human).", "so": "Kuwa cuna labadaba dhirta iyo hilibka, sida Orsada iyo Aadanaha.", "speak": "Omnivores eat both plants and animals, like bear and human."},
            {"q": "Why does a lion have sharp teeth while a giraffe has flat teeth?", "a": "Lion has sharp teeth to tear meat; giraffe has flat teeth to chew leaves.", "so": "Libaaxu wuxuu leeyahay ilko af badan oo hilibka jeexjeexa; gerigu ilko siman oo caleemaha calaliya.", "speak": "A lion has sharp teeth to tear meat, and a giraffe has flat teeth to chew leaves."},
            {"q": "What are Energy-giving, Body-building, and Protective foods?", "a": "Energy: Rice/Potato • Body-building: Milk/Egg/Fish • Protective: Fruits/Vegetables", "so": "Tamar: Bariis/Baradho • Dhisid: Caano/Ukun/Kalluun • Difaac: Khudaar & Miro.", "speak": "Energy giving: rice. Body building: egg and milk. Protective: fruits and vegetables."},
            {"q": "What is a balanced diet?", "a": "Food that contains different types of food in the right amount.", "so": "Cunto isku dheellitiran oo leh noocyada kala duwan ee cuntada qiyaas sax ah.", "speak": "A balanced diet contains different types of food in the right amount."},
            {"q": "Why should we avoid uncovered roadside snacks?", "a": "They may contain dust and germs and can make us sick.", "so": "Waxay yeelan karaan boodh iyo jeermis keena jirro.", "speak": "Uncovered snacks may contain dust and germs and make us sick."}
        ],
        "worksheets": [
            {
                "title": "Worksheet 1: Plants & Wild Animals (Ch. 2 & 3)",
                "subtitle": "From Revision Worksheet Section A, B & D",
                "items": [
                    {"type": "mcq", "q": "1. Which plant part do we eat in spinach?", "opts": ["Flower", "Stem", "Leaf"], "ans": 2, "exp": "Leaf."},
                    {"type": "mcq", "q": "2. Which animal is an omnivore?", "opts": ["Lion", "Zebra", "Bear"], "ans": 2, "exp": "Bear eats both plants and animals."},
                    {"type": "fill", "q": "3. A lion lives in a ____. (den / burrow)", "answers": ["den"], "exp": "A lion lives in a den."},
                    {"type": "fill", "q": "4. We use pepper and cardamom as ____. (spices / junk food)", "answers": ["spices"], "exp": "Spices."},
                    {"type": "fill", "q": "5. From sugar cane we get ____.", "answers": ["sugar"], "exp": "Sugar."},
                    {"type": "fill", "q": "6. From sunflower we get ____.", "answers": ["oil"], "exp": "Oil."},
                    {"type": "write", "q": "7. Circle the odd one out and give reason: Deer, Lion, Giraffe, Zebra.", "model": "Lion is the odd one out because it is a carnivore, while Deer, Giraffe, and Zebra are herbivores.", "marks": 2}
                ]
            },
            {
                "title": "Worksheet 2: Food & Healthy Habits (Ch. 6)",
                "subtitle": "Body-building, Protective, Energy-giving & Real Life",
                "items": [
                    {"type": "mcq", "q": "1. Which of the following is a body-building food?", "opts": ["Rice", "Egg", "Orange"], "ans": 1, "exp": "Egg builds our body."},
                    {"type": "mcq", "q": "2. Which is a good healthy eating habit?", "opts": ["Skipping breakfast", "Washing hands before meals", "Eating uncovered food"], "ans": 1, "exp": "Washing hands before meals."},
                    {"type": "fill", "q": "3. ____ foods help us fight diseases. (Protective / Junk)", "answers": ["protective"], "exp": "Protective foods (fruits & vegetables)."},
                    {"type": "fill", "q": "4. Food with different types in the right amount is called a ____ diet.", "answers": ["balanced"], "exp": "Balanced diet."},
                    {"type": "write", "q": "5. Riya sees uncovered snacks at a roadside stall. Should she eat them? Why?", "model": "No, she should not eat uncovered snacks because they may have dust and germs that can make her sick.", "marks": 2},
                    {"type": "write", "q": "6. Write any three uses of plants.", "model": "1. Plants give us food. 2. Plants give us wood. 3. Plants provide medicines.", "marks": 3}
                ]
            }
        ],
        "practice": [
            {"q": "Which plant helps cure cough and cold?", "opts": ["Tulsi", "Neem", "Rice"], "ans": 0, "exp": "Tulsi helps with cough and cold."},
            {"q": "Neem is useful for:", "opts": ["Skin problems", "Energy", "Making sugar"], "ans": 0, "exp": "Neem helps with skin problems."},
            {"q": "Animals that eat only plants are:", "opts": ["Carnivores", "Herbivores", "Omnivores"], "ans": 1, "exp": "Herbivores."},
            {"q": "A zebra is a ______.", "opts": ["herbivore", "carnivore", "omnivore"], "ans": 0, "exp": "Herbivore."},
            {"q": "Odd one out: Cardamom, Clove, Pepper, Milk", "opts": ["Cardamom", "Pepper", "Milk"], "ans": 2, "exp": "Milk is body-building food; others are spices."},
            {"q": "Odd one out: Apple, Mango, Watermelon, Egg", "opts": ["Apple", "Watermelon", "Egg"], "ans": 2, "exp": "Egg is body-building; others are protective fruits."},
            {"q": "Which is an energy-giving food?", "opts": ["Rice", "Spinach", "Egg"], "ans": 0, "exp": "Rice, potato, and butter give energy."},
            {"q": "Fruits and vegetables give us:", "opts": ["Vitamins and minerals", "Only oil", "Only wood"], "ans": 0, "exp": "Vitamins and minerals."},
            {"q": "A giraffe has ______ teeth to chew leaves.", "opts": ["sharp", "flat", "no"], "ans": 1, "exp": "Flat teeth."},
            {"q": "How can we protect wild animals?", "opts": ["Hunt them", "Protect forests and stop hunting", "Cut trees"], "ans": 1, "exp": "Protect forests and stop hunting."}
        ],
        "writtenExam": {
            "title": "Term 1 Half-Yearly Science Written Exam",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "Section A: Multiple Choice (6 Marks — 1.5 marks each)",
                    "items": [
                        {"type": "mcq", "q": "1. Which is a protective food?", "opts": ["Chips", "Apple", "Butter"], "ans": 1, "marks": 1.5, "exp": "Fruits like apple are protective."},
                        {"type": "mcq", "q": "2. A bear eats:", "opts": ["Only plants", "Only meat", "Both plants and animals"], "ans": 2, "marks": 1.5, "exp": "Bear is an omnivore."},
                        {"type": "mcq", "q": "3. Rice is a(n) ______ food.", "opts": ["energy-giving", "body-building", "junk"], "ans": 0, "marks": 1.5, "exp": "Energy-giving."},
                        {"type": "mcq", "q": "4. Which animal is a carnivore?", "opts": ["Giraffe", "Tiger", "Deer"], "ans": 1, "marks": 1.5, "exp": "Tiger."}
                    ]
                },
                {
                    "heading": "Section B: Fill in the Blanks (8 Marks — 2 marks each)",
                    "items": [
                        {"type": "fill", "q": "5. Animals that eat both plants and animals are called ____.", "answers": ["omnivores", "omnivore"], "marks": 2, "exp": "Omnivores."},
                        {"type": "fill", "q": "6. From sugar cane we get ____.", "answers": ["sugar"], "marks": 2, "exp": "Sugar."},
                        {"type": "fill", "q": "7. A lion has ____ teeth to tear meat.", "answers": ["sharp"], "marks": 2, "exp": "Sharp teeth."},
                        {"type": "fill", "q": "8. Always ____ your hands before eating meals.", "answers": ["wash"], "marks": 2, "exp": "Wash."}
                    ]
                },
                {
                    "heading": "Section C: Short Answer Questions (6 Marks — 3 marks each)",
                    "items": [
                        {"type": "write", "q": "9. Why should we eat fresh fruits and green leafy vegetables? Give two benefits.", "model": "1. They help us fight diseases. 2. They keep our body healthy and give us vitamins and minerals.", "marks": 3},
                        {"type": "write", "q": "10. Write two steps you can take as a wildlife protector to keep wild animals safe.", "model": "1. Protect forests and their habitats. 2. Stop hunting animals.", "marks": 3}
                    ]
                }
            ]
        }
    },
    {
        "id": "arabic",
        "term": "term1",
        "title": "اللغة العربية (أ)",
        "subtitle": "أقسام الكلام • التنوين • العطف • بيت وسط العاصفة",
        "part": "ar",
        "examDate": "الجمعة 02/10/26",
        "examOrder": 2,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#0D9488",
        "softBg": "#F0FDFA",
        "border": "#99F6E4",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="14" fill="#0D9488"/><text x="18" y="24" font-size="16" font-weight="bold" text-anchor="middle" fill="#fff" font-family="Geeza Pro, Arial">ض</text></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. أقسام الكلام والأفعال</h3>
            <ul>
              <li><strong>ينقسم الكلام إلى:</strong> <strong>اسم</strong> (أمير، مدرسة، الإمارات) &bull; <strong>فعل</strong> (يكتب، قرأ، يدافع) &bull; <strong>حرف</strong> (في، إلى، على، عن). <span class="so-hint">🇸🇴 Qaybaha hadalka: Magac, Fal, Xaraf</span></li>
              <li><strong>الفعل الماضي:</strong> حدث في الزمن الماضي (<em>قرأ، كتبَ، نامَ</em>). <span class="so-hint">🇸🇴 Fal hore u dhacay</span></li>
              <li><strong>الفعل المضارع:</strong> يحدث في الحاضر (<em>يقرأ، يكتبُ، يدرسُ</em>). <span class="so-hint">🇸🇴 Fal hadda socda</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. التنوين وحروف العطف <button class="mini-speak" onclick="playClip('t1_ar_atf')">🔊 استمع</button></h3>
            <ul>
              <li><strong>التنوين:</strong> تنوين فتح (ـاً مثل <em>نشيطاً، سريعاً</em>)، تنوين ضم (ٌ مثل <em>أميرٌ</em>)، تنوين كسر (ٍ مثل <em>بطيخٍ</em>). <span class="so-hint">🇸🇴 Tanwiinka (Fatxo, Damo, Kasro)</span></li>
              <li><strong>حروف العطف:</strong> <strong>و</strong> (للجمع والمشاركة)، <strong>ثم</strong> (للترتيب)، <strong>أو</strong> (للتخيير). <span class="so-hint">🇸🇴 Xarfaha xiriiriyaha</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. قصة «بيت وسط العاصفة» ونشيد «اسأل اسأل»</h3>
            <ul>
              <li><strong>عناصر قصة بيت وسط العاصفة:</strong> الشخصيات (الأم، العصفور الصغير، السيد إوز، السيدة إوزة) &bull; الزمان (في يوم عاصف) &bull; المكان (عند شجرة الموز قرب البحيرة) &bull; الحل (إنقاذ السيد والسيدة إوز للعصفور). <span class="so-hint">🇸🇴 Sheekada guriga duufaanta</span></li>
              <li><strong>نشيد اسأل اسأل (الشاعر أسعد الديري):</strong> <em>لا تعرف</em> = تجهل &bull; <em>غيوماً</em> = سحاباً &bull; <em>قمراً</em> = بدراً &bull; <em>يجري</em> = يعدو &bull; <em>يُسمعنا</em> = يتحفنا.</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "ما أقسام الكلام الثلاثة في اللغة العربية؟", "a": "اسم، وفعل، وحرف.", "so": "Hadalka Carabigu wuxuu u qaybsamaa: Magac (اسم), Fal (فعل), iyo Xaraf (حرف).", "speak": "ينقسم الكلام إلى اسم وفعل وحرف."},
            {"q": "ما الفرق بين الفعل الماضي والفعل المضارع؟", "a": "الماضي حدث وانتهى (كتبَ)، والمضارع يحدث الآن في الحاضر (يكتبُ).", "so": "Falka الماضي waa wixii dhacay (sida كتبَ), المضارع waa waxa hadda dhacaya (sida يكتبُ).", "speak": "الفعل الماضي حدث في الماضي مثل كتب، والمضارع في الحاضر مثل يكتب."},
            {"q": "ما أنواع التنوين الثلاثة؟", "a": "تنوين الفتح (ً) ، تنوين الضم (ٌ) ، تنوين الكسر (ٍ).", "so": "Saddexda nooc ee Tanwiinka: Fatxo (ً), Damo (ٌ), iyo Kasro (ٍ).", "speak": "أنواع التنوين: تنوين الفتح، وتنوين الضم، وتنوين الكسر."},
            {"q": "لماذا نستخدم حروف العطف (و / ثم / أو)؟", "a": "الواو للجمع، ثم للترتيب، أو للتخيير.", "so": "و (isku darid), ثم (kala dambayn/markaas kadib), أو (kala doorasho/ama).", "speak": "الواو للجمع، ثم للترتيب، وأو للتخيير."},
            {"q": "أين وقعت أحداث قصة «بيت وسط العاصفة»؟", "a": "عند شجرة الموز قرب ضفة البحيرة في يوم عاصف.", "so": "Sheekadu waxay ka dhacday geed moos ah agtiisa oo ku yaal harada maalin duufaan leh.", "speak": "عند شجرة الموز قرب ضفة البحيرة في يوم عاصف."},
            {"q": "مَن أنقذ العصفور الصغير في قصة بيت وسط العاصفة؟", "a": "السيد إوز والسيدة إوزة.", "so": "Mudane Iwis iyo Marwo Iwis ayaa badbaadiyay shimbirka yar.", "speak": "أنقذ السيد إوز والسيدة إوزة العصفور الصغير."},
            {"q": "مَن كاتب نشيد «اسأل اسأل»؟", "a": "الشاعر أسعد الديري.", "so": "Gabayga 'Is'al Is'al' waxaa qoray Ascad Al-Diiri.", "speak": "كاتب نشيد اسأل اسأل هو أسعد الديري."},
            {"q": "ما معنى (لا تعرف) و(يجري) و(يُسمعنا) في نشيد اسأل اسأل؟", "a": "لا تعرف: تجهل • يجري: يعدو • يُسمعنا: يُتحفنا", "so": "لا تعرف = ma taqaannid (tajahal), يجري = wuu ordaa, يُسمعنا = wuu na maqashiiyaa.", "speak": "لا تعرف معناها تجهل، يجري معناها يعدو، ويسمعنا معناها يتحفنا."},
            {"q": "اذكر مثالاً لاسم وفعل وحرف.", "a": "اسم: الإمارات • فعل: يدافع • حرف: في", "so": "Magac: الإمارات • Fal: يدافع • Xaraf: في.", "speak": "مثال للاسم الإمارات، والفعل يدافع، والحرف في."},
            {"q": "أكمل: «تأسست دولة الإمارات عام 1971 ____ بدأت رحلة التطوير».", "a": "ثم", "so": "Waxaa la adeegsadaa 'ثم' (kadibna) si loogu xiro labada dhacdo ee isku xiga.", "speak": "ثم بدأت رحلة التطوير."}
        ],
        "worksheets": [
            {
                "title": "ورقة عمل 1: أقسام الكلام والأفعال وحروف العطف",
                "subtitle": "من أوراق عمل الفصل الأول (أقسام الكلام، الفعل الماضي والمضارع، العطف)",
                "passage": "«ذَهَبَ أَمِيرٌ إِلَى حَدِيقَةِ الْحَيَوَانِ، وَشَاهَدَ الْفِيلَ الضَّخْمَ يَعِيشُ فِي الْقَفَصِ. حَاوَلَ الاقْتِرَابَ مِنَ الْفِيلِ فصَاحَ وَالِدُهُ: احْتَرِسْ!»",
                "items": [
                    {"type": "fill", "q": "1. استخرج من الفقرة اسم إنسان: ____", "answers": ["امير", "أمير"], "exp": "أمير اسم إنسان."},
                    {"type": "fill", "q": "2. استخرج من الفقرة حرف جر: ____", "answers": ["الى", "إلى", "في", "من"], "exp": "إلى / في / من."},
                    {"type": "fill", "q": "3. أكمل: ينقسم الكلام إلى اسم وفعل و____.", "answers": ["حرف"], "exp": "حرف."},
                    {"type": "fill", "q": "4. أكمل بحرف مناسب: توجد إمارة عجمان ____ دولة الإمارات.", "answers": ["في"], "exp": "في."},
                    {"type": "fill", "q": "5. أكمل بحرف عطف (و / ثم / أو): أتناول الفطور ____ أذهب إلى المدرسة.", "answers": ["ثم"], "exp": "ثم تفيد الترتيب."},
                    {"type": "mcq", "q": "6. أي كلمة تدل على فعل ماضٍ؟", "opts": ["نامَ", "يلعبُ", "يدرسُ"], "ans": 0, "exp": "نامَ فعل ماضٍ."}
                ]
            },
            {
                "title": "ورقة عمل 2: قصة بيت وسط العاصفة ونشيد اسأل اسأل",
                "subtitle": "الفهم القرائي والمفردات",
                "items": [
                    {"type": "mcq", "q": "1. ما الزمان في قصة «بيت وسط العاصفة»؟", "opts": ["في يوم مشمس", "في يوم عاصف", "في ليلة هادئة"], "ans": 1, "exp": "في يوم عاصف."},
                    {"type": "mcq", "q": "2. ما الحل الذي أنقذ العصفور الصغير؟", "opts": ["هرب إلى الجبل", "أنقذه السيد والسيدة إوز", "نام في البيت"], "ans": 1, "exp": "أنقذه السيد والسيدة إوز."},
                    {"type": "fill", "q": "3. ما معنى كلمة «غيوماً» في نشيد اسأل اسأل؟ ____", "answers": ["سحابا", "سحاباً", "سحاب"], "exp": "غيوماً = سحاباً."},
                    {"type": "fill", "q": "4. ما معنى كلمة «قمراً» في النشيد؟ ____", "answers": ["بدرا", "بدراً", "بدر"], "exp": "قمراً = بدراً."},
                    {"type": "write", "q": "5. اكتب جملة مفيدة تحتوي على أقسام الكلام الثلاثة (اسم وفعل وحرف).", "model": "تضعُ البنتُ الكتابَ في الحقيبةِ.", "marks": 2}
                ]
            }
        ],
        "practice": [
            {"q": "كلمة (مدرسة) تُعدّ:", "opts": ["اسماً", "فعلاً", "حرفاً"], "ans": 0, "exp": "مدرسة اسم."},
            {"q": "كلمة (يكتبُ) تُعدّ:", "opts": ["فعلاً ماضياً", "فعلاً مضارعاً", "حرفاً"], "ans": 1, "exp": "يكتبُ فعل مضارع."},
            {"q": "كلمة (على) تُعدّ:", "opts": ["اسماً", "فعلاً", "حرفاً"], "ans": 2, "exp": "على حرف جر."},
            {"q": "«يمكنني أن أركب الدراجة ___ أمشي» (حرف للتخيير):", "opts": ["أو", "ثم", "و"], "ans": 0, "exp": "أو للتخيير."},
            {"q": "تنوين الفتح في كلمة (نشيط):", "opts": ["نشيطٌ", "نشيطاً", "نشيطٍ"], "ans": 1, "exp": "نشيطاً."},
            {"q": "مَن أنقذ العصفور في بيت وسط العاصفة؟", "opts": ["السيد والسيدة إوز", "الثعلب", "الفيل"], "ans": 0, "exp": "السيد والسيدة إوز."},
            {"q": "ما نوع الطقس في قصة بيت وسط العاصفة؟", "opts": ["مشمس", "عاصف وفيه رياح قوية", "حار"], "ans": 1, "exp": "عاصف وفيه رياح قوية."},
            {"q": "معنى كلمة (يجري) في نشيد اسأل اسأل:", "opts": ["ينام", "يعدو", "يقف"], "ans": 1, "exp": "يجري = يعدو."},
            {"q": "معنى كلمة (لا تعرف):", "opts": ["تجهل", "تفرح", "تحفظ"], "ans": 0, "exp": "تجهل."},
            {"q": "أكمل: «يدافع الجندي عن ____ بشجاعة» (اسم):", "opts": ["وطنه", "في", "كتب"], "ans": 0, "exp": "وطنه."}
        ],
        "writtenExam": {
            "title": "الاختبار الكتابي التفاعلي — اللغة العربية (الفصل الأول)",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "أولاً: الاختيار من متعدد (6 درجات — 1.5 درجة لكل فقرة)",
                    "items": [
                        {"type": "mcq", "q": "1. أي الكلمات الآتية فعل مضارع؟", "opts": ["قرأ", "يقرأُ", "إلى"], "ans": 1, "marks": 1.5, "exp": "يقرأُ فعل مضارع."},
                        {"type": "mcq", "q": "2. الحرف الذي يفيد الترتيب هو:", "opts": ["و", "ثم", "أو"], "ans": 1, "marks": 1.5, "exp": "ثم للترتيب."},
                        {"type": "mcq", "q": "3. المكان في قصة بيت وسط العاصفة:", "opts": ["عند شجرة الموز قرب البحيرة", "في الصحراء", "في المدرسة"], "ans": 0, "marks": 1.5, "exp": "عند شجرة الموز قرب ضفة البحيرة."},
                        {"type": "mcq", "q": "4. كاتب نشيد «اسأل اسأل» هو:", "opts": ["أسعد الديري", "أحمد شوقي", "السيد حازم"], "ans": 0, "marks": 1.5, "exp": "أسعد الديري."}
                    ]
                },
                {
                    "heading": "ثانياً: أكمل واكتب الإجابة (8 درجات — درجتان لكل فقرة)",
                    "items": [
                        {"type": "fill", "q": "5. ينقسم الكلام إلى: اسم، وفعل، و____.", "answers": ["حرف"], "marks": 2, "exp": "حرف."},
                        {"type": "fill", "q": "6. أستيقظُ صباحاً ____ أفرش أسناني. (حرف عطف)", "answers": ["و", "ثم"], "marks": 2, "exp": "و / ثم."},
                        {"type": "fill", "q": "7. معنى كلمة «يُسمعنا» في النشيد: ____", "answers": ["يتحفنا", "يُتحفنا"], "marks": 2, "exp": "يُتحفنا."},
                        {"type": "fill", "q": "8. اكتب الفعل الماضي من «يكتبُ»: ____", "answers": ["كتب"], "marks": 2, "exp": "كتب."}
                    ]
                },
                {
                    "heading": "ثالثاً: التعبير والفهم الكتابي (6 درجات — 3 درجات لكل سؤال)",
                    "items": [
                        {"type": "write", "q": "9. اذكر اثنين من شخصيات قصة «بيت وسط العاصفة» وما المشكلة التي حدثت للعصفور؟", "model": "الشخصيات: الأم، العصفور الصغير، السيد إوز، السيدة إوزة. المشكلة: تعرّض العصفور للخطر بسبب العاصفة وتأرجح البيت.", "marks": 3},
                        {"type": "write", "q": "10. اكتب جملة فيها فعل ماضٍ وجملة فيها فعل مضارع.", "model": "فعل ماضٍ: طَبَخَتِ الأمُّ الطعامَ. فعل مضارع: يدرسُ الطالبُ دروسَهُ.", "marks": 3}
                    ]
                }
            ]
        }
    },
    {
        "id": "sst",
        "term": "term1",
        "title": "الدراسات الاجتماعية (أ)",
        "subtitle": "كوكبنا الأرضي • قبل الاتحاد • اتحاد بلادي • المياه",
        "part": "ar",
        "examDate": "الأربعاء 14/10/26",
        "examOrder": 6,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#EA580C",
        "softBg": "#FFF7ED",
        "border": "#FED7AA",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="14" fill="#EA580C"/><circle cx="18" cy="18" r="7" fill="none" stroke="#fff" stroke-width="2"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. درس: كوكبنا الأرضي</h3>
            <ul>
              <li><strong>الأرض:</strong> كوكب أزرق يتكون من اليابسة والماء. <span class="so-hint">🇸🇴 Dhulka: birri iyo biyo</span></li>
              <li><strong>الحركة اليومية:</strong> تدور الأرض حول نفسها فينتج <strong>الليل والنهار</strong>. <span class="so-hint">🇸🇴 Habeen &amp; maalin</span></li>
              <li><strong>الحركة السنوية:</strong> تدور الأرض حول الشمس فينتج <strong>الفصول الأربعة</strong> (الشتاء، الصيف، الربيع، الخريف). <span class="so-hint">🇸🇴 Afarta xilli</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. بلادي قبل الاتحاد (التعليم والمهن)</h3>
            <ul>
              <li><strong>التعليم قديماً:</strong> <strong>المطوّع</strong> يعلّم الأولاد القرآن في الكتّاب، و<strong>المطوّعة</strong> تعلّم البنات في بيتها. <span class="so-hint">🇸🇴 Macallinkii dugsiga qadiimka</span></li>
              <li><strong>المهن القديمة:</strong> <strong>الغوص على اللؤلؤ</strong>، صناعة التلي والخوص، صيد السمك (لأهل الساحل)، الزراعة والرعي (لأهل الداخل)، صناعة الفخار (لأهل الجبال). <span class="so-hint">🇸🇴 Shaqooyinkii hore</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. اتحاد بلادي والمياه في بلادي</h3>
            <ul>
              <li><strong>الاتحاد:</strong> تأسست دولة الإمارات العربية المتحدة بقيادة الشيخ زايد رحمه الله.</li>
              <li><strong>الترابط:</strong> التعاون بين أفراد المجتمع &bull; <strong>السنع:</strong> السلوك والآداب الحسنة.</li>
              <li><strong>مصادر المياه في الإمارات:</strong> مياه سطحية (الأودية، البحار، العيون والينابيع) ومياه جوفية (الآبار والأفلاج). <span class="so-hint">🇸🇴 Ilaha biyaha</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "ماذا ينتج عن دوران الأرض حول نفسها (الحركة اليومية)؟", "a": "الليل والنهار", "so": "Wareegga maalinlaha ah ee dhulku naftiisa ku wareego wuxuu keenaa Habeenka iyo Maalinta.", "speak": "ينتج عن الحركة اليومية الليل والنهار."},
            {"q": "ماذا ينتج عن دوران الأرض حول الشمس (الحركة السنوية)؟", "a": "الفصول الأربعة", "so": "Wareegga sanadlaha ah ee qorraxda wuxuu keenaa Afarta Xilli.", "speak": "ينتج عن الحركة السنوية الفصول الأربعة."},
            {"q": "مَن كان يعلّم الأولاد ومَن كان يعلّم البنات في الماضي؟", "a": "المطوّع يعلّم الأولاد في الكتّاب • المطوّعة تعلّم البنات في بيتها.", "so": "Macallinka (المطوع) wiilasha ayuu dugsiga ku barayay; macallimadda (المطوعة) gabdhaha gurigeeda.", "speak": "المطوع يعلم الأولاد في الكتاب، والمطوعة تعلم البنات في بيتها."},
            {"q": "ما المهن المشهورة لأهل الساحل وأهل الداخل وأهل الجبال؟", "a": "الساحل: الغوص والصيد • الداخل: الزراعة والرعي • الجبال: صناعة الفخار", "so": "Xeebta: quusidda & kalluumaysiga • Gudaha: beeraha & xoolaha • Buuraha: dhoobada/dheryaha.", "speak": "أهل الساحل الغوص والصيد، أهل الداخل الزراعة والرعي، وأهل الجبال صناعة الفخار."},
            {"q": "ما معنى (الترابط) و(السنع)؟", "a": "الترابط: التعاون بين أفراد المجتمع • السنع: السلوك والآداب الحسنة.", "so": "الترابط = iskaashiga bulshada • السنع = dhaqanka & anshaxa suubban.", "speak": "الترابط التعاون بين أفراد المجتمع، والسنع السلوك والآداب الحسنة."},
            {"q": "ما اللعبة التراثية التي ذكرت في بوكليت الفصل الأول؟", "a": "الصقلة", "so": "الصقلة waa ciyaar dhaqameed dhagaxyo yar lagu ciyaaro.", "speak": "الصقلة لعبة تراثية قديمة."},
            {"q": "اذكر مهنة قديمة للنساء والرجال.", "a": "النساء: صناعة التلي والخوص • الرجال: الغوص على اللؤلؤ والصيد", "so": "Haweenka: samaynta Tilli & Khoos • Ragga: luul-raadis iyo kalluumaysi.", "speak": "النساء يصنعن التلي والخوص، والرجال الغوص على اللؤلؤ."},
            {"q": "ما الأدوات التي يستخدمها صياد السمك قديماً؟", "a": "الشبكة والقارب", "so": "Shabagga kalluunka iyo doonta (الشبكة والقارب).", "speak": "الشبكة والقارب."},
            {"q": "اذكر أمثلة للمياه الجوفية والسطحية في الإمارات.", "a": "الجوفية: الآبار والأفلاج • السطحية: البحار والأودية والعيون", "so": "Biyaha hoose: ceelasha & aflaj • Biyaha dusha: badda, togagga (وديان), iyo ilaha biyaha.", "speak": "المياه الجوفية مثل الآبار، والسطحية مثل البحار والأودية."},
            {"q": "اذكر بعض إنجازات دولة الإمارات.", "a": "المدارس، المستشفيات، المباني العمرانية، ومسبار/الفضاء.", "so": "Iskuullada, isbitaallada, dhismayaasha waaweyn, iyo horumarka hawada sare.", "speak": "من إنجازات الإمارات المدارس والمستشفيات والمباني العمرانية والفضاء."}
        ],
        "worksheets": [
            {
                "title": "ورقة عمل 1: كوكبنا الأرضي والمفاهيم التراثية",
                "subtitle": "من بوكليت نصف العام",
                "items": [
                    {"type": "fill", "q": "1. التعاون بين أفراد المجتمع يُسمى ____.", "answers": ["الترابط"], "exp": "الترابط."},
                    {"type": "fill", "q": "2. السلوك والآداب الحسنة التي نلتزم بها هي ____.", "answers": ["السنع"], "exp": "السنع."},
                    {"type": "fill", "q": "3. لعبة تراثية قديمة كان يلعبها الأطفال: ____", "answers": ["الصقلة"], "exp": "الصقلة."},
                    {"type": "mcq", "q": "4. الغوص على اللؤلؤ من المهن:", "opts": ["القديمة", "الحديثة"], "ans": 0, "exp": "من المهن القديمة."},
                    {"type": "mcq", "q": "5. صناعة الخوص من المهن:", "opts": ["القديمة", "الحديثة"], "ans": 0, "exp": "صناعة الخوص من المهن القديمة."}
                ]
            },
            {
                "title": "ورقة عمل 2: التعليم والمهن في الماضي والمياه",
                "subtitle": "صل، واختر، وأجب",
                "items": [
                    {"type": "mcq", "q": "1. كان المطوّع يعلّم الأولاد القرآن في الكتّاب:", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صح."},
                    {"type": "mcq", "q": "2. صيد السمك هو المهنة الأساسية لأهل الجبال:", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "exp": "خطأ! لأهل الساحل؛ أهل الجبال اشتهروا بصناعة الفخار."},
                    {"type": "mcq", "q": "3. أهل المناطق الداخلية يشتهرون بالزراعة والرعي:", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صح."},
                    {"type": "fill", "q": "4. لو كنت تعيش قديماً بجوار البحر، ستختار ____ للصيد. (الشبكة والقارب / الفأس والمحراث)", "answers": ["الشبكة والقارب"], "exp": "الشبكة والقارب."},
                    {"type": "write", "q": "5. تخيّل أنك تعيش في المناطق الداخلية قديماً، ما المهن التي ستمارسها لتأمين غذائك؟", "model": "الزراعة والرعي.", "marks": 2}
                ]
            }
        ],
        "practice": [
            {"q": "تنتج الفصول الأربعة عن:", "opts": ["دوران الأرض حول الشمس", "دوران القمر", "الرياح"], "ans": 0, "exp": "الحركة السنوية للأرض حول الشمس."},
            {"q": "ينتج الليل والنهار عن:", "opts": ["دوران الأرض حول نفسها", "الغوص", "الأمطار"], "ans": 0, "exp": "الحركة اليومية للأرض حول نفسها."},
            {"q": "كانت النساء قديماً يصنعنَ:", "opts": ["التلي والخوص", "الطائرات", "الحواسيب"], "ans": 0, "exp": "التلي والخوص."},
            {"q": "المهنة الأساسية لأهل الجبال قديماً:", "opts": ["صناعة الفخار", "صيد اللؤلؤ", "الملاحة"], "ans": 0, "exp": "صناعة الفخار."},
            {"q": "من المياه الجوفية في الإمارات:", "opts": ["الآبار", "البحار", "الغيوم"], "ans": 0, "exp": "الآبار."},
            {"q": "من المؤسسات التعليمية الحديثة:", "opts": ["المدارس والجامعات", "الكتّاب فقط", "الآبار"], "ans": 0, "exp": "المدارس."},
            {"q": "تعلّم البنات قديماً على يد:", "opts": ["المطوّعة", "الطبيبة", "المهندسة"], "ans": 0, "exp": "المطوّعة."},
            {"q": "الأداة التي يحتاجها المزارع في المناطق الداخلية:", "opts": ["الفأس والمحراث", "الشبكة والقارب", "المجهر"], "ans": 0, "exp": "الفأس والمحراث."},
            {"q": "المهنة التي تجمع أهل الساحل:", "opts": ["الغوص والصيد", "صناعة الفخار", "الرعي"], "ans": 0, "exp": "الغوص والصيد."},
            {"q": "من إنجازات بلادي الصحية:", "opts": ["المستشفيات", "الأودية", "الفصول"], "ans": 0, "exp": "المستشفيات."}
        ],
        "writtenExam": {
            "title": "الاختبار الكتابي التفاعلي — الدراسات الاجتماعية (الفصل الأول)",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "أولاً: صح أم خطأ واختر الإجابة (6 درجات — 1.5 درجة لكل فقرة)",
                    "items": [
                        {"type": "mcq", "q": "1. الصقلة من الألعاب الحديثة.", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "marks": 1.5, "exp": "خطأ، الصقلة لعبة تراثية قديمة."},
                        {"type": "mcq", "q": "2. المطوّعة تعلّم البنات الأخلاق والقرآن في بيتها.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "marks": 1.5, "exp": "صح."},
                        {"type": "mcq", "q": "3. أهل الداخل يشتهرون بـ:", "opts": ["الزراعة والرعي", "الغوص والصيد", "صناعة السفن"], "ans": 0, "marks": 1.5, "exp": "الزراعة والرعي."},
                        {"type": "mcq", "q": "4. من المياه السطحية:", "opts": ["الآبار", "البحار والأودية", "المياه الجوفية"], "ans": 1, "marks": 1.5, "exp": "البحار والأودية."}
                    ]
                },
                {
                    "heading": "ثانياً: أكمل الفراغات (8 درجات — درجتان لكل فقرة)",
                    "items": [
                        {"type": "fill", "q": "5. ينتج الليل والنهار عن دوران الأرض حول ____.", "answers": ["نفسها"], "marks": 2, "exp": "نفسها."},
                        {"type": "fill", "q": "6. التعاون بين أفراد المجتمع يُسمى ____.", "answers": ["الترابط"], "marks": 2, "exp": "الترابط."},
                        {"type": "fill", "q": "7. المهنة المشهورة لأهل الجبال هي صناعة ____.", "answers": ["الفخار"], "marks": 2, "exp": "الفخار."},
                        {"type": "fill", "q": "8. من المياه الجوفية في الإمارات: ____.", "answers": ["الابار", "الآبار", "الافلاج", "الأفلاج"], "marks": 2, "exp": "الآبار والأفلاج."}
                    ]
                },
                {
                    "heading": "ثالثاً: أسئلة التفكير والكتابة (6 درجات — 3 درجات لكل سؤال)",
                    "items": [
                        {"type": "write", "q": "9. لو كنتَ تعيش قديماً في قرية على الساحل بجوار البحر، ما الأدوات التي تختارها لعملك ولماذا؟", "model": "أختار الشبكة والقارب لأنني سأعمل في مهنة الصيد والغوص التي تحتاج إلى الشبكة والقارب.", "marks": 3},
                        {"type": "write", "q": "10. اذكر مثالين لإنجازات دولة الإمارات (تعليمية أو صحية أو عمرانية).", "model": "بناء المدارس والجامعات (تعليمية)، والمستشفيات الحديثة (صحية)، والأبراج والطرق (عمرانية).", "marks": 3}
                    ]
                }
            ]
        }
    },
    {
        "id": "islamic",
        "term": "term1",
        "title": "التربية الإسلامية (أ)",
        "subtitle": "آية الكرسي • الرسل • الطهارة • علي بن أبي طالب • أنا أصلي",
        "part": "ar",
        "examDate": "الجمعة 16/10/26",
        "examOrder": 7,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#15803D",
        "softBg": "#F0FDF4",
        "border": "#BBF7D0",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="14" fill="#15803D"/><path d="M21 10a8 8 0 1 0 5 14 7 7 0 1 1-5-14z" fill="#fff"/></svg>',
        "notesHtml": """
        <div class="quran-card">
          <div style="font-weight:700; margin-bottom:4px;">آية الكرسي (أعظم آية في القرآن الكريم) <button class="mini-speak" onclick="playClip('t1_isl_kursi')">🔊 استمع للآية</button></div>
          <div style="font-size:1.12em;">﴿اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ ۚ لَا تَأْخُذُهُ سِنَةٌ وَلَا نَوْمٌ ۚ لَّهُ مَا فِي السَّمَاوَاتِ وَمَا فِي الْأَرْضِ ۗ مَن ذَا الَّذِي يَشْفَعُ عِندَهُ إِلَّا بِإِذْنِهِ ۚ يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ ۖ وَلَا يُحِيطُونَ بِشَيْءٍ مِّنْ عِلْمِهِ إِلَّا بِمَا شَاءَ ۚ وَسِعَ كُرْسِيُّهُ السَّمَاوَاتِ وَالْأَرْضَ ۖ وَلَا يَئُودُهُ حِفْظُهُمَا ۚ وَهُوَ الْعَلِيُّ الْعَظِيمُ﴾</div>
        </div>
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. معاني آية الكرسي</h3>
            <ul>
              <li><strong>الْحَيُّ:</strong> الذي لا يموت <span class="so-hint">🇸🇴 Kan nool ee aan dhiman</span> &bull; <strong>الْقَيُّومُ:</strong> المدبّر لكل شيء &bull; <strong>سِنَةٌ:</strong> النعاس <span class="so-hint">🇸🇴 Lulmo</span>.</li>
              <li><strong>يَشْفَعُ:</strong> يطلب العفو والمغفرة من الله لغيره &bull; <strong>لَا يَئُودُهُ:</strong> لا يتعبه ولا يعجزه.</li>
              <li><strong>فضلها:</strong> قراءتها قبل النوم تحفظنا من الأحلام المزعجة، وبعد كل صلاة سبب لدخول الجنة.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. الإيمان بالرسل عليهم السلام</h3>
            <ul>
              <li><strong>أركان الإيمان:</strong> 6 أركان (الرابع: الإيمان بالرسل). <span class="so-hint">🇸🇴 Lixda tiir ee iimaanka</span></li>
              <li><strong>عدد الرسل في القرآن:</strong> 25 رسولاً &bull; <strong>أولو العزم:</strong> 5 رسل.</li>
              <li><strong>نوح (عليه السلام):</strong> دعا قومه 950 سنة، صنع سفينة، وأغرق الله الكافرين بالطوفان. <span class="so-hint">🇸🇴 Nebi Nuux (CS)</span></li>
              <li><strong>إبراهيم (عليه السلام):</strong> نجاه الله من الحرق بالنار. &bull; <strong>خاتم الأنبياء:</strong> محمد ﷺ.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. الطهارة وأنا أصلي + علي بن أبي طالب</h3>
            <ul>
              <li><strong>الخلاء:</strong> ندخل بالقدم اليسرى ونقول <em>«اللهم إني أعوذ بك من الخبث والخبائث»</em>؛ ونخرج باليمنى ونقول <em>«غفرانك»</em>. &bull; من مبطلات الوضوء: النوم العميق. <span class="so-hint">🇸🇴 Anshaxa musqusha &amp; waxyaabaha waysada jebiya</span></li>
              <li><strong>أنا أصلي:</strong> تبدأ بتكبيرة الإحرام وتنتهي بالسلام. الركوع: <em>سبحان ربي العظيم (3)</em> &bull; السجود: <em>سبحان ربي الأعلى (3)</em>. الفجر ركعتان. <span class="so-hint">🇸🇴 Salaadda</span></li>
              <li><strong>علي بن أبي طالب (رضي الله عنه):</strong> ابن عم النبي ﷺ وزوج فاطمة ووالد الحسن والحسين؛ أول من أسلم من الفتيان؛ نام في فراش النبي ﷺ ليلة الهجرة ليؤدي الأمانات. <span class="so-hint">🇸🇴 Cali bin Abii Daalib (RC)</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "ما هي أعظم آية في القرآن الكريم؟", "a": "آية الكرسي", "so": "Aayadda ugu weyn Qur'aanka waa Aayatul Kursi.", "speak": "أعظم آية في القرآن هي آية الكرسي."},
            {"q": "ما معنى (الحي)، (القيوم)، و(سنة) في آية الكرسي؟", "a": "الحي: الذي لا يموت • القيوم: المدبّر لكل شيء • سنة: النعاس", "so": "الحي = Kan aan dhiman • القيوم = Maamulaha wax kasta • سنة = Lulmo.", "speak": "الحي الذي لا يموت، والقيوم المدبر لكل شيء، وسنة تعني النعاس."},
            {"q": "ما فائدة قراءة آية الكرسي قبل النوم وبعد كل صلاة؟", "a": "قبل النوم تحفظنا، وبعد كل صلاة سبب في دخول الجنة.", "so": "Hurdada ka hor way ku ilaalisaa; salaad kasta kadibna waa sababta Jannada lagu galo.", "speak": "تحفظنا قبل النوم، وبعد كل صلاة سبب في دخول الجنة."},
            {"q": "كم عدد أركان الإيمان؟ وكم عدد الرسل المذكورين في القرآن؟", "a": "أركان الإيمان: 6 • الرسل في القرآن: 25 • أولو العزم: 5", "so": "Tiirarka iimaanku waa 6; rususha Qur'aanka ku xusan waa 25; Ulul Cazmi waa 5.", "speak": "أركان الإيمان ستة، والرسل في القرآن خمسة وعشرون."},
            {"q": "كم سنة دعا نوح عليه السلام قومه؟ وبمَ عاقبهم الله؟", "a": "دعاهم 950 سنة، وعاقبهم الله بالغرق بالطوفان.", "so": "Nebi Nuux wuxuu dadkiisa ugu yeerayay diinta 950 sano; Ilaahayna daad (duufaan biyo) ayuu ku halaagay.", "speak": "دعا نوح قومه تسعمئة وخمسين سنة، وعاقبهم الله بالطوفان."},
            {"q": "ماذا نقول عند دخول الخلاء وعند الخروج منه؟", "a": "عند الدخول (باليسرى): اللهم إني أعوذ بك من الخبث والخبائث • عند الخروج (باليمنى): غفرانك", "so": "Gelidda (lugta bidix): Allaahumma innii acuudu bika minal khubthi wal khabaa'ith. Bixidda (midig): Gufraanak.", "speak": "عند الدخول نقول: اللهم إني أعوذ بك من الخبث والخبائث، وعند الخروج: غفرانك."},
            {"q": "بمَ تبدأ الصلاة وبمَ تنتهي؟", "a": "تبدأ بتكبيرة الإحرام وتنتهي بالسلام.", "so": "Salaaddu waxay ku bilaabataa Takbiiratul Ixraam (Allaahu Akbar), waxayna ku dhammaataa Salaam.", "speak": "تبدأ الصلاة بتكبيرة الإحرام وتنتهي بالسلام."},
            {"q": "ماذا نقول في الركوع وفي السجود؟", "a": "في الركوع: سبحان ربي العظيم (3 مرات) • في السجود: سبحان ربي الأعلى (3 مرات)", "so": "Rukuucda: Subxaana rabbiyal cadiim (3) • Sujuudda: Subxaana rabbiyal aclaa (3).", "speak": "في الركوع سبحان ربي العظيم، وفي السجود سبحان ربي الأعلى."},
            {"q": "ما صلة قرابة علي بن أبي طالب رضي الله عنه بالنبي ﷺ؟", "a": "ابن عم النبي ﷺ وزوج ابنته السيدة فاطمة رضي الله عنها.", "so": "Waa ina adeerkii Nebiga ﷺ, wuxuuna qabay gabadhiisa Faadumo (RC).", "speak": "هو ابن عم النبي وزوج ابنته السيدة فاطمة."},
            {"q": "لماذا طلب النبي ﷺ من علي بن أبي طالب البقاء في مكة ليلة الهجرة؟", "a": "ليؤدي الأمانات لأصحابها.", "so": "Si uu dadkii lahaa ugu celiyo amaanadii (waxyaabihii loo dhiibtay).", "speak": "ليؤدي الأمانات إلى أصحابها."}
        ],
        "worksheets": [
            {
                "title": "ورقة عمل 1: آية الكرسي والإيمان بالرسل",
                "subtitle": "من مراجعة الفصل الدراسي الأول",
                "items": [
                    {"type": "fill", "q": "1. ما هي أعظم آية في القرآن الكريم؟ ____", "answers": ["اية الكرسي", "آية الكرسي"], "exp": "آية الكرسي."},
                    {"type": "fill", "q": "2. معنى «لا يئوده حفظهما»: لا ____ ولا يعجزه.", "answers": ["يتعبه", "يثقله"], "exp": "لا يتعبه ولا يعجزه."},
                    {"type": "fill", "q": "3. عدد الرسل المذكورين في القرآن الكريم: ____ رسولاً.", "answers": ["25", "خمسة وعشرون"], "exp": "25 رسولاً."},
                    {"type": "fill", "q": "4. عدد أولي العزم من الرسل: ____ رسل.", "answers": ["5", "خمسة"], "exp": "5 رسل."},
                    {"type": "mcq", "q": "5. استمر نوح عليه السلام يدعو قومه:", "opts": ["500 سنة", "950 سنة", "1100 سنة"], "ans": 1, "exp": "950 سنة."},
                    {"type": "mcq", "q": "6. نجّى الله سيدنا إبراهيم عليه السلام من:", "opts": ["الحرق", "الغرق", "الرياح"], "ans": 0, "exp": "الحرق بالنار."}
                ]
            },
            {
                "title": "ورقة عمل 2: الطهارة وأنا أصلي وعلي بن أبي طالب",
                "subtitle": "أحكام العبادات والشخصيات",
                "items": [
                    {"type": "mcq", "q": "1. عند دخول الخلاء ندخل بالقدم:", "opts": ["اليمنى", "اليسرى"], "ans": 1, "exp": "ندخل باليسرى ونخرج باليمنى."},
                    {"type": "mcq", "q": "2. من مبطلات الوضوء:", "opts": ["السهر", "البكاء", "النوم العميق"], "ans": 2, "exp": "النوم العميق."},
                    {"type": "fill", "q": "3. نقول بعد الخروج من الخلاء: ____.", "answers": ["غفرانك"], "exp": "غفرانك."},
                    {"type": "fill", "q": "4. تبدأ الصلاة بـ تكبيرة الإحرام وتنتهي بـ ____.", "answers": ["السلام", "التسليم"], "exp": "السلام."},
                    {"type": "fill", "q": "5. عندما أركع أقول: سبحان ربي ____ ثلاث مرات.", "answers": ["العظيم"], "exp": "العظيم."},
                    {"type": "fill", "q": "6. من أبناء علي بن أبي طالب رضي الله عنه: الحسن و____.", "answers": ["الحسين"], "exp": "الحسين."}
                ]
            }
        ],
        "practice": [
            {"q": "من أسماء الله الحسنى الواردة في آية الكرسي:", "opts": ["العلي العظيم", "الودود", "المجيد"], "ans": 0, "exp": "الحي القيوم العلي العظيم."},
            {"q": "كم عدد أركان الإيمان؟", "opts": ["5", "6", "7"], "ans": 1, "exp": "6 أركان."},
            {"q": "الركن الرابع من أركان الإيمان هو:", "opts": ["الإيمان بالملائكة", "الإيمان بالرسل", "الإيمان بالكتب"], "ans": 1, "exp": "الإيمان بالرسل عليهم السلام."},
            {"q": "أمر الله تعالى نوحاً عليه السلام أن يصنع:", "opts": ["سفينة", "طائرة", "سيارة"], "ans": 0, "exp": "سفينة."},
            {"q": "الإستنجاء هو:", "opts": ["تنظيف مكان خروج البول والغائط", "الوضوء فقط", "الأكل"], "ans": 0, "exp": "تنظيف مكان خروج البول والغائط."},
            {"q": "في كل ركعة من الصلاة يجب قراءة سورة:", "opts": ["الفاتحة", "الناس", "الفلق"], "ans": 0, "exp": "سورة الفاتحة."},
            {"q": "عدد ركعات صلاة الفجر:", "opts": ["ركعتان", "ثلاث ركعات", "أربع ركعات"], "ans": 0, "exp": "ركعتان."},
            {"q": "أول مَن أسلم من الفتيان هو:", "opts": ["أبو بكر الصديق", "علي بن أبي طالب", "عمر بن الخطاب"], "ans": 1, "exp": "علي بن أبي طالب رضي الله عنه."},
            {"q": "زوجة علي بن أبي طالب رضي الله عنه هي السيدة:", "opts": ["فاطمة", "زينب", "رقية"], "ans": 0, "exp": "فاطمة رضي الله عنها."},
            {"q": "خاتم الأنبياء والمرسلين هو سيدنا:", "opts": ["موسى", "عيسى", "محمد ﷺ"], "ans": 2, "exp": "محمد ﷺ."}
        ],
        "writtenExam": {
            "title": "الاختبار الكتابي التفاعلي — التربية الإسلامية (الفصل الأول)",
            "totalMarks": 20,
            "sections": [
                {
                    "heading": "أولاً: صح أم خطأ (6 درجات — 1.5 درجة لكل فقرة)",
                    "items": [
                        {"type": "mcq", "q": "1. آية الكرسي سبب لدخول الجنة عند قراءتها بعد كل صلاة.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "marks": 1.5, "exp": "صح."},
                        {"type": "mcq", "q": "2. الأكل من مبطلات الوضوء.", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "marks": 1.5, "exp": "خطأ."},
                        {"type": "mcq", "q": "3. صلاة الفجر ثلاث ركعات.", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "marks": 1.5, "exp": "خطأ، الفجر ركعتان."},
                        {"type": "mcq", "q": "4. علي بن أبي طالب رضي الله عنه من العشرة المبشرين بالجنة.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "marks": 1.5, "exp": "صح."}
                    ]
                },
                {
                    "heading": "ثانياً: أكمل الإجابة (8 درجات — درجتان لكل فقرة)",
                    "items": [
                        {"type": "fill", "q": "5. معنى كلمة «سِنَةٌ» في آية الكرسي: ____.", "answers": ["النعاس", "نعاس"], "marks": 2, "exp": "النعاس."},
                        {"type": "fill", "q": "6. عند الخروج من الخلاء أخرج بالقدم ____.", "answers": ["اليمنى"], "marks": 2, "exp": "اليمنى."},
                        {"type": "fill", "q": "7. عندما أسجد أقول: سبحان ربي ____ ثلاث مرات.", "answers": ["الاعلى", "الأعلى"], "marks": 2, "exp": "الأعلى."},
                        {"type": "fill", "q": "8. عاقب الله قوم نوح بالغرق بـ ____.", "answers": ["الطوفان", "طوفان"], "marks": 2, "exp": "الطوفان."}
                    ]
                },
                {
                    "heading": "ثالثاً: أسئلة كتابية (6 درجات — 3 درجات لكل سؤال)",
                    "items": [
                        {"type": "write", "q": "9. اذكر ثلاثاً من أسماء الله الحسنى الواردة في آية الكرسي.", "model": "الله، الحي، القيوم، العلي، العظيم.", "marks": 3},
                        {"type": "write", "q": "10. اذكر اثنتين من صفات علي بن أبي طالب رضي الله عنه.", "model": "الشجاعة، الأمانة، الرحمة، العطف، وحب العلم.", "marks": 3}
                    ]
                }
            ]
        }
    }
]
