#!/usr/bin/env python3
"""
Builds a single self-contained, offline-ready Interactive Study Web App
for Grade 2 Term-2 (January 2027 Monthly Test — Arabs Track A & French),
with Neural Human TTS MP3 audio + clear Somali explanations (Af-Soomaali).
"""

import json
from pathlib import Path

OUT_DIR = Path("/Users/mac/Xasharadii Ciyaalka /Interactive Study App")
INDEX_HTML = OUT_DIR / "index.html"
AUDIO_MANIFEST = Path("/Users/mac/.gemini/antigravity/brain/d95fc7b7-30c8-49c9-8e59-8cb2ca5a3a65/scratch/audio_manifest.json")

# Extra audio clips embedded directly inside Quick Notes (French, English, Science, Arabic, Islamic)
NOTE_AUDIO_CLIPS = [
    # French conjugations & expressions & feelings & house
    {"key": "note_fr_avoir_all", "voice": "fr-FR-DeniseNeural", "text": "J'ai. Tu as. Il a. Elle a. Nous avons. Vous avez. Ils ont. Elles ont."},
    {"key": "note_fr_jai", "voice": "fr-FR-DeniseNeural", "text": "J'ai un livre."},
    {"key": "note_fr_tuas", "voice": "fr-FR-DeniseNeural", "text": "Tu as un stylo."},
    {"key": "note_fr_ila", "voice": "fr-FR-DeniseNeural", "text": "Elle a une gomme."},
    {"key": "note_fr_nous", "voice": "fr-FR-DeniseNeural", "text": "Nous avons des cahiers."},
    {"key": "note_fr_vous", "voice": "fr-FR-DeniseNeural", "text": "Vous avez un robot."},
    {"key": "note_fr_ils", "voice": "fr-FR-DeniseNeural", "text": "Ils ont des trousses."},
    {"key": "note_fr_faim", "voice": "fr-FR-DeniseNeural", "text": "J'ai faim."},
    {"key": "note_fr_soif", "voice": "fr-FR-DeniseNeural", "text": "J'ai soif."},
    {"key": "note_fr_chaud", "voice": "fr-FR-DeniseNeural", "text": "J'ai chaud."},
    {"key": "note_fr_froid", "voice": "fr-FR-DeniseNeural", "text": "J'ai froid."},
    {"key": "note_fr_sommeil", "voice": "fr-FR-DeniseNeural", "text": "J'ai sommeil."},
    {"key": "note_fr_mal", "voice": "fr-FR-DeniseNeural", "text": "J'ai mal."},
    {"key": "note_fr_content", "voice": "fr-FR-DeniseNeural", "text": "Je suis content. Je suis contente."},
    {"key": "note_fr_triste", "voice": "fr-FR-DeniseNeural", "text": "Je suis triste."},
    {"key": "note_fr_fatigue", "voice": "fr-FR-DeniseNeural", "text": "Je suis fatigué. Je suis fatiguée."},
    {"key": "note_fr_malade", "voice": "fr-FR-DeniseNeural", "text": "Je suis malade."},
    {"key": "note_fr_calme", "voice": "fr-FR-DeniseNeural", "text": "Je suis calme."},
    {"key": "note_fr_jaloux", "voice": "fr-FR-DeniseNeural", "text": "Je suis jaloux. Je suis jalouse."},
    {"key": "note_fr_couleurs", "voice": "fr-FR-DeniseNeural", "text": "Vert, verte. Bleu, bleue. Noir, noire. Violet, violette. Blanc, blanche. Rouge, rose, orange, marron."},
    {"key": "note_fr_maison1", "voice": "fr-FR-DeniseNeural", "text": "Une porte. Une fenêtre. Une chaise."},
    {"key": "note_fr_maison2", "voice": "fr-FR-DeniseNeural", "text": "Un lit. Un canapé. Un miroir."},
    # English & Science key terms
    {"key": "note_en_bumoni_glossary", "voice": "en-US-JennyNeural", "text": "Backyard. Bursting. Chops. Blossoms. Toss. Pit."},
    {"key": "note_en_sun_glossary", "voice": "en-US-JennyNeural", "text": "Bright. Chills. Float."},
    {"key": "note_en_owl_glossary", "voice": "en-US-JennyNeural", "text": "Farther. Supper. Cheer me up. Shining."},
    {"key": "note_sci_air", "voice": "en-US-JennyNeural", "text": "Wind. Breeze. Weight. Water vapour. Polluted air. Gills."},
    {"key": "note_sci_rocks", "voice": "en-US-JennyNeural", "text": "Marble. Red sandstone. Granite. Coal. Slate. Chalk. Diamond. Talc. Graphite. Silica."},
    # Arabic & Islamic key audio
    {"key": "note_ar_ta_examples", "voice": "ar-AE-FatimaNeural", "text": "تاء مفتوحة: بنت، جلست، البيت، الإمارات. تاء مربوطة: مدرسة، حقيبة، دولة. هاء: له، كتابه، مياه."},
    {"key": "note_ar_istifham", "voice": "ar-AE-FatimaNeural", "text": "متى، أين، من، لماذا، ما، ماذا، كيف، هل."},
    {"key": "note_isl_qadr", "voice": "ar-AE-FatimaNeural", "text": "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ. إِنَّا أَنزَلْنَاهُ فِي لَيْلَةِ الْقَدْرِ. وَمَا أَدْرَاكَ مَا لَيْلَةُ الْقَدْرِ. لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ. تَنَزَّلُ الْمَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِم مِّن كُلِّ أَمْرٍ. سَلَامٌ هِيَ حَتَّىٰ مَطْلَعِ الْفَجْرِ."},
    {"key": "note_isl_hadith", "voice": "ar-AE-FatimaNeural", "text": "قال رسول الله صلى الله عليه وسلم: من قرأ حرفا من كتاب الله فله به حسنة، والحسنة بعشر أمثالها."},
]

SUBJECTS = [
    {
        "id": "math",
        "title": "Mathematics",
        "subtitle": "Ch. 5: Multiplication",
        "part": "en",
        "examDate": "Mon 18/01/27",
        "examOrder": 3,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#2563EB",
        "softBg": "#EFF6FF",
        "border": "#BFDBFE",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="4" width="12" height="12" rx="3" fill="#2563EB"/><rect x="20" y="4" width="12" height="12" rx="3" fill="#60A5FA"/><rect x="4" y="20" width="12" height="12" rx="3" fill="#60A5FA"/><rect x="20" y="20" width="12" height="12" rx="3" fill="#1D4ED8"/><path d="M8 10h4M10 8v4M24 10h4M8 24l4 4M12 24l-4 4M24 25h4M24 27h4" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Key Math Vocabulary</h3>
            <ul>
              <li><strong>Multiplication (&times;):</strong> Repeated addition of equal groups (<code>3 &times; 4 = 4 + 4 + 4 = 12</code>). <span class="so-hint">🇸🇴 Isku-dhufasho (isugayn soo noqnoqota)</span></li>
              <li><strong>Factors:</strong> The numbers we multiply (<code>3</code> and <code>4</code>). <span class="so-hint">🇸🇴 Labada tiro ee la isku dhufto</span></li>
              <li><strong>Product:</strong> The answer of multiplication (<code>12</code>). <span class="so-hint">🇸🇴 Natiijada / jawaabta isku-dhufashada</span></li>
              <li><strong>Dozen:</strong> 1 dozen = <code>12</code> items &bull; 2 dozen = <code>24</code> items. <span class="so-hint">🇸🇴 Darsin = 12 xabbo</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Three Properties of Multiplication</h3>
            <ol>
              <li><strong>Order Property:</strong> Changing order gives the same answer: <code>4 &times; 2 = 2 &times; 4 = 8</code>. <span class="so-hint">🇸🇴 Kala beddelidda tirada jawaabta ma beddesho</span></li>
              <li><strong>Zero Property:</strong> Any number &times; <code>0</code> = <code>0</code> (<code>9 &times; 0 = 0</code>). <span class="so-hint">🇸🇴 Tiro kasta oo eber lagu dhufto waa 0</span></li>
              <li><strong>Property of 1:</strong> Any number &times; <code>1</code> = itself (<code>7 &times; 1 = 7</code>). <span class="so-hint">🇸🇴 Tiro kasta oo 1 lagu dhufto waa isla iyadii</span></li>
            </ol>
          </div>
          <div class="note-card">
            <h3>3. 2-Digit &times; 1-Digit (Column Method)</h3>
            <p>Example: <strong>24 &times; 7</strong> <span class="so-hint">🇸🇴 Laba-god oo lagu dhufto hal-god</span></p>
            <ol>
              <li>Ones: <code>4 &times; 7 = 28</code> &rarr; write <code>8</code>, carry <code>2</code> to Tens. <span class="so-hint">🇸🇴 Kowda ku bilow, 2 u gudbi tobanka</span></li>
              <li>Tens: <code>2 &times; 7 = 14</code>, add carried <code>2</code> &rarr; <code>16</code>.</li>
              <li>Answer = <strong>168</strong>!</li>
            </ol>
          </div>
          <div class="note-card">
            <h3>4. Mind Grind: Place Value Product</h3>
            <p>Product of the place values of <strong>1</strong>s in <strong>2141</strong>: <span class="so-hint">🇸🇴 Qiimaha meesha ay tiradu ku jirto</span></p>
            <ul>
              <li>First <code>1</code> is in Hundreds = <code>100</code>.</li>
              <li>Second <code>1</code> is in Ones = <code>1</code>.</li>
              <li>Product = <code>100 &times; 1 = 100</code>!</li>
            </ul>
          </div>
        </div>
        <div class="widget-box" id="math-times-widget">
          <h3>Interactive Times Table Explorer (Tap any cell!) <span class="so-hint">🇸🇴 Taabo si aad u aragto isugaynta</span></h3>
          <div id="times-grid" class="times-grid"></div>
          <div id="times-preview" class="times-preview">Tap any multiplication fact above to see its repeated addition!</div>
        </div>
        """,
        "flashcards": [
            {"q": "What is Multiplication?", "a": "Repeated addition of equal groups (e.g., 3 × 4 = 4 + 4 + 4 = 12).", "so": "Isku-dhufashadu waa isugayn soo noqnoqota oo kooxo siman ah.", "speak": "Multiplication is repeated addition of equal groups."},
            {"q": "In 6 × 5 = 30, what are 6 and 5 called?", "a": "Factors", "so": "Labada tiro ee la isku dhufto (6 iyo 5) waxaa la yiraahdaa Factors.", "speak": "6 and 5 are called factors."},
            {"q": "In 6 × 5 = 30, what is 30 called?", "a": "The Product", "so": "Jawaabta ka soo baxda isku-dhufashada (30) waxaa la yiraahdaa Product.", "speak": "30 is called the product."},
            {"q": "What is the Zero Property of Multiplication?", "a": "Any number multiplied by 0 is always 0 (e.g., 9 × 0 = 0).", "so": "Xeerka Eberka: Tiro kasta oo 0 lagu dhufto waxay noqotaa 0.", "speak": "Any number multiplied by zero is always zero."},
            {"q": "What is the Property of 1?", "a": "Any number multiplied by 1 equals the number itself (e.g., 15 × 1 = 15).", "so": "Xeerka 1: Tiro kasta oo 1 lagu dhufto waa isla iyadii.", "speak": "Any number multiplied by one equals the number itself."},
            {"q": "What is the Order Property?", "a": "Changing the order of factors gives the same product: 3 × 6 = 6 × 3 = 18.", "so": "Xeerka Kala-horraynta: Haddii la kala beddelo booska labada tiro, jawaabtu isma beddesho.", "speak": "Order property: 3 times 6 equals 6 times 3."},
            {"q": "How many eggs are in 2 dozen?", "a": "24 eggs (1 dozen = 12, so 12 × 2 = 24).", "so": "Hal darsin waa 12 xabbo; laba darsin oo ukun ah waa 24.", "speak": "Two dozen eggs equals 24 eggs."},
            {"q": "What is 24 × 7?", "a": "168 (4 × 7 = 28, carry 2; 2 × 7 + 2 = 16).", "so": "4×7=28 (8 qor, 2 qaad); 2×7=14 + 2 = 16 → 168.", "speak": "24 times 7 equals 168."},
            {"q": "What is 8 × 8?", "a": "64", "so": "Siddeed jeer siddeed waa 64.", "speak": "8 times 8 equals 64."},
            {"q": "What is the product of the place values of 1s in 2141?", "a": "100 × 1 = 100", "so": "Qiimaha meelaha ay ku jiraan labada 1 ee tirada 2141 waa 100 iyo 1 → 100 × 1 = 100.", "speak": "100 times 1 equals 100."}
        ],
        "practice": [
            {"q": "Write 3 + 3 + 3 + 3 as a multiplication sentence:", "opts": ["4 × 3 = 12", "3 × 3 = 9", "4 + 3 = 7"], "ans": 0, "exp": "There are 4 groups of 3, so 4 × 3 = 12."},
            {"q": "Any number multiplied by 0 is always:", "opts": ["1", "0", "The number itself"], "ans": 1, "exp": "Zero property: anything × 0 = 0."},
            {"q": "True or False: 4 × 0 = 4", "opts": ["True", "False"], "ans": 1, "exp": "False! 4 × 0 = 0."},
            {"q": "7 × 4 = ____", "opts": ["24", "28", "32"], "ans": 1, "exp": "7 groups of 4 equal 28."},
            {"q": "8 × ____ = 64", "opts": ["6", "7", "8"], "ans": 2, "exp": "8 × 8 = 64."},
            {"q": "9 × 3 = ____", "opts": ["27", "24", "30"], "ans": 0, "exp": "9 × 3 = 27."},
            {"q": "In 5 × 9 = 45, what is 45 called?", "opts": ["Factor", "Product", "Sum"], "ans": 1, "exp": "The result of multiplication is called the product."},
            {"q": "How many eggs are in 2 dozen? (1 dozen = 12)", "opts": ["12", "20", "24"], "ans": 2, "exp": "12 × 2 = 24 eggs."},
            {"q": "Student A wrote 24 × 3 = 62. Student B wrote 24 × 3 = 72. Who is correct?", "opts": ["Student A", "Student B"], "ans": 1, "exp": "Student B is right! 4×3=12 (carry 1 ten), 2×3=6 + 1 = 7 tens → 72."},
            {"q": "Multiply: 32 × 3 =", "opts": ["96", "69", "93"], "ans": 0, "exp": "Ones: 2×3=6. Tens: 3×3=9 → 96."}
        ],
        "mock": [
            {"q": "5 + 5 + 5 + 5 = ____ × 5 = 20", "opts": ["3", "4", "5"], "ans": 1, "exp": "Four 5s added together = 4 × 5 = 20."},
            {"q": "15 × 1 = ____", "opts": ["1", "0", "15"], "ans": 2, "exp": "Any number × 1 = the number itself."},
            {"q": "True or False: 3 × 6 = 6 × 3", "opts": ["True", "False"], "ans": 0, "exp": "True! Order property says both equal 18."},
            {"q": "Multiply: 46 × 2 =", "opts": ["82", "92", "88"], "ans": 1, "exp": "6×2=12 (carry 1), 4×2+1=9 → 92."},
            {"q": "Multiply: 18 × 4 =", "opts": ["72", "42", "64"], "ans": 0, "exp": "8×4=32 (carry 3), 1×4+3=7 → 72."},
            {"q": "A school has 4 rows with 18 chairs in each row. How many chairs altogether?", "opts": ["62 chairs", "72 chairs", "22 chairs"], "ans": 1, "exp": "18 × 4 = 72 chairs."},
            {"q": "Mary is 12 years old. Her grandmother is 6 times her age. How old is her grandmother?", "opts": ["62 years", "72 years", "84 years"], "ans": 1, "exp": "12 × 6 = 72 years old."},
            {"q": "Which two numbers have a product of 48?", "opts": ["6 × 8", "7 × 7", "5 × 9"], "ans": 0, "exp": "6 × 8 = 48."},
            {"q": "A packet has 14 pencils. How many pencils are in 5 packets?", "opts": ["60", "70", "54"], "ans": 1, "exp": "14 × 5 = 70 pencils."},
            {"q": "Find the product of the place values of the two 3s in 303:", "opts": ["9", "90", "900"], "ans": 2, "exp": "Place values are 300 and 3 → 300 × 3 = 900."}
        ]
    },
    {
        "id": "french",
        "title": "French (2nd Lang)",
        "subtitle": "Avoir, Sentiments, Couleurs, Maison",
        "part": "en",
        "examDate": "Tue 19/01/27",
        "examOrder": 4,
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
            <h3>1. Le verbe AVOIR (to have) <button class="mini-speak" onclick="playClip('note_fr_avoir_all')">🔊 Listen All</button></h3>
            <table class="mini-table">
              <tr><th>Pronom</th><th>Verbe</th><th>English / Somali</th><th>Audio</th></tr>
              <tr><td>J'</td><td><strong>ai</strong></td><td>I have <span class="so-hint">🇸🇴 Anigu waxaan leeyahay</span></td><td><button class="mini-speak" onclick="playClip('note_fr_jai')">🔊</button></td></tr>
              <tr><td>Tu</td><td><strong>as</strong></td><td>You have <span class="so-hint">🇸🇴 Adigu waxaad leedahay</span></td><td><button class="mini-speak" onclick="playClip('note_fr_tuas')">🔊</button></td></tr>
              <tr><td>Il / Elle</td><td><strong>a</strong></td><td>He / She has <span class="so-hint">🇸🇴 Isagu/Iyadu waxay leedahay</span></td><td><button class="mini-speak" onclick="playClip('note_fr_ila')">🔊</button></td></tr>
              <tr><td>Nous</td><td><strong>avons</strong></td><td>We have <span class="so-hint">🇸🇴 Annagu waxaan leennahay</span></td><td><button class="mini-speak" onclick="playClip('note_fr_nous')">🔊</button></td></tr>
              <tr><td>Vous</td><td><strong>avez</strong></td><td>You (pl.) <span class="so-hint">🇸🇴 Idinku waxaad leedihiin</span></td><td><button class="mini-speak" onclick="playClip('note_fr_vous')">🔊</button></td></tr>
              <tr><td>Ils / Elles</td><td><strong>ont</strong></td><td>They have <span class="so-hint">🇸🇴 Iyagu waxay leeyihiin</span></td><td><button class="mini-speak" onclick="playClip('note_fr_ils')">🔊</button></td></tr>
            </table>
          </div>
          <div class="note-card">
            <h3>2. Expressions avec AVOIR</h3>
            <ul>
              <li><strong>J'ai faim</strong> — I am hungry <span class="so-hint">🇸🇴 Waan gaajoonayaa</span> <button class="mini-speak" onclick="playClip('note_fr_faim')">🔊</button></li>
              <li><strong>J'ai soif</strong> — I am thirsty <span class="so-hint">🇸🇴 Waan oomanahay</span> <button class="mini-speak" onclick="playClip('note_fr_soif')">🔊</button></li>
              <li><strong>J'ai chaud</strong> — I am hot <span class="so-hint">🇸🇴 Waa ii kulushahay</span> <button class="mini-speak" onclick="playClip('note_fr_chaud')">🔊</button></li>
              <li><strong>J'ai froid</strong> — I am cold <span class="so-hint">🇸🇴 Waa ii qabowdahay</span> <button class="mini-speak" onclick="playClip('note_fr_froid')">🔊</button></li>
              <li><strong>J'ai sommeil</strong> — I am sleepy <span class="so-hint">🇸🇴 Hurdo baa i haysa</span> <button class="mini-speak" onclick="playClip('note_fr_sommeil')">🔊</button></li>
              <li><strong>J'ai mal</strong> — I am hurt <span class="so-hint">🇸🇴 Meel baa i xanuunaysa</span> <button class="mini-speak" onclick="playClip('note_fr_mal')">🔊</button></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. Je suis + Les sentiments (Feelings)</h3>
            <ul>
              <li><strong>Je suis content(e)</strong> — Happy 😊 <span class="so-hint">🇸🇴 Waan faraxsanahay</span> <button class="mini-speak" onclick="playClip('note_fr_content')">🔊</button></li>
              <li><strong>Je suis triste</strong> — Sad 😢 <span class="so-hint">🇸🇴 Waan murugaysanahay</span> <button class="mini-speak" onclick="playClip('note_fr_triste')">🔊</button></li>
              <li><strong>Je suis fatigué(e)</strong> — Tired 😴 <span class="so-hint">🇸🇴 Waan daalanahay</span> <button class="mini-speak" onclick="playClip('note_fr_fatigue')">🔊</button></li>
              <li><strong>Je suis malade</strong> — Sick 🤒 <span class="so-hint">🇸🇴 Waan xanuunsanahay</span> <button class="mini-speak" onclick="playClip('note_fr_malade')">🔊</button></li>
              <li><strong>Je suis calme</strong> — Calm 😌 <span class="so-hint">🇸🇴 Waan degganahay</span> <button class="mini-speak" onclick="playClip('note_fr_calme')">🔊</button></li>
              <li><strong>Je suis jaloux(se)</strong> — Jealous <span class="so-hint">🇸🇴 Waan masayrsanahay</span> <button class="mini-speak" onclick="playClip('note_fr_jaloux')">🔊</button></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>4. Les couleurs &amp; La maison</h3>
            <p><strong>Colors (Féminin):</strong> <button class="mini-speak" onclick="playClip('note_fr_couleurs')">🔊 Listen</button><br>
            <em>vert &rarr; verte</em> <span class="so-hint">🇸🇴 cagaar</span>, <em>bleu &rarr; bleue</em> <span class="so-hint">🇸🇴 buluug</span>, <em>noir &rarr; noire</em> <span class="so-hint">🇸🇴 madow</span>, <em>violet &rarr; violette</em> <span class="so-hint">🇸🇴 guduud-buluug</span>, <em>blanc &rarr; blanche</em> <span class="so-hint">🇸🇴 caddaan</span>. (<em>rouge</em> casaan, <em>rose</em> basali, <em>orange</em> liimi, <em>marron</em> bunni ma isbeddelaan!)</p>
            <p><strong>La maison (Guriga):</strong></p>
            <ul>
              <li><strong>une</strong> porte (albaab), <strong>une</strong> fenêtre (daaqad), <strong>une</strong> chaise (kursi) <button class="mini-speak" onclick="playClip('note_fr_maison1')">🔊</button></li>
              <li><strong>un</strong> lit (sariir), <strong>un</strong> canapé (fadhi/soofa), <strong>un</strong> miroir (muraayad) <button class="mini-speak" onclick="playClip('note_fr_maison2')">🔊</button></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "J'___ (avoir - I have)", "a": "J'ai", "so": "J'ai = Anigu waxaan leeyahay / haystaa.", "speak": "J'ai."},
            {"q": "Nous ___ (avoir - We have)", "a": "Nous avons", "so": "Nous avons = Annagu waxaan leennahay.", "speak": "Nous avons."},
            {"q": "Ils / Elles ___ (avoir - They have)", "a": "Ils ont / Elles ont", "so": "Ils ont (wiilal) / Elles ont (gabdho) = Iyagu waxay leeyihiin.", "speak": "Ils ont. Elles ont."},
            {"q": "J'ai faim — What does it mean?", "a": "I am hungry (Je veux manger)", "so": "J'ai faim = Waan gaajoonayaa (waxaan rabaa inaan wax cuno).", "speak": "J'ai faim."},
            {"q": "J'ai soif — What does it mean?", "a": "I am thirsty (Je veux boire de l'eau)", "so": "J'ai soif = Waan oomanahay (biyo ayaan rabaa inaan cabbo).", "speak": "J'ai soif."},
            {"q": "Je suis content(e) — What does it mean?", "a": "I am happy", "so": "Je suis content(e) = Waan faraxsanahay.", "speak": "Je suis content."},
            {"q": "Je suis fatigué(e) — What does it mean?", "a": "I am tired", "so": "Je suis fatigué(e) = Waan daalanahay.", "speak": "Je suis fatigué."},
            {"q": "What is the feminine form of 'blanc' (une gomme ___)?", "a": "blanche (une gomme blanche)", "so": "Marka shaygu yahay dheddig (une gomme), blanc waxay noqotaa blanche (caddaan).", "speak": "Une gomme blanche."},
            {"q": "What is the feminine form of 'vert' (une trousse ___)?", "a": "verte (une trousse verte)", "so": "Marka shaygu yahay dheddig (une trousse), vert waxay noqotaa verte (cagaar).", "speak": "Une trousse verte."},
            {"q": "How do you say 'a door' and 'a window' in French?", "a": "une porte • une fenêtre", "so": "une porte = albaab • une fenêtre = daaqad.", "speak": "Une porte. Une fenêtre."},
            {"q": "How do you say 'a bed' and 'a sofa' in French?", "a": "un lit • un canapé", "so": "un lit = sariir • un canapé = kursi fadhi / soofa.", "speak": "Un lit. Un canapé."}
        ],
        "practice": [
            {"q": "J'______ une gomme.", "opts": ["ai", "as", "a"], "ans": 0, "exp": "With Je / J', avoir is 'ai' → J'ai."},
            {"q": "Vous ______ des livres.", "opts": ["avons", "avez", "ont"], "ans": 1, "exp": "With Vous, avoir is 'avez' → Vous avez."},
            {"q": "Je veux manger. J'ai ______.", "opts": ["soif", "faim", "sommeil"], "ans": 1, "exp": "J'ai faim = I am hungry!"},
            {"q": "Je veux boire de l'eau. J'ai ______.", "opts": ["faim", "soif", "froid"], "ans": 1, "exp": "J'ai soif = I am thirsty!"},
            {"q": "Trouvez l'intrus (Find the odd word out): vert – rouge – orange – un livre", "opts": ["vert", "orange", "un livre"], "ans": 2, "exp": "'un livre' is a school object, while the others are colors."},
            {"q": "Accordez la couleur: J'ai une gomme (blanc) ______.", "opts": ["blanc", "blanche", "blancs"], "ans": 1, "exp": "'une gomme' is feminine, so blanc becomes 'blanche'."},
            {"q": "Accordez la couleur: J'ai une robe (vert) ______.", "opts": ["vert", "verte", "verts"], "ans": 1, "exp": "'une robe' is feminine, so vert becomes 'verte'."},
            {"q": "😊 Comment tu te sens? Je suis ______.", "opts": ["content", "triste", "malade"], "ans": 0, "exp": "😊 = Je suis content (I am happy)."},
            {"q": "What does 'une fenêtre' mean?", "opts": ["A door", "A window", "A chair"], "ans": 1, "exp": "une fenêtre = a window."},
            {"q": "Complete: Dans ma chambre, il y a ______ lit.", "opts": ["un", "une", "des"], "ans": 0, "exp": "'lit' is masculine → un lit."}
        ],
        "mock": [
            {"q": "Tu ______ une banane.", "opts": ["ai", "as", "a"], "ans": 1, "exp": "Tu as."},
            {"q": "Nous ______ des trousses vertes.", "opts": ["avons", "avez", "ont"], "ans": 0, "exp": "Nous avons."},
            {"q": "Elles ______ des cahiers.", "opts": ["a", "avons", "ont"], "ans": 2, "exp": "Elles ont."},
            {"q": "En hiver, dans la neige: J'ai ______.", "opts": ["chaud", "froid", "soif"], "ans": 1, "exp": "In winter in the snow: J'ai froid (I am cold)."},
            {"q": "Put in order: livre / un / Il / a / vert / .", "opts": ["Il a un livre vert.", "Il un livre a vert.", "Un vert livre il a."], "ans": 0, "exp": "Subject + verb + noun + color: Il a un livre vert."},
            {"q": "Accordez: J'ai une trousse (bleu) ______.", "opts": ["bleu", "bleue", "bleus"], "ans": 1, "exp": "'une trousse' is feminine → bleue."},
            {"q": "Accordez: J'ai une fleur (violet) ______.", "opts": ["violet", "violette", "violets"], "ans": 1, "exp": "'une fleur' is feminine → violette."},
            {"q": "🤒 Je vais chez le docteur: Je suis ______.", "opts": ["calme", "content", "malade"], "ans": 2, "exp": "Je suis malade = I am sick."},
            {"q": "Which French word means 'a sofa'?", "opts": ["un miroir", "un canapé", "une chaise"], "ans": 1, "exp": "un canapé = a sofa."},
            {"q": "What are the 4 colors of the UAE Flag in French?", "opts": ["vert, rouge, noir, blanc", "bleu, jaune, rose, blanc", "vert, orange, noir, gris"], "ans": 0, "exp": "Green (vert), red (rouge), black (noir), white (blanc)."}
        ]
    },
    {
        "id": "cs",
        "title": "Computer Science",
        "subtitle": "AI & Patterns • Tux Paint",
        "part": "en",
        "examDate": "Wed 20/01/27",
        "examOrder": 5,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#4F46E5",
        "softBg": "#EEF2FF",
        "border": "#C7D2FE",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><rect x="4" y="6" width="28" height="19" rx="3" fill="#4F46E5"/><rect x="7" y="9" width="22" height="13" rx="1.5" fill="#fff"/><path d="M13 28h10M18 25v3" stroke="#4F46E5" stroke-width="2.5" stroke-linecap="round"/><circle cx="18" cy="15.5" r="3.5" fill="#818CF8"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Artificial Intelligence (AI)</h3>
            <ul>
              <li><strong>Pattern:</strong> A repeating design. Computers use <em>patterns</em> to learn. <span class="so-hint">🇸🇴 Qaab ama naqshad soo noqnoqota</span></li>
              <li><strong>Artificial:</strong> Something made by humans. <span class="so-hint">🇸🇴 Wax aadanuhu sameeyay</span></li>
              <li><strong>AI:</strong> Making a machine intelligent so it mimics the <strong>human brain</strong>. <span class="so-hint">🇸🇴 Garaadka macmalka ah ee kombiyuutarka</span></li>
              <li><strong>Examples:</strong> Google Home, Alexa, SIRI (Apple devices), Face Recognition lock <span class="so-hint">🇸🇴 Aqoonsiga wejiga</span>, Self-Driving Cars <span class="so-hint">🇸🇴 Baabuurta is-wadda</span>, Robots.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. Tux Paint Tools &amp; Magic</h3>
            <ul>
              <li><strong>Tux Paint:</strong> A <strong>free</strong>, award-winning drawing program for children (plays sound effects). <span class="so-hint">🇸🇴 Barnaamij bilaash ah oo sawirro lagu sameeyo</span></li>
              <li><strong>Paint tool:</strong> Draw freehand. <span class="so-hint">🇸🇴 Qalin gacanta lagu sawiro</span></li>
              <li><strong>Lines tool:</strong> Draw straight lines &amp; patterns. <span class="so-hint">🇸🇴 Xariiqo toosan</span></li>
              <li><strong>Shapes tool:</strong> Has <strong>16 shapes</strong>; unique feature is <strong>Rotation</strong>. <span class="so-hint">🇸🇴 16 qaab + wareejin</span></li>
              <li><strong>Stamp tool:</strong> Insert in-built images. <span class="so-hint">🇸🇴 Sawirro diyaarsan oo lagu dhejiyo</span></li>
              <li><strong>Magic Effects:</strong> <em>Real Rainbow</em> (qaanso-roobaad), <em>Drip magic</em> (dhicitaan qoyaan), <em>Edges effect</em>.</li>
            </ul>
          </div>
        </div>
        <div class="widget-box">
          <h3>Interactive Tux Paint Window (Click any numbered part 1&ndash;6!) <span class="so-hint">🇸🇴 Guji lambarada 1–6 si aad u barato</span></h3>
          <div class="tux-wrap">
            <svg viewBox="0 0 540 205" style="width:100%; max-width:560px; display:block; margin:auto; border:2px solid #334155; border-radius:10px; background:#fff;">
              <rect x="0" y="0" width="540" height="24" fill="#E2E8F0"/>
              <text x="12" y="16" font-size="11" font-weight="bold" fill="#0F172A">Tux Paint</text>
              <g class="tux-part" onclick="selectTuxPart(1)" style="cursor:pointer;">
                <rect id="tux-r1" x="8" y="30" width="84" height="118" rx="6" fill="#EEF2FF" stroke="#4F46E5" stroke-width="2"/>
                <text x="50" y="46" font-size="10" text-anchor="middle" font-weight="bold" fill="#312E81">Tools Bar</text>
                <circle cx="50" cy="96" r="14" fill="#4F46E5"/><text x="50" y="101" font-size="13" text-anchor="middle" font-weight="bold" fill="#fff">1</text>
              </g>
              <g class="tux-part" onclick="selectTuxPart(2)" style="cursor:pointer;">
                <rect id="tux-r2" x="98" y="30" width="342" height="118" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="2"/>
                <text x="269" y="54" font-size="11" text-anchor="middle" font-weight="bold" fill="#334155">Drawing Area / Canvas</text>
                <circle cx="269" cy="96" r="15" fill="#0EA5E9"/><text x="269" y="101" font-size="13" text-anchor="middle" font-weight="bold" fill="#fff">2</text>
              </g>
              <g class="tux-part" onclick="selectTuxPart(3)" style="cursor:pointer;">
                <rect id="tux-r3" x="446" y="30" width="86" height="76" rx="6" fill="#EEF2FF" stroke="#4F46E5" stroke-width="2"/>
                <text x="489" y="45" font-size="9.5" text-anchor="middle" font-weight="bold" fill="#312E81">Sub-toolbox</text>
                <circle cx="489" cy="74" r="13" fill="#4F46E5"/><text x="489" y="79" font-size="12" text-anchor="middle" font-weight="bold" fill="#fff">3</text>
              </g>
              <g class="tux-part" onclick="selectTuxPart(4)" style="cursor:pointer;">
                <rect id="tux-r4" x="446" y="110" width="86" height="38" rx="6" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>
                <text x="466" y="133" font-size="12" font-weight="bold" fill="#92400E">▲ ▼</text>
                <circle cx="508" cy="129" r="12" fill="#D97706"/><text x="508" y="134" font-size="12" text-anchor="middle" font-weight="bold" fill="#fff">4</text>
              </g>
              <g class="tux-part" onclick="selectTuxPart(5)" style="cursor:pointer;">
                <rect id="tux-r5" x="8" y="154" width="524" height="22" rx="5" fill="#FCE7F3" stroke="#DB2777" stroke-width="2"/>
                <circle cx="26" cy="165" r="6" fill="#EF4444"/><circle cx="42" cy="165" r="6" fill="#3B82F6"/><circle cx="58" cy="165" r="6" fill="#10B981"/><circle cx="74" cy="165" r="6" fill="#F59E0B"/>
                <circle cx="269" cy="165" r="10" fill="#DB2777"/><text x="269" y="169" font-size="11" text-anchor="middle" font-weight="bold" fill="#fff">5</text>
              </g>
              <g class="tux-part" onclick="selectTuxPart(6)" style="cursor:pointer;">
                <rect id="tux-r6" x="8" y="180" width="524" height="20" rx="5" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>
                <text x="18" y="194" font-size="10" font-weight="bold" fill="#14532D">Help Area: Tux Penguin Helper</text>
                <circle cx="269" cy="190" r="9" fill="#16A34A"/><text x="269" y="194" font-size="10.5" text-anchor="middle" font-weight="bold" fill="#fff">6</text>
              </g>
            </svg>
            <div id="tux-info" class="times-preview" style="margin-top:10px;">Tap any numbered part (1&ndash;6) of the Tux Paint window above!</div>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "What is a pattern?", "a": "A repeating design. Computers use patterns to learn.", "so": "Pattern waa qaab ama naqshad soo noqnoqota oo kombiyuutarku wax ku barto.", "speak": "A pattern is a repeating design."},
            {"q": "What does 'Artificial' mean?", "a": "Something made by humans.", "so": "Artificial waxay la macno tahay wax ay dadku sameeyeen (aan dabiici ahayn).", "speak": "Artificial means something made by humans."},
            {"q": "What is Artificial Intelligence (AI)?", "a": "Making a machine intelligent so it mimics the human brain.", "so": "Waa in mashiinka la siiyo caqli u dhigma ama ku dayda maskaxda aadanaha.", "speak": "Artificial intelligence means making a machine intelligent."},
            {"q": "Which AI assistant is used on Apple devices (iPhone, iPad, Apple TV)?", "a": "SIRI", "so": "Kaaliyaha codka ee qalabka Apple (iPhone, iPad) waa SIRI.", "speak": "Siri is used on Apple devices."},
            {"q": "Which AI technology unlocks your phone by scanning your face?", "a": "Face Recognition", "so": "Face Recognition waa farsamo aqoonsata wejigaaga si ay taleefanka u furto.", "speak": "Face recognition unlocks your phone."},
            {"q": "Is Tux Paint free or paid?", "a": "Free! It is a free, award-winning drawing program for children.", "so": "Waa bilaash (Free)! Waa barnaamij carruurtu sawirrada ku samayso.", "speak": "Tux Paint is a free drawing program for children."},
            {"q": "Name the 6 parts of the Tux Paint window.", "a": "Tools bar, Drawing Area (Canvas), Sub-toolbox, Up & down arrows, Colours palette, Help area.", "so": "Qalabka, meesha sawirka, qalab-hoosaadka, fallaaraha kor/hoos, midabbada, iyo caawiyaha.", "speak": "Tools bar, drawing area, sub-toolbox, up and down arrows, colours palette, and help area."},
            {"q": "How many shapes are in the Shapes tool, and what is its unique feature?", "a": "16 shapes; its unique feature is Rotation.", "so": "Wuxuu leeyahay 16 qaab (shapes), waxaana lagu wareejin karaa (Rotation).", "speak": "16 shapes, and rotation is its unique feature."},
            {"q": "Which tool draws straight lines and patterns?", "a": "Lines tool", "so": "Lines tool waxaa lagu sawiraa xariiqo toosan iyo naqshado.", "speak": "The lines tool draws straight lines and patterns."},
            {"q": "What does the Real Rainbow Magic tool do?", "a": "It draws a rainbow just like the one you see in the sky.", "so": "Wuxuu sawiraa qaanso-roobaad dhab ah sidii tan cirka lagu arko.", "speak": "Real rainbow draws a rainbow like the one in the sky."}
        ],
        "practice": [
            {"q": "A repeating design is known as a ______.", "opts": ["Pattern", "Canvas", "Stamp"], "ans": 0, "exp": "A pattern is a repeating design."},
            {"q": "Artificial intelligence makes computers mimic the ______.", "opts": ["Birds", "Human Brain", "Trees"], "ans": 1, "exp": "AI mimics the human brain."},
            {"q": "Ananya bought a new iPhone. Her smart assistant is ______.", "opts": ["SIRI", "Tux Paint", "Paint tool"], "ans": 0, "exp": "SIRI is the AI assistant on Apple devices."},
            {"q": "Michael uses his face to unlock his phone. This technology is ______.", "opts": ["Drip magic", "Face Recognition", "Rotation"], "ans": 1, "exp": "Face Recognition identifies your face to unlock devices."},
            {"q": "True or False: Tux Paint is a paid hardware device.", "opts": ["True", "False"], "ans": 1, "exp": "False! Tux Paint is free drawing software."},
            {"q": "True or False: Sound effects play when we select any tool in Tux Paint.", "opts": ["True", "False"], "ans": 0, "exp": "True! Tux Paint plays fun sound effects."},
            {"q": "Which tool is used to draw freehand?", "opts": ["Paint tool", "Lines tool", "Stamp tool"], "ans": 0, "exp": "Paint tool is for freehand drawing."},
            {"q": "Which tool inserts in-built images into your drawing?", "opts": ["Shapes tool", "Stamp tool", "Lines tool"], "ans": 1, "exp": "Stamp tool adds in-built pictures."},
            {"q": "What is the unique feature of the Shapes tool?", "opts": ["Dripping", "Rotation", "Playing music"], "ans": 1, "exp": "Shapes can be rotated with the Shapes tool!"},
            {"q": "Where do you find the Rainbow effect?", "opts": ["Under the Magic tool", "Under the Stamp tool", "In the Help area"], "ans": 0, "exp": "Real Rainbow and Drip magic are under the Magic tool."}
        ],
        "mock": [
            {"q": "AI stands for ______ Intelligence.", "opts": ["Animal", "Artificial", "Automatic"], "ans": 1, "exp": "AI = Artificial Intelligence."},
            {"q": "Intelligent computers use ______ to learn.", "opts": ["Patterns", "Erasers", "Chalk"], "ans": 0, "exp": "Computers use patterns in sound & pictures to learn."},
            {"q": "Which of these is an AI-based device that controls your home & plays music?", "opts": ["Google Home", "Pencil", "Ruler"], "ans": 0, "exp": "Google Home (and Alexa) are smart AI speakers."},
            {"q": "SIRI is used in:", "opts": ["iPhone only", "iPad only", "iPhone, iPad, and Apple TV (all Apple devices)"], "ans": 2, "exp": "SIRI works across all Apple devices."},
            {"q": "Which of these is NOT a tool in Tux Paint?", "opts": ["Paint tool", "Lines tool", "Explore tool"], "ans": 2, "exp": "Explore tool is not a Tux Paint tool."},
            {"q": "How many shapes are available in the Tux Paint Shapes tool?", "opts": ["6", "10", "16"], "ans": 2, "exp": "There are 16 shapes in the Shapes tool."},
            {"q": "Which tool draws straight lines and straight patterns?", "opts": ["Lines tool", "Paint tool", "Stamp tool"], "ans": 0, "exp": "Lines tool draws straight lines and patterns."},
            {"q": "Which Magic tool gives a dripping effect to the drawing?", "opts": ["Real Rainbow", "Drip magic", "Edges effect"], "ans": 1, "exp": "Drip magic gives a dripping effect."},
            {"q": "The big white space where we draw in Tux Paint is called the:", "opts": ["Drawing Area / Canvas", "Tools bar", "Colours palette"], "ans": 0, "exp": "We draw on the Drawing Area / Canvas."},
            {"q": "True or False: Tux Paint can be used to create videos.", "opts": ["True", "False"], "ans": 1, "exp": "False! Tux Paint is a drawing program, not a video maker."}
        ]
    },
    {
        "id": "english",
        "title": "English",
        "subtitle": "Bumoni, The Sun, Owl & Moon",
        "part": "en",
        "examDate": "Fri 22/01/27",
        "examOrder": 7,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#059669",
        "softBg": "#ECFDF5",
        "border": "#A7F3D0",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><path d="M6 9c4-2 8-2 12 1 4-3 8-3 12-1v18c-4-2-8-2-12 1-4-3-8-3-12-1V9z" fill="#10B981"/><path d="M18 10v18" stroke="#fff" stroke-width="2"/><path d="M9 14h6M9 18h6M21 14h6M21 18h6" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. Bumoni's Banana Trees <button class="mini-speak" onclick="playClip('note_en_bumoni_glossary')">🔊 Words</button></h3>
            <ul>
              <li><strong>Story:</strong> Bumoni lives in a village near a national park &amp; river, with banana trees in her backyard. <span class="so-hint">🇸🇴 Tuulo ku dhow beeraha xayawaanka iyo webi</span></li>
              <li><strong>Banana plant uses:</strong> Stems &rarr; <em>boats &amp; bowls</em> (doon &amp; baaquli); Blossoms &rarr; <em>curry</em> (suugo); Leaves &rarr; <em>plates</em> (saxanno); Fruits &rarr; <em>food</em>.</li>
              <li><strong>Elephants:</strong> Came for food. Family planted <strong>citronella grass</strong> safely instead of lighting bamboo torches. <span class="so-hint">🇸🇴 Maroodiyada waxaa si nabad ah looga fogeeyay caws udgoon</span></li>
              <li><strong>Glossary:</strong> <em>backyard</em> <span class="so-hint">🇸🇴 deyrka dambe</span>, <em>bursting</em> <span class="so-hint">🇸🇴 buux-dhaafiyay</span>, <em>chops</em> <span class="so-hint">🇸🇴 jarjaraa</span>, <em>blossoms</em> <span class="so-hint">🇸🇴 ubaxyo yaryar</span>, <em>toss</em> <span class="so-hint">🇸🇴 tuuraa</span>, <em>pit</em> <span class="so-hint">🇸🇴 god dhulka ah</span>.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. The Sun (Poem) <button class="mini-speak" onclick="playClip('note_en_sun_glossary')">🔊 Words</button></h3>
            <ul>
              <li><strong>Ideas:</strong> Speaker thinks the moon is the other side of the sun, hiding behind hills or living in London or Rome.</li>
              <li><strong>Science &amp; UAE:</strong> The sun never sleeps! The Earth spins. The UAE uses sunlight to make electricity. <span class="so-hint">🇸🇴 Dhulka ayaa wareega, qorraxdu ma seexato; UAE waxay ka dhalisaa koronto</span></li>
              <li><strong>Rhyming Words:</strong> bright&ndash;night, hide&ndash;side, hills&ndash;chills, rest&ndash;best, Rome&ndash;home, that&ndash;flat, round&ndash;ground. <span class="so-hint">🇸🇴 Ereyo dhawaaq isku mid ah leh</span></li>
              <li><strong>Glossary:</strong> <em>bright</em> <span class="so-hint">🇸🇴 iftiin badan</span>, <em>chills</em> <span class="so-hint">🇸🇴 qabooba</span>, <em>float</em> <span class="so-hint">🇸🇴 dul sabbayn</span>.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. Owl and the Moon <button class="mini-speak" onclick="playClip('note_en_owl_glossary')">🔊 Words</button></h3>
            <ul>
              <li><strong>Plot:</strong> Owl first saw the moon at the <strong>seashore</strong> (xeebta). His house was too <strong>small</strong>. Owl climbed a <strong>hill</strong> (buur yar) to shout "Goodbye, moon!" <span class="so-hint">🇸🇴 Dayaxu wuu fog yahay, sidaas darteed wuxuu u muuqdaa inuu ku raacayo</span></li>
              <li><strong>UAE Connect:</strong> Sighting the crescent moon marks <strong>Ramadan &amp; Eid</strong>. <span class="so-hint">🇸🇴 Bilashada bisha Ramadan iyo Ciidda</span></li>
              <li><strong>Glossary:</strong> <em>farther</em> <span class="so-hint">🇸🇴 fogaan dheeraad ah</span>, <em>supper</em> <span class="so-hint">🇸🇴 casho</span>, <em>cheer me up</em> <span class="so-hint">🇸🇴 i faraxgeli</span>, <em>shining</em> <span class="so-hint">🇸🇴 ifaysa</span>.</li>
              <li><strong>Synonyms &amp; Antonyms:</strong> large=big/huge/massive &bull; small=tiny/little &bull; dark&times;bright, short&times;long, day&times;night, open&times;close, enemy&times;friend.</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "Where does Bumoni live?", "a": "In a village near a national park and a river, with a big backyard of banana trees.", "so": "Bumoni waxay ku nooshahay tuulo u dhow beeraha xayawaanka iyo webi, gurigeeduna wuxuu leeyahay deyr geed-moos badan.", "speak": "Bumoni lives in a village near a national park and a river."},
            {"q": "What did Bumoni's family plant to keep elephants away safely?", "a": "Citronella grass (instead of unsafe bamboo torches).", "so": "Waxay beereen caws la yiraahdo Citronella si maroodiyadu uga fogaadaan iyagoon la waxyeellayn.", "speak": "They planted citronella grass."},
            {"q": "What does 'blossoms' mean?", "a": "Small flowers", "so": "Blossoms = ubaxyo yaryar.", "speak": "Blossoms means small flowers."},
            {"q": "What does 'supper' mean?", "a": "The last meal of the day", "so": "Supper = casho (cuntada ugu dambaysa maalinta).", "speak": "Supper is the last meal of the day."},
            {"q": "Where does the speaker in 'The Sun' think the sun has a home?", "a": "In London or Rome", "so": "Gabayagu wuxuu moodayaa in qorraxdu guri ku leedahay London ama Rome.", "speak": "The speaker thinks the sun has a home in London or Rome."},
            {"q": "Does the sun really sleep or move around the Earth?", "a": "No! The sun never sleeps; the Earth spins and moves around the sun.", "so": "Maya! Qorraxdu ma seexato; dhulka ayaa wareega oo ku meerta qorraxda.", "speak": "No, the earth spins and moves around the sun."},
            {"q": "Give 3 rhyming pairs from the poem 'The Sun'.", "a": "bright–night, hide–side, hills–chills, rest–best, Rome–home, round–ground.", "so": "Ereyada dhawaaqa isku midka ah leh (Rhyming words) ee gabayga ku jira.", "speak": "Bright night, hide side, hills chills."},
            {"q": "Where was Owl when he first saw the moon?", "a": "At the seashore", "so": "Guumaystu markii ugu horraysay dayaxa waxay ku aragtay xeebta badda (seashore).", "speak": "Owl was at the seashore."},
            {"q": "Why did Owl not want the moon to come home with him?", "a": "Because Owl thought his house was too small for the moon to fit through the door.", "so": "Sababtoo ah waxay u malaysay in gurigeedu aad u yar yahay oo dayaxu albaabka ka geli waayo.", "speak": "Owl thought his house was too small."},
            {"q": "What is the antonym (opposite) of 'enemy' and 'bright'?", "a": "enemy × friend • bright × dark", "so": "Lidka enemy (cadow) waa friend (saaxiib) • Lidka bright (iftiin) waa dark (mugdi).", "speak": "The opposite of enemy is friend, and bright is dark."}
        ],
        "practice": [
            {"q": "What does 'backyard' mean?", "opts": ["Area behind a house", "Front door", "A tall mountain"], "ans": 0, "exp": "Backyard is the area behind a house."},
            {"q": "What does Bumoni's family use banana stems for?", "opts": ["Making plates", "Making boats and bowls", "Making curry"], "ans": 1, "exp": "They make boats & bowls from stems, curry from blossoms, and plates from leaves."},
            {"q": "Why did the elephants leave the national park?", "opts": ["To play in the river", "Because there was not enough food there", "To visit Bumoni's school"], "ans": 1, "exp": "They lacked enough food in the national park."},
            {"q": "Which word rhymes with 'hills' in 'The Sun'?", "opts": ["chills", "bright", "home"], "ans": 0, "exp": "hills – chills."},
            {"q": "What does 'float' mean?", "opts": ["Run very fast", "Move slowly in a liquid or air", "Dig a hole"], "ans": 1, "exp": "Float means moving slowly in liquid or the air."},
            {"q": "How does the UAE use the bright sun?", "opts": ["To freeze water", "To make electricity for homes", "To hide the moon"], "ans": 1, "exp": "The UAE uses solar energy (sun's light) to make electricity."},
            {"q": "Write a synonym (same meaning) for 'large':", "opts": ["tiny", "massive", "short"], "ans": 1, "exp": "Large = big, huge, massive."},
            {"q": "Write the antonym (opposite) of 'open':", "opts": ["close", "wide", "bright"], "ans": 0, "exp": "open × close."},
            {"q": "Why did Owl climb to the top of a hill?", "opts": ["To eat supper", "To shout 'Goodbye, moon!'", "To find bananas"], "ans": 1, "exp": "Owl climbed the hill and shouted goodbye before going to sleep."},
            {"q": "In the UAE, sighting the new crescent moon marks:", "opts": ["The start of Ramadan and Eid", "The start of summer", "The start of school"], "ans": 0, "exp": "The crescent moon marks Islamic months including Ramadan and Eid."}
        ],
        "mock": [
            {"q": "'chops' means:", "opts": ["Cuts into pieces with a knife", "Throws lightly", "Laughs loudly"], "ans": 0, "exp": "Chops = cuts into pieces with a knife."},
            {"q": "'Now they know what to do.' Who are 'they'?", "opts": ["The elephants", "Bumoni's family", "The neighbours"], "ans": 1, "exp": "'They' refers to Bumoni's family planting citronella grass."},
            {"q": "Which of these is a synonym for 'small'?", "opts": ["huge", "miniature", "bright"], "ans": 1, "exp": "small = tiny, little, miniature."},
            {"q": "In 'The Sun', where is the sun's hiding place?", "opts": ["Behind the hills", "Under the sea", "Inside a house"], "ans": 0, "exp": "The speaker says the sun hides behind the hills."},
            {"q": "'Yes, I think it must do that!' What is 'it'?", "opts": ["The moon", "The sun", "The river"], "ans": 1, "exp": "'It' is the sun spreading sunshine from town to town."},
            {"q": "Which pair of words does NOT rhyme?", "opts": ["round – ground", "Rome – home", "day – night"], "ans": 2, "exp": "day and night are antonyms, not rhymes!"},
            {"q": "Where was Owl when he first saw the moon?", "opts": ["In a forest", "At the seashore", "In a village"], "ans": 1, "exp": "Owl was at the seashore."},
            {"q": "'What a good friend you are!' Who said this line?", "opts": ["The Moon", "Owl", "Bumoni"], "ans": 1, "exp": "Owl said this to the Moon."},
            {"q": "Was the moon actually following Owl?", "opts": ["Yes, it walked behind him", "No, it looks like that because it is far away", "Yes, it wanted supper"], "ans": 1, "exp": "The moon is very far away, so as we move it looks like it follows us."},
            {"q": "What does 'cheer me up' mean?", "opts": ["Make me feel happier than before", "Go to sleep", "Shout loudly"], "ans": 0, "exp": "Cheer me up = make me feel happier."}
        ]
    },
    {
        "id": "science",
        "title": "Science",
        "subtitle": "Ch. 9: Air • Ch. 13: Rocks",
        "part": "en",
        "examDate": "Mon 25/01/27",
        "examOrder": 8,
        "rtl": False,
        "lang": "en-US",
        "voice": "en-US-JennyNeural",
        "color": "#D97706",
        "softBg": "#FFFBEB",
        "border": "#FDE68A",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="13" fill="#F59E0B"/><path d="M10 16c4-3 12-3 16 0M10 21c4-2 12-2 16 0" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/><circle cx="18" cy="10" r="2.2" fill="#fff"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>Chapter 9: Air <button class="mini-speak" onclick="playClip('note_sci_air')">🔊 Terms</button></h3>
            <ul>
              <li><strong>Wind:</strong> Moving air <span class="so-hint">🇸🇴 Dabayl (hawo socota)</span> &bull; <strong>Breeze:</strong> Gentle slow wind <span class="so-hint">🇸🇴 Neecow fudud</span>.</li>
              <li><strong>Water vapour:</strong> Water particles in air <span class="so-hint">🇸🇴 Uumiga biyaha</span>.</li>
              <li><strong>Polluted Air:</strong> Dirty air containing <em>dust, smoke, or germs</em> <span class="so-hint">🇸🇴 Hawo wasakhaysan (boodh, qiiq, jeermis)</span>.</li>
              <li><strong>2 Properties of Air:</strong>
                <ol>
                  <li>Air <strong>takes up space</strong> &amp; gives shape <span class="so-hint">🇸🇴 Meel ayay buuxisaa qaabna way siisaa</span>.</li>
                  <li>Air <strong>has weight</strong> <span class="so-hint">🇸🇴 Hawadu miisaan bay leedahay</span>.</li>
                </ol>
              </li>
              <li><strong>Uses &amp; Clean Air:</strong> Breathing (fish use <em>gills</em> <span class="so-hint">🇸🇴 mangacyada kalluunka</span>), burning, planes, wind turbines. Green plants keep air clean!</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>Chapter 13: Rocks &amp; Minerals <button class="mini-speak" onclick="playClip('note_sci_rocks')">🔊 Terms</button></h3>
            <ul>
              <li><strong>Rocks:</strong> Hard solid materials made of <strong>minerals</strong>. <span class="so-hint">🇸🇴 Dhagaxyadu macdan ayay ka samaysan yihiin</span></li>
              <li><strong>Hard Rocks:</strong> <em>Marble</em> (marmar — Sheikh Zayed Grand Mosque &amp; Taj Mahal), <em>Red Sandstone</em> (Red Fort), <em>Granite</em> (dhagax adag).</li>
              <li><strong>Soft Rocks:</strong> <em>Coal</em> <span class="so-hint">🇸🇴 dhuxul dhagax</span> (fuel), <em>Slate</em> (blackboards), <em>Chalk</em> <span class="so-hint">🇸🇴 jeesto</span>.</li>
              <li><strong>Useful Minerals:</strong>
                <ul>
                  <li><strong>Diamond:</strong> Hardest mineral <span class="so-hint">🇸🇴 Dheeman — macdanta ugu adag</span>.</li>
                  <li><strong>Talc:</strong> Softest mineral <span class="so-hint">🇸🇴 Macdanta ugu jilicsan (boodhaha)</span>.</li>
                  <li><strong>Graphite:</strong> Pencil lead <span class="so-hint">🇸🇴 qalinka qoriga gudihiisa</span> &bull; <strong>Silica:</strong> In sand (glass &amp; mirrors <span class="so-hint">🇸🇴 quraarad &amp; muraayad</span>).</li>
                  <li><strong>Iron:</strong> Nails (musmaar) &bull; <strong>China clay:</strong> Crockery (koobab &amp; saxanno).</li>
                </ul>
              </li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "What is wind? What is a gentle slow wind called?", "a": "Wind is moving air. A gentle slow wind is a breeze.", "so": "Wind = dabayl (hawo dhaqaaqaysa). Breeze = neecow qabow oo fudud.", "speak": "Wind is moving air. A gentle wind is a breeze."},
            {"q": "What are the two main properties of air?", "a": "1. Air takes up space and gives shape. 2. Air has weight.", "so": "1) Hawadu meel bay buuxisaa qaabna way siisaa. 2) Hawadu miisaan bay leedahay.", "speak": "Air takes up space, gives shape, and has weight."},
            {"q": "What makes air dirty (polluted air)?", "a": "Dust, smoke, and germs.", "so": "Waxyaabaha hawada wasakheeya waa boodhka, qiiqa, iyo jeermiska.", "speak": "Dust, smoke, and germs make air polluted."},
            {"q": "How do fish breathe in water?", "a": "Fish take in air present in water through their gills.", "so": "Kalluunku wuxuu ka neefsadaa hawada biyaha ku jirta isagoo adeegsanaya mangacyadiisa (gills).", "speak": "Fish breathe through their gills."},
            {"q": "Which rock is used in the Sheikh Zayed Grand Mosque and Taj Mahal?", "a": "White Marble (a hard rock).", "so": "Marmar cad (White Marble) oo ah dhagax adag.", "speak": "White marble is used in the Sheikh Zayed Grand Mosque and Taj Mahal."},
            {"q": "Which soft black rock is used as fuel for cooking?", "a": "Coal", "so": "Dhuxul-dhagax (Coal) oo ah dhagax jilicsan oo madow oo wax lagu karsado.", "speak": "Coal is a soft black rock used as fuel."},
            {"q": "What is the hardest mineral, and what is the softest mineral?", "a": "Hardest: Diamond • Softest: Talc", "so": "Ugu adag: Dheeman (Diamond) • Ugu jilicsan: Talc (boodhaha laga sameeyo).", "speak": "Diamond is the hardest mineral, and talc is the softest."},
            {"q": "What mineral is used to make pencil lead?", "a": "Graphite", "so": "Graphite waa macdanta laga sameeyo qalinka qoriga gudihiisa.", "speak": "Graphite is used to make pencil lead."},
            {"q": "What mineral found in sand is used to make glass and mirrors?", "a": "Silica", "so": "Silica waxaa laga helaa ciidda, waxaana laga sameeyaa quraaradda iyo muraayadaha.", "speak": "Silica is used to make glass and mirrors."},
            {"q": "What are crockery (cups & plates) and nails made of?", "a": "Crockery: China clay • Nails: Iron", "so": "Koobabka & saxannada: China clay • Musmaarrada: Birta (Iron).", "speak": "Crockery is made of China clay, and nails are made of iron."}
        ],
        "practice": [
            {"q": "Burning of a candle needs ______.", "opts": ["water", "air", "wood"], "ans": 1, "exp": "A candle needs air (oxygen) to burn."},
            {"q": "Why does the UAE plant more trees?", "opts": ["To make the air clean and fresh", "To block the sun", "To make sand harder"], "ans": 0, "exp": "Green plants and trees keep our air fresh and clean."},
            {"q": "An inflated balloon is heavier than a flat balloon because air has ______.", "opts": ["colour", "weight", "smell"], "ans": 1, "exp": "The balloon balance experiment proves air has weight."},
            {"q": "Fish take in air present in water through their ______.", "opts": ["lungs", "gills", "scales"], "ans": 1, "exp": "Fish breathe using gills."},
            {"q": "The Red Fort in Delhi is made of ______.", "opts": ["white marble", "red sandstone", "coal"], "ans": 1, "exp": "Red Fort is built with red sandstone."},
            {"q": "Which rock is used for making blackboards?", "opts": ["slate", "granite", "coal"], "ans": 0, "exp": "Slate is a soft rock used for blackboards and roofs."},
            {"q": "Talcum powder is made from ______.", "opts": ["silica", "talc", "iron"], "ans": 1, "exp": "Talc is the softest mineral and makes talcum powder."},
            {"q": "All rocks are made of ______.", "opts": ["minerals", "plastic", "paper"], "ans": 0, "exp": "Rocks are made of minerals."},
            {"q": "What would happen if we built the Taj Mahal out of coal?", "opts": ["It would sparkle forever", "It would crumble, look dirty, and could catch fire", "It would turn into glass"], "ans": 1, "exp": "Coal is soft, black, and burns easily."},
            {"q": "When you rub chalk and granite with a coin, which one leaves powder?", "opts": ["Granite (hard rock)", "Chalk (soft rock)", "Neither"], "ans": 1, "exp": "Chalk is a soft rock so it rubs off easily into powder."}
        ],
        "mock": [
            {"q": "Dirty air containing dust, smoke, and germs is called ______ air.", "opts": ["fresh", "polluted", "clean"], "ans": 1, "exp": "Polluted air contains dust, smoke, and germs."},
            {"q": "Heat from the sun turns water into ______ in the air.", "opts": ["rocks", "water vapour", "ice"], "ans": 1, "exp": "Heat turns liquid water into water vapour."},
            {"q": "How can wind produce electricity?", "opts": ["By turning the blades of a wind turbine", "By melting rocks", "By freezing water"], "ans": 0, "exp": "Wind turns giant wind turbine blades to generate electricity."},
            {"q": "A bicycle tire becomes round and heavier when pumped because air:", "opts": ["takes up space and has weight", "is black and soft", "has no mass"], "ans": 0, "exp": "Air occupies space (shape) and has weight."},
            {"q": "Which is the hardest mineral, also used for cutting glass?", "opts": ["Talc", "Graphite", "Diamond"], "ans": 2, "exp": "Diamond is the hardest mineral."},
            {"q": "The Sheikh Zayed Grand Mosque in Abu Dhabi is decorated with white ______.", "opts": ["marble", "chalk", "coal"], "ans": 0, "exp": "White marble was used."},
            {"q": "Which mineral is found in sand and used to make glass and mirrors?", "opts": ["Iron", "Silica", "China clay"], "ans": 1, "exp": "Silica comes from sand and makes glass & mirrors."},
            {"q": "Nails are made of ______.", "opts": ["iron", "gold", "talc"], "ans": 0, "exp": "Nails are made of strong iron."},
            {"q": "Very hard minerals cut and polished to make jewellery are called ______.", "opts": ["gemstones", "chalk", "slate"], "ans": 0, "exp": "Gemstones are hard minerals used for jewellery."},
            {"q": "Crockery (cups and plates) is made of ______.", "opts": ["coal", "China clay", "sandstone"], "ans": 1, "exp": "Crockery is made from China clay."}
        ]
    },
    {
        "id": "arabic",
        "title": "اللغة العربية (أ)",
        "subtitle": "التاء والهاء • الدجاج لا يرى • الاستفهام",
        "part": "ar",
        "examDate": "الخميس 14/01/27",
        "examOrder": 1,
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
            <h3>1. التاء المفتوحة (ت) والمربوطة (ة) والهاء (ه) <button class="mini-speak" onclick="playClip('note_ar_ta_examples')">🔊 استمع</button></h3>
            <ul>
              <li><strong>التاء المفتوحة (ت):</strong> تُنطق <strong>تاءً</strong> دائماً في الحركة والوقف: <em>بنتٌ، جلستْ، الإمارات</em>. <span class="so-hint">🇸🇴 Taa furan — mar walba 'T' baa loogu dhawaaqaa</span></li>
              <li><strong>التاء المربوطة (ة / ـة):</strong> تُنطق <strong>تاءً</strong> عند الحركة، و<strong>هاءً</strong> عند الوقف: <em>مدرسة، حقيبة، دولة</em>. <span class="so-hint">🇸🇴 Taa xiran — markii la istaago 'H' bay noqotaa</span></li>
              <li><strong>الهاء (ه / ـه):</strong> تُنطق <strong>هاءً</strong> دائماً في الحركة والوقف: <em>لهُ، كتابهُ، مياهْ</em>. <span class="so-hint">🇸🇴 Haa — mar walba 'H' baa loogu dhawaaqaa</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. قصة «الدجاج لا يرى في الظلام»</h3>
            <ul>
              <li><strong>القصة:</strong> شعرت الدجاجة <strong>بيبا</strong> بالإحباط لأن الدجاج لا يرى في الظلام، فقرأت أن <strong>الجزر يقوي النظر</strong>، وأعدّت وليمة من الجزر! <span class="so-hint">🇸🇴 Digaagaddu karooto ayay cuntay si ay mugdiga wax ugu aragto</span></li>
              <li><strong>المفردات:</strong> <strong>الإحباط</strong> <span class="so-hint">🇸🇴 quus/niyad-jab</span> &bull; <strong>خلّاب</strong> <span class="so-hint">🇸🇴 qurux badan</span> &bull; <strong>هُراء</strong> <span class="so-hint">🇸🇴 hadal aan micne lahayn</span> &bull; <strong>ربّتَ</strong> <span class="so-hint">🇸🇴 si tartiib ah u salaaxay</span> &bull; <strong>وليمة</strong> <span class="so-hint">🇸🇴 casuumaad/cunto badan</span>.</li>
              <li><strong>معاني «التقط»:</strong> جمع (العنب) &bull; عثر عليه مصادفة &bull; استراح (التقط أنفاسه) &bull; أخذ (صوراً).</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. أسلوب الاستفهام وأدواته <button class="mini-speak" onclick="playClip('note_ar_istifham')">🔊 استمع</button></h3>
            <p>أداة استفهام + الجملة + علامة الاستفهام (<strong>؟</strong>) <span class="so-hint">🇸🇴 Ereyada wax lagu weydiiyo</span></p>
            <ul>
              <li><strong>مَتَى:</strong> للزمان <span class="so-hint">🇸🇴 Goorma</span> &bull; <strong>أَيْنَ:</strong> للمكان <span class="so-hint">🇸🇴 Xaggee</span></li>
              <li><strong>مَنْ:</strong> للعاقل <span class="so-hint">🇸🇴 Kuma / Ayaa</span> &bull; <strong>لِمَاذَا:</strong> للسبب <span class="so-hint">🇸🇴 Sababtee / Maxaa yeelay</span></li>
              <li><strong>مَا / مَاذَا:</strong> لغير العاقل <span class="so-hint">🇸🇴 Maxay</span> &bull; <strong>كَيْفَ:</strong> للحال <span class="so-hint">🇸🇴 Sidee</span> &bull; <strong>هَلْ:</strong> نعم/لا <span class="so-hint">🇸🇴 Ma</span></li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "ما الفرق بين التاء المفتوحة والتاء المربوطة عند الوقف (السكون)؟", "a": "التاء المفتوحة تُنطق تاءً (بنتْ)، أما التاء المربوطة فتُنطق هاءً (مدرسةْ).", "so": "Taa furan (ت) markii lagu istaago 'T' bay dhawaaqdaa, taa xiran (ة) iyadu 'H' bay noqotaa.", "speak": "التاء المفتوحة تنطق تاء عند السكون، والتاء المربوطة تنطق هاء عند السكون."},
            {"q": "كيف تُنطق الهاء في آخر الكلمة عند الحركة وعند السكون؟", "a": "تُنطق هاءً دائماً في الحركة والوصل والسكون (مثل: كتابهُ، مياهْ).", "so": "Haa-da dhammaadka erayga (ه/ـه) mar walba 'H' baa loogu dhawaaqaa.", "speak": "الهاء تنطق هاء دائما في الحركة والسكون."},
            {"q": "ما اسم بطلة قصة «الدجاج لا يرى في الظلام»؟ ومن كاتبتها؟", "a": "البطلة: الدجاجة الصغيرة بيبا • الكاتبة: كرستينا ليتين.", "so": "Sheekada waxaa leh digaagadda yar ee Biiba (Pippa), qoraaguna waa Christina.", "speak": "البطلة هي بيبا والكاتبة كرستينا ليتين."},
            {"q": "كيف تمكّن الدجاج من الرؤية في الظلام؟", "a": "قرأت بيبا أن الجزر يقوي النظر، فصنعت وليمة من الجزر وأكلوا منها.", "so": "Biiba waxay baratay in karootadu aragga xoojiso, markaas bay karooto cunaan.", "speak": "تعلمت أن الجزر يقوي النظر."},
            {"q": "ما معنى كلمة (الإحباط) وما ضد كلمة (النور)؟", "a": "معنى الإحباط: اليأس • ضد النور: الظلام.", "so": "الإحباط = quus / niyad-jab • Lidka النور (iftiin) = الظلام (mugdi).", "speak": "معنى الإحباط اليأس، وضد النور الظلام."},
            {"q": "ما معنى كلمة (خلّاب) وكلمة (ربّتَ على)؟", "a": "خلّاب: جذّاب ورائع • ربّتَ: مسح مسحاً خفيفاً.", "so": "خلّاب = aad u qurux badan • ربّتَ = si naxariis leh u salaaxay.", "speak": "خلاب معناها جذاب ورائع."},
            {"q": "ما معنى (التقط المزارع العنب) و(التقط أنفاسه)؟", "a": "التقط العنب: جمعه • التقط أنفاسه: استراح واطمأن.", "so": "التقط العنب = guray/ururiyay • التقط أنفاسه = nastay.", "speak": "التقط العنب أي جمعه، والتقط أنفاسه أي استراح."},
            {"q": "ما أدوات الاستفهام للزمان والمكان؟", "a": "للزمان: مَتَى • للمكان: أَيْنَ", "so": "مَتَى = Goorma (waqti) • أَيْنَ = Xaggee (meel).", "speak": "متى للزمان، وأين للمكان."},
            {"q": "ما أدوات الاستفهام للعاقل وللسبب؟", "a": "للعاقل: مَنْ • للسبب: لِمَاذَا", "so": "مَنْ = Kuma/Ayaa (qof) • لِمَاذَا = Sababtee / Maxaa yeelay.", "speak": "من للعاقل، ولماذا للسبب."},
            {"q": "متى نستخدم أداة الاستفهام (هَلْ)؟", "a": "عندما تكون الإجابة بـ (نعم) أو (لا).", "so": "هَلْ (Ma...) waxaa la adeegsadaa marka jawaabtu tahay Haa ama Maya.", "speak": "نستخدم هل عندما تكون الإجابة بنعم أو لا."}
        ],
        "practice": [
            {"q": "اختر الحرف الصحيح لإكمال الكلمة: «دَوْلَـ___»", "opts": ["ت", "ة", "ه"], "ans": 1, "exp": "دولة تنتهي بتاء مربوطة تُنطق هاءً عند الوقف وتاءً عند الحركة."},
            {"q": "اختر الحرف الصحيح لإكمال الكلمة: «الإمارا___»", "opts": ["ت", "ة", "ه"], "ans": 0, "exp": "الإمارات تنتهي بتاء مفتوحة لأنها تُنطق تاءً عند السكون والحركة."},
            {"q": "أي كلمة مما يلي تنتهي بهاء أصليّة (وليست تاء مربوطة)؟", "opts": ["فاطمة", "مِياه", "حديقة"], "ans": 1, "exp": "كلمة (مياه) تنتهي بهاء تُنطق هاءً دائماً."},
            {"q": "ما معنى كلمة (اليأس) في قصة الدجاج لا يرى في الظلام؟", "opts": ["الإحباط", "الهراء", "الوليمة"], "ans": 0, "exp": "الإحباط يعني اليأس."},
            {"q": "ما معنى كلمة «التقط» في جملة: «التقط المزارع العنب من الشجرة»؟", "opts": ["جمع", "ترك", "نسي"], "ans": 0, "exp": "التقط المزارع العنب = جمعه."},
            {"q": "في أي مكان عاش الدجاج في القصة؟", "opts": ["الغابة", "مزرعة الإشراق", "المدينة"], "ans": 1, "exp": "عاش الدجاج في مزرعة الإشراق."},
            {"q": "أداة الاستفهام المناسبة: «___ يذهب الطالب إلى المدرسة؟» (الإجابة: في الصباح)", "opts": ["أَيْنَ", "مَتَى", "مَنْ"], "ans": 1, "exp": "الإجابة تدل على الزمن (في الصباح)، لذا نستخدم (مَتَى)."},
            {"q": "أداة الاستفهام المناسبة: «___ تلعب سلمى؟» (الإجابة: في الحديقة)", "opts": ["أَيْنَ", "لِمَاذَا", "مَتَى"], "ans": 0, "exp": "الإجابة مكان (في الحديقة)، لذا نستخدم (أَيْنَ)."},
            {"q": "أداة الاستفهام المناسبة: «___ تحب القراءة؟» (الإجابة: نعم)", "opts": ["كَيْفَ", "مَاذَا", "هَلْ"], "ans": 2, "exp": "الإجابة بـ نعم أو لا نستخدم لها (هَلْ)."},
            {"q": "ما العلامة التي نضعها في نهاية جملة الاستفهام؟", "opts": ["؟", "!", "."], "ans": 0, "exp": "نضع علامة الاستفهام (؟) في نهاية السؤال."}
        ],
        "mock": [
            {"q": "صح أم خطأ: كلمة (ورقةٌ) تنتهي بتاء مفتوحة.", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "exp": "خطأ، ورقةٌ تنتهي بتاء مربوطة (ة)."},
            {"q": "صح أم خطأ: التاء المفتوحة تقبل السكون والحركة وتُنطق تاءً دائماً.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صحيح!"},
            {"q": "أكمل الكلمة بالحرف الصحيح: «حقيبـ___»", "opts": ["ت", "ة", "ه"], "ans": 1, "exp": "حقيبة تنتهي بتاء مربوطة."},
            {"q": "أكمل الكلمة بالحرف الصحيح: «نَبَا___»", "opts": ["ت", "ة", "ه"], "ans": 0, "exp": "نبات تنتهي بتاء مفتوحة."},
            {"q": "الثمرة التي استخدمتها بيبا في إعداد الوليمة هي:", "opts": ["التفاح", "الجزر", "الخيار"], "ans": 1, "exp": "استخدمت الجزر لأنه يقوي النظر."},
            {"q": "ما المغزى من قصة «الدجاج لا يرى في الظلام»؟", "opts": ["الحرص على العمل والبحث", "النوم طوال اليوم", "الخوف من الظلام"], "ans": 0, "exp": "الحرص على العمل والبحث وعدم الاستسلام."},
            {"q": "أداة استفهام تُستخدم للسؤال عن السبب:", "opts": ["مَتَى", "لِمَاذَا", "أَيْنَ"], "ans": 1, "exp": "لماذا يُسأل بها عن السبب."},
            {"q": "أداة الاستفهام المناسبة: «___ حالُكَ اليومَ؟»", "opts": ["كَيْفَ", "مَنْ", "مَتَى"], "ans": 0, "exp": "كيف يُسأل بها عن الحال."},
            {"q": "أداة الاستفهام المناسبة: «___ قابلتَ اليومَ؟» (الإجابة: صديقي راشد)", "opts": ["مَاذَا", "مَنْ", "أَيْنَ"], "ans": 1, "exp": "مَنْ يُسأل بها عن الشخص العاقل."},
            {"q": "اختر السؤال المناسب للإجابة: «فازت أختي بالجائزة».", "opts": ["مَن فازت بالجائزة؟", "أين الجائزة؟", "متى نذهب؟"], "ans": 0, "exp": "مَن فازت بالجائزة؟ الإجابة: فازت أختي بالجائزة."}
        ]
    },
    {
        "id": "sst",
        "title": "الدراسات الاجتماعية (أ)",
        "subtitle": "هويتي • الألعاب • الضيف • السلع والخدمات",
        "part": "ar",
        "examDate": "الجمعة 15/01/27",
        "examOrder": 2,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#EA580C",
        "softBg": "#FFF7ED",
        "border": "#FED7AA",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="14" fill="#EA580C"/><circle cx="18" cy="18" r="7" fill="none" stroke="#fff" stroke-width="2"/><path d="M4 18h28M18 4c4 4 4 24 0 28M18 4c-4 4-4 24 0 28" stroke="#fff" stroke-width="1.6" fill="none"/></svg>',
        "notesHtml": """
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. درس: هويتي إماراتية</h3>
            <ul>
              <li><strong>الهوية الوطنية:</strong> حب الوطن والدفاع عنه. <span class="so-hint">🇸🇴 Jacaylka dalka iyo difaaciisa</span></li>
              <li><strong>بطاقة الهوية:</strong> وثيقة يوجد بها اسمي وصورتي. <span class="so-hint">🇸🇴 Kaarka aqoonsiga (Emirates ID)</span></li>
              <li><strong>جواز السفر:</strong> وثيقة تُستخدم عند السفر من دولة لأخرى. <span class="so-hint">🇸🇴 Baasaboor</span></li>
              <li><strong>شهادة الميلاد:</strong> يحصل عليها المولود بعد ولادته. <span class="so-hint">🇸🇴 Shahaadada dhalashada</span></li>
              <li><strong>خلاصة القيد:</strong> وثيقة تُكتب فيها أسماء أفراد الأسرة. <span class="so-hint">🇸🇴 Buugga diiwaanka qoyska</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. الألعاب الشعبية + 3. إكرام الضيف</h3>
            <ul>
              <li><strong>الغميضة:</strong> لعبة تُعصَب فيها عين الأطفال. <span class="so-hint">🇸🇴 Ciyaarta indho-xirka</span></li>
              <li><strong>خوصة بوصة:</strong> لعبة مخصصة للفتيات فقط. <span class="so-hint">🇸🇴 Ciyaar gabdhaha u gaar ah</span></li>
              <li><strong>التيلة &bull; الصقلة</strong> (تُستخدم فيها الحجارة) &bull; <strong>المريحانة</strong>.</li>
              <li><strong>السنع:</strong> الآداب والأخلاق والسلوك الإماراتي. <span class="so-hint">🇸🇴 Anshaxa &amp; dhaqanka wanaagsan</span></li>
              <li><strong>الفوالة:</strong> سفرة طعام وشراب للضيف (القهوة والتمر). <span class="so-hint">🇸🇴 Cunto &amp; qaxwo martida loo dhigo</span></li>
              <li><strong>هزّ الفنجان:</strong> يعني أن الضيف <strong>انتهى من شرب القهوة</strong>. <span class="so-hint">🇸🇴 Ruxidda koobka = Wuu ka dhergay qaxwaha</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>4. درس: السلع وأنواعها</h3>
            <ul>
              <li><strong>السلع:</strong> أشياء نشتريها ونستخدمها. <span class="so-hint">🇸🇴 Alaabta la iibsado</span></li>
              <li><strong>سلع أساسية:</strong> لا نعيش بدونها (الطعام، الماء، الملابس). <span class="so-hint">🇸🇴 Alaab aasaasi ah</span></li>
              <li><strong>سلع غير أساسية:</strong> يمكن العيش بدونها (المثلجات، الأجهزة الإلكترونية). <span class="so-hint">🇸🇴 Alaab aan qasab ahayn</span></li>
              <li><strong>سلع طبيعية مجانية:</strong> من الله مثل <strong>الشمس</strong>.</li>
              <li><strong>خصائص السلع:</strong> تختلف في السعر والحجم والأهمية.</li>
            </ul>
          </div>
          <div class="note-card">
            <h3>5. درس: الخدمات وأنواعها</h3>
            <ul>
              <li><strong>الخدمة:</strong> ما تقدمه الدولة للمواطنين والمقيمين لتسهيل حياتهم. <span class="so-hint">🇸🇴 Adeegga dawladdu bixiso</span></li>
              <li><strong>مجانية (بدون نقود):</strong> التعليم، الصحة، الطرق، الحدائق. <span class="so-hint">🇸🇴 Bilaash</span></li>
              <li><strong>غير مجانية (بدفع نقود):</strong> الاتصالات، المواصلات. <span class="so-hint">🇸🇴 Lacag baa lagu helaa</span></li>
              <li><strong>أساسية:</strong> التعليم، الصحة، إنارة الشوارع، الدفاع المدني، شبكات المياه.</li>
              <li><strong>غير أساسية:</strong> الحدائق والمدن الترفيهية.</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "ما معنى الهوية الوطنية؟", "a": "حب الوطن والدفاع عنه.", "so": "Waddaniyad / Aqoonsiga qaranka: waa jacaylka dalka iyo difaaciisa.", "speak": "الهوية الوطنية هي حب الوطن والدفاع عنه."},
            {"q": "ما الوثيقة التي يوجد بها اسمي وصورتي؟", "a": "بطاقة الهوية", "so": "Kaarka aqoonsiga (Emirates ID) oo ay ku qoran yihiin magacayga iyo sawirkayga.", "speak": "بطاقة الهوية."},
            {"q": "ما الوثيقة التي تُستخدم عند السفر إلى دولة أخرى؟", "a": "جواز السفر", "so": "Baasaboorka (جواز السفر) waxaa lagu safraa dalalka kale.", "speak": "جواز السفر."},
            {"q": "ما الوثيقة التي تُكتب فيها أسماء أفراد الأسرة؟", "a": "خلاصة القيد", "so": "Diiwaanka qoyska (خلاصة القيد) oo magacyada qoyska lagu qoro.", "speak": "خلاصة القيد."},
            {"q": "ما اللعبة الشعبية التي تُعصَب فيها عين الأطفال؟", "a": "الغميضة", "so": "الغميضة waa ciyaar dhaqameed ilmaha indhaha laga xiro.", "speak": "الغميضة."},
            {"q": "ما اللعبة الشعبية المخصصة للفتيات فقط؟", "a": "خوصة بوصة", "so": "خوصة بوصة waa ciyaar u gaar ah gabdhaha keliya.", "speak": "خوصة بوصة."},
            {"q": "ما معنى (السنع) و(الفوالة)؟", "a": "السنع: الآداب والأخلاق والسلوك • الفوالة: سفرة طعام وشراب تُقدم للضيف.", "so": "السنع = dhaqanka wanaagsan • الفوالة = cunto & qaxwo martida loo dhigo.", "speak": "السنع الآداب والأخلاق، والفوالة سفرة الطعام والشراب للضيف."},
            {"q": "ماذا يعني قيام الضيف بهزّ الفنجان؟", "a": "انتهى الضيف من شرب القهوة.", "so": "Haddii martidu ruxdo koobka qaxwaha, micnaheedu waa wuu dhammaystay.", "speak": "يعني أن الضيف انتهى من شرب القهوة."},
            {"q": "اذكر مثالاً لسلعة أساسية وسلعة غير أساسية.", "a": "أساسية: الطعام والملابس • غير أساسية: المثلجات والأجهزة الإلكترونية.", "so": "Aasaasi: cunto iyo dhar • Aan aasaasi ahayn: jalaato iyo qalabka elektarooniga.", "speak": "السلع الأساسية مثل الطعام، وغير الأساسية مثل المثلجات."},
            {"q": "اذكر مثالاً لخدمة مجانية وخدمة غير مجانية.", "a": "مجانية: التعليم والصحة • غير مجانية: المواصلات والاتصالات.", "so": "Adeeg bilaash ah: waxbarashada & caafimaadka • Lacag leh: gaadiidka & isgaarsiinta.", "speak": "الخدمات المجانية مثل التعليم والصحة، وغير المجانية مثل المواصلات."}
        ],
        "practice": [
            {"q": "وثيقة يوجد بها اسمي وصورتي:", "opts": ["بطاقة الهوية", "خلاصة القيد", "جواز السفر"], "ans": 0, "exp": "بطاقة الهوية تحتوي على اسمي وصورتي."},
            {"q": "عند ولادة أخ جديد، يحصل على:", "opts": ["جواز السفر", "شهادة الميلاد", "رخصة قيادة"], "ans": 1, "exp": "المولود يحصل على شهادة الميلاد."},
            {"q": "لعبة تُعصَب فيها عين الأطفال:", "opts": ["التيلة", "الغميضة", "الصقلة"], "ans": 1, "exp": "الغميضة."},
            {"q": "إذا هزّ الضيف الفنجان فهذا يعني:", "opts": ["يريد المزيد من القهوة", "انتهى من شرب القهوة", "غاضب"], "ans": 1, "exp": "هزّ الفنجان في السنع الإماراتي يعني أنه اكتفى وانتهى."},
            {"q": "الطعام والملابس تُعد من السلع:", "opts": ["الأساسية", "غير الأساسية", "الخدمات"], "ans": 0, "exp": "لا نستطيع العيش بدونها فهي سلع أساسية."},
            {"q": "الشمس من السلع التي نحصل عليها من الطبيعة وهي مجانية:", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صحيح! الشمس سلعة طبيعية مجانية من الله."},
            {"q": "كل ما تقدمه الدولة للمواطنين والمقيمين لتسهيل حياتهم يُسمى:", "opts": ["السلع", "الخدمات", "الوثائق"], "ans": 1, "exp": "الخدمات."},
            {"q": "التعليم والصحة من الخدمات:", "opts": ["غير المجانية", "المجانية", "غير الأساسية"], "ans": 1, "exp": "التعليم والصحة خدمات مجانية توفرها الدولة."},
            {"q": "خدمة نحصل عليها مقابل دفع النقود:", "opts": ["المواصلات", "الطرق", "الحدائق"], "ans": 0, "exp": "المواصلات والاتصالات خدمات غير مجانية (بدفع نقود)."},
            {"q": "من الخدمات غير الأساسية:", "opts": ["الدفاع المدني", "الحدائق والمدن الترفيهية", "شبكات المياه"], "ans": 1, "exp": "الحدائق والمدن الترفيهية خدمات غير أساسية."}
        ],
        "mock": [
            {"q": "حب الوطن والدفاع عنه يعني:", "opts": ["الهوية الوطنية", "السلع", "السنع"], "ans": 0, "exp": "الهوية الوطنية."},
            {"q": "لعبة شعبية كانت للفتيات فقط هي:", "opts": ["خوصة بوصة", "التيلة", "الغميضة"], "ans": 0, "exp": "خوصة بوصة كانت للفتيات فقط."},
            {"q": "لعبة شعبية كانت تُستخدم فيها الحجارة:", "opts": ["الصقلة", "المريحانة", "خوصة بوصة"], "ans": 0, "exp": "الصقلة."},
            {"q": "سفرة عليها طعام وشراب تُقدَّم للضيف تُسمى:", "opts": ["السنع", "الفوالة", "الهوية"], "ans": 1, "exp": "الفوالة."},
            {"q": "صح أم خطأ: من سنع إكرام الضيف تقديم القهوة العربية مع التمر.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صحيح!"},
            {"q": "تحتاج أسرتك للسفر إلى دولة أخرى لقضاء الإجازة، ما الوثيقة المطلوبة؟", "opts": ["شهادة الميلاد", "جواز السفر", "خلاصة القيد"], "ans": 1, "exp": "جواز السفر يُستخدم عند السفر بين الدول."},
            {"q": "الأجهزة الإلكترونية والمثلجات من السلع:", "opts": ["الأساسية", "غير الأساسية", "الطبيعية"], "ans": 1, "exp": "سلع غير أساسية."},
            {"q": "صح أم خطأ: تختلف السلع في السعر والحجم والأهمية.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صحيح!"},
            {"q": "من الخدمات الأساسية المهمة لحماية الناس:", "opts": ["الدفاع المدني", "المدن الترفيهية", "الحدائق"], "ans": 0, "exp": "الدفاع المدني خدمة أساسية."},
            {"q": "هل يصح أن يعبث الطفل بوثائق أسرته؟", "opts": ["نعم، يصح", "لا، لأنه قد يضيعها"], "ans": 1, "exp": "يجب المحافظة على الوثائق الرسمية وعدم العبث بها."}
        ]
    },
    {
        "id": "islamic",
        "title": "التربية الإسلامية (أ)",
        "subtitle": "سورة القدر • السيدة فاطمة • فضل تلاوة القرآن",
        "part": "ar",
        "examDate": "الخميس 21/01/27",
        "examOrder": 6,
        "rtl": True,
        "lang": "ar-AE",
        "voice": "ar-AE-FatimaNeural",
        "color": "#15803D",
        "softBg": "#F0FDF4",
        "border": "#BBF7D0",
        "iconSvg": '<svg viewBox="0 0 36 36" width="32" height="32"><circle cx="18" cy="18" r="14" fill="#15803D"/><path d="M21 10a8 8 0 1 0 5 14 7 7 0 1 1-5-14z" fill="#fff"/></svg>',
        "notesHtml": """
        <div class="quran-card">
          <div style="font-weight:700; margin-bottom:4px;">سورة القدر (للحفظ والفهم) <button class="mini-speak" onclick="playClip('note_isl_qadr')">🔊 استمع للسورة</button></div>
          <div>بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>
          <div style="font-size:1.22em;">﴿إِنَّا أَنزَلْنَاهُ فِي لَيْلَةِ الْقَدْرِ (1) وَمَا أَدْرَاكَ مَا لَيْلَةُ الْقَدْرِ (2) لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ (3) تَنَزَّلُ الْمَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِم مِّن كُلِّ أَمْرٍ (4) سَلَامٌ هِيَ حَتَّىٰ مَطْلَعِ الْفَجْرِ (5)﴾</div>
        </div>
        <div class="notes-grid">
          <div class="note-card">
            <h3>1. شرح سورة القدر</h3>
            <ul>
              <li><strong>أَنزَلْنَاهُ:</strong> القرآن الكريم <span class="so-hint">🇸🇴 Qur'aanka ayaan soo dejinnay</span> &bull; <strong>الرُّوحُ:</strong> جبريل عليه السلام <span class="so-hint">🇸🇴 Malag Jibriil (CS)</span> &bull; <strong>سَلَامٌ:</strong> أمان وطمأنينة <span class="so-hint">🇸🇴 Nabad &amp; xasillooni</span>.</li>
              <li><strong>فضلها:</strong> خيرٌ من <strong>ألف شهر</strong> (83 سنة تقريباً). <span class="so-hint">🇸🇴 Waxay ka khayr badan tahay kun bilood</span></li>
              <li><strong>وقتها:</strong> في <strong>العشر الأواخر</strong> من رمضان (الليالي الفردية: 21، 23، 25، 27، 29) من <strong>غروب الشمس إلى طلوع الفجر</strong>. <span class="so-hint">🇸🇴 Tobanka habeen ee dambe ee Ramadaan</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>2. السيدة فاطمة رضي الله عنها</h3>
            <ul>
              <li><strong>نسبها:</strong> أصغر بنات النبي ﷺ، أمها <strong>خديجة بنت خويلد</strong>. <span class="so-hint">🇸🇴 Gabadhii ugu yarayd Nebiga ﷺ</span></li>
              <li><strong>أسرتها:</strong> زوجها <strong>علي بن أبي طالب</strong>، وأبناؤها الحسن والحسين.</li>
              <li><strong>مكانتها:</strong> بشّرها النبي ﷺ أنها <strong>سيدة نساء أهل الجنة</strong>، ولقبها <strong>الزهراء</strong>. <span class="so-hint">🇸🇴 Sayidadda haweenka Jannada</span></li>
              <li><strong>الذكر بدل الخادم:</strong> <em>سبحان الله (33)، الحمد لله (33)، الله أكبر (34)</em>. <span class="so-hint">🇸🇴 Tasbiixda hurdada ka hor</span></li>
            </ul>
          </div>
          <div class="note-card">
            <h3>3. فضل تلاوة القرآن الكريم <button class="mini-speak" onclick="playClip('note_isl_hadith')">🔊 الحديث</button></h3>
            <p>قال ﷺ: «مَنْ قَرَأَ حَرْفًا مِنْ كِتَابِ اللَّهِ فَلَهُ بِهِ حَسَنَةٌ، وَالْحَسَنَةُ بِعَشْرِ أَمْثَالِهَا...»</p>
            <ul>
              <li><strong>بعشر أمثالها:</strong> تتضاعف الحسنة 10 مرات! <span class="so-hint">🇸🇴 Xaraf kasta waa toban xasanaad</span></li>
              <li><strong>الماهر بالقرآن:</strong> مع الملائكة يوم القيامة، والقرآن يشفع لصاحبه.</li>
              <li><strong>حساب الحسنات:</strong> ﴿قُلْ هُوَ اللَّهُ أَحَدٌ﴾ (11 حرفاً = <strong>110</strong>) &bull; ﴿اللَّهُ الصَّمَدُ﴾ (9 أحرف = <strong>90</strong>).</li>
            </ul>
          </div>
        </div>
        """,
        "flashcards": [
            {"q": "ما الشيء العظيم الذي أنزله الله في ليلة القدر؟", "a": "القرآن الكريم", "so": "Habeenka Laylatul Qadr waxaa la soo dejiyay Qur'aanka Kariimka ah.", "speak": "القرآن الكريم."},
            {"q": "من المقصود بـ (الرُّوح) في سورة القدر؟", "a": "الملك جبريل عليه السلام", "so": "الرُّوح waxaa looga jeedaa Malag Jibriil (Calayhi Salaam).", "speak": "سيدنا جبريل عليه السلام."},
            {"q": "ما فضل ليلة القدر ومتى تبدأ وتنتهي؟", "a": "خير من ألف شهر، وتبدأ من غروب الشمس إلى طلوع الفجر.", "so": "Waxay ka khayr badan tahay kun bilood; waxay bilaabataa qorrax-dhaca ilaa waaberiga (Fajarka).", "speak": "ليلة القدر خير من ألف شهر، من غروب الشمس إلى طلوع الفجر."},
            {"q": "ما الليالي الفردية في العشر الأواخر من رمضان؟", "a": "21، 23، 25، 27، 29", "so": "Habeennada kisiga ah ee tobanka dambe ee Ramadaan waa: 21, 23, 25, 27, 29.", "speak": "21، 23، 25، 27، 29."},
            {"q": "من أم السيدة فاطمة رضي الله عنها ومن زوجها؟", "a": "أمها: السيدة خديجة بنت خويلد • زوجها: علي بن أبي طالب رضي الله عنه.", "so": "Hooyadeed waa Khadiija bintu Khuwaylid; saygeeduna waa Cali bin Abii Daalib (RC).", "speak": "أمها خديجة بنت خويلد، وزوجها علي بن أبي طالب."},
            {"q": "بمَ بشّر النبي ﷺ ابنته السيدة فاطمة رضي الله عنها؟", "a": "بأنها سيدة نساء أهل الجنة.", "so": "Nebigu ﷺ wuxuu ugu bishaareeyay inay tahay sayidadda haweenka Jannada.", "speak": "بشرها بأنها سيدة نساء أهل الجنة."},
            {"q": "ما الذكر الذي علّمه النبي ﷺ للسيدة فاطمة بدلاً من خادم؟", "a": "سبحان الله (33)، الحمد لله (33)، الله أكبر (34).", "so": "Subxaanallaah (33), Alxamdulillaah (33), Allaahu Akbar (34) markii la seexanayo.", "speak": "سبحان الله 33، والحمد لله 33، والله أكبر 34."},
            {"q": "ما معنى (بعشر أمثالها) في حديث فضل تلاوة القرآن؟", "a": "تتضاعف الحسنة عشر مرات.", "so": "Hal xasanaad waxaa loo labanlaabaa toban jeer (xaraf kasta = 10 ajir).", "speak": "تتضاعف الحسنة عشر مرات."},
            {"q": "كم حسنة في قراءة ﴿قُلْ هُوَ اللَّهُ أَحَدٌ﴾ (11 حرفاً)؟", "a": "11 × 10 = 110 حسنة", "so": "11 xaraf × 10 xasanaad = 110 ajir.", "speak": "مئة وعشر حسنات."},
            {"q": "كم حسنة في قراءة ﴿اللَّهُ الصَّمَدُ﴾ (9 أحرف)؟", "a": "9 × 10 = 90 حسنة", "so": "9 xaraf × 10 xasanaad = 90 ajir.", "speak": "تسعون حسنة."}
        ],
        "practice": [
            {"q": "تكون ليلة القدر في شهر:", "opts": ["محرم", "رمضان", "شوال"], "ans": 1, "exp": "ليلة القدر تكون في العشر الأواخر من شهر رمضان."},
            {"q": "ليلة القدر خيرٌ من:", "opts": ["ألف يوم", "ألف شهر", "ألف سنة"], "ans": 1, "exp": "قال تعالى: ﴿لَيْلَةُ الْقَدْرِ خَيْرٌ مِّنْ أَلْفِ شَهْرٍ﴾."},
            {"q": "المقصود بـ (الروح) في سورة القدر:", "opts": ["جبريل عليه السلام", "ميكائيل عليه السلام", "إسرافيل عليه السلام"], "ans": 0, "exp": "الروح هو جبريل عليه السلام."},
            {"q": "أم السيدة فاطمة رضي الله عنها هي:", "opts": ["السيدة عائشة", "السيدة خديجة بنت خويلد", "السيدة حليمة"], "ans": 1, "exp": "أمها أم المؤمنين السيدة خديجة بنت خويلد رضي الله عنها."},
            {"q": "صلة قرابة السيدة فاطمة بالنبي محمد ﷺ هي:", "opts": ["أخته", "بنته", "زوجته"], "ans": 1, "exp": "السيدة فاطمة هي أصغر بنات النبي ﷺ."},
            {"q": "زوج السيدة فاطمة رضي الله عنها هو:", "opts": ["عمر بن الخطاب", "علي بن أبي طالب", "عثمان بن عفان"], "ans": 1, "exp": "زوجها علي بن أبي طالب رضي الله عنه."},
            {"q": "العمل الذي ورد ذكره في الحديث الشريف عن أجر الحروف هو:", "opts": ["تلاوة القرآن الكريم", "النوم", "اللعب"], "ans": 0, "exp": "تلاوة القرآن الكريم."},
            {"q": "معنى «بعشر أمثالها»:", "opts": ["تتضاعف الحسنة عشر مرات", "عشر خطوات", "عشر صفحات"], "ans": 0, "exp": "الحسنة الواحدة تتضاعف عشر مرات."},
            {"q": "احسب عدد الحسنات عند قراءة ﴿قُلْ هُوَ اللَّهُ أَحَدٌ﴾ (11 حرفاً):", "opts": ["11 حسنة", "110 حسنة", "100 حسنة"], "ans": 1, "exp": "11 حرفاً × 10 حسنات = 110 حسنة."},
            {"q": "من آداب تلاوة القرآن الكريم:", "opts": ["القراءة بسرعة", "الترتيل الحسن والإنصات", "الكلام أثناء القراءة"], "ans": 1, "exp": "من آداب التلاوة الترتيل الحسن والوضوء والإنصات."}
        ],
        "mock": [
            {"q": "صح أم خطأ: تبدأ ليلة القدر من غروب الشمس إلى طلوع الفجر.", "opts": ["صح ✓", "خطأ ✗"], "ans": 0, "exp": "صحيح!"},
            {"q": "صح أم خطأ: أستطيع إحياء ليلة القدر باللعب وإضاعة الوقت.", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "exp": "خطأ! تُحيا بالعبادة وقراءة القرآن والدعاء."},
            {"q": "من الليالي الفردية في العشر الأواخر من رمضان:", "opts": ["20 و 22", "21 و 23 و 25 و 27 و 29", "1 و 3 و 5"], "ans": 1, "exp": "الليالي الفردية في العشر الأواخر هي 21، 23، 25، 27، 29."},
            {"q": "بشّر النبي ﷺ السيدة فاطمة رضي الله عنها بأنها:", "opts": ["سيدة نساء أهل الجنة", "الأكبر سناً", "أفضل تاجرة"], "ans": 0, "exp": "سيدة نساء أهل الجنة."},
            {"q": "صح أم خطأ: السيدة فاطمة هي الابنة الوحيدة للنبي ﷺ.", "opts": ["صح ✓", "خطأ ✗"], "ans": 1, "exp": "خطأ، لها أخوات هن زينب ورقية وأم كلثوم."},
            {"q": "ما الذكر الذي علّمه النبي ﷺ للسيدة فاطمة بدلاً من خادم؟", "opts": ["سبحان الله 33، الحمد لله 33، الله أكبر 34", "الاستغفار فقط", "قراءة قصة"], "ans": 0, "exp": "التسبيح 33 والتحميد 33 والتكبير 34 قبل النوم."},
            {"q": "الماهر بالقرآن يكون يوم القيامة مع:", "opts": ["الملائكة في أعلى درجات الجنة", "النائمين", "المتكاسلين"], "ans": 0, "exp": "يكون مع السفرة الكرام البررة (الملائكة)."},
            {"q": "احسب عدد الحسنات في قراءة ﴿اللَّهُ الصَّمَدُ﴾ (9 أحرف):", "opts": ["90 حسنة", "9 حسنات", "900 حسنة"], "ans": 0, "exp": "9 × 10 = 90 حسنة."},
            {"q": "من هو الصحابي الذي قال عنه النبي ﷺ: «لقد أُوتيتَ مزماراً من مزامير آل داود»؟", "opts": ["أبو موسى الأشعري", "خالد بن الوليد", "بلال بن رباح"], "ans": 0, "exp": "أبو موسى الأشعري رضي الله عنه."},
            {"q": "صديقتك تحتاج مساعدة في الصف، كيف تقتدين بالسيدة فاطمة رضي الله عنها؟", "opts": ["أساعدها بلطف وأحترمها", "أتركها وحدها", "أسخر منها"], "ans": 0, "exp": "الاقتداء بالسيدة فاطمة في اللطف ومساعدة الآخرين."}
        ]
    }
]

DATE_SHEET = [
    {"date": "14/01/27", "day": "Thursday", "subject": "Arabic (A) — اللغة العربية", "id": "arabic"},
    {"date": "15/01/27", "day": "Friday", "subject": "UAE SST (A) — الدراسات الاجتماعية", "id": "sst"},
    {"date": "18/01/27", "day": "Monday", "subject": "Mathematics", "id": "math"},
    {"date": "19/01/27", "day": "Tuesday", "subject": "French (Second Language)", "id": "french"},
    {"date": "20/01/27", "day": "Wednesday", "subject": "Computer Science", "id": "cs"},
    {"date": "21/01/27", "day": "Thursday", "subject": "Islamic Education (A) — التربية الإسلامية", "id": "islamic"},
    {"date": "22/01/27", "day": "Friday", "subject": "English", "id": "english"},
    {"date": "25/01/27", "day": "Monday", "subject": "Science", "id": "science"},
]


def build_audio_manifest() -> list:
    manifest = list(NOTE_AUDIO_CLIPS)
    for s in SUBJECTS:
        for i, fc in enumerate(s["flashcards"]):
            key = f"fc_{s['id']}_{i}"
            fc["audioKey"] = key
            manifest.append({
                "key": key,
                "voice": s["voice"],
                "text": fc.get("speak") or fc["a"],
            })
    return manifest


def validate_data() -> None:
    assert len(SUBJECTS) == 8, "Expected 8 subjects"
    for s in SUBJECTS:
        assert len(s["flashcards"]) >= 10, f"{s['id']} needs >=10 flashcards"
        for i, fc in enumerate(s["flashcards"]):
            assert fc.get("so", "").strip(), f"{s['id']} flashcard[{i}] missing Somali explanation"
            assert fc.get("audioKey", "").strip(), f"{s['id']} flashcard[{i}] missing audioKey"
        assert len(s["practice"]) == 10, f"{s['id']} needs 10 practice questions"
        assert len(s["mock"]) == 10, f"{s['id']} needs 10 mock questions"
        for qset_name in ("practice", "mock"):
            for idx, q in enumerate(s[qset_name]):
                assert q["q"].strip(), f"{s['id']} {qset_name}[{idx}] empty question"
                assert 0 <= q["ans"] < len(q["opts"]), f"{s['id']} {qset_name}[{idx}] invalid ans"
                assert q["exp"].strip(), f"{s['id']} {qset_name}[{idx}] empty explanation"


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Grade 2 Exam Studio — Jan 2027</title>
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
/* Somali explanation badges */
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
  background: rgba(255,255,255,0.95);
  backdrop-filter: blur(8px);
  border-bottom: 2px solid var(--border);
  padding: 10px 16px;
}
.topbar-inner {
  max-width: 1080px;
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
  font-size: 1.15rem;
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
  font-size: 0.86rem;
  color: var(--text);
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
  max-width: 1080px;
  margin: 0 auto;
  padding: 18px 16px 48px 16px;
}

/* Hero & Filters */
.hero-card {
  background: var(--card);
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  border-radius: 18px;
  padding: 16px 20px;
  margin-bottom: 18px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}
.hero-title {
  margin: 0 0 4px 0;
  font-size: 1.35rem;
  font-weight: 800;
}
.hero-sub {
  margin: 0;
  color: var(--muted);
  font-size: 0.96rem;
}
.progress-wrap {
  min-width: 240px;
  flex: 0 1 320px;
}
.progress-track {
  height: 14px;
  background: #E2E8F0;
  border-radius: 999px;
  overflow: hidden;
  margin-top: 6px;
}
.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #F59E0B, #10B981);
  width: 0%;
  transition: width 0.35s ease;
}

.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}
.filter-pill {
  padding: 8px 15px;
  border-radius: 999px;
  background: #fff;
  border: 2px solid var(--border);
  font-weight: 700;
  font-size: 0.92rem;
  color: var(--muted);
}
.filter-pill.active {
  background: #1E293B;
  border-color: #1E293B;
  color: #fff;
}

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
.subj-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(15, 23, 42, 0.08);
}
.subj-card.is-rtl {
  direction: rtl;
  text-align: right;
  font-family: var(--font-rtl);
}
.subj-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.subj-date {
  font-size: 0.78rem;
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 999px;
}
.subj-name {
  font-size: 1.15rem;
  font-weight: 800;
  margin: 0;
}
.subj-sub {
  font-size: 0.88rem;
  color: var(--muted);
  margin: 2px 0 0 0;
}
.subj-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 8px;
  border-top: 1px dashed var(--border);
  font-size: 0.86rem;
  font-weight: 700;
}
.stars-row { letter-spacing: 2px; font-size: 1rem; }

/* Subject Workspace */
.workspace.rtl {
  direction: rtl;
  text-align: right;
  font-family: var(--font-rtl);
  line-height: 1.75;
}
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
  font-size: 0.95rem;
}
.tabs-bar {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin-bottom: 16px;
}
@media (max-width: 680px) {
  .tabs-bar { grid-template-columns: repeat(2, 1fr); }
}
.tab-btn {
  min-height: 48px;
  padding: 10px 12px;
  border-radius: 14px;
  background: #fff;
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  font-weight: 800;
  font-size: 0.96rem;
  color: var(--muted);
}
.tab-btn.active {
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
}

/* Notes & Widgets */
.notes-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
  gap: 14px;
}
.note-card, .widget-box, .quran-card {
  background: var(--card);
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  border-radius: 16px;
  padding: 15px 18px;
}
.note-card h3, .widget-box h3 {
  margin: 0 0 8px 0;
  font-size: 1.08rem;
  border-bottom: 1.5px dashed var(--border);
  padding-bottom: 5px;
}
.note-card ul, .note-card ol { margin: 4px 0 0 0; padding-inline-start: 20px; }
.note-card li { margin-bottom: 6px; }
.quran-card {
  background: #F0FDF4;
  border-color: #86EFAC;
  text-align: center;
  margin-bottom: 14px;
  line-height: 2.1;
}
.widget-box { margin-top: 14px; }
.mini-table { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
.mini-table th, .mini-table td { border: 1px solid var(--border); padding: 5px 7px; text-align: left; }
.mini-table th { background: #F8FAFC; }
.mini-speak {
  background: #F1F5F9;
  border: 1px solid #CBD5E1;
  border-radius: 8px;
  padding: 2px 8px;
  font-size: 0.8rem;
  font-weight: 700;
}
.mini-speak:hover { background: #E2E8F0; }
.times-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(76px, 1fr));
  gap: 6px;
  margin-top: 8px;
}
.times-btn {
  padding: 8px 4px;
  border-radius: 10px;
  border: 1.5px solid #BFDBFE;
  background: #EFF6FF;
  font-weight: 800;
  color: #1E3A8A;
}
.times-btn.selected {
  background: #2563EB;
  color: #fff;
  border-color: #1D4ED8;
}
.times-preview {
  margin-top: 10px;
  padding: 10px 14px;
  border-radius: 12px;
  background: #F8FAFC;
  border: 1.5px dashed #94A3B8;
  font-weight: 700;
  text-align: center;
}

/* Flashcards */
.fc-wrap {
  max-width: 660px;
  margin: 0 auto;
}
.fc-status {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 700;
  margin-bottom: 10px;
}
.fc-stage {
  perspective: 1000px;
  margin-bottom: 14px;
}
.fc-card {
  position: relative;
  min-height: 260px;
  transform-style: preserve-3d;
  transition: transform 0.45s cubic-bezier(.2,.8,.2,1);
  cursor: pointer;
}
.fc-card.flipped { transform: rotateY(180deg); }
.fc-face {
  position: absolute;
  inset: 0;
  backface-visibility: hidden;
  background: #fff;
  border: 2.5px solid var(--accent);
  border-bottom-width: 6px;
  border-radius: 20px;
  padding: 22px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}
.fc-back {
  transform: rotateY(180deg);
  background: var(--accent-soft);
}
.fc-label {
  font-size: 0.82rem;
  font-weight: 800;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 8px;
}
.fc-text {
  font-size: 1.24rem;
  font-weight: 800;
}
.fc-controls {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 8px;
}
.action-btn {
  min-height: 46px;
  padding: 10px 16px;
  border-radius: 13px;
  font-weight: 800;
  font-size: 0.95rem;
  border: 2px solid var(--border);
  border-bottom-width: 4px;
  background: #fff;
  color: var(--text);
}
.action-btn.primary {
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
}
.action-btn.good {
  background: #16A34A;
  border-color: #15803D;
  color: #fff;
}

/* Practice & Mock Quiz */
.quiz-box {
  max-width: 720px;
  margin: 0 auto;
  background: #fff;
  border: 2px solid var(--border);
  border-bottom-width: 5px;
  border-radius: 20px;
  padding: 20px;
}
.q-nav-dots {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}
.q-dot {
  width: 32px;
  height: 32px;
  border-radius: 10px;
  border: 1.5px solid #CBD5E1;
  font-weight: 800;
  background: #F8FAFC;
}
.q-dot.current { border-color: var(--accent); background: var(--accent); color: #fff; }
.q-dot.answered { background: #DBEAFE; border-color: #60A5FA; }
.q-dot.right { background: var(--good-bg); border-color: var(--good); color: #166534; }
.q-dot.wrong { background: var(--bad-bg); border-color: var(--bad); color: #991B1B; }

.q-prompt {
  font-size: 1.22rem;
  font-weight: 800;
  margin-bottom: 14px;
}
.opts-list {
  display: grid;
  gap: 10px;
}
.opt-btn {
  min-height: 50px;
  padding: 12px 16px;
  border-radius: 14px;
  border: 2px solid #CBD5E1;
  border-bottom-width: 4px;
  background: #F8FAFC;
  font-size: 1.02rem;
  font-weight: 700;
  text-align: inherit;
  color: var(--text);
}
.opt-btn:hover { background: #F1F5F9; }
.opt-btn.selected { border-color: var(--accent); background: var(--accent-soft); }
.opt-btn.correct { border-color: var(--good); background: var(--good-bg); color: #14532D; }
.opt-btn.wrong { border-color: var(--bad); background: var(--bad-bg); color: #7F1D1D; }

.feedback-banner {
  margin-top: 14px;
  padding: 12px 14px;
  border-radius: 14px;
  font-weight: 700;
}
.feedback-banner.good { background: var(--good-bg); border: 1.5px solid var(--good); color: #14532D; }
.feedback-banner.bad { background: var(--bad-bg); border: 1.5px solid var(--bad); color: #7F1D1D; }

.quiz-footer {
  margin-top: 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.review-item {
  border: 1.5px solid var(--border);
  border-radius: 12px;
  padding: 10px 12px;
  margin-top: 8px;
}

/* Modal */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.5);
  z-index: 60;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 16px;
}
.modal-backdrop.open { display: flex; }
.modal-card {
  background: #fff;
  border-radius: 20px;
  border: 2px solid var(--border);
  max-width: 640px;
  width: 100%;
  max-height: 88vh;
  overflow-y: auto;
  padding: 20px;
}

#confetti-canvas {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 80;
}
</style>
</head>
<body>

<canvas id="confetti-canvas"></canvas>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand" onclick="goHome()" style="cursor:pointer;">
      <span class="brand-badge">G2</span>
      <span>Grade 2 Exam Studio &mdash; Jan 2027</span>
    </div>
    <div class="top-actions">
      <button class="chip-btn" onclick="editName()" id="name-chip">👤 Student</button>
      <span class="chip-btn star-pill" id="stars-badge">⭐ 0 / 24</span>
      <button class="chip-btn so-on" onclick="toggleSomali()" id="somali-btn">🇸🇴 Somali: ON</button>
      <button class="chip-btn" onclick="toggleSpeed()" id="speed-btn">🐇 1.0x</button>
      <button class="chip-btn" onclick="toggleSound()" id="sound-btn">🔊 Sound On</button>
      <button class="chip-btn" onclick="openSchedule()">📅 Date Sheet</button>
    </div>
  </div>
</header>

<main class="container" id="app-root"></main>

<div class="modal-backdrop" id="schedule-modal" onclick="if(event.target===this) closeSchedule()">
  <div class="modal-card">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
      <h2 style="margin:0;">📅 Primary Monthly Test Date Sheet (Jan 2027)</h2>
      <button class="chip-btn" onclick="closeSchedule()">✕ Close</button>
    </div>
    <table class="mini-table">
      <thead><tr><th>Date &amp; Day</th><th>Grade 2 Subject</th><th>Action</th></tr></thead>
      <tbody id="schedule-tbody"></tbody>
    </table>
  </div>
</div>

<script>
const SUBJECTS = __SUBJECTS_JSON__;
const DATE_SHEET = __DATE_SHEET_JSON__;
const CLIP_TEXTS = __CLIP_TEXTS_JSON__;
const STORAGE_KEY = "g2_exam_studio_2027_v1";

const DEFAULT_STATE = {
  studentName: "Student",
  soundOn: true,
  somaliOn: true,
  slowSpeech: false,
  filter: "all",
  stars: {},
  bestScores: {},
  knownCards: {}
};

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return structuredClone(DEFAULT_STATE);
    const parsed = JSON.parse(raw);
    return { ...structuredClone(DEFAULT_STATE), ...parsed };
  } catch (e) {
    return structuredClone(DEFAULT_STATE);
  }
}

function saveState() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch (e) {}
}

let state = loadState();
let currentSubjectId = null;
let currentTab = "notes";
let fcIndex = 0;
let fcFlipped = false;
let fcOrder = [];
let prIndex = 0;
let prSelected = null;
let prScore = 0;
let prAnswers = {};
let mkIndex = 0;
let mkAnswers = {};
let mkSubmitted = false;
let mkSeconds = 0;
let mkTimer = null;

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
  try {
    if ("speechSynthesis" in window) {
      cachedVoices = window.speechSynthesis.getVoices() || [];
    }
  } catch (e) {}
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
  const preferredByLang = {
    en: ["Google US English", "Google UK English Female", "Ava", "Zoe", "Siri", "Samantha", "Daniel"],
    fr: ["Google français", "Amélie", "Audrey", "Siri", "Thomas"],
    ar: ["Google", "Laila", "Mariam", "Fatima", "Siri", "Majed", "Maged", "Tarik"]
  };
  const prefs = preferredByLang[base] || [];
  for (const p of prefs) {
    const found = matches.find(v => v.name.includes(p));
    if (found) return found;
  }
  return matches[0] || null;
}

function stopAllSpeech() {
  if (activeAudio) {
    try {
      activeAudio.pause();
      activeAudio.currentTime = 0;
    } catch (e) {}
    activeAudio = null;
  }
  try {
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
  } catch (e) {}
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
  if (!audioKey) {
    speakFallback(fbText, fbLang);
    return;
  }
  try {
    const audio = new Audio("audio/" + audioKey + ".mp3");
    audio.playbackRate = state.slowSpeech ? 0.82 : 1.0;
    activeAudio = audio;
    audio.onerror = () => speakFallback(fbText, fbLang);
    const p = audio.play();
    if (p && typeof p.catch === "function") {
      p.catch(() => speakFallback(fbText, fbLang));
    }
  } catch (e) {
    speakFallback(fbText, fbLang);
  }
}

// Web Audio API Sound Synthesizer for Quiz Chimes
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
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    if (isGood) {
      osc.type = "sine";
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.14);
      gain.gain.setValueAtTime(0.14, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.28);
      osc.start(now);
      osc.stop(now + 0.28);
    } else {
      osc.type = "triangle";
      osc.frequency.setValueAtTime(240, now);
      osc.frequency.exponentialRampToValueAtTime(170, now + 0.18);
      gain.gain.setValueAtTime(0.12, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      osc.start(now);
      osc.stop(now + 0.22);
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
    x: Math.random() * canvas.width,
    y: -20 - Math.random() * 140,
    vx: (Math.random() - 0.5) * 4,
    vy: 3 + Math.random() * 4,
    size: 6 + Math.random() * 6,
    color: colors[Math.floor(Math.random() * colors.length)],
    rot: Math.random() * 360
  }));
  let frames = 0;
  function tick() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (const p of pieces) {
      p.x += p.vx; p.y += p.vy; p.rot += 6;
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.rotate(p.rot * Math.PI / 180);
      ctx.fillStyle = p.color;
      ctx.fillRect(-p.size/2, -p.size/2, p.size, p.size * 0.6);
      ctx.restore();
    }
    frames++;
    if (frames < 120) requestAnimationFrame(tick);
    else ctx.clearRect(0, 0, canvas.width, canvas.height);
  }
  tick();
}

function getStarsCount() {
  let total = 0;
  for (const s of SUBJECTS) {
    const st = state.stars[s.id] || {};
    if (st.fc) total++;
    if (st.pr) total++;
    if (st.mk) total++;
  }
  return total;
}

function awardStar(subjId, kind) {
  if (!state.stars[subjId]) state.stars[subjId] = {};
  state.stars[subjId][kind] = true;
  saveState();
  updateTopBar();
}

function updateTopBar() {
  document.getElementById("name-chip").textContent = "👤 " + (state.studentName || "Student");
  document.getElementById("stars-badge").textContent = "⭐ " + getStarsCount() + " / 24";
  document.getElementById("sound-btn").textContent = state.soundOn ? "🔊 Sound On" : "🔇 Muted";
  const soBtn = document.getElementById("somali-btn");
  soBtn.textContent = state.somaliOn ? "🇸🇴 Somali: ON" : "🇸🇴 Somali: OFF";
  soBtn.classList.toggle("so-on", !!state.somaliOn);
  document.body.classList.toggle("hide-somali", !state.somaliOn);
  document.getElementById("speed-btn").textContent = state.slowSpeech ? "🐢 0.8x" : "🐇 1.0x";
}

function editName() {
  const n = prompt("Enter student's name:", state.studentName || "Student");
  if (n !== null && n.trim()) {
    state.studentName = n.trim();
    saveState();
    updateTopBar();
    render();
  }
}

function toggleSomali() {
  state.somaliOn = !state.somaliOn;
  saveState();
  updateTopBar();
}

function toggleSpeed() {
  state.slowSpeech = !state.slowSpeech;
  saveState();
  updateTopBar();
}

function toggleSound() {
  state.soundOn = !state.soundOn;
  saveState();
  updateTopBar();
}

function openSchedule() {
  const tbody = document.getElementById("schedule-tbody");
  tbody.innerHTML = DATE_SHEET.map(r => `
    <tr>
      <td><strong>${r.date}</strong><br><span style="color:#64748B;font-size:0.82rem;">${r.day}</span></td>
      <td><strong>${r.subject}</strong></td>
      <td><button class="chip-btn" onclick="closeSchedule(); openSubject('${r.id}')">Study &rarr;</button></td>
    </tr>
  `).join("");
  document.getElementById("schedule-modal").classList.add("open");
}

function closeSchedule() {
  document.getElementById("schedule-modal").classList.remove("open");
}

function setFilter(f) {
  state.filter = f;
  saveState();
  render();
}

function goHome() {
  stopMockTimer();
  stopAllSpeech();
  currentSubjectId = null;
  render();
}

function openSubject(id) {
  stopMockTimer();
  stopAllSpeech();
  currentSubjectId = id;
  currentTab = "notes";
  resetSubjectSession(id);
  render();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function resetSubjectSession(id) {
  const subj = SUBJECTS.find(s => s.id === id);
  fcIndex = 0;
  fcFlipped = false;
  fcOrder = subj.flashcards.map((_, i) => i);
  prIndex = 0; prSelected = null; prScore = 0; prAnswers = {};
  mkIndex = 0; mkAnswers = {}; mkSubmitted = false; mkSeconds = 0;
}

function switchTab(tab) {
  stopMockTimer();
  stopAllSpeech();
  currentTab = tab;
  if (tab === "mock" && !mkSubmitted) startMockTimer();
  render();
}

function startMockTimer() {
  stopMockTimer();
  mkTimer = setInterval(() => {
    mkSeconds++;
    const el = document.getElementById("mock-timer-el");
    if (el) {
      const m = String(Math.floor(mkSeconds / 60)).padStart(2, "0");
      const s = String(mkSeconds % 60).padStart(2, "0");
      el.textContent = "⏱ " + m + ":" + s;
    }
  }, 1000);
}

function stopMockTimer() {
  if (mkTimer) { clearInterval(mkTimer); mkTimer = null; }
}

function renderHome() {
  const totalStars = getStarsCount();
  const pct = Math.round((totalStars / 24) * 100);
  let list = [...SUBJECTS];
  if (state.filter === "en") list = list.filter(s => s.part === "en");
  else if (state.filter === "ar") list = list.filter(s => s.part === "ar");
  else if (state.filter === "exam") list.sort((a, b) => a.examOrder - b.examOrder);

  const root = document.getElementById("app-root");
  root.innerHTML = `
    <div class="hero-card">
      <div>
        <h1 class="hero-title">Marhaba, ${escapeHtml(state.studentName)}! Ready for January Exams? 🚀</h1>
        <p class="hero-sub">Pick any subject: read Quick Notes (with 🇸🇴 Somali help), listen with natural voices, flip Flashcards, and earn all 24 Stars!</p>
      </div>
      <div class="progress-wrap">
        <div style="display:flex; justify-content:space-between; font-weight:800; font-size:0.9rem;">
          <span>Overall Mastery</span>
          <span>${totalStars} / 24 ⭐ (${pct}%)</span>
        </div>
        <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
      </div>
    </div>

    <div class="filter-bar">
      <button class="filter-pill ${state.filter==='all'?'active':''}" onclick="setFilter('all')">All Subjects (8)</button>
      <button class="filter-pill ${state.filter==='en'?'active':''}" onclick="setFilter('en')">English &amp; French (5)</button>
      <button class="filter-pill ${state.filter==='ar'?'active':''}" onclick="setFilter('ar')">العربية — Track A (3)</button>
      <button class="filter-pill ${state.filter==='exam'?'active':''}" onclick="setFilter('exam')">📅 Exam Order (14 Jan &rarr; 25 Jan)</button>
    </div>

    <div class="subjects-grid">
      ${list.map(s => {
        const st = state.stars[s.id] || {};
        const best = state.bestScores[s.id];
        const starIcons = (st.fc ? "⭐" : "☆") + (st.pr ? "⭐" : "☆") + (st.mk ? "⭐" : "☆");
        const bestText = best !== undefined ? (s.rtl ? `أفضل درجة: ${best}/20` : `Best Mock: ${best}/20`) : (s.rtl ? "لم يُحل الاختبار بعد" : "Mock: --/20");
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
              <span class="stars-row" title="Flashcards / Practice / Mock">${starIcons}</span>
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
      tabs: { notes: "📖 المراجعة السريعة", flashcards: "🃏 بطاقات المراجعة", practice: "🎯 تدريب تفاعلي", mock: "🏆 اختبار تجريبي (20)" },
      flipHint: "اضغط على البطاقة لقلبها",
      qLabel: "السؤال",
      aLabel: "الإجابة",
      prev: "السابق",
      next: "التالي",
      flip: "اقلب البطاقة",
      listen: "🔊 استمع",
      know: "✓ أعرفها!",
      knownDone: "✓ محفوظة",
      shuffle: "🔀 خلط",
      correctMsg: "أحسنت! إجابة صحيحة 🌟",
      wrongMsg: "حاول تذكّر المعلومة! الإجابة الصحيحة موضّحة أدناه:",
      finishPr: "إنهاء التدريب",
      prDoneTitle: "عمل رائع! أنهيت التدريب التفاعلي! 🎉",
      retry: "إعادة المحاولة",
      submitMock: "تسليم الاختبار التجريبي",
      mockDoneTitle: "نتيجة الاختبار التجريبي",
      mockStarYes: "⭐ حصلتَ على نجمة الاختبار التجريبي!",
      mockStarNo: "واصل التدريب ثم حاول مجدداً للحصول على النجمة (14+/20)!",
      yourAns: "إجابتك:",
      correctAns: "الإجابة الصحيحة:",
      reviewTitle: "مراجعة الإجابات"
    };
  }
  return {
    back: "← All Subjects",
    tabs: { notes: "📖 Quick Notes", flashcards: "🃏 Flashcards", practice: "🎯 Practice Quiz", mock: "🏆 Mock Exam (20)" },
    flipHint: "Tap card or press Space to flip",
    qLabel: "Question",
    aLabel: "Answer",
    prev: "Previous",
    next: "Next",
    flip: "Flip Card",
    listen: "🔊 Listen",
    know: "✓ I Know It!",
    knownDone: "✓ Mastered",
    shuffle: "🔀 Shuffle",
    correctMsg: "Awesome! Correct answer 🌟",
    wrongMsg: "Good try! Here is the answer:",
    finishPr: "Finish Practice",
    prDoneTitle: "Great job! You completed the Practice Quiz! 🎉",
    retry: "Try Again",
    submitMock: "Submit Mock Exam",
    mockDoneTitle: "Mock Exam Result",
    mockStarYes: "⭐ Mock Exam Star Earned!",
    mockStarNo: "Keep practicing and try again to earn the Mock Star (14+/20)!",
    yourAns: "Your answer:",
    correctAns: "Correct:",
    reviewTitle: "Answer Review"
  };
}

function renderSubjectWorkspace(subj) {
  const L = labelsFor(subj);
  document.documentElement.style.setProperty("--accent", subj.color);
  document.documentElement.style.setProperty("--accent-soft", subj.softBg);

  let bodyHtml = "";
  if (currentTab === "notes") bodyHtml = subj.notesHtml;
  else if (currentTab === "flashcards") bodyHtml = renderFlashcards(subj, L);
  else if (currentTab === "practice") bodyHtml = renderPractice(subj, L);
  else if (currentTab === "mock") bodyHtml = renderMock(subj, L);

  const root = document.getElementById("app-root");
  root.innerHTML = `
    <div class="workspace ${subj.rtl ? 'rtl' : ''}" dir="${subj.rtl ? 'rtl' : 'ltr'}" lang="${subj.rtl ? 'ar' : 'en'}">
      <div class="ws-header" style="border-bottom-color:${subj.color};">
        <div style="display:flex; align-items:center; gap:12px;">
          ${subj.iconSvg}
          <div>
            <h1 style="margin:0; font-size:1.35rem;">${subj.title}</h1>
            <div style="color:#64748B; font-size:0.9rem; font-weight:700;">${subj.subtitle} &bull; ${subj.examDate}</div>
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

  if (currentTab === "notes" && subj.id === "math") initTimesWidget();
}

function initTimesWidget() {
  const grid = document.getElementById("times-grid");
  if (!grid) return;
  const facts = [];
  for (let a = 2; a <= 9; a++) {
    for (let b = 2; b <= 5; b++) facts.push([a, b]);
  }
  grid.innerHTML = facts.map(([a, b]) => `
    <button class="times-btn" onclick="showTimesFact(${a}, ${b}, this)">${a} &times; ${b}</button>
  `).join("");
}

function showTimesFact(a, b, btn) {
  document.querySelectorAll(".times-btn").forEach(el => el.classList.remove("selected"));
  if (btn) btn.classList.add("selected");
  const prod = a * b;
  const rep = Array.from({ length: a }, () => b).join(" + ");
  document.getElementById("times-preview").innerHTML = `
    <span style="font-size:1.25rem; color:#1D4ED8;">${a} &times; ${b} = ${prod}</span><br>
    <span>${a} groups of ${b} = ${rep} = ${prod}</span>
  `;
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

function renderFlashcards(subj, L) {
  const realIdx = fcOrder[fcIndex] ?? 0;
  const card = subj.flashcards[realIdx];
  const knownArr = state.knownCards[subj.id] || [];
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
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  fcIndex = (fcIndex + delta + subj.flashcards.length) % subj.flashcards.length;
  fcFlipped = false;
  render();
}
function speakCurrentCard() {
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  const card = subj.flashcards[fcOrder[fcIndex] ?? 0];
  playClip(card.audioKey, card.speak || card.a, subj.lang);
}
function markCardKnown(realIdx) {
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  if (!state.knownCards[subj.id]) state.knownCards[subj.id] = [];
  const arr = state.knownCards[subj.id];
  if (!arr.includes(realIdx)) {
    arr.push(realIdx);
    playTone(true);
    if (arr.length >= subj.flashcards.length) {
      awardStar(subj.id, "fc");
      launchConfetti();
    }
    saveState();
  }
  moveCard(1);
}
function shuffleCards() {
  stopAllSpeech();
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  fcOrder = subj.flashcards.map((_, i) => i).sort(() => Math.random() - 0.5);
  fcIndex = 0; fcFlipped = false;
  render();
}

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
      ${answered ? `
        <div class="feedback-banner ${isRight ? 'good' : 'bad'}">
          <div>${isRight ? L.correctMsg : L.wrongMsg}</div>
          <div style="font-weight:600; margin-top:4px;">${escapeHtml(q.exp)}</div>
        </div>
      ` : ""}
      <div class="quiz-footer">
        <span style="font-weight:700;">${subj.rtl ? `النقاط: ${prScore} / ${total}` : `Score: ${prScore} / ${total}`}</span>
        ${answered ? `<button class="action-btn primary" onclick="nextPractice()">${prIndex === total - 1 ? L.finishPr : L.next}</button>` : ""}
      </div>
    </div>
  `;
}

function answerPractice(idx) {
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  const q = subj.practice[prIndex];
  prSelected = idx;
  const ok = idx === q.ans;
  prAnswers[prIndex] = ok;
  if (ok) prScore++;
  playTone(ok);
  render();
}
function nextPractice() {
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  prIndex++;
  prSelected = null;
  if (prIndex >= subj.practice.length) {
    awardStar(subj.id, "pr");
    launchConfetti();
  }
  render();
}
function restartPractice() {
  prIndex = 0; prSelected = null; prScore = 0; prAnswers = {};
  render();
}

function renderMock(subj, L) {
  const totalQ = subj.mock.length;
  if (mkSubmitted) {
    let correctCount = 0;
    subj.mock.forEach((q, i) => { if (mkAnswers[i] === q.ans) correctCount++; });
    const marks = correctCount * 2;
    return `
      <div class="quiz-box">
        <div style="text-align:center; padding-bottom:12px; border-bottom:2px dashed var(--border);">
          <h2 style="margin:0 0 6px 0;">${L.mockDoneTitle}</h2>
          <div style="font-size:2rem; font-weight:900; color:${subj.color};">${marks} / 20</div>
          <p style="margin:4px 0 12px 0; font-weight:700;">${marks >= 14 ? L.mockStarYes : L.mockStarNo}</p>
          <button class="action-btn primary" onclick="restartMock()">${L.retry}</button>
        </div>
        <h3 style="margin:14px 0 6px 0;">${L.reviewTitle}</h3>
        ${subj.mock.map((q, i) => {
          const picked = mkAnswers[i];
          const ok = picked === q.ans;
          return `
            <div class="review-item" style="background:${ok ? '#F0FDF4' : '#FEF2F2'}; border-color:${ok ? '#86EFAC' : '#FCA5A5'};">
              <div style="font-weight:800;">${i+1}. ${escapeHtml(q.q)} (${ok ? '2/2' : '0/2'})</div>
              <div>${L.yourAns} <strong>${picked !== undefined ? escapeHtml(q.opts[picked]) : '—'}</strong> &bull; ${L.correctAns} <strong>${escapeHtml(q.opts[q.ans])}</strong></div>
              <div style="font-size:0.88rem; color:#475569;">${escapeHtml(q.exp)}</div>
            </div>
          `;
        }).join("")}
      </div>
    `;
  }

  const q = subj.mock[mkIndex];
  const answeredCount = Object.keys(mkAnswers).length;
  const m = String(Math.floor(mkSeconds / 60)).padStart(2, "0");
  const s = String(mkSeconds % 60).padStart(2, "0");

  return `
    <div class="quiz-box">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px; font-weight:800;">
        <span>${subj.rtl ? `السؤال ${mkIndex+1} من ${totalQ} (درجتان)` : `Question ${mkIndex+1} of ${totalQ} (2 Marks)`}</span>
        <span id="mock-timer-el">⏱ ${m}:${s}</span>
      </div>
      <div class="q-nav-dots">
        ${subj.mock.map((_, i) => {
          let cls = "q-dot";
          if (i === mkIndex) cls += " current";
          else if (mkAnswers[i] !== undefined) cls += " answered";
          return `<button class="${cls}" onclick="jumpMock(${i})">${i+1}</button>`;
        }).join("")}
      </div>
      <div class="q-prompt">${mkIndex + 1}. ${escapeHtml(q.q)}</div>
      <div class="opts-list">
        ${q.opts.map((opt, i) => `
          <button class="opt-btn ${mkAnswers[mkIndex]===i?'selected':''}" onclick="pickMock(${i})">${escapeHtml(opt)}</button>
        `).join("")}
      </div>
      <div class="quiz-footer">
        <button class="action-btn" onclick="jumpMock(${Math.max(0, mkIndex - 1)})" ${mkIndex===0?'disabled':''}>${L.prev}</button>
        <div style="display:flex; gap:8px;">
          ${mkIndex < totalQ - 1 ? `<button class="action-btn primary" onclick="jumpMock(${mkIndex + 1})">${L.next}</button>` : ""}
          <button class="action-btn good" onclick="submitMock()">${L.submitMock} (${answeredCount}/${totalQ})</button>
        </div>
      </div>
    </div>
  `;
}

function pickMock(optIdx) {
  mkAnswers[mkIndex] = optIdx;
  playTone(true);
  render();
}
function jumpMock(idx) {
  mkIndex = idx;
  render();
}
function submitMock() {
  stopMockTimer();
  mkSubmitted = true;
  const subj = SUBJECTS.find(s => s.id === currentSubjectId);
  let correctCount = 0;
  subj.mock.forEach((q, i) => { if (mkAnswers[i] === q.ans) correctCount++; });
  const marks = correctCount * 2;
  const prevBest = state.bestScores[subj.id] || 0;
  if (marks >= prevBest) state.bestScores[subj.id] = marks;
  if (marks >= 14) awardStar(subj.id, "mk");
  if (marks >= 16) launchConfetti();
  saveState();
  render();
}
function restartMock() {
  mkIndex = 0; mkAnswers = {}; mkSubmitted = false; mkSeconds = 0;
  startMockTimer();
  render();
}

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
    const subj = SUBJECTS.find(s => s.id === currentSubjectId);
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
        for c in NOTE_AUDIO_CLIPS
    }
    html = (
        HTML_TEMPLATE
        .replace("__SUBJECTS_JSON__", json.dumps(SUBJECTS, ensure_ascii=False))
        .replace("__DATE_SHEET_JSON__", json.dumps(DATE_SHEET, ensure_ascii=False))
        .replace("__CLIP_TEXTS_JSON__", json.dumps(clip_texts, ensure_ascii=False))
    )
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {INDEX_HTML} ({INDEX_HTML.stat().st_size:,} bytes)")
    print(f"Wrote {AUDIO_MANIFEST} ({len(manifest)} clips)")


if __name__ == "__main__":
    main()
