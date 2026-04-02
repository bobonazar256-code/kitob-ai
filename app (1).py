import streamlit as st
import time
import random
from datetime import datetime, date

# ══════════════════════════════════════════════════════════════
# CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="KitobAI — Bilim Platformasi",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ══════════════════════════════════════════════════════════════
# CSS — WARM LUXURY THEME
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
  --gold:   #b8860b;
  --gold2:  #e8c878;
  --teal:   #1a5c52;
  --rose:   #8b2635;
  --lapis:  #1a3a6b;
  --ink:    #1a1209;
  --parch:  #fdf8f0;
  --cream:  #f5ede0;
  --border: rgba(184,134,11,0.22);
  --card:   #ffffff;
  --muted:  #8a7f74;
  --shadow: 0 2px 16px rgba(26,18,9,0.09);
}
html, body, [class*="css"] {
  font-family: 'DM Sans', sans-serif;
  background: var(--parch) !important;
  color: var(--ink) !important;
}
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

[data-testid="stSidebar"] {
  background: #1a1209 !important;
  border-right: none !important;
}
[data-testid="stSidebar"] * { color: var(--parch) !important; }
[data-testid="stSidebar"] .stButton > button {
  background: transparent !important;
  color: var(--parch) !important;
  border: 1px solid rgba(253,248,240,0.13) !important;
  border-radius: 10px !important;
  font-size: 0.88rem !important;
  text-align: left !important;
  padding: 0.55rem 1rem !important;
  width: 100% !important;
  transition: all 0.2s !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
  background: rgba(184,134,11,0.18) !important;
  border-color: var(--gold2) !important;
}

.stButton > button {
  background: linear-gradient(135deg,#b8860b,#e8c878) !important;
  color: #1a1209 !important;
  border: none !important;
  border-radius: 10px !important;
  font-weight: 600 !important;
  font-family: 'DM Sans', sans-serif !important;
  transition: all 0.25s !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 20px rgba(184,134,11,0.35) !important;
}

.kcard {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 1.4rem;
  margin: 0.6rem 0;
  box-shadow: var(--shadow);
  transition: all 0.25s;
}
.kcard:hover { transform: translateY(-2px); box-shadow: 0 8px 32px rgba(26,18,9,0.12); }
.kcard-gold { border-top: 4px solid var(--gold); }
.kcard-teal { border-top: 4px solid var(--teal); }
.kcard-rose { border-top: 4px solid var(--rose); }
.kcard-lapis{ border-top: 4px solid var(--lapis); }

.hero {
  background: linear-gradient(135deg,#1a1209 0%,#2a1a09 55%,#1a3a6b 100%);
  border-radius: 22px;
  padding: 2.5rem 2rem;
  margin-bottom: 1.5rem;
  position: relative;
  overflow: hidden;
}
.hero::before {
  content: '📚';
  position: absolute; right: -1rem; top: -1rem;
  font-size: 9rem; opacity: 0.04;
}
.hero-title {
  font-family: 'Cormorant Garamond', serif;
  font-size: 2.2rem; font-weight: 700;
  color: #fdf8f0; line-height: 1.2;
}
.hero-sub { color: rgba(253,248,240,0.68); font-size: 0.95rem; margin-top: 0.4rem; }

.badge {
  display: inline-block;
  padding: 0.22rem 0.7rem;
  border-radius: 20px;
  font-size: 0.73rem;
  font-weight: 600;
}
.bg-gold { background:#fef3db; color:#8b6508; border:1px solid #f0d89a; }
.bg-teal { background:#e8f5f3; color:#1a5c52; border:1px solid #b5ddd8; }
.bg-rose { background:#fce8ec; color:#8b2635; border:1px solid #f0b8c4; }
.bg-lapis{ background:#e8edf8; color:#1a3a6b; border:1px solid #b5c4e8; }
.bg-ink  { background:#e8e6e4; color:#1a1209; border:1px solid #ccc8c2; }

.section-h {
  font-family: 'Cormorant Garamond', serif;
  font-size: 1.7rem; font-weight: 700;
  color: var(--ink);
  padding-bottom: 0.45rem;
  border-bottom: 2px solid var(--border);
  margin: 1.4rem 0 1rem;
}

.bcard {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 15px;
  overflow: hidden;
  transition: all 0.25s;
  box-shadow: var(--shadow);
  height: 100%;
}
.bcard:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 36px rgba(26,18,9,0.15);
  border-color: var(--gold);
}
.bcard img { width:100%; height:190px; object-fit:cover; display:block; }
.bcard-body { padding: 0.9rem; }
.bcard-title {
  font-family: 'Cormorant Garamond', serif;
  font-size: 1rem; font-weight: 700; color: var(--ink);
  margin-bottom: 0.2rem; line-height: 1.3;
}
.bcard-author { font-size: 0.76rem; color: var(--muted); margin-bottom: 0.4rem; }
.bcard-stars { color: var(--gold); font-size: 0.82rem; }

.prog-bar { background:#e8ddd0; border-radius:8px; height:7px; overflow:hidden; margin:0.35rem 0; }
.prog-fill { height:100%; border-radius:8px; background:linear-gradient(90deg,#1a5c52,#3da08f); }

.lb-row {
  display:flex; align-items:center; gap:1rem;
  padding:0.7rem 1rem; border-radius:12px; margin:0.3rem 0;
  background:var(--card); border:1px solid var(--border);
  transition:all 0.2s;
}
.lb-row:hover { border-color:var(--gold); transform:translateX(3px); }
.lb-rank {
  font-family:'Cormorant Garamond',serif;
  font-size:1.3rem; font-weight:700; width:2rem; text-align:center;
}

.aplayer {
  background:var(--card); border:1px solid var(--border);
  border-radius:15px; padding:1.1rem 1.4rem;
  display:flex; align-items:center; gap:1rem;
  margin:0.45rem 0; box-shadow:var(--shadow); transition:all 0.2s;
}
.aplayer:hover { border-color:var(--teal); }
.aplayer img { width:58px; height:58px; border-radius:9px; object-fit:cover; flex-shrink:0; }
.wave {
  flex:1; height:34px; border-radius:5px;
  background:repeating-linear-gradient(90deg,#1a5c52 0px,#1a5c52 3px,transparent 3px,transparent 7px);
  opacity:0.3;
}

.sub-card {
  background:var(--card); border:2px solid var(--border);
  border-radius:20px; padding:2rem 1.4rem; text-align:center;
  position:relative; transition:all 0.25s; box-shadow:var(--shadow);
}
.sub-card:hover { transform:translateY(-4px); box-shadow:0 14px 40px rgba(26,18,9,0.15); }
.sub-card.popular { border-color:var(--gold); background:linear-gradient(160deg,#fffbf0,#fff8e8); }
.sub-popular-badge {
  position:absolute; top:-13px; left:50%; transform:translateX(-50%);
  background:linear-gradient(90deg,#b8860b,#e8c878); color:#1a1209;
  font-size:0.7rem; font-weight:700; padding:0.28rem 1.1rem;
  border-radius:20px; white-space:nowrap; letter-spacing:0.05em;
}
.sub-price {
  font-family:'Cormorant Garamond',serif;
  font-size:2.6rem; font-weight:700; color:var(--gold); line-height:1;
}
.sub-name { font-size:1.15rem; font-weight:700; color:var(--ink); margin:0.45rem 0; }
.sub-feat { font-size:0.8rem; color:var(--muted); margin:0.22rem 0; text-align:left; }
.sub-feat.yes { color:var(--teal); font-weight:500; }
.sub-feat.no  { color:#ccc; text-decoration:line-through; }

.chat-msg {
  background:var(--card); border:1px solid var(--border);
  border-radius:14px; padding:0.9rem 1.1rem;
  margin:0.5rem 0; transition:all 0.2s;
}
.chat-msg:hover { border-color:rgba(184,134,11,0.35); }
.chat-user-msg {
  background:linear-gradient(135deg,#1a3a6b,#2a5a9b);
  border:none; color:#fdf8f0;
}

.hist-card {
  background:var(--card); border:1px solid var(--border);
  border-radius:15px; overflow:hidden; transition:all 0.25s;
  box-shadow:var(--shadow); cursor:pointer;
}
.hist-card:hover { transform:translateY(-3px); box-shadow:0 10px 30px rgba(26,18,9,0.14); border-color:var(--gold); }
.hist-banner {
  height:90px; display:flex; align-items:center; justify-content:center;
  font-size:3rem; position:relative; overflow:hidden;
}
.hist-body { padding:0.9rem; }
.hist-name { font-family:'Cormorant Garamond',serif; font-size:1.05rem; font-weight:700; color:var(--ink); }
.hist-years { font-size:0.76rem; color:var(--gold); font-weight:600; margin:0.2rem 0; }
.hist-role { font-size:0.78rem; color:var(--muted); line-height:1.5; margin-bottom:0.5rem; }

.place-card {
  background:var(--card); border:1px solid var(--border);
  border-radius:15px; overflow:hidden; transition:all 0.25s; box-shadow:var(--shadow);
}
.place-card:hover { transform:translateY(-3px); box-shadow:0 10px 30px rgba(26,18,9,0.14); border-color:var(--gold); }
.place-img { height:130px; display:flex; align-items:center; justify-content:center; font-size:3.5rem; }
.place-body { padding:0.9rem; }
.place-name { font-family:'Cormorant Garamond',serif; font-size:1rem; font-weight:700; color:var(--ink); }
.place-city { font-size:0.75rem; color:var(--gold); font-weight:600; margin:0.2rem 0; }

.sl-card {
  background:linear-gradient(135deg,#e8f5f3,#f0faff);
  border:2px solid #3da08f; border-radius:18px;
  padding:1.3rem; text-align:center; transition:all 0.2s;
}
.sl-card:hover { transform:scale(1.04); }
.sl-emoji { font-size:3.2rem; line-height:1.2; }
.sl-word { font-weight:700; font-size:0.95rem; color:var(--ink); margin-top:0.3rem; }

.qa-box {
  background:var(--card); border-left:5px solid var(--teal);
  border-radius:15px; padding:1.4rem; margin:0.9rem 0; box-shadow:var(--shadow);
}
.qa-text {
  font-family:'Cormorant Garamond',serif;
  font-size:1.2rem; font-weight:600; color:var(--ink); line-height:1.5;
}

.notif {
  background:linear-gradient(135deg,rgba(184,134,11,0.08),rgba(26,58,107,0.08));
  border:1px solid rgba(184,134,11,0.28); border-radius:13px;
  padding:0.9rem 1.3rem; display:flex; align-items:center; gap:0.9rem; margin:0.8rem 0;
}

.kdiv {
  height:1px;
  background:linear-gradient(90deg,transparent,var(--border),transparent);
  margin:1.1rem 0;
}

.stTextInput input, .stSelectbox select, .stTextArea textarea {
  background:white !important;
  border:1.5px solid var(--border) !important;
  border-radius:10px !important;
  color:var(--ink) !important;
  font-family:'DM Sans',sans-serif !important;
}
.stTabs [data-baseweb="tab-highlight"] { background-color:var(--teal) !important; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# DATA
# ══════════════════════════════════════════════════════════════
BOOKS = {
    "shaxsiy_rivojlanish": [
        {"id":1,"title":"Atom Odatlar","author":"James Clear","rating":4.9,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1535115320i/40121378.jpg",
         "desc":"Kichik odatlar orqali hayotni o'zgartirish.","pages":320,"level":"Oson","free":True},
        {"id":2,"title":"7 Odatlar","author":"Stephen Covey","rating":4.8,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1421842784i/36072.jpg",
         "desc":"Samarali insonlarning 7 asosiy odati.","pages":381,"level":"O'rta","free":False},
        {"id":3,"title":"Kuch Qonuni","author":"Robert Greene","rating":4.7,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1348033362i/1303.jpg",
         "desc":"48 kuch qonuni va hayotda qo'llash.","pages":452,"level":"Qiyin","free":False},
    ],
    "biznes": [
        {"id":4,"title":"Noldan Milliardga","author":"Peter Thiel","rating":4.6,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1414347376i/18050143.jpg",
         "desc":"Startap va innovatsion biznes haqida.","pages":195,"level":"O'rta","free":True},
        {"id":5,"title":"Rich Dad Poor Dad","author":"Robert Kiyosaki","rating":4.7,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1388591665i/69571.jpg",
         "desc":"Moliyaviy savodxonlik va boy bo'lish.","pages":336,"level":"Oson","free":False},
        {"id":6,"title":"Think and Grow Rich","author":"Napoleon Hill","rating":4.8,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1463241782i/30186948.jpg",
         "desc":"Boylik va muvaffaqiyatga erishish.","pages":233,"level":"Oson","free":False},
    ],
    "psixologiya": [
        {"id":7,"title":"Thinking Fast and Slow","author":"Daniel Kahneman","rating":4.9,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1317793965i/11468377.jpg",
         "desc":"Tez va sekin fikrlash psixologiyasi.","pages":499,"level":"Qiyin","free":True},
        {"id":8,"title":"Inson Tabiatini Tushunish","author":"Alfred Adler","rating":4.5,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1388340786i/17234895.jpg",
         "desc":"Insonning ichki motivatsiyasi.","pages":280,"level":"O'rta","free":False},
    ],
    "dasturlash": [
        {"id":9,"title":"Clean Code","author":"Robert Martin","rating":4.8,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1436202607i/3735293.jpg",
         "desc":"Toza va professional kod yozish.","pages":431,"level":"O'rta","free":True},
        {"id":10,"title":"Python Crash Course","author":"Eric Matthes","rating":4.7,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1397540994i/23241059.jpg",
         "desc":"Python dasturlash tilini noldan o'rganish.","pages":560,"level":"Oson","free":False},
    ],
    "tarix": [
        {"id":11,"title":"Sapiens","author":"Yuval Noah Harari","rating":4.9,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1420585954i/23692271.jpg",
         "desc":"Insoniyat tarixi — qisqa va ajoyib.","pages":443,"level":"O'rta","free":True},
        {"id":12,"title":"Homo Deus","author":"Yuval Noah Harari","rating":4.7,
         "img":"https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1468760805i/31138556.jpg",
         "desc":"Insoniyatning kelajagi.","pages":449,"level":"Qiyin","free":False},
    ],
}

CAT = {
    "shaxsiy_rivojlanish": "🌱 Shaxsiy Rivojlanish",
    "biznes":              "💼 Biznes",
    "psixologiya":         "🧠 Psixologiya",
    "dasturlash":          "💻 Dasturlash",
    "tarix":               "🏛️ Tarix",
}

LEADERBOARD = [
    {"r":1,"n":"Aziz Karimov",       "s":2840,"b":24,"str":47,"badge":"👑"},
    {"r":2,"n":"Malika Yusupova",    "s":2650,"b":21,"str":39,"badge":"🥈"},
    {"r":3,"n":"Bobur Toshmatov",    "s":2410,"b":19,"str":31,"badge":"🥉"},
    {"r":4,"n":"Nilufar Rashidova",  "s":2180,"b":17,"str":28,"badge":"⭐"},
    {"r":5,"n":"Jamshid Holmatov",   "s":1990,"b":15,"str":22,"badge":"⭐"},
    {"r":6,"n":"Dilnoza Mirzayeva",  "s":1840,"b":14,"str":18,"badge":"📚"},
    {"r":7,"n":"Sardor Nazarov",     "s":1720,"b":13,"str":15,"badge":"📚"},
    {"r":8,"n":"Kamola Ergasheva",   "s":1580,"b":12,"str":12,"badge":"📚"},
    {"r":9,"n":"Ulugbek Sotvoldiyev","s":1440,"b":11,"str":10,"badge":"📚"},
    {"r":10,"n":"Barno Nishonova",   "s":1320,"b":10,"str":8, "badge":"📚"},
]

QUIZ = {
    "Atom Odatlar": [
        {"q":"'1% qoida' nimani anglatadi?",
         "opts":["Har kuni 1% yaxshilanish","1 soat kitob o'qish","1 odat shakllantirish","1 oy mashq"],
         "ans":0,"exp":"Har kuni 1% yaxshilanish yil oxirida 37x natija beradi (1.01^365 ≈ 37)."},
        {"q":"Odat siklining to'rt bosqichi?",
         "opts":["Istak, Harakat, Mukofot, Takror","Signal → Istak → Javob → Mukofot","Maqsad, Reja, Harakat, Natija","Ko'rish, Eshitish, Qilish, Takror"],
         "ans":1,"exp":"Signal → Istak → Javob → Mukofot — Odat Siklining asosi."},
        {"q":"Identitetga asoslangan odat tamoyili?",
         "opts":["Ko'proq mashq qilish","Kim bo'lmoqchilgingizdan boshlash","Natijaga e'tibor berish","Odat grafigi"],
         "ans":1,"exp":"'Qanday inson bo'lmoqchiman?' savoliga javob berib harakat qiling."},
    ],
    "Sapiens": [
        {"q":"'Kognitiv Inqilob' qachon sodir bo'lgan?",
         "opts":["70,000 yil avval","10,000 yil avval","500 yil avval","2 million yil avval"],
         "ans":0,"exp":"70,000 yil avval inson miyasida o'zgarish sodir bo'ldi."},
        {"q":"'Hayoliy tartib' tushunchasi nima?",
         "opts":["Tushlar olami","Umumiy e'tiqodlar: pul, qonun, davlat","Tabiat qonunlari","Din"],
         "ans":1,"exp":"Pul, qonun, davlat — inson xayolida mavjud bo'lgan umumiy e'tiqodlar."},
    ],
    "Rich Dad Poor Dad": [
        {"q":"Kiyosaki bo'yicha 'aktiv' nima?",
         "opts":["Uyingiz","Mashinangiz","Cho'ntakka pul soladigan narsa","Bank hisobi"],
         "ans":2,"exp":"Aktiv — cho'ntakka pul soladigan narsa. Uy (ipoteka bilan) — majburiyat."},
        {"q":"Moliyaviy erkinlikka qanday erishiladi?",
         "opts":["Ko'proq maosh","Aktivlar → passiv daromad","Bank krediti","Tejash"],
         "ans":1,"exp":"Passiv daromad xarajatlardan oshganda moliyaviy erkinlik kelib chiqadi."},
    ],
}

HIST_PERSONS = [
    {"name":"Amir Temur","years":"1336—1405","era":"Temuriylar","emoji":"⚔️",
     "bg":"linear-gradient(135deg,#3a1a0a,#8b4513)","role":"Sarkarda va imperiya asoschisi",
     "quote":"Agar bizning kuchimizga shubha qilsangiz, biz qurgan inshootlarga qarang.",
     "full":"Shahrisabzda tug'ilgan Temur 30 yil ichida ulkan imperiya barpo etdi — Hindistondan Yevropagacha. Samarqandni dunyoning poytaxtiga aylantirdi. Bibi-Xonim masjidi, Shoh-i-Zinda kabi buyuk inshootlar qurdirdi. 44 yil hukmronlik qildi.",
     "facts":["44 yil hukmronlik","25M km² hudud","1000+ qurilish","100+ harbiy yurish"]},
    {"name":"Mirzo Ulug'bek","years":"1394—1449","era":"Temuriylar","emoji":"🔭",
     "bg":"linear-gradient(135deg,#1a3a6b,#2a5a9b)","role":"Astronomchi va Samarqand hukmdori",
     "quote":"Din sultonlar qo'lida qurol, ammo ilm — abadiy.",
     "full":"Amir Temurning nabirasi. 1428 yilda Samarqandda ulkan observatoriya qurdi. 1018 yulduzning aniq koordinatalarini aniqladi. Trigonometriya bo'yicha asarlar yozdi. Samarqandda madrasa barpo etdi.",
     "facts":["1018 yulduz katalogi","Observatoriya (1428)","±1' aniqlik","10 yil tadqiqot"]},
    {"name":"Ibn Sino (Avicenna)","years":"980—1037","era":"Somoniylar","emoji":"📜",
     "bg":"linear-gradient(135deg,#1a5c52,#0a3a2a)","role":"Tabib, faylasuf, ensiklopedist",
     "quote":"Kasalni davolash — bu tabiatga yordam berish.",
     "full":"Buxoro yaqinida tug'ilgan. 'Tib qonunlari' asari 600 yil davomida Yevropa va Osiyoda tibbiyot darsligi bo'ldi. 450+ asar yozdi. 40+ fan sohasida tadqiqot olib bordi.",
     "facts":["450+ asar","600 yil Evropada","1M so'z ensiklopediya","40 fan sohasi"]},
    {"name":"Al-Xorazmiy","years":"780—850","era":"Abbosiylar","emoji":"🔢",
     "bg":"linear-gradient(135deg,#1a1a3a,#2a2a6b)","role":"Algebra va algoritmning otasi",
     "quote":"Raqamlar — koinotning tili.",
     "full":"Xorazmda tug'ilgan. 'Al-jabr' asaridan algebra so'zi, ismidan algoritm so'zi kelib chiqqan. Arab raqamlarini Evropaga tanishtirdi. Geografiya atlasi yaratdi.",
     "facts":["Algebra ixtirosi","Algoritm tushunchasi","Arab raqamlari","Geografiya atlasi"]},
    {"name":"Alisher Navoiy","years":"1441—1501","era":"Temuriylar","emoji":"📝",
     "bg":"linear-gradient(135deg,#8b2635,#5a1020)","role":"Shoir, o'zbek adabiyotining otasi",
     "quote":"Til — millatning ruhi, so'z — inson qalbining ko'zgusi.",
     "full":"Hirotda tug'ilgan. 'Xamsa' — besh ulkan doston. O'zbek adabiy tilini yaratdi. 30 yil davlat arbobi sifatida xizmat qildi. 50000+ misra she'r yozdi.",
     "facts":["5 ta ulkan doston","50000+ misra","30 yil vazir","O'zbek adabiyoti"]},
    {"name":"Al-Beruniy","years":"973—1048","era":"Somoniylar","emoji":"🌍",
     "bg":"linear-gradient(135deg,#8b6508,#5a3a08)","role":"Olim, geograf, matematik",
     "quote":"Bilim — insoniyatning eng qimmatli mulki.",
     "full":"Xorazmda tug'ilgan. Er dumaloq ekanini va Yer radiusini matematik yo'l bilan hisoblab chiqqan. 150+ ilmiy asar yozdi. Hindiston tarixi va madaniyati bo'yicha katta asar yaratdi.",
     "facts":["150+ ilmiy asar","Yer radusi (6371 km)","18 fan sohasi","1000 yil oldinda"]},
    {"name":"Ismoil Somoniy","years":"849—907","era":"Somoniylar","emoji":"👑",
     "bg":"linear-gradient(135deg,#1a3a6b,#0a2a5a)","role":"Somoniylar davlati asoschisi",
     "quote":"Adolat — davlatning poydevori.",
     "full":"Buxoroni poytaxt qilib mustaqil davlat barpo etdi. 38 yil hukmronlik qildi. Olimlarni himoya qildi. Savdo yo'llarini xavfsizlashtirdi. Oltin tangalar zarb ettirdi.",
     "facts":["892 yil mustaqillik","38 yil hukmronlik","100+ olim saroyda","Oltin tangalar"]},
    {"name":"Babur Mirzo","years":"1483—1530","era":"Temuriylar","emoji":"📖",
     "bg":"linear-gradient(135deg,#2a4a1a,#1a3a0a)","role":"Shoir va Boburiylar imperiyasi asoschisi",
     "quote":"Hayot — bir nafas, lekin abadiylikni his etish mumkin.",
     "full":"Farg'onada tug'ilgan Temuriylar avlodi. 1494 yilda Farg'ona xoni bo'ldi. 1526 yilda Hindistonda Boburiylar imperiyasini barpo etdi. 'Boburnoma' — jahon adabiyotining durdonasi.",
     "facts":["'Boburnoma' durdonasi","Hindistonda imperiya","1494 Farg'ona xoni","300 yil Boburiylar"]},
]

HIST_PLACES = [
    {"name":"Registon maydoni","city":"Samarqand","emoji":"🕌",
     "bg":"linear-gradient(135deg,#1a3a6b,#2a5a9b)",
     "desc":"Uch tomondan madrasalar bilan o'ralgan dunyo me'morchilik durdonasi.",
     "built":"1417—1660","unesco":True,
     "detail":"Ulug'bek (1417), Sher-Dor (1636) va Tillakori (1660) madrasalari. Dunyodagi eng yirik me'moriy ansambl. 35000 m² maydon."},
    {"name":"Bibi-Xonim masjidi","city":"Samarqand","emoji":"🏛️",
     "bg":"linear-gradient(135deg,#3a1a0a,#6b2a0a)",
     "desc":"Amir Temur qurdirgan — qurilish vaqtida dunyodagi eng katta masjid.",
     "built":"1399—1404","unesco":True,
     "detail":"200 ustakir, 95 fil ishlatilgan. Minora balandligi 41 metr. Amir Temurning sevimli xotiniga bag'ishlangan."},
    {"name":"Shoh-i-Zinda","city":"Samarqand","emoji":"✨",
     "bg":"linear-gradient(135deg,#1a5c52,#0a3a2a)",
     "desc":"XI—XV asrlarda qurilgan maqbaralar majmuasi — muqaddas ziyoratgoh.",
     "built":"XI—XV asr","unesco":True,
     "detail":"11 ta asosiy maqbara. Ko'k koshinlari va geometrik naqshlari bilan mashhur. 'Tirik Shoh' ma'nosini anglatadi."},
    {"name":"Ark qal'asi","city":"Buxoro","emoji":"🏰",
     "bg":"linear-gradient(135deg,#5a3a08,#8b6508)",
     "desc":"2500+ yillik qal'a — Buxoro hukmdorlarining asosiy qarorgohi.",
     "built":"2500+ yil","unesco":True,
     "detail":"Somoniylar, Mo'g'ullar, Shayboniylar hukmronlik qildi. 4 ga maydon. 1920 yil qisman vayron qilingan."},
    {"name":"Kalon Minorasi","city":"Buxoro","emoji":"🗼",
     "bg":"linear-gradient(135deg,#1a1a3a,#2a2a5a)",
     "desc":"1127 yilda qurilgan 47 m balandlikdagi minora — Mo'g'ul bosqinidan omon qolgan.",
     "built":"1127 yil","unesco":True,
     "detail":"Chingizxon bu minorani ko'rib hayron qoldi va buzmaslikni buyurdi. Spiral g'isht naqshlari noyob."},
    {"name":"Ichan-Qal'a","city":"Xiva","emoji":"🏘️",
     "bg":"linear-gradient(135deg,#2a4a1a,#4a6a2a)",
     "desc":"Xivaning qadimiy ichki shahri — O'zbekistonning birinchi UNESCO ob'yekti.",
     "built":"V asr","unesco":True,
     "detail":"1990 yilda UNESCO ro'yxatiga kiritildi. 26 ga maydon. Kalta Minor, Pahlavon Mahmud maqbarasi shu yerda."},
    {"name":"Fayoztepa monastiri","city":"Termiz","emoji":"🏺",
     "bg":"linear-gradient(135deg,#8b2635,#5a1020)",
     "desc":"II—III asrlarga oid budda monastiri — Kushon imperiyasi davri yodgorligi.",
     "built":"II—III asr","unesco":False,
     "detail":"Budda haykallari, freska va stupa topilgan. Termiz — O'zbekistonning eng qadimiy shahri (2500+ yil)."},
    {"name":"Shahrisabz tarixi","city":"Qashqadaryo","emoji":"🌟",
     "bg":"linear-gradient(135deg,#3a2a0a,#6b4a0a)",
     "desc":"Amir Temurning tug'ilgan shahri va Oq-Saroy saroyi joylashgan tarixiy markaz.",
     "built":"VII asr AV.M.","unesco":True,
     "detail":"Oq-Saroy saroyining ulkan darvoza qoldiqlari (38 m) saqlanib qolgan. 2000 yilda UNESCO ro'yxatiga kiritildi."},
]

TIMELINE = [
    {"y":"3000 AV.M.","n":"Qadimiy sivilizatsiyalar","d":"Zarafshon va Amudaryo vodiylarida birinchi shaharlar vujudga keldi.","tag":"Qadimiy"},
    {"y":"VI asr AV.M.","n":"Ahamoniylar bosqini","d":"Kir II So'g'diyona va Baqtriyani Fors imperiyasiga qo'shdi.","tag":"Fors"},
    {"y":"329 AV.M.","n":"Iskandar Zulqarnayn","d":"Makedoniyalik Iskandar Zarafshon vodiysi orqali keldi, Marakandani egalladi.","tag":"Ellinizm"},
    {"y":"I—IV asr","n":"Kushon imperiyasi","d":"Ipak yo'lining oltin davri. Budda, zardushtiylik va yunon madaniyatlari uyg'unlashdi.","tag":"Kushon"},
    {"y":"651 yil","n":"Islom dini tarqalishi","d":"Arab qo'shinlari O'rta Osiyoni zabt etdi. Islom dini va yozuvi kirib keldi.","tag":"Arab"},
    {"y":"875—999","n":"Somoniylar davlati","d":"Ibn Sino, al-Beruniy, al-Xorazmiy yashadi. Buxoro — islom olamining markazi.","tag":"Somoniy"},
    {"y":"1220","n":"Mo'g'ul bosqini","d":"Chingizxon Samarqand, Buxoro, Urganchni vayron qildi.","tag":"Mo'g'ul"},
    {"y":"1370—1405","n":"Amir Temur imperiyasi","d":"Ulkan imperiya. Samarqand rivojlandi. Bibi-Xonim, Shoh-i-Zinda qurildi.","tag":"Temuriy"},
    {"y":"1428","n":"Ulug'bek Observatoriyasi","d":"1018 yulduz katalogi yaratildi.","tag":"Fan"},
    {"y":"1500+","n":"Xonliklar davri","d":"Buxoro, Xiva, Qo'qon xonliklari tashkil etildi.","tag":"Xonlik"},
    {"y":"1865","n":"Rossiya bosqini","d":"Toshkent bosib olindi. 1876 yilga kelib butun hudud nazorat ostiga o'tdi.","tag":"Mustamlaka"},
    {"y":"1924","n":"O'zbek SSR","d":"Sovet Ittifoqi hududlarni milliy chegaralarga bo'ldi. O'zbek SSR tashkil etildi.","tag":"Sovet"},
    {"y":"1991","n":"Mustaqillik!","d":"1991 yil 1 sentabrda O'zbekiston Respublikasi mustaqilligini e'lon qildi.","tag":"Mustaqil"},
    {"y":"2016+","n":"Yangi O'zbekiston","d":"Shavkat Mirziyoyev boshchiligida keng islohotlar amalga oshirilmoqda.","tag":"Hozir"},
]

SIGN_WORDS = {
    "Salom":"👋","Kitob":"📖","O'qish":"📚","Rahmat":"🙏",
    "Ha":"👍","Yo'q":"👎","Bilaman":"🤔","Tushundim":"💡",
    "Davom et":"➡️","Orqaga":"⬅️","Yaxshi":"👌","Ajoyib":"🌟",
    "Savol":"❓","Javob":"💬","O'yin":"🎮","Sovrin":"🏆",
    "Yordam":"🤝","Sever":"❤️","Baxt":"😊","Qo'rqma":"💪",
}

SUBS = [
    {"name":"Bepul","price":"0","period":"/oy","popular":False,"color":"#8a7f74",
     "features":[("✅ 5 ta kitob/oy","yes"),("✅ Matn o'qish","yes"),("✅ Reyting","yes"),
                 ("❌ Audio kitoblar","no"),("❌ Video tahlil","no"),("❌ Cheksiz kitoblar","no")]},
    {"name":"Oylik","price":"19 000","period":"/oy","popular":False,"color":"#1a5c52",
     "features":[("✅ 50 ta kitob/oy","yes"),("✅ Audio kitoblar","yes"),("✅ SI Quiz","yes"),
                 ("✅ Video tahlil","yes"),("✅ Chat forum","yes"),("❌ Offline","no")]},
    {"name":"Yillik","price":"39 000","period":"/yil","popular":True,"color":"#b8860b",
     "features":[("✅ Cheksiz kitoblar","yes"),("✅ Audio kitoblar","yes"),("✅ Video tahlil","yes"),
                 ("✅ Imzolar tili","yes"),("✅ Offline rejim","yes"),("✅ Oylik sovrinlar","yes")]},
]

AI_PERSONA = {
    "name":"Zulfiya — SI O'qituvchi",
    "emoji":"🤖",
    "intro":"Salom! Men Zulfiya — sizning SI o'qituvchingizman. Imzolar tili va kitob o'qishni birga o'rganamiz!",
    "lessons":[
        {"step":1,"title":"Salomlashish","words":["Salom","Rahmat","Ha","Yo'q"],"desc":"Birinchi darsimiz — asosiy salomlashish iboralari."},
        {"step":2,"title":"Kitob terminlari","words":["Kitob","O'qish","Savol","Javob"],"desc":"Kitob o'qish jarayonida ishlatiladigan so'zlar."},
        {"step":3,"title":"His-tuyg'ular","words":["Yaxshi","Ajoyib","Bilaman","Tushundim"],"desc":"His-tuyg'ularni ifodalash."},
        {"step":4,"title":"Harakatlar","words":["Davom et","Orqaga","Yordam","Qo'rqma"],"desc":"Amaliy harakatlarni bildiruvchi imzolar."},
    ]
}

# ══════════════════════════════════════════════════════════════
# DEMO CHAT MESSAGES
# ══════════════════════════════════════════════════════════════
DEMO_CHAT = [
    {"user":"Aziz K.","time":"10:32","msg":"'Atom Odatlar' kitobini o'qib chiqdim — juda zo'r ekan!","role":"student","likes":7},
    {"user":"Malika Y.","time":"10:45","msg":"Men ham o'qidim! 1% qoidasi hayotimni o'zgartirdi. Siz ham o'qib ko'ring 📚","role":"student","likes":12},
    {"user":"O'qituvchi Sarvar","time":"11:03","msg":"Yaxshi kitob! Lekin 'Thinking Fast and Slow' ham undan kam emas, psixologiya faniga kirishmoqchi bo'lsangiz zo'r asar.","role":"teacher","likes":9},
    {"user":"Bobur T.","time":"11:20","msg":"'Rich Dad Poor Dad' ni moliyaviy savodxonlik uchun tavsiya qilaman. Kim o'qigan?","role":"student","likes":5},
    {"user":"Nilufar R.","time":"11:35","msg":"Men o'qiganman! Aktiv va passiv daromad tushunchasi juda muhim. @Bobur T. siz qanday tushundingiz?","role":"student","likes":4},
]

# ══════════════════════════════════════════════════════════════
# SESSION STATE
# ══════════════════════════════════════════════════════════════
def init():
    d = {
        "page":"login","user":None,
        "quiz_book":"Atom Odatlar","quiz_idx":0,"quiz_score":0,"quiz_ans":None,
        "chat_messages":list(DEMO_CHAT),
        "sl_lesson":0,"sl_quiz_idx":0,"sl_quiz_score":0,
        "hist_tab":"timeline",
        "expand_person":None,"expand_place":None,
    }
    for k,v in d.items():
        if k not in st.session_state: st.session_state[k] = v
init()

def go(p):
    st.session_state.page = p
    st.rerun()

def stars(r):
    f=int(r)
    return "★"*f+("½" if r-f>=0.5 else "")+"☆"*(5-f-(1 if r-f>=0.5 else 0))

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
def sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='padding:1.4rem 0 0.4rem;text-align:center;'>
          <div style='font-family:Cormorant Garamond,serif;font-size:1.8rem;font-weight:700;
               color:#e8c878;letter-spacing:0.05em;'>📚 KitobAI</div>
          <div style='font-size:0.7rem;color:rgba(253,248,240,0.45);margin-top:0.2rem;'>
            Bilim Platformasi · v2.0</div>
        </div>
        """, unsafe_allow_html=True)

        if st.session_state.user:
            u = st.session_state.user
            sub_icon = "💎" if u.get("subscription")=="yillik" else "🔑" if u.get("subscription")=="oylik" else "🆓"
            st.markdown(f"""
            <div style='background:rgba(184,134,11,0.1);border:1px solid rgba(184,134,11,0.28);
                 border-radius:13px;padding:0.9rem;margin:0.5rem 0 0.8rem;'>
              <div style='display:flex;align-items:center;gap:0.7rem;'>
                <div style='width:38px;height:38px;border-radius:50%;
                     background:linear-gradient(135deg,#b8860b,#1a5c52);
                     display:flex;align-items:center;justify-content:center;
                     font-size:1rem;font-weight:700;color:#fdf8f0;flex-shrink:0;'>
                  {u["name"][0].upper()}
                </div>
                <div>
                  <div style='font-weight:600;font-size:0.88rem;color:#fdf8f0;'>{u["name"]}</div>
                  <div style='font-size:0.68rem;color:rgba(253,248,240,0.52);'>{u["role_label"]}</div>
                </div>
              </div>
              <div style='margin-top:0.5rem;font-size:0.72rem;color:#e8c878;'>
                ⭐ {u.get("points",0)} ball · 📚 {u.get("books_read",0)} kitob · {sub_icon} {u.get("subscription","bepul").title()}
              </div>
            </div>
            """, unsafe_allow_html=True)

        nav = [
            ("🏠","Bosh Sahifa","home"),
            ("📚","Kutubxona","library"),
            ("🎧","Audio Kitoblar","audio"),
            ("🎬","Video Tahlil","video"),
            ("🧠","SI Quiz","quiz"),
            ("🏆","Reyting & Sovrinlar","leaderboard"),
            ("🇺🇿","O'zbekiston Tarixi","history"),
            ("🏛️","Tarixiy Shaxslar","persons"),
            ("📍","Tarixiy Joylar","places"),
            ("💬","Chat & Munozara","chat"),
            ("🤟","Imzolar Tili","sign"),
            ("🤖","SI O'qituvchi","aiteacher"),
            ("💎","Narxlar & Obuna","pricing"),
            ("⏱️","Vaqt Tejash","time"),
        ]
        if st.session_state.user:
            nav.append(("👤","Profilim","profile"))

        for icon,label,pid in nav:
            if st.button(f"{icon}  {label}", key=f"nav_{pid}", use_container_width=True):
                go(pid)

        st.markdown("<div style='height:0.8rem;'></div>", unsafe_allow_html=True)
        if st.session_state.user:
            if st.button("🚪  Chiqish", use_container_width=True, key="logout"):
                st.session_state.user = None
                go("login")
        else:
            if st.button("🔑  Kirish", use_container_width=True, key="to_login"):
                go("login")

        st.markdown("""
        <div style='text-align:center;padding:0.8rem 0 0.2rem;font-size:0.68rem;
             color:rgba(253,248,240,0.3);'>© 2025 KitobAI · v2.0 Demo</div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 1 & 2 — LOGIN / REGISTER
# ══════════════════════════════════════════════════════════════
def page_login():
    _,mc,_ = st.columns([1,1.4,1])
    with mc:
        st.markdown("""
        <div style='text-align:center;padding:2rem 0 1.3rem;'>
          <div style='font-family:Cormorant Garamond,serif;font-size:3.2rem;
               font-weight:700;color:#1a1209;line-height:1;'>📚 KitobAI</div>
          <div style='color:#8a7f74;font-size:0.95rem;margin-top:0.4rem;'>
            Bilim dunyosiga xush kelibsiz</div>
        </div>
        """, unsafe_allow_html=True)

        t1,t2 = st.tabs(["🔑  Kirish","📝  Ro'yxatdan o'tish"])

        with t1:
            st.markdown("<div class='kcard kcard-teal'>", unsafe_allow_html=True)
            em = st.text_input("📧 Email",placeholder="email@example.com",key="li_em")
            pw = st.text_input("🔒 Parol",type="password",key="li_pw")
            c1,c2 = st.columns(2)
            with c1:
                if st.button("Kirish →",use_container_width=True,key="login_btn"):
                    if em and pw:
                        st.session_state.user = {
                            "name":em.split("@")[0].replace("."," ").title(),
                            "email":em,"role":"student","role_label":"🎓 Talaba",
                            "interests":["shaxsiy_rivojlanish","biznes"],
                            "points":340,"books_read":7,"subscription":"bepul","streak":12,
                        }
                        go("home")
                    else: st.error("Email va parol kiriting!")
            with c2:
                if st.button("🚀 Demo kirish",use_container_width=True,key="demo"):
                    st.session_state.user = {
                        "name":"Alisher Navoiy","email":"demo@kitobai.uz",
                        "role":"student","role_label":"🎓 Talaba",
                        "interests":["shaxsiy_rivojlanish","psixologiya","biznes","tarix"],
                        "points":1250,"books_read":14,"subscription":"yillik","streak":21,
                    }
                    go("home")
            st.markdown("</div>",unsafe_allow_html=True)

        with t2:
            st.markdown("<div class='kcard kcard-gold'>",unsafe_allow_html=True)
            name=st.text_input("👤 To'liq ism",placeholder="Ism Familiya",key="rg_nm")
            em2 =st.text_input("📧 Email",placeholder="email@example.com",key="rg_em")
            pw1 =st.text_input("🔒 Parol",type="password",key="rg_p1")
            pw2 =st.text_input("🔒 Tasdiqlang",type="password",key="rg_p2")
            st.markdown("---")
            st.markdown("**👥 Men kimman?**")
            role=st.selectbox("",["🎓 Talaba","👩‍🏫 O'qituvchi","💼 Mutaxassis","📖 Kitob sevuvchi"],key="rg_role",label_visibility="collapsed")
            st.markdown("**💡 Qiziqishlarim**")
            ints=st.multiselect("",["🌱 Shaxsiy Rivojlanish","💼 Biznes","🧠 Psixologiya","💻 Dasturlash","🏛️ Tarix"],key="rg_ints",label_visibility="collapsed")
            if st.button("✅ Ro'yxatdan o'tish",use_container_width=True,key="reg_btn"):
                if name and em2 and pw1==pw2:
                    rmap={"🎓 Talaba":("student","🎓 Talaba"),"👩‍🏫 O'qituvchi":("teacher","👩‍🏫 O'qituvchi"),
                          "💼 Mutaxassis":("pro","💼 Mutaxassis"),"📖 Kitob sevuvchi":("reader","📖 Kitobxon")}
                    r,rl=rmap.get(role,("reader","📖 Kitobxon"))
                    imap={"🌱 Shaxsiy Rivojlanish":"shaxsiy_rivojlanish","💼 Biznes":"biznes",
                          "🧠 Psixologiya":"psixologiya","💻 Dasturlash":"dasturlash","🏛️ Tarix":"tarix"}
                    st.session_state.user={
                        "name":name,"email":em2,"role":r,"role_label":rl,
                        "interests":[imap[i] for i in ints] or ["shaxsiy_rivojlanish"],
                        "points":0,"books_read":0,"subscription":"bepul","streak":0,
                    }
                    st.success(f"🎉 Xush kelibsiz, {name}!")
                    time.sleep(1); go("home")
                elif pw1!=pw2: st.error("Parollar mos kelmadi!")
                else: st.error("Barcha maydonlarni to'ldiring!")
            st.markdown("</div>",unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE — HOME
# ══════════════════════════════════════════════════════════════
def page_home():
    u=st.session_state.user
    sub=u.get("subscription","bepul")
    sub_colors={"bepul":"#8a7f74","oylik":"#1a5c52","yillik":"#b8860b"}
    sub_c=sub_colors.get(sub,"#8a7f74")

    st.markdown(f"""
    <div class='hero'>
      <div class='hero-title'>Xush kelibsiz, {u["name"]}! 📚</div>
      <div class='hero-sub'>{u["role_label"]} · Bugun ham bilim olamiga sho'ng'ing</div>
      <div style='margin-top:1rem;display:flex;gap:0.55rem;flex-wrap:wrap;'>
        <span class='badge bg-gold'>⭐ {u.get("points",0)} ball</span>
        <span class='badge bg-teal'>📚 {u.get("books_read",0)} kitob</span>
        <span class='badge bg-rose'>🔥 {u.get("streak",0)} kun streak</span>
        <span class='badge' style='background:{sub_c}18;color:{sub_c};border:1px solid {sub_c}40;'>
          💎 {sub.title()} obuna
        </span>
      </div>
    </div>
    """,unsafe_allow_html=True)

    c1,c2,c3,c4=st.columns(4)
    for col,(icon,lbl,val) in zip([c1,c2,c3,c4],[
        ("📖","O'qilyotgan","3 ta"),("✅","Tugatilgan",f"{u.get('books_read',0)} ta"),
        ("🏆","Reyting","#47"),("⏱️","Bugungi","1.5 soat")
    ]):
        with col:
            st.markdown(f"""
            <div class='kcard' style='text-align:center;padding:1.1rem 0.8rem;'>
              <div style='font-size:1.5rem;'>{icon}</div>
              <div style='font-family:Cormorant Garamond,serif;font-size:1.7rem;
                   font-weight:700;color:#b8860b;'>{val}</div>
              <div style='font-size:0.75rem;color:#8a7f74;'>{lbl}</div>
            </div>
            """,unsafe_allow_html=True)

    st.markdown("<div class='section-h'>⚡ Tez Kirish</div>",unsafe_allow_html=True)
    qc=st.columns(5)
    for col,(lbl,pid) in zip(qc,[("🎧 Audio","audio"),("🎬 Video","video"),
                                   ("🧠 Quiz","quiz"),("🇺🇿 Tarix","history"),("💬 Chat","chat")]):
        with col:
            if st.button(lbl,use_container_width=True,key=f"q_{pid}"):
                go(pid)

    st.markdown("<div class='section-h'>✨ Siz uchun tavsiya</div>",unsafe_allow_html=True)
    role=u.get("role","student")
    ints=u.get("interests",["shaxsiy_rivojlanish"])
    if role=="teacher": ints=["psixologiya","shaxsiy_rivojlanish"]
    recs=[]
    for cat in ints:
        recs.extend(BOOKS.get(cat,[]))
    recs=recs[:4]
    if recs:
        cols=st.columns(4)
        for i,bk in enumerate(recs[:4]):
            with cols[i]:
                locked = bk.get("free",False)==False and sub=="bepul"
                lock_icon = "🔒 " if locked else ""
                st.markdown(f"""
                <div class='bcard'>
                  <img src='{bk["img"]}' onerror="this.src='https://via.placeholder.com/300x200/f5ede0/b8860b?text=📚'">
                  <div class='bcard-body'>
                    <div class='bcard-title'>{lock_icon}{bk["title"]}</div>
                    <div class='bcard-author'>{bk["author"]}</div>
                    <div class='bcard-stars'>{stars(bk["rating"])} {bk["rating"]}</div>
                    <div style='margin-top:0.35rem;'>
                      <span class='badge bg-teal' style='font-size:0.68rem;'>{bk["level"]}</span>
                      <span class='badge bg-gold' style='font-size:0.68rem;margin-left:0.3rem;'>{bk["pages"]}b</span>
                      {"<span class='badge bg-rose' style='font-size:0.68rem;margin-left:0.3rem;'>Bepul</span>" if bk.get("free") else ""}
                    </div>
                  </div>
                </div>
                """,unsafe_allow_html=True)
                if locked:
                    if st.button("🔒 Obuna kerak",key=f"hr_{bk['id']}",use_container_width=True):
                        go("pricing")
                else:
                    if st.button("📖 O'qish",key=f"hr_{bk['id']}",use_container_width=True):
                        st.info(f"📖 '{bk['title']}' ochildi!")

    if sub=="bepul":
        st.markdown("""
        <div class='notif'>
          <div style='font-size:2rem;'>💎</div>
          <div>
            <div style='font-weight:700;'>Oylik 19 000 so'm bilan premium imkoniyatlarga ega bo'ling!</div>
            <div style='font-size:0.83rem;color:#8a7f74;'>Audio kitoblar · Video tahlil · Cheksiz kitoblar · Oylik sovrinlar</div>
          </div>
        </div>
        """,unsafe_allow_html=True)
        if st.button("💎 Narxlarni ko'rish →",key="home_pricing"):
            go("pricing")

# ══════════════════════════════════════════════════════════════
# PAGE — LIBRARY
# ══════════════════════════════════════════════════════════════
def page_library():
    u=st.session_state.user
    sub=u.get("subscription","bepul")
    st.markdown("<div class='section-h'>📚 Kutubxona</div>",unsafe_allow_html=True)

    role=u.get("role","student")
    msgs={"teacher":"👩‍🏫 **O'qituvchi uchun** — Psixologiya, metodika va rivojlanish kitoblari.","student":"🎓 **Talaba uchun** — Dasturlash, shaxsiy rivojlanish va tarix.","pro":"💼 **Mutaxassis uchun** — Biznes, moliya va liderlik.","reader":"📖 **Kitobxon uchun** — Barcha janrdagi kitoblar."}
    st.info(msgs.get(role,"📚 Barcha kitoblar sizga ochiq!"))

    cs,cf=st.columns([3,1])
    with cs: srch=st.text_input("🔍",placeholder="Kitob yoki muallif nomi...",key="lib_s",label_visibility="collapsed")
    with cf: catf=st.selectbox("",["Hammasi"]+list(CAT.values()),key="lib_cat",label_visibility="collapsed")

    for cat_key,cat_label in CAT.items():
        if catf!="Hammasi" and catf!=cat_label: continue
        books=BOOKS.get(cat_key,[])
        if srch: books=[b for b in books if srch.lower() in b["title"].lower() or srch.lower() in b["author"].lower()]
        if not books: continue
        st.markdown(f"<div class='section-h' style='font-size:1.25rem;'>{cat_label}</div>",unsafe_allow_html=True)
        cols=st.columns(min(len(books),4))
        for i,bk in enumerate(books):
            with cols[i%4]:
                locked=bk.get("free",False)==False and sub=="bepul"
                li="🔒 " if locked else ""
                st.markdown(f"""
                <div class='bcard'>
                  <img src='{bk["img"]}' onerror="this.src='https://via.placeholder.com/300x200/f5ede0/b8860b?text=📚'">
                  <div class='bcard-body'>
                    <div class='bcard-title'>{li}{bk["title"]}</div>
                    <div class='bcard-author'>{bk["author"]}</div>
                    <div class='bcard-stars'>{stars(bk["rating"])} {bk["rating"]}</div>
                    <div style='margin-top:0.35rem;'>
                      <span class='badge bg-teal' style='font-size:0.68rem;'>{bk["level"]}</span>
                      <span class='badge bg-gold' style='font-size:0.68rem;margin-left:0.3rem;'>{bk["pages"]}bet</span>
                      {"<span class='badge bg-rose' style='font-size:0.68rem;margin-left:0.3rem;'>Bepul</span>" if bk.get("free") else ""}
                    </div>
                    <div style='font-size:0.76rem;color:#8a7f74;margin-top:0.35rem;line-height:1.4;'>{bk["desc"][:65]}...</div>
                  </div>
                </div>
                """,unsafe_allow_html=True)
                b1,b2=st.columns(2)
                with b1:
                    if locked:
                        if st.button("🔒 Obuna",key=f"lr_{bk['id']}",use_container_width=True): go("pricing")
                    else:
                        if st.button("📖 O'qi",key=f"lr_{bk['id']}",use_container_width=True):
                            st.info(f"'{bk['title']}' ochildi!")
                with b2:
                    if st.button("🎧",key=f"la_{bk['id']}",use_container_width=True): go("audio")

# ══════════════════════════════════════════════════════════════
# PAGE 3 — SUBSCRIPTION / PRICING  (14-bosqich)
# ══════════════════════════════════════════════════════════════
def page_pricing():
    st.markdown("<div class='section-h'>💎 Narxlar & Obuna Rejalari</div>",unsafe_allow_html=True)
    st.markdown("""
    <p style='color:#8a7f74;font-size:0.92rem;margin-bottom:1.3rem;'>
    KitobAI'dan to'liq foydalanish uchun obuna tanlang.
    <strong>Oylik reyting g'oliblariga kitoblar va obunalar sovg'a qilinadi!</strong>
    </p>
    """,unsafe_allow_html=True)

    cols=st.columns(3)
    for col,sub in zip(cols,SUBS):
        with col:
            pb='<div class="sub-popular-badge">🔥 ENG YAXSHI TANLOV</div>' if sub["popular"] else ""
            fh="".join([f'<div class="sub-feat {c}">{f}</div>' for f,c in sub["features"]])
            st.markdown(f"""
            <div class='sub-card {"popular" if sub["popular"] else ""}'>
              {pb}
              <div style='margin-top:{"1.4rem" if sub["popular"] else "0"};'>
                <div class='sub-name' style='color:{sub["color"]};'>{sub["name"]}</div>
                <div class='sub-price' style='color:{sub["color"]};'>{sub["price"]}
                  <small style='font-size:1rem;color:#8a7f74;font-family:DM Sans,sans-serif;'>{sub["period"]}</small>
                </div>
                <div style='margin:0.9rem 0;'>{fh}</div>
              </div>
            </div>
            """,unsafe_allow_html=True)
            if sub["price"]=="0":
                if st.button("Bepul boshlash",key=f"sb_{sub['name']}",use_container_width=True):
                    st.success("✅ Bepul rejimdasiz!")
            else:
                if st.button(f"💳 {sub['price']} so'm → Sotib olish",key=f"sb_{sub['name']}",use_container_width=True):
                    u=st.session_state.user
                    if u:
                        sub_key="oylik" if sub["name"]=="Oylik" else "yillik"
                        st.session_state.user["subscription"]=sub_key
                        st.success(f"✅ {sub['name']} obuna faollashtirildi! Endi barcha imkoniyatlar ochiq.")
                    else:
                        go("login")

    st.markdown("<div class='kdiv'></div>",unsafe_allow_html=True)
    st.markdown("<div class='section-h'>✅ Bepul va Pullik farqi</div>",unsafe_allow_html=True)
    c1,c2=st.columns(2)
    with c1:
        st.markdown("""
        <div class='kcard kcard-teal'>
          <div style='font-weight:700;margin-bottom:0.7rem;'>🆓 Bepul rejimda nima bor?</div>
          <div style='font-size:0.83rem;color:#8a7f74;line-height:1.9;'>
            ✅ 5 ta tanlangan kitobni bepul o'qing<br>
            ✅ Reyting tizimida qatnashing<br>
            ✅ Chat forumga kirish<br>
            ✅ O'zbekiston tarixi sahifasi<br>
            ✅ Imzolar tili — asosiy darslar<br>
            ❌ Audio kitoblar (obuna kerak)<br>
            ❌ Video tahlillar (obuna kerak)<br>
            ❌ Cheksiz kitoblar (obuna kerak)
          </div>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class='kcard kcard-gold'>
          <div style='font-weight:700;margin-bottom:0.7rem;'>🏆 Oylik sovrinlar tizimi</div>
          <div style='font-size:0.83rem;color:#8a7f74;line-height:1.9;'>
            🥇 1-o'rin → 3 ta muhim kitob + 1 oy Yillik obuna<br>
            🥈 2-o'rin → 2 ta kitob + 2 hafta obuna<br>
            🥉 3-o'rin → 1 ta kitob + 1 hafta obuna<br>
            📚 4–10-o'rin → 1 ta kitob sovg'a<br>
            <br>
            <em style='color:#b8860b;'>🔮 Kelajakda: obuna sovg'a berish rejimi ham qo'shiladi!</em>
          </div>
        </div>
        """,unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 4 — QUIZ & LEADERBOARD
# ══════════════════════════════════════════════════════════════
def page_quiz():
    st.markdown("<div class='section-h'>🧠 SI Quiz — Bilimni sinab ko'ring</div>",unsafe_allow_html=True)
    t1,t2=st.tabs(["📝 Quiz O'ynash","🏆 Reyting & Sovrinlar"])

    with t1:
        sel=st.selectbox("📚 Kitob tanlang",list(QUIZ.keys()),key="qsel")
        if sel!=st.session_state.quiz_book:
            st.session_state.quiz_book=sel; st.session_state.quiz_idx=0
            st.session_state.quiz_score=0; st.session_state.quiz_ans=None

        qs=QUIZ[sel]; idx=st.session_state.quiz_idx; total=len(qs)
        pct=int(idx/total*100) if total>0 else 0

        st.markdown(f"""
        <div style='display:flex;justify-content:space-between;font-size:0.8rem;color:#8a7f74;margin-bottom:0.3rem;'>
          <span>Savol {idx+1} / {total}</span><span>⭐ {st.session_state.quiz_score} ball</span>
        </div>
        <div class='prog-bar'><div class='prog-fill' style='width:{pct}%;'></div></div>
        """,unsafe_allow_html=True)

        if idx<total:
            q=qs[idx]
            st.markdown(f"""
            <div class='qa-box'>
              <div style='font-size:0.73rem;color:#8a7f74;margin-bottom:0.45rem;'>📘 {sel}</div>
              <div class='qa-text'>{q["q"]}</div>
            </div>
            """,unsafe_allow_html=True)
            answered=st.session_state.quiz_ans is not None
            for oi,opt in enumerate(q["opts"]):
                lb=["A","B","C","D"][oi]
                if answered:
                    if oi==q["ans"]: st.success(f"**{lb})** {opt} ✅")
                    elif oi==st.session_state.quiz_ans: st.error(f"**{lb})** {opt} ❌")
                    else: st.markdown(f"<div style='color:#8a7f74;padding:0.3rem 0;'>{lb}) {opt}</div>",unsafe_allow_html=True)
                else:
                    if st.button(f"{lb}) {opt}",key=f"qo_{idx}_{oi}",use_container_width=True):
                        st.session_state.quiz_ans=oi
                        if oi==q["ans"]: st.session_state.quiz_score+=10
                        st.rerun()
            if answered:
                if st.session_state.quiz_ans==q["ans"]: st.success(f"🎉 To'g'ri! +10 ball\n\n💡 {q['exp']}")
                else: st.error(f"❌ Noto'g'ri.\n\n💡 To'g'ri: **{q['opts'][q['ans']]}**\n\n{q['exp']}")
                if st.button("▶️ Keyingi →",key="q_next",use_container_width=True):
                    st.session_state.quiz_idx+=1; st.session_state.quiz_ans=None; st.rerun()
        else:
            sc=st.session_state.quiz_score; maxs=total*10
            pct_s=int(sc/maxs*100) if maxs else 0
            grade="🏆 A'lo!" if pct_s>=80 else "👍 Yaxshi!" if pct_s>=60 else "📚 Ko'proq o'qing"
            st.markdown(f"""
            <div class='kcard kcard-gold' style='text-align:center;padding:2.3rem;'>
              <div style='font-size:3.5rem;'>{grade.split()[0]}</div>
              <div style='font-family:Cormorant Garamond,serif;font-size:1.9rem;font-weight:700;margin:0.4rem 0;'>
                {sc} / {maxs} ball</div>
              <div style='color:#8a7f74;'>{grade} — {pct_s}% to'g'ri</div>
              <div class='prog-bar' style='margin:0.9rem auto;max-width:280px;'>
                <div class='prog-fill' style='width:{pct_s}%;'></div>
              </div>
            </div>
            """,unsafe_allow_html=True)
            if st.button("🔄 Qayta boshlash",use_container_width=True,key="q_restart"):
                st.session_state.quiz_idx=0; st.session_state.quiz_score=0; st.session_state.quiz_ans=None; st.rerun()

    with t2:
        st.markdown("""
        <div class='kcard kcard-gold' style='margin-bottom:1rem;'>
          <div style='font-weight:700;font-size:1rem;margin-bottom:0.5rem;'>🏆 Oylik sovrinlar</div>
          <div style='font-size:0.82rem;color:#8a7f74;line-height:1.8;'>
            🥇 1-o'rin → 3 muhim kitob + 1 oy Yillik obuna<br>
            🥈 2-o'rin → 2 kitob + 2 hafta obuna<br>
            🥉 3-o'rin → 1 kitob + 1 hafta obuna<br>
            📚 4–10 → 1 ta kitob sovg'a
          </div>
        </div>
        """,unsafe_allow_html=True)
        for p in LEADERBOARD:
            rc="#ffd700" if p["r"]==1 else "#c0c0c0" if p["r"]==2 else "#cd7f32" if p["r"]==3 else "#8a7f74"
            st.markdown(f"""
            <div class='lb-row'>
              <div class='lb-rank' style='color:{rc};font-size:{"1.5rem" if p["r"]<=3 else "1rem"};'>{p["badge"]}</div>
              <div style='flex:1;'>
                <div style='font-weight:600;font-size:0.9rem;'>{p["n"]}</div>
                <div style='font-size:0.73rem;color:#8a7f74;'>📚 {p["b"]} kitob · 🔥 {p["str"]} kun</div>
              </div>
              <div>
                <div style='font-family:Cormorant Garamond,serif;font-size:1.2rem;font-weight:700;color:#b8860b;text-align:right;'>{p["s"]:,}</div>
                <div style='font-size:0.7rem;color:#8a7f74;text-align:right;'>ball</div>
              </div>
            </div>
            """,unsafe_allow_html=True)

def page_leaderboard():
    page_quiz()

# ══════════════════════════════════════════════════════════════
# PAGE 5 & 8 — AUDIO
# ══════════════════════════════════════════════════════════════
def page_audio():
    u=st.session_state.user; sub=u.get("subscription","bepul")
    st.markdown("<div class='section-h'>🎧 Audio Kitoblar</div>",unsafe_allow_html=True)
    st.markdown("""
    <div class='notif'>
      <div style='font-size:2rem;'>♿</div>
      <div>
        <div style='font-weight:700;'>Ko'ra olmaydigan insonlar uchun maxsus</div>
        <div style='font-size:0.82rem;color:#8a7f74;'>Barcha kitoblar professional ovoz bilan o'qilgan. SI yordamida qisqa xulosa taqdim etiladi.</div>
      </div>
    </div>
    """,unsafe_allow_html=True)
    if sub=="bepul":
        st.warning("⚠️ Audio kitoblar uchun obuna kerak! Oylik 19 000 so'm.")
        if st.button("💎 Obunani sotib olish →",key="aud_sub"): go("pricing")
        st.markdown("---")
        st.info("📢 Demo: 2 ta audio kitobni bepul tinglashingiz mumkin!")

    c1,c2,c3=st.columns(3)
    with c1: speed=st.select_slider("⚡ Tezlik",["0.5x","0.75x","1x","1.25x","1.5x","2x"],value="1x")
    with c2: voice=st.selectbox("🎙️ Ovoz",["👨 Erkak","👩 Ayol","🤖 SI ovozi"])
    with c3: lang=st.selectbox("🌍 Til",["🇺🇿 O'zbek","🇷🇺 Rus","🇬🇧 Ingliz"])

    st.markdown("<div class='kdiv'></div>",unsafe_allow_html=True)
    all_books=[b for bl in BOOKS.values() for b in bl]
    for i,bk in enumerate(all_books[:6]):
        prog=random.randint(10,90); dur=int(bk["pages"]*1.8/60); done=int(dur*prog/100)
        locked=(sub=="bepul" and i>=2)
        li="🔒 " if locked else ""
        st.markdown(f"""
        <div class='aplayer' style='opacity:{"0.6" if locked else "1"}'>
          <img src='{bk["img"]}' onerror="this.src='https://via.placeholder.com/58x58/f5ede0/b8860b?text=📚'">
          <div style='flex:1;'>
            <div style='font-weight:600;font-size:0.92rem;'>{li}{bk["title"]}</div>
            <div style='font-size:0.76rem;color:#8a7f74;'>{bk["author"]}</div>
            <div class='wave' style='margin:0.35rem 0;'></div>
            <div class='prog-bar'><div class='prog-fill' style='width:{prog}%;'></div></div>
            <div style='display:flex;justify-content:space-between;font-size:0.7rem;color:#8a7f74;margin-top:0.2rem;'>
              <span>{done} daq</span><span>{dur} daq jami</span>
            </div>
          </div>
        </div>
        """,unsafe_allow_html=True)
        if locked:
            if st.button(f"🔒 Obuna kerak — {bk['title'][:20]}",key=f"ap_{bk['id']}",use_container_width=True): go("pricing")
        else:
            b1,b2,b3=st.columns(3)
            with b1:
                if st.button(f"▶️ Tinglash",key=f"ap_{bk['id']}",use_container_width=True):
                    st.success(f"🎧 '{bk['title']}' boshlandi! ({speed}, {voice})")
            with b2:
                if st.button(f"🧠 SI Xulosa",key=f"as_{bk['id']}",use_container_width=True):
                    with st.spinner("SI xulosani tayyorlamoqda..."):
                        time.sleep(1)
                    st.info(f"""**📝 '{bk["title"]}' — SI Qisqa Xulosasi**

**Asosiy g'oya:** {bk["desc"]}

**Muhim fikrlar:**
• Birinchi qism asosiy muammoni belgilaydi
• O'rta qism amaliy usullar va misollarni taqdim etadi
• Xulosa qismida o'quvchi uchun qadamlar berilgan

**⏱️ Vaqt:** {dur} daq (to'liq) → 8 daq (xulosa)""")
            with b3:
                st.button(f"⬇️ Yuklab olish",key=f"ad_{bk['id']}",use_container_width=True)
        st.markdown("<div class='kdiv' style='margin:0.3rem 0;'></div>",unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 6 — VIDEO
# ══════════════════════════════════════════════════════════════
def page_video():
    u=st.session_state.user; sub=u.get("subscription","bepul")
    st.markdown("<div class='section-h'>🎬 Video Tahlil</div>",unsafe_allow_html=True)
    if sub=="bepul":
        st.warning("⚠️ Video tahlil uchun obuna kerak! Oylik 19 000 so'm.")
        if st.button("💎 Obunani sotib olish →",key="vid_sub"): go("pricing")
    else:
        st.success("✅ Premium foydalanuvchi! Barcha video tahlillar ochiq.")

    c1,c2=st.columns([1,1])
    with c1:
        st.markdown("""
        <div class='kcard kcard-gold' style='text-align:center;padding:2.3rem;'>
          <div style='font-size:2.8rem;'>📤</div>
          <div style='font-weight:700;margin:0.45rem 0;'>Kitob faylini yuklang</div>
          <div style='font-size:0.8rem;color:#8a7f74;'>PDF · EPUB · TXT formatlar</div>
        </div>
        """,unsafe_allow_html=True)
        upf=st.file_uploader("Fayl yuklash",type=["pdf","epub","txt"],label_visibility="collapsed")
        if upf:
            if sub=="bepul":
                st.warning("🔒 Video tahlil uchun obuna kerak!")
                if st.button("💎 Obuna olish",key="upf_sub"): go("pricing")
            else:
                with st.spinner("🎬 SI video tahlil tayyorlamoqda..."):
                    time.sleep(2)
                st.success("✅ Video tahlil tayyor!")
                st.markdown(f"""
                <div class='kcard kcard-teal'>
                  <div style='font-weight:700;margin-bottom:0.65rem;'>🎬 {upf.name} — Video Tahlil</div>
                  <div style='font-size:0.83rem;color:#8a7f74;line-height:1.85;'>
                    📌 00:00 — Kitob va muallif haqida<br>
                    📌 02:30 — Asosiy muammo va g'oya<br>
                    📌 06:00 — 1-qism: Asosiy tushunchalar<br>
                    📌 11:30 — 2-qism: Amaliy misollar<br>
                    📌 18:00 — 3-qism: Xulosa va qadamlar<br>
                    📌 23:00 — Kitobdan 5 ta muhim dars
                  </div>
                </div>
                """,unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class='kcard'>
          <div style='font-weight:700;margin-bottom:0.65rem;'>🎬 Video tahlil nima beradi?</div>
          <div style='font-size:0.83rem;color:#8a7f74;line-height:1.9;'>
            ✅ Kitob g'oyalari vizual ko'rinishda<br>
            ✅ Animatsiya va infografika<br>
            ✅ Muallif haqida qisqacha ma'lumot<br>
            ✅ Amaliy misollar<br>
            ✅ 15–25 daqiqa (kitob: 8+ soat)<br>
            ✅ O'zbek, Rus, Ingliz tillarida
          </div>
        </div>
        """,unsafe_allow_html=True)

    st.markdown("<div class='section-h'>📚 Tayyor Video Tahlillar</div>",unsafe_allow_html=True)
    all_books=[b for bl in BOOKS.values() for b in bl]
    cols=st.columns(3)
    for i,bk in enumerate(all_books[:6]):
        with cols[i%3]:
            dur=random.randint(14,26); views=random.randint(800,15000)
            locked=(sub=="bepul")
            st.markdown(f"""
            <div style='background:white;border:1px solid var(--border);border-radius:14px;overflow:hidden;
                 box-shadow:var(--shadow);transition:all 0.25s;margin-bottom:0.5rem;'>
              <div style='position:relative;'>
                <img src='{bk["img"]}' style='width:100%;height:150px;object-fit:cover;display:block;'>
                <div style='position:absolute;inset:0;background:rgba(26,18,9,0.35);
                     display:flex;align-items:center;justify-content:center;font-size:1.8rem;'>
                  {"🔒" if locked else "▶️"}
                </div>
                <div style='position:absolute;bottom:7px;right:7px;background:rgba(26,18,9,0.82);color:white;
                     padding:0.18rem 0.45rem;border-radius:4px;font-size:0.7rem;'>{dur} daq</div>
              </div>
              <div style='padding:0.8rem;'>
                <div style='font-weight:600;font-size:0.88rem;'>{bk["title"]}</div>
                <div style='font-size:0.73rem;color:#8a7f74;'>{bk["author"]} · 👁️ {views:,}</div>
              </div>
            </div>
            """,unsafe_allow_html=True)
            if locked:
                if st.button("🔒 Obuna",key=f"vw_{bk['id']}",use_container_width=True): go("pricing")
            else:
                if st.button(f"▶️ Ko'rish",key=f"vw_{bk['id']}",use_container_width=True):
                    st.info(f"🎬 '{bk['title']}' video tahlili ochilmoqda...")

# ══════════════════════════════════════════════════════════════
# PAGE 7 — TIME SAVING
# ══════════════════════════════════════════════════════════════
def page_time():
    st.markdown("<div class='section-h'>⏱️ Vaqt Tejash Tizimi</div>",unsafe_allow_html=True)
    st.markdown("<p style='color:#8a7f74;margin-bottom:1.3rem;'>Kamroq vaqt — ko'proq bilim!</p>",unsafe_allow_html=True)
    modes=[
        ("⚡ Blits","5–10 daqiqa","Ertalab kofe ichayotganda.","teal",
         ["Eng muhim 5 fikr","Infografika","Audio: 5 daq"]),
        ("📖 O'rta","15–25 daqiqa","Tushlik paytida.","gold",
         ["Video tahlil","Boblar xulosasi","Quiz 5 ta"]),
        ("📚 To'liq","1–3 soat","Vaqt bo'lgan kunda.","rose",
         ["To'liq kitob","Audio versiya","Video + Quiz"]),
    ]
    cols=st.columns(3)
    for col,(name,dur,desc,c,feats) in zip(cols,modes):
        with col:
            fh="".join([f"<div style='font-size:0.77rem;color:#8a7f74;margin:0.18rem 0;'>✅ {f}</div>" for f in feats])
            st.markdown(f"""
            <div class='kcard kcard-{c}'>
              <div style='font-weight:700;font-size:1.02rem;'>{name}</div>
              <div style='font-family:Cormorant Garamond,serif;font-size:1.4rem;font-weight:700;
                   color:#b8860b;margin:0.28rem 0;'>{dur}</div>
              <div style='font-size:0.8rem;color:#8a7f74;margin-bottom:0.65rem;'>{desc}</div>
              {fh}
            </div>
            """,unsafe_allow_html=True)
            if st.button(f"Boshlash",key=f"tm_{name}",use_container_width=True):
                st.success(f"✅ {name} rejimi boshlandi!")

    c1,c2=st.columns(2)
    with c1:
        st.markdown("""
        <div class='kcard kcard-teal'>
          <div style='font-weight:700;margin-bottom:0.8rem;'>⏱️ KitobAI bilan vaqt tejash</div>
          <table style='width:100%;font-size:0.82rem;border-collapse:collapse;'>
            <tr style='color:#8a7f74;'><th style='text-align:left;padding:0.35rem;border-bottom:1px solid #e8ddd0;'>Kitob</th>
              <th style='padding:0.35rem;border-bottom:1px solid #e8ddd0;'>An'anaviy</th>
              <th style='padding:0.35rem;border-bottom:1px solid #e8ddd0;'>KitobAI</th>
              <th style='padding:0.35rem;border-bottom:1px solid #e8ddd0;'>Tejash</th></tr>
            <tr><td style='padding:0.35rem;'>Atom Odatlar</td><td style='padding:0.35rem;text-align:center;'>8 soat</td>
              <td style='padding:0.35rem;text-align:center;color:#1a5c52;font-weight:600;'>18 daq</td>
              <td style='padding:0.35rem;text-align:center;color:#b8860b;font-weight:600;'>96%</td></tr>
            <tr style='background:#fdf8f0;'><td style='padding:0.35rem;'>Sapiens</td><td style='padding:0.35rem;text-align:center;'>11 soat</td>
              <td style='padding:0.35rem;text-align:center;color:#1a5c52;font-weight:600;'>22 daq</td>
              <td style='padding:0.35rem;text-align:center;color:#b8860b;font-weight:600;'>97%</td></tr>
            <tr><td style='padding:0.35rem;'>7 Odatlar</td><td style='padding:0.35rem;text-align:center;'>9 soat</td>
              <td style='padding:0.35rem;text-align:center;color:#1a5c52;font-weight:600;'>20 daq</td>
              <td style='padding:0.35rem;text-align:center;color:#b8860b;font-weight:600;'>96%</td></tr>
          </table>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class='kcard kcard-gold'>
          <div style='font-weight:700;margin-bottom:0.65rem;'>🎯 Aqlli O'qish Usullari</div>
          <div style='font-size:0.82rem;color:#8a7f74;line-height:1.9;'>
            <strong style='color:#1a1209;'>1. 5-daqiqalik Blits</strong><br>Har kuni 5 daq — oyda 30 kitob xulosasi<br><br>
            <strong style='color:#1a1209;'>2. Audio + Harakat</strong><br>Yurganingizda, mashq qilganingizda tinglang<br><br>
            <strong style='color:#1a1209;'>3. Video birinchi</strong><br>Avval video, so'ng to'liq o'qish<br><br>
            <strong style='color:#1a1209;'>4. Quiz mustahkamlash</strong><br>O'qigandan so'ng darhol quiz o'ynang
          </div>
        </div>
        """,unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 9 — SIGN LANGUAGE (imzolar tili)
# ══════════════════════════════════════════════════════════════
def page_sign():
    st.markdown("<div class='section-h'>🤟 Imzolar Tili — Eshita Olmaydigan Insonlar Uchun</div>",unsafe_allow_html=True)
    st.markdown("""
    <div class='notif'>
      <div style='font-size:1.8rem;'>🤟</div>
      <div>
        <div style='font-weight:700;'>SI yordamida Imzolar Tili</div>
        <div style='font-size:0.82rem;color:#8a7f74;'>Kitob mazmuni harakat va imzolar tili ko'rinishida taqdim etiladi. Har bir so'z uchun harakat ko'rsatiladi.</div>
      </div>
    </div>
    """,unsafe_allow_html=True)
    t1,t2,t3=st.tabs(["📖 Kitob → Imzolar","🔤 Imzolar Lug'ati","🎮 Mashq"])
    with t1:
        bk_sel=st.selectbox("Kitob tanlang",[b["title"] for bl in BOOKS.values() for b in bl],key="sl_bk")
        if st.button("🤟 Imzolar tiliga o'girish",key="sl_conv",use_container_width=True):
            with st.spinner("SI imzolar tiliga tarjima qilmoqda..."):
                time.sleep(1.5)
            st.success("✅ Tarjima tayyor!")
            words=["Salom","Kitob","O'qish","Bilaman","Yaxshi","Davom et","Tushundim","Rahmat"]
            cols=st.columns(4)
            for i,word in enumerate(words):
                with cols[i%4]:
                    emoji=SIGN_WORDS.get(word,"🤲")
                    st.markdown(f"""<div class='sl-card' style='margin:0.3rem 0;'>
                      <div class='sl-emoji'>{emoji}</div><div class='sl-word'>{word}</div></div>""",unsafe_allow_html=True)
            st.markdown("""
            <div class='kcard' style='margin-top:0.9rem;'>
              <div style='font-weight:600;margin-bottom:0.45rem;'>📝 Kitob xulosasi (Imzolar tilida):</div>
              <div style='font-size:0.82rem;color:#8a7f74;line-height:1.85;'>
                👋 [Salom] → 📖 [Bu kitob] → 💡 [asosiy g'oya] → 🌱 [kichik odatlar] →
                📈 [katta natija] → ⏰ [har kuni] → 🔄 [takrorlash] → 🏆 [muvaffaqiyat] → 🙏 [rahmat]
              </div>
              <div style='font-size:0.73rem;color:#1a5c52;margin-top:0.45rem;'>
                * To'liq animatsion versiya Premium obunada mavjud
              </div>
            </div>
            """,unsafe_allow_html=True)
    with t2:
        st.markdown("<div style='margin-bottom:0.9rem;font-size:0.88rem;color:#8a7f74;'>Kitob o'qishda ishlatiladigan asosiy imzolar:</div>",unsafe_allow_html=True)
        cols=st.columns(4)
        for i,(word,emoji) in enumerate(SIGN_WORDS.items()):
            with cols[i%4]:
                st.markdown(f"""<div class='sl-card' style='margin:0.28rem 0;'>
                  <div class='sl-emoji'>{emoji}</div><div class='sl-word'>{word}</div></div>""",unsafe_allow_html=True)
    with t3:
        quiz_words=list(SIGN_WORDS.items())
        if "sl_quiz_idx" not in st.session_state: st.session_state.sl_quiz_idx=0; st.session_state.sl_quiz_score=0
        qidx=st.session_state.sl_quiz_idx%len(quiz_words)
        cword,cemoji=quiz_words[qidx]
        wrong=[w for w,_ in quiz_words if w!=cword]
        opts=random.sample(wrong,3)+[cword]; random.shuffle(opts)
        st.markdown(f"""
        <div class='kcard kcard-gold' style='text-align:center;padding:1.8rem;'>
          <div style='font-size:5rem;margin:0.5rem 0;'>{cemoji}</div>
          <div style='font-size:0.82rem;color:#8a7f74;'>Bu imzo qaysi so'zni anglatadi?</div>
        </div>""",unsafe_allow_html=True)
        oc=st.columns(2)
        for i,opt in enumerate(opts):
            with oc[i%2]:
                if st.button(opt,key=f"sl_{qidx}_{i}",use_container_width=True):
                    if opt==cword: st.success(f"✅ To'g'ri! '{cword}' = {cemoji}"); st.session_state.sl_quiz_score+=1
                    else: st.error(f"❌ Noto'g'ri. To'g'ri: '{cword}'")
                    st.session_state.sl_quiz_idx+=1; time.sleep(0.5); st.rerun()
        st.markdown(f"<div style='text-align:center;margin-top:0.8rem;color:#b8860b;font-weight:600;'>⭐ {st.session_state.sl_quiz_score} ball</div>",unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 10 — HISTORY
# ══════════════════════════════════════════════════════════════
def page_history():
    st.markdown("<div class='section-h'>🇺🇿 O'zbekiston Tarixi</div>",unsafe_allow_html=True)
    t1,t2,t3=st.tabs(["📅 Vaqt Chizig'i","🗺️ Xarita va Joylar","🎬 Animatsion Tarix"])
    with t1:
        tag_colors={"Qadimiy":"#1a3a6b","Fors":"#2a4a1a","Ellinizm":"#4a1a2a","Kushon":"#1a5c52","Arab":"#3a1a0a","Somoniy":"#1a1a3a","Mo'g'ul":"#5a1a1a","Temuriy":"#3a1a0a","Fan":"#1a3a6b","Xonlik":"#2a3a1a","Mustamlaka":"#5a5a1a","Sovet":"#2a1a2a","Mustaqil":"#1a4a1a","Hozir":"#0a2a3a"}
        for item in TIMELINE:
            tc=tag_colors.get(item["tag"],"#333")
            st.markdown(f"""
            <div style='display:flex;gap:1rem;margin-bottom:0.9rem;align-items:flex-start;'>
              <div style='min-width:90px;text-align:right;padding-top:0.2rem;'>
                <span style='font-size:0.72rem;font-weight:600;color:#b8860b;'>{item["y"]}</span>
              </div>
              <div style='width:12px;flex-shrink:0;display:flex;flex-direction:column;align-items:center;'>
                <div style='width:10px;height:10px;border-radius:50%;background:#b8860b;margin-top:0.3rem;flex-shrink:0;'></div>
                <div style='width:1px;flex:1;background:rgba(184,134,11,0.2);margin-top:2px;'></div>
              </div>
              <div class='kcard' style='flex:1;padding:0.85rem;margin:0;'>
                <div style='font-weight:600;font-size:0.92rem;'>{item["n"]}</div>
                <div style='font-size:0.78rem;color:#8a7f74;line-height:1.5;margin:0.2rem 0;'>{item["d"]}</div>
                <span style='background:{tc}18;color:{tc};border:1px solid {tc}38;
                     border-radius:20px;font-size:0.68rem;padding:0.15rem 0.6rem;font-weight:600;'>{item["tag"]}</span>
              </div>
            </div>
            """,unsafe_allow_html=True)

    with t2:
        st.info("🗺️ O'zbekistondagi tarixiy joylar. Batafsil ma'lumot uchun bosingiz.")
        cols=st.columns(3)
        for i,pl in enumerate(HIST_PLACES):
            with cols[i%3]:
                st.markdown(f"""
                <div class='place-card'>
                  <div class='place-img' style='background:{pl["bg"]};'>
                    <div style='position:absolute;inset:0;opacity:0.08;background:repeating-linear-gradient(45deg,#fff 0,#fff 1px,transparent 0,transparent 8px);'></div>
                    <div style='position:relative;z-index:1;font-size:3.2rem;'>{pl["emoji"]}</div>
                  </div>
                  <div class='place-body'>
                    <div class='place-name'>{pl["name"]}</div>
                    <div class='place-city'>📍 {pl["city"]} {"· UNESCO 🏛️" if pl["unesco"] else ""}</div>
                    <div style='font-size:0.78rem;color:#8a7f74;line-height:1.5;margin-bottom:0.5rem;'>{pl["desc"]}</div>
                    <div style='font-size:0.72rem;color:#8a7f74;'>🗓️ {pl["built"]}</div>
                  </div>
                </div>
                """,unsafe_allow_html=True)
                if st.button(f"🔍 Batafsil",key=f"pl_{i}",use_container_width=True):
                    st.info(f"""**{pl["emoji"]} {pl["name"]} — {pl["city"]}**

{pl["detail"]}

📅 Qurilgan: {pl["built"]}
{"🏛️ UNESCO Jahon Merosi" if pl["unesco"] else "📍 Tarixiy yodgorlik"}""")

    with t3:
        st.markdown("""
        <div class='kcard kcard-lapis' style='text-align:center;padding:2rem;'>
          <div style='font-size:2.5rem;margin-bottom:0.7rem;'>🎬</div>
          <div style='font-family:Cormorant Garamond,serif;font-size:1.6rem;font-weight:700;'>
            O'zbekiston Tarixi — Animatsion Video</div>
          <div style='font-size:0.85rem;color:#8a7f74;margin-top:0.5rem;'>
            Qadimiy sivilizatsiyadan zamonaviy O'zbekistongacha</div>
        </div>
        """,unsafe_allow_html=True)
        eras=[
            ("🏛️","Qadimiy Davr","3000+ yil avval","Zarafshon va Amudaryo vodiylarida birinchi shaharlar, Baqtriya va So'g'diyona davlatlari."),
            ("⚔️","Iskandar & Kushonlar","329 AV.M. — IV asr","Makedoniyalik Iskandar va Kushon shohligi davrida Ipak yo'li gulladi."),
            ("📚","Somoniylar & Ilm","875—999","Ibn Sino, al-Beruniy, al-Xorazmiy yashadi. Buxoro — dunyoning markazi."),
            ("⚔️","Mo'g'ul Bosqini","1220","Chingizxon hujumi. Ko'plab shaharlar vayron qilindi."),
            ("🌟","Temuriylar Renessansi","1370—1507","Amir Temur imperiyasi. Samarqand — dunyo poytaxti. Ulug'bek, Navoiy davri."),
            ("🇺🇿","Mustaqil O'zbekiston","1991+","Mustaqillik e'lon qilindi. Yangi O'zbekiston qurilmoqda."),
        ]
        for i,era in enumerate(eras):
            emoji,name,years,desc=era
            with st.expander(f"{emoji} {name} — {years}"):
                st.markdown(f"""
                <div style='padding:0.5rem 0;'>
                  <div style='font-size:0.88rem;color:#8a7f74;line-height:1.7;'>{desc}</div>
                  <div class='prog-bar' style='margin-top:0.7rem;'>
                    <div class='prog-fill' style='width:{min(100,(i+1)*17)}%;'></div>
                  </div>
                </div>
                """,unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 11 — HISTORICAL PERSONS
# ══════════════════════════════════════════════════════════════
def page_persons():
    st.markdown("<div class='section-h'>🏛️ Tarixiy Shaxslar</div>",unsafe_allow_html=True)
    st.markdown("<p style='color:#8a7f74;margin-bottom:1rem;'>O'zbekiston tarixiga o'z izini qoldirgan buyuk shaxslar.</p>",unsafe_allow_html=True)
    eras=list(set([p["era"] for p in HIST_PERSONS]))
    sel_era=st.selectbox("Davr bo'yicha filtrlash",["Hammasi"]+eras,key="per_era")
    filtered=HIST_PERSONS if sel_era=="Hammasi" else [p for p in HIST_PERSONS if p["era"]==sel_era]
    cols=st.columns(3)
    for i,per in enumerate(filtered):
        with cols[i%3]:
            facts_html="".join([f"<span class='badge bg-gold' style='margin:2px;font-size:0.68rem;'>{f}</span>" for f in per["facts"]])
            st.markdown(f"""
            <div class='hist-card'>
              <div class='hist-banner' style='background:{per["bg"]};'>
                <div style='position:absolute;inset:0;opacity:0.07;background:repeating-linear-gradient(45deg,#fff 0,#fff 1px,transparent 0,transparent 8px);'></div>
                <div style='position:relative;z-index:1;font-size:2.8rem;'>{per["emoji"]}</div>
              </div>
              <div class='hist-body'>
                <div class='hist-name'>{per["name"]}</div>
                <div class='hist-years'>{per["years"]} · {per["era"]}</div>
                <div class='hist-role'>{per["role"]}</div>
                <div style='font-size:0.77rem;color:#8a7f74;font-style:italic;
                     border-left:2px solid rgba(184,134,11,0.4);padding-left:7px;
                     margin-bottom:0.5rem;line-height:1.5;'>"{per["quote"]}"</div>
                <div style='flex-wrap:wrap;display:flex;gap:2px;'>{facts_html}</div>
              </div>
            </div>
            """,unsafe_allow_html=True)
            if st.button(f"📖 Batafsil",key=f"per_{i}",use_container_width=True):
                with st.expander(f"🔍 {per['name']} haqida to'liq ma'lumot",expanded=True):
                    st.markdown(f"""
                    <div class='kcard'>
                      <div style='display:flex;gap:1rem;align-items:flex-start;'>
                        <div style='font-size:3rem;flex-shrink:0;'>{per["emoji"]}</div>
                        <div>
                          <div style='font-family:Cormorant Garamond,serif;font-size:1.3rem;font-weight:700;'>{per["name"]}</div>
                          <div style='color:#b8860b;font-size:0.82rem;font-weight:600;'>{per["years"]} · {per["era"]}</div>
                          <div style='font-size:0.82rem;color:#8a7f74;'>{per["role"]}</div>
                        </div>
                      </div>
                      <div style='margin-top:1rem;font-size:0.85rem;color:#8a7f74;line-height:1.7;'>{per["full"]}</div>
                      <div style='margin-top:0.8rem;font-size:0.8rem;color:#1a1209;font-style:italic;
                           background:#fef3db;border-left:3px solid #b8860b;padding:0.6rem 0.8rem;border-radius:0 8px 8px 0;'>
                        "{per["quote"]}"
                      </div>
                    </div>
                    """,unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# PAGE 12 — CHAT / DISCUSSION
# ══════════════════════════════════════════════════════════════
def page_chat():
    u=st.session_state.user
    st.markdown("<div class='section-h'>💬 Chat & Munozara</div>",unsafe_allow_html=True)
    t1,t2=st.tabs(["💬 Umumiy Chat","🔥 Bahslar & Munozaralar"])

    with t1:
        st.markdown("<p style='font-size:0.85rem;color:#8a7f74;margin-bottom:1rem;'>Barcha foydalanuvchilar shu yerda gaplashadi, kitoblar haqida fikr almashadi.</p>",unsafe_allow_html=True)

        for msg in st.session_state.chat_messages:
            is_me=(u and msg["user"]==u["name"])
            role_badge="👩‍🏫" if msg["role"]=="teacher" else "🎓"
            st.markdown(f"""
            <div class='chat-msg {"chat-user-msg" if is_me else ""}'>
              <div style='display:flex;justify-content:space-between;margin-bottom:0.3rem;'>
                <span style='font-weight:600;font-size:0.85rem;{"color:#fdf8f0;" if is_me else ""}'>
                  {role_badge} {msg["user"]}
                </span>
                <span style='font-size:0.72rem;{"color:rgba(253,248,240,0.55);" if is_me else "color:#8a7f74;"}'>
                  {msg["time"]} · ❤️ {msg["likes"]}
                </span>
              </div>
              <div style='font-size:0.85rem;{"color:rgba(253,248,240,0.92);" if is_me else "color:#1a1209;"}'>
                {msg["msg"]}
              </div>
            </div>
            """,unsafe_allow_html=True)

        st.markdown("<div class='kdiv'></div>",unsafe_allow_html=True)
        new_msg=st.text_area("✏️ Xabar yozing...",placeholder="Kitob haqida fikringizni ulashing...",key="new_msg",height=80)
        c1,c2=st.columns([3,1])
        with c2:
            if st.button("📤 Yuborish",use_container_width=True,key="send_msg"):
                if new_msg.strip():
                    st.session_state.chat_messages.append({
                        "user":u["name"] if u else "Mehmon",
                        "time":datetime.now().strftime("%H:%M"),
                        "msg":new_msg,"role":u.get("role","student") if u else "reader","likes":0
                    })
                    st.rerun()

    with t2:
        topics=[
            {"title":"🔥 'Atom Odatlar' vs '7 Odatlar' — Qaysi biri yaxshiroq?","votes":47,"comments":23,"hot":True},
            {"title":"📚 O'qituvchi rolida Psixologiya kitoblari muhimmi?","votes":31,"comments":18,"hot":False},
            {"title":"💼 Biznes kitoblarini o'qish kerakmi yoki tajriba muhimroqmi?","votes":56,"comments":34,"hot":True},
            {"title":"🧠 Har kuni kitob o'qish hayotni o'zgartiradimi?","votes":88,"comments":52,"hot":True},
            {"title":"🌍 O'zbekiston tarixi haqida qaysi kitob yaxshi?","votes":24,"comments":15,"hot":False},
        ]
        for top in topics:
            fire="🔥 HOT" if top["hot"] else ""
            st.markdown(f"""
            <div class='kcard' style='margin-bottom:0.6rem;'>
              <div style='display:flex;justify-content:space-between;align-items:flex-start;'>
                <div style='font-weight:600;font-size:0.9rem;flex:1;'>{top["title"]}</div>
                <span style='font-size:0.7rem;color:#8b2635;font-weight:700;margin-left:0.5rem;'>{fire}</span>
              </div>
              <div style='margin-top:0.4rem;font-size:0.76rem;color:#8a7f74;'>
                👍 {top["votes"]} ovoz · 💬 {top["comments"]} izoh
              </div>
            </div>
            """,unsafe_allow_html=True)
            if st.button(f"💬 Munozaraga qo'shilish",key=f"top_{top['title'][:15]}",use_container_width=False):
                st.info(f"💬 '{top['title'][:40]}...' munozarasiga qo'shildingiz!")

# ══════════════════════════════════════════════════════════════
# PAGE 13 — AI TEACHER (Gapira olmaydigan uchun)
# ══════════════════════════════════════════════════════════════
def page_aiteacher():
    st.markdown("<div class='section-h'>🤖 SI O'qituvchi — Maxsus Ta'lim</div>",unsafe_allow_html=True)
    st.markdown("""
    <div class='notif'>
      <div style='font-size:1.8rem;'>🎓</div>
      <div>
        <div style='font-weight:700;'>Gapira olmaydigan insonlar uchun SI personaj</div>
        <div style='font-size:0.82rem;color:#8a7f74;'>SI o'qituvchi Zulfiya sizga imzolar tili va kitob o'qishni o'rgatadi. Bosqichma-bosqich, sizning sur'atingizda.</div>
      </div>
    </div>
    """,unsafe_allow_html=True)

    t1,t2,t3=st.tabs(["🤖 SI Personaj Zulfiya","📚 Kitob O'qitish","🎯 Amaliy Mashqlar"])

    with t1:
        c1,c2=st.columns([1,2])
        with c1:
            st.markdown("""
            <div class='kcard kcard-teal' style='text-align:center;padding:1.8rem 1rem;'>
              <div style='font-size:4rem;'>🤖</div>
              <div style='font-family:Cormorant Garamond,serif;font-size:1.2rem;font-weight:700;margin:0.4rem 0;'>Zulfiya</div>
              <div style='font-size:0.78rem;color:#8a7f74;'>SI O'qituvchi</div>
              <div style='margin-top:0.8rem;'>
                <span class='badge bg-teal'>Sabr bilan o'rgatadi</span>
              </div>
            </div>
            """,unsafe_allow_html=True)
        with c2:
            st.markdown("""
            <div class='kcard'>
              <div style='font-weight:700;margin-bottom:0.7rem;'>Zulfiya haqida</div>
              <div style='font-size:0.85rem;color:#8a7f74;line-height:1.8;'>
                Men Zulfiya — sizning shaxsiy SI o'qituvchingizman. Mening vazifam:<br><br>
                🤟 Imzolar tilini o'rgatish<br>
                📖 Kitob mazmunini tushuntirish<br>
                🎮 Interaktiv mashqlar o'tkazish<br>
                💡 Har bir qadam uchun tushuntirish<br>
                ❤️ Sabr va mehrli munosabat
              </div>
            </div>
            """,unsafe_allow_html=True)

        st.markdown("<div class='section-h' style='font-size:1.3rem;'>💬 Zulfiya bilan suhbat</div>",unsafe_allow_html=True)
        if "ai_chat" not in st.session_state:
            st.session_state.ai_chat=[{"role":"ai","msg":AI_PERSONA["intro"]}]

        for msg in st.session_state.ai_chat:
            if msg["role"]=="ai":
                st.markdown(f"""
                <div style='display:flex;gap:0.8rem;margin-bottom:0.7rem;'>
                  <div style='font-size:1.5rem;flex-shrink:0;'>🤖</div>
                  <div class='kcard' style='flex:1;padding:0.8rem;margin:0;background:#e8f5f3;border-color:#3da08f;'>
                    <div style='font-size:0.85rem;color:#1a1209;line-height:1.6;'>{msg["msg"]}</div>
                  </div>
                </div>
                """,unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style='display:flex;gap:0.8rem;margin-bottom:0.7rem;justify-content:flex-end;'>
                  <div style='background:#1a3a6b;border-radius:14px;padding:0.8rem;max-width:70%;'>
                    <div style='font-size:0.85rem;color:#fdf8f0;line-height:1.6;'>{msg["msg"]}</div>
                  </div>
                  <div style='font-size:1.5rem;flex-shrink:0;'>👤</div>
                </div>
                """,unsafe_allow_html=True)

        user_inp=st.text_input("✏️ Zulfiyaga yozing...",placeholder="Savol yoki so'rov...",key="ai_inp")
        if st.button("📤 Yuborish",key="ai_send"):
            if user_inp.strip():
                st.session_state.ai_chat.append({"role":"user","msg":user_inp})
                responses=[
                    "Juda yaxshi savol! Keling, bu imzoni birga o'rganamiz: 👋 Bu 'Salom' imzosi — qo'lingizni silkitasiz.",
                    "Ajoyib! Siz tez o'rganmoqdasiz! Endi keyingi bosqichga o'tamiz — 📖 'Kitob' imzosi.",
                    "To'g'ri! +10 ball! Bu kitobning asosiy g'oyasi shuki: kichik o'zgarishlar katta natijaga olib keladi.",
                    "Qo'rqmang, bu normal! Keling, yana bir bor ko'ramiz. Men har doim yordamga tayyorman! 💪",
                    "Siz juda iste'dodlisiz! Bu daraja uchun sizga 🌟 sovrin! Davom etamizmi?",
                ]
                ai_resp=random.choice(responses)
                st.session_state.ai_chat.append({"role":"ai","msg":ai_resp})
                st.rerun()

    with t2:
        st.markdown("<div style='font-size:0.88rem;color:#8a7f74;margin-bottom:1rem;'>SI o'qituvchi siz uchun kitobni bosqichma-bosqich o'rgatadi.</div>",unsafe_allow_html=True)
        bk_sel=st.selectbox("O'rganish uchun kitob tanlang",[b["title"] for bl in BOOKS.values() for b in bl],key="ait_bk")
        if st.button("🤖 Zulfiya bilan o'rganishni boshlash",use_container_width=True,key="ait_start"):
            with st.spinner("Zulfiya darsni tayyorlamoqda..."):
                time.sleep(1.5)
            st.markdown(f"""
            <div class='kcard kcard-teal'>
              <div style='font-weight:700;margin-bottom:0.7rem;'>🤖 Zulfiya: "{bk_sel}" darsi</div>
              <div style='font-size:0.85rem;color:#8a7f74;line-height:1.85;'>
                <strong>1-dars: Kitob nima haqida?</strong><br>
                Bu kitob hayotni yaxshilash haqida. Kichik o'zgarishlar katta natijaga olib keladi.<br><br>
                <strong>Imzo:</strong> 📖 (kitob) + 💡 (g'oya) + 🌱 (o'sish)<br><br>
                <strong>2-dars: Asosiy g'oya</strong><br>
                Har kuni 1% yaxshilanish. Yil oxirida 37 marta yaxshilangan bo'lasiz!<br><br>
                <strong>Imzo:</strong> ⬆️ (yuqoriga) + 1️⃣ (bir) + % (foiz) + 📅 (har kuni)
              </div>
            </div>
            """,unsafe_allow_html=True)

    with t3:
        lessons=AI_PERSONA["lessons"]
        lesson_idx=st.session_state.sl_lesson
        if lesson_idx<len(lessons):
            les=lessons[lesson_idx]
            st.markdown(f"""
            <div class='kcard kcard-lapis'>
              <div style='font-size:0.72rem;color:#8a7f74;margin-bottom:0.3rem;'>Dars {les["step"]} / {len(lessons)}</div>
              <div style='font-weight:700;font-size:1.05rem;'>{les["title"]}</div>
              <div style='font-size:0.83rem;color:#8a7f74;margin:0.4rem 0;'>{les["desc"]}</div>
              <div class='prog-bar'>
                <div class='prog-fill' style='width:{(lesson_idx/len(lessons))*100}%;'></div>
              </div>
            </div>
            """,unsafe_allow_html=True)
            cols=st.columns(2)
            for i,word in enumerate(les["words"]):
                with cols[i%2]:
                    emoji=SIGN_WORDS.get(word,"🤲")
                    st.markdown(f"""<div class='sl-card' style='margin:0.25rem 0;'>
                      <div class='sl-emoji'>{emoji}</div><div class='sl-word'>{word}</div></div>""",unsafe_allow_html=True)
            col_a,col_b=st.columns(2)
            with col_a:
                if st.button("✅ Tushundim! Keyingi dars →",use_container_width=True,key="les_next"):
                    st.session_state.sl_lesson+=1; st.rerun()
            with col_b:
                if st.button("🔄 Qaytadan ko'rish",use_container_width=True,key="les_retry"):
                    st.info("Darsni yana bir bor ko'rib chiqing!")
        else:
            st.markdown("""
            <div class='kcard kcard-gold' style='text-align:center;padding:2.3rem;'>
              <div style='font-size:3.5rem;'>🏆</div>
              <div style='font-family:Cormorant Garamond,serif;font-size:1.7rem;font-weight:700;margin:0.45rem 0;'>
                Barcha darslarni tugatdingiz!</div>
              <div style='color:#8a7f74;font-size:0.88rem;'>Ajoyib natija! Endi kitob o'qishni boshla!</div>
            </div>
            """,unsafe_allow_html=True)
            if st.button("🔄 Qaytadan boshlash",use_container_width=True,key="les_reset"):
                st.session_state.sl_lesson=0; st.rerun()

# ══════════════════════════════════════════════════════════════
# PAGE — PLACES
# ══════════════════════════════════════════════════════════════
def page_places():
    st.markdown("<div class='section-h'>📍 Tarixiy Joylar</div>",unsafe_allow_html=True)
    city_filter=st.selectbox("Shahar bo'yicha",["Hammasi"]+list(set([p["city"] for p in HIST_PLACES])),key="pl_city")
    filtered=HIST_PLACES if city_filter=="Hammasi" else [p for p in HIST_PLACES if p["city"]==city_filter]
    cols=st.columns(2)
    for i,pl in enumerate(filtered):
        with cols[i%2]:
            st.markdown(f"""
            <div class='place-card' style='margin-bottom:0.8rem;'>
              <div class='place-img' style='background:{pl["bg"]};height:110px;position:relative;'>
                <div style='position:absolute;inset:0;opacity:0.08;background:repeating-linear-gradient(45deg,#fff 0,#fff 1px,transparent 0,transparent 8px);'></div>
                <div style='position:relative;z-index:1;font-size:3rem;'>{pl["emoji"]}</div>
              </div>
              <div class='place-body'>
                <div class='place-name'>{pl["name"]}</div>
                <div class='place-city'>📍 {pl["city"]} {"· 🏛️ UNESCO" if pl["unesco"] else ""}</div>
                <div style='font-size:0.8rem;color:#8a7f74;line-height:1.5;margin-bottom:0.5rem;'>{pl["desc"]}</div>
                <div style='font-size:0.77rem;color:#8a7f74;'>🗓️ {pl["built"]}</div>
              </div>
            </div>
            """,unsafe_allow_html=True)
            if st.button(f"🔍 {pl['name'][:20]} haqida",key=f"plc_{i}",use_container_width=True):
                st.info(f"""**{pl["emoji"]} {pl["name"]}** — {pl["city"]}

{pl["detail"]}

📅 Qurilgan/Tarixi: {pl["built"]}
{"🏛️ UNESCO Jahon Merosi ob'yekti" if pl["unesco"] else "📍 Tarixiy yodgorlik"}""")

# ══════════════════════════════════════════════════════════════
# PAGE — PROFILE
# ══════════════════════════════════════════════════════════════
def page_profile():
    u=st.session_state.user
    st.markdown("<div class='section-h'>👤 Mening Profilim</div>",unsafe_allow_html=True)
    c1,c2=st.columns([1,2])
    with c1:
        sub_c={"bepul":"#8a7f74","oylik":"#1a5c52","yillik":"#b8860b"}.get(u.get("subscription","bepul"),"#8a7f74")
        st.markdown(f"""
        <div class='kcard kcard-gold' style='text-align:center;padding:1.8rem 1rem;'>
          <div style='width:75px;height:75px;border-radius:50%;
               background:linear-gradient(135deg,#b8860b,#1a5c52);
               display:flex;align-items:center;justify-content:center;
               font-size:1.9rem;font-weight:700;color:white;margin:0 auto 0.9rem;'>
            {u["name"][0].upper()}
          </div>
          <div style='font-family:Cormorant Garamond,serif;font-size:1.3rem;font-weight:700;'>{u["name"]}</div>
          <div style='color:#8a7f74;font-size:0.82rem;margin:0.25rem 0;'>{u["email"]}</div>
          <div style='margin:0.65rem 0;'><span class='badge bg-teal'>{u["role_label"]}</span></div>
          <div><span class='badge' style='background:{sub_c}18;color:{sub_c};border:1px solid {sub_c}40;'>
            💎 {u.get("subscription","bepul").title()} Obuna
          </span></div>
        </div>
        """,unsafe_allow_html=True)
    with c2:
        sc=st.columns(2)
        for i,(icon,lbl,val) in enumerate([
            ("⭐","Jami Ball",u.get("points",0)),("📚","O'qilgan",u.get("books_read",0)),
            ("🔥","Streak (kun)",u.get("streak",0)),("🏆","Reyting","#47"),
        ]):
            with sc[i%2]:
                st.markdown(f"""
                <div class='kcard' style='text-align:center;padding:1.1rem;'>
                  <div style='font-size:1.4rem;'>{icon}</div>
                  <div style='font-family:Cormorant Garamond,serif;font-size:1.8rem;font-weight:700;color:#b8860b;'>{val}</div>
                  <div style='font-size:0.75rem;color:#8a7f74;'>{lbl}</div>
                </div>
                """,unsafe_allow_html=True)

    st.markdown("<div class='section-h' style='font-size:1.25rem;'>📖 O'qish Jarayonim</div>",unsafe_allow_html=True)
    for bk,prog in [(BOOKS["shaxsiy_rivojlanish"][0],67),(BOOKS["biznes"][0],100),(BOOKS["psixologiya"][0],32)]:
        st.markdown(f"""
        <div class='kcard' style='display:flex;align-items:center;gap:0.9rem;padding:0.9rem;'>
          <img src='{bk["img"]}' style='width:46px;height:60px;object-fit:cover;border-radius:7px;flex-shrink:0;'
               onerror="this.src='https://via.placeholder.com/46x60/f5ede0/b8860b?text=📚'">
          <div style='flex:1;'>
            <div style='font-weight:600;font-size:0.88rem;'>{bk["title"]}</div>
            <div style='font-size:0.73rem;color:#8a7f74;margin:0.18rem 0;'>{bk["author"]}</div>
            <div class='prog-bar'><div class='prog-fill' style='width:{prog}%;background:{"#b8860b" if prog==100 else "linear-gradient(90deg,#1a5c52,#3da08f)"};'></div></div>
            <div style='font-size:0.7rem;color:#8a7f74;margin-top:0.18rem;'>{"✅ Tugatildi!" if prog==100 else f"{prog}% o'qildi"}</div>
          </div>
        </div>
        """,unsafe_allow_html=True)

    st.markdown("<div class='section-h' style='font-size:1.25rem;'>💡 Qiziqishlarimni yangilash</div>",unsafe_allow_html=True)
    ni=st.multiselect("Qiziqishlarim",list(CAT.values()),
       default=[CAT.get(i,"") for i in u.get("interests",[]) if i in CAT],key="prof_ints")
    if st.button("💾 Saqlash",key="save_ints"):
        rv={v:k for k,v in CAT.items()}
        st.session_state.user["interests"]=[rv[i] for i in ni if i in rv]
        st.success("✅ Qiziqishlar saqlandi!")

    if u.get("subscription","bepul")=="bepul":
        st.markdown("""
        <div class='notif' style='margin-top:1rem;'>
          <div style='font-size:1.8rem;'>💎</div>
          <div>
            <div style='font-weight:700;'>Oylik 19 000 so'm bilan premium oching!</div>
            <div style='font-size:0.82rem;color:#8a7f74;'>Audio, video, cheksiz kitoblar, oylik sovrinlar.</div>
          </div>
        </div>
        """,unsafe_allow_html=True)
        if st.button("💎 Obuna haqida ko'proq",key="prof_pricing"): go("pricing")

# ══════════════════════════════════════════════════════════════
# ROUTER
# ══════════════════════════════════════════════════════════════
def main():
    page=st.session_state.page
    if page!="login":
        sidebar()
    else:
        with st.sidebar:
            st.markdown("""
            <div style='padding:1.5rem 0;text-align:center;'>
              <div style='font-family:Cormorant Garamond,serif;font-size:2rem;font-weight:700;color:#e8c878;'>📚 KitobAI</div>
              <div style='font-size:0.7rem;color:rgba(253,248,240,0.4);'>Bilim Platformasi</div>
            </div>
            """,unsafe_allow_html=True)

    if page=="login":          page_login()
    elif page=="home":         page_home()
    elif page=="library":      page_library()
    elif page=="audio":        page_audio()
    elif page=="video":        page_video()
    elif page=="quiz":         page_quiz()
    elif page=="leaderboard":  page_leaderboard()
    elif page=="history":      page_history()
    elif page=="persons":      page_persons()
    elif page=="places":       page_places()
    elif page=="chat":         page_chat()
    elif page=="sign":         page_sign()
    elif page=="aiteacher":    page_aiteacher()
    elif page=="pricing":      page_pricing()
    elif page=="time":         page_time()
    elif page=="profile":      page_profile()
    else:                      go("home")

main()
