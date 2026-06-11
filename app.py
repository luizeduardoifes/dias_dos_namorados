import streamlit as st
import streamlit.components.v1 as components
from datetime import date, datetime
import os
import base64
from pathlib import Path

# ── HEIC support ─────────────────────────────────────────────────────────────
try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
    HEIC_SUPPORT = True
except ImportError:
    HEIC_SUPPORT = False

from PIL import Image
import io

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Para Samira 💕",
    page_icon="💕",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Constants ─────────────────────────────────────────────────────────────────
START_DATE = date(2025, 1, 25)
PARTNER_NAME = "Samira"
MP3_FILE = "ed-sheeran-thinking-out-loud-lyrics-128-ytshorts.savetube.me.mp3"

# ── Image loader ──────────────────────────────────────────────────────────────
SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}

def load_images_from_folder(folder: str = "img") -> list:
    folder_path = Path(folder)
    if not folder_path.exists():
        return []
    images = []
    for f in sorted(folder_path.iterdir()):
        if f.suffix.lower() in SUPPORTED_EXTS:
            try:
                img = Image.open(f)
                if img.mode in ("RGBA", "P", "CMYK"):
                    img = img.convert("RGB")
                elif img.mode != "RGB":
                    img = img.convert("RGB")
                img.thumbnail((800, 800), Image.LANCZOS)
                buf = io.BytesIO()
                img.save(buf, format="JPEG", quality=88)
                b64 = base64.b64encode(buf.getvalue()).decode()
                images.append({"path": str(f), "b64": b64, "name": f.stem})
            except Exception as e:
                st.warning(f"Não foi possível carregar {f.name}: {e}")
    return images

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400;1,700&family=Lato:wght@300;400;700&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background: #0d0d0d !important;
}
[data-testid="stMain"] { background: transparent !important; }
.main .block-container { padding: 0 !important; max-width: 100% !important; }
#MainMenu, footer, header { display: none !important; }

.page-wrapper {
    background: linear-gradient(160deg, #0d0d0d 0%, #1a0a0a 40%, #0d0d0d 100%);
    min-height: 100vh;
    font-family: 'Lato', sans-serif;
    color: #f5e6e8;
    padding: 0;
    overflow-x: hidden;
}

/* ---- Music indicator (fixed) ---- */
.music-notice {
    position: fixed;
    bottom: 20px;
    right: 20px;
    z-index: 9999;
    background: rgba(18,5,10,0.92);
    border: 1px solid rgba(200,40,74,0.4);
    border-radius: 50px;
    padding: 10px 18px 10px 14px;
    display: flex;
    align-items: center;
    gap: 10px;
    backdrop-filter: blur(12px);
    font-family: 'Lato', sans-serif;
    font-size: 12px;
    color: rgba(245,230,232,0.7);
    letter-spacing: 0.5px;
    box-shadow: 0 4px 24px rgba(200,40,74,0.2);
}
.music-dot {
    width: 8px; height: 8px;
    background: #e8304a;
    border-radius: 50%;
    animation: musicPulse 1.2s ease-in-out infinite;
    flex-shrink: 0;
}
@keyframes musicPulse {
    0%,100% { transform: scale(1); opacity:1; }
    50% { transform: scale(1.6); opacity:0.6; }
}
.music-bars { display: flex; align-items: flex-end; gap: 2px; height: 14px; }
.music-bar { width: 3px; background: #e8304a; border-radius: 2px; animation: barBounce 0.8s ease-in-out infinite; }
.music-bar:nth-child(1) { animation-delay: 0s;    height: 6px; }
.music-bar:nth-child(2) { animation-delay: 0.15s; height: 10px; }
.music-bar:nth-child(3) { animation-delay: 0.3s;  height: 14px; }
.music-bar:nth-child(4) { animation-delay: 0.15s; height: 8px; }
@keyframes barBounce {
    0%,100% { transform: scaleY(0.4); }
    50%      { transform: scaleY(1);   }
}

/* ---- Hero ---- */
.hero {
    position: relative; text-align: center;
    padding: 80px 24px 60px;
    background: radial-gradient(ellipse 80% 50% at 50% -10%, rgba(200,40,80,0.22) 0%, transparent 70%),
                linear-gradient(180deg, #1a0505 0%, transparent 100%);
    border-bottom: 1px solid rgba(200,60,80,0.18);
}
.hero-eyebrow { font-size: 11px; font-weight: 700; letter-spacing: 5px; text-transform: uppercase; color: #c8284a; margin-bottom: 20px; }
.hero-title { font-family: 'Playfair Display', serif; font-size: clamp(3rem, 10vw, 6.5rem); font-weight: 700; font-style: italic; line-height: 1.05; color: #f5e6e8; letter-spacing: -1px; margin: 0 0 12px; }
.hero-title span { color: #e8304a; font-style: normal; }
.hero-sub { font-weight: 300; font-size: 1.1rem; color: rgba(245,230,232,0.55); letter-spacing: 1px; margin-top: 8px; }

/* ---- Floating hearts ---- */
.hearts-bg { position: fixed; top:0; left:0; width:100%; height:100%; pointer-events:none; z-index:0; overflow:hidden; }
.heart-float { position: absolute; bottom: -60px; font-size: 1.4rem; opacity: 0; animation: floatUp linear infinite; }
@keyframes floatUp {
    0%   { transform: translateY(0) rotate(-15deg); opacity: 0; }
    10%  { opacity: 0.35; }
    90%  { opacity: 0.15; }
    100% { transform: translateY(-110vh) rotate(15deg); opacity: 0; }
}

/* ---- Gallery ---- */
.gallery-section { position: relative; z-index: 1; padding: 60px 24px; border-top: 1px solid rgba(200,60,80,0.12); }
.section-heading { text-align: center; font-family: 'Playfair Display', serif; font-size: 2.2rem; font-style: italic; color: #f5e6e8; margin-bottom: 8px; }
.section-sub { text-align: center; font-size: 11px; letter-spacing: 4px; text-transform: uppercase; color: rgba(200,40,74,0.7); margin-bottom: 40px; }
.gallery-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; max-width: 900px; margin: 0 auto; }
.photo-card-img { position: relative; border-radius: 20px; overflow: hidden; aspect-ratio: 1; border: 1px solid rgba(200,40,74,0.3); cursor: pointer; transition: transform 0.3s, box-shadow 0.3s; }
.photo-card-img:hover { transform: scale(1.03); box-shadow: 0 20px 60px rgba(200,40,74,0.35); }
.photo-card-img img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.4s; }
.photo-card-img:hover img { transform: scale(1.07); }
.photo-card-img .overlay { position: absolute; bottom: 0; left: 0; right: 0; padding: 28px 16px 16px; background: linear-gradient(to top, rgba(13,0,5,0.85) 0%, transparent 100%); }
.photo-card-img .overlay p { font-family: 'Playfair Display', serif; font-style: italic; font-size: 0.9rem; color: rgba(245,230,232,0.9); margin: 0; text-align: center; }
.photo-card { position: relative; border-radius: 20px; overflow: hidden; aspect-ratio: 1; background: linear-gradient(135deg, rgba(200,40,74,0.15), rgba(100,10,30,0.4)); border: 1px solid rgba(200,40,74,0.2); display: flex; align-items: center; justify-content: center; flex-direction: column; gap: 12px; transition: transform 0.3s, box-shadow 0.3s; }
.photo-card:hover { transform: scale(1.03); box-shadow: 0 20px 60px rgba(200,40,74,0.3); }
.photo-emoji { font-size: 4rem; }
.photo-caption { font-family: 'Playfair Display', serif; font-style: italic; font-size: 0.95rem; color: rgba(245,230,232,0.7); text-align: center; padding: 0 16px; }

/* ---- Letter ---- */
.letter-section { position: relative; z-index: 1; padding: 60px 24px; border-top: 1px solid rgba(200,60,80,0.12); }
.letter-card { max-width: 620px; margin: 0 auto; background: rgba(255,255,255,0.03); border: 1px solid rgba(200,40,74,0.2); border-radius: 24px; padding: 52px 48px; backdrop-filter: blur(12px); position: relative; }
.letter-card::before { content: '❝'; position: absolute; top: -18px; left: 40px; font-size: 4rem; color: #c8284a; line-height: 1; font-family: 'Playfair Display', serif; }
.letter-text { font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.15rem; line-height: 1.85; color: rgba(245,230,232,0.85); }
.letter-signature { margin-top: 32px; font-size: 11px; letter-spacing: 4px; text-transform: uppercase; color: #c8284a; }

/* ---- Timeline ---- */
.memories-section { position: relative; z-index: 1; padding: 60px 24px; border-top: 1px solid rgba(200,60,80,0.12); }
.memory-timeline { max-width: 600px; margin: 0 auto; position: relative; padding-left: 32px; }
.memory-timeline::before { content: ''; position: absolute; left: 6px; top: 0; bottom: 0; width: 1px; background: linear-gradient(to bottom, transparent, #c8284a 15%, #c8284a 85%, transparent); }
.memory-item { position: relative; margin-bottom: 36px; }
.memory-item::before { content: '♥'; position: absolute; left: -29px; top: 2px; font-size: 10px; color: #e8304a; }
.memory-date { font-size: 10px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; color: #c8284a; margin-bottom: 4px; }
.memory-title { font-family: 'Playfair Display', serif; font-size: 1.1rem; color: #f5e6e8; margin-bottom: 4px; }
.memory-desc { font-size: 0.88rem; color: rgba(245,230,232,0.5); line-height: 1.6; }

/* ---- Footer ---- */
.footer { position: relative; z-index: 1; text-align: center; padding: 48px 24px 80px; border-top: 1px solid rgba(200,60,80,0.12); }
.footer-heart { font-size: 2.5rem; display: block; margin-bottom: 16px; animation: pulse 1.8s ease-in-out infinite; }
@keyframes pulse { 0%,100% { transform: scale(1); } 50% { transform: scale(1.2); } }
.footer-text { font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.4rem; color: rgba(245,230,232,0.7); }
.footer-text span { color: #e8304a; font-style:normal; font-weight:700; }
</style>
""", unsafe_allow_html=True)

# ── Música: botão de play visível dentro de components.html ──────────────────
# Browsers bloqueiam autoplay sem interação do usuário.
# A solução é um botão estilizado que o usuário clica UMA vez — depois toca e faz loop para sempre.
MP3_PATH = Path(MP3_FILE)
if MP3_PATH.exists():
    mp3_bytes = MP3_PATH.read_bytes()
    mp3_b64 = base64.b64encode(mp3_bytes).decode("utf-8")
    music_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
    * {{ margin:0; padding:0; box-sizing:border-box; }}
    body {{ background: transparent; }}

    #play-btn {{
        position: fixed;
        bottom: 20px;
        right: 20px;
        z-index: 9999;
        background: rgba(18,5,10,0.92);
        border: 1px solid rgba(200,40,74,0.4);
        border-radius: 50px;
        padding: 10px 18px 10px 14px;
        display: flex;
        align-items: center;
        gap: 10px;
        backdrop-filter: blur(12px);
        font-family: 'Lato', sans-serif;
        font-size: 12px;
        color: rgba(245,230,232,0.85);
        letter-spacing: 0.5px;
        cursor: pointer;
        box-shadow: 0 4px 24px rgba(200,40,74,0.2);
        transition: all 0.3s;
        outline: none;
    }}
    #play-btn:hover {{ background: rgba(200,40,74,0.2); color: #fff; }}

    .dot {{
        width: 8px; height: 8px;
        background: #e8304a;
        border-radius: 50%;
        flex-shrink: 0;
    }}
    .dot.pulse {{ animation: mp 1.2s ease-in-out infinite; }}
    @keyframes mp {{ 0%,100%{{transform:scale(1);opacity:1}} 50%{{transform:scale(1.6);opacity:0.6}} }}

    .bars {{ display:flex; align-items:flex-end; gap:2px; height:14px; }}
    .bar {{ width:3px; background:#e8304a; border-radius:2px; }}
    .bar.anim {{ animation: bb 0.8s ease-in-out infinite; }}
    .bar:nth-child(1) {{ height:6px;  animation-delay:0s;    }}
    .bar:nth-child(2) {{ height:10px; animation-delay:0.15s; }}
    .bar:nth-child(3) {{ height:14px; animation-delay:0.3s;  }}
    .bar:nth-child(4) {{ height:8px;  animation-delay:0.15s; }}
    @keyframes bb {{ 0%,100%{{transform:scaleY(0.4)}} 50%{{transform:scaleY(1)}} }}

    #label {{ white-space: nowrap; }}
    </style>
    </head>
    <body>
    <audio id="bgMusic" loop preload="auto">
        <source src="data:audio/mpeg;base64,{mp3_b64}" type="audio/mpeg">
    </audio>

    <button id="play-btn" onclick="startMusic()">
        <span class="dot" id="dot"></span>
        <div class="bars" id="bars">
            <div class="bar" id="b1"></div>
            <div class="bar" id="b2"></div>
            <div class="bar" id="b3"></div>
            <div class="bar" id="b4"></div>
        </div>
        <span id="label">▶ Tocar nossa música 🎵</span>
    </button>

    <script>
    var audio   = document.getElementById('bgMusic');
    var btn     = document.getElementById('play-btn');
    var label   = document.getElementById('label');
    var dot     = document.getElementById('dot');
    var bars    = [document.getElementById('b1'),document.getElementById('b2'),
                   document.getElementById('b3'),document.getElementById('b4')];
    var playing = false;

    function startMusic() {{
        if (!playing) {{
            audio.play().then(function() {{
                playing = true;
                label.textContent = 'Nossa música 🎵';
                dot.classList.add('pulse');
                bars.forEach(function(b){{ b.classList.add('anim'); }});
                btn.onclick = toggleMusic;
            }}).catch(function(e){{ label.textContent = '⚠ Clique novamente'; }});
        }}
    }}

    function toggleMusic() {{
        if (audio.paused) {{
            audio.play();
            label.textContent = 'Nossa música 🎵';
            dot.classList.add('pulse');
            bars.forEach(function(b){{ b.classList.add('anim'); }});
        }} else {{
            audio.pause();
            label.textContent = '⏸ Pausado';
            dot.classList.remove('pulse');
            bars.forEach(function(b){{ b.classList.remove('anim'); }});
        }}
    }}

    // Garante loop manual (redundância)
    audio.addEventListener('ended', function() {{
        audio.currentTime = 0;
        audio.play();
    }});
    </script>
    </body>
    </html>
    """
    components.html(music_html, height=60)
else:
    # MP3 não encontrado — mostra aviso
    st.markdown("""
    <div style="position:fixed;bottom:20px;right:20px;z-index:9999;
        background:rgba(18,5,10,0.92);border:1px solid rgba(200,40,74,0.4);
        border-radius:50px;padding:10px 18px;font-family:sans-serif;font-size:12px;
        color:rgba(245,230,232,0.6);">
        🎵 MP3 não encontrado
    </div>
    """, unsafe_allow_html=True)

# ── Floating hearts ───────────────────────────────────────────────────────────
st.markdown("""
<div class="hearts-bg" id="hearts-bg"></div>
<script>
(function(){
    var bg = document.getElementById('hearts-bg');
    if (!bg) return;
    var emojis = ['❤️','💕','💗','💓','💖','🌹','💝','💞'];
    function spawnHeart() {
        var h = document.createElement('span');
        h.className = 'heart-float';
        h.textContent = emojis[Math.floor(Math.random() * emojis.length)];
        h.style.left = Math.random() * 100 + 'vw';
        var dur = 7 + Math.random() * 9;
        h.style.animationDuration = dur + 's';
        h.style.fontSize = (0.9 + Math.random() * 1.4) + 'rem';
        bg.appendChild(h);
        setTimeout(function(){ bg.removeChild(h); }, (dur + 0.5) * 1000);
    }
    setInterval(spawnHeart, 700);
    for(var i=0;i<6;i++) spawnHeart();
})();
</script>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="page-wrapper">
<div class="hero">
    <p class="hero-eyebrow">12 de Junho · Dia dos Namorados</p>
    <h1 class="hero-title">Para<br><span>{PARTNER_NAME}</span></h1>
    <p class="hero-sub">com todo o amor do mundo 🌹</p>
</div>
""", unsafe_allow_html=True)

# ── Contador em tempo real via components.html (JS puro dentro de iframe isolado) ──
# Passamos a data de início do Python para o JS. O JS atualiza os números a cada segundo
# sem precisar de st.rerun nem de comunicação com o servidor.
start_ts = int(datetime.combine(START_DATE, datetime.min.time()).timestamp()) * 1000  # ms

counter_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,700&family=Lato:wght@300;400;700&display=swap');
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
    background: transparent;
    font-family: 'Lato', sans-serif;
    color: #f5e6e8;
}}
.counter-section {{
    padding: 60px 24px;
    text-align: center;
    background: transparent;
}}
.counter-label {{
    font-size: 11px; font-weight: 700;
    letter-spacing: 5px; text-transform: uppercase;
    color: #c8284a; margin-bottom: 32px;
}}
.counter-grid {{
    display: flex; justify-content: center;
    gap: 10px; flex-wrap: wrap;
    max-width: 640px; margin: 0 auto 32px;
}}
.counter-card {{
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(200,40,74,0.25);
    border-radius: 16px; padding: 22px 18px 16px;
    min-width: 90px;
    transition: transform 0.2s;
}}
.counter-card:hover {{ transform: translateY(-4px); }}
.counter-num {{
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem; font-weight: 700;
    color: #e8304a; line-height: 1; display: block;
}}
.counter-unit {{
    font-size: 10px; font-weight: 700;
    letter-spacing: 3px; text-transform: uppercase;
    color: rgba(245,230,232,0.4); margin-top: 6px; display: block;
}}
.total-days {{
    font-family: 'Playfair Display', serif;
    font-style: italic; font-size: 1.05rem;
    color: rgba(245,230,232,0.5); margin-top: 8px;
}}
.total-days span {{ color: #e8304a; font-style: normal; font-weight: 700; }}
</style>
</head>
<body>
<div class="counter-section">
    <p class="counter-label">Juntos há</p>
    <div class="counter-grid">
        <div class="counter-card"><span class="counter-num" id="c-years">0</span><span class="counter-unit" id="u-years">Anos</span></div>
        <div class="counter-card"><span class="counter-num" id="c-months">0</span><span class="counter-unit" id="u-months">Meses</span></div>
        <div class="counter-card"><span class="counter-num" id="c-days">0</span><span class="counter-unit" id="u-days">Dias</span></div>
        <div class="counter-card"><span class="counter-num" id="c-hours">0</span><span class="counter-unit">Horas</span></div>
        <div class="counter-card"><span class="counter-num" id="c-mins">0</span><span class="counter-unit">Min</span></div>
        <div class="counter-card"><span class="counter-num" id="c-secs">0</span><span class="counter-unit">Seg</span></div>
    </div>
    <p class="total-days" id="total-line">...</p>
</div>
<script>
var START = new Date({start_ts});

function pad(n) {{ return n < 10 ? '0' + n : '' + n; }}

function update() {{
    var now = new Date();
    var diffMs = now - START;
    if (diffMs < 0) diffMs = 0;

    var totalSec = Math.floor(diffMs / 1000);
    var totalDays = Math.floor(diffMs / (1000 * 60 * 60 * 24));

    var years  = Math.floor(totalDays / 365);
    var rem    = totalDays % 365;
    var months = Math.floor(rem / 30);
    var days   = rem % 30;
    var hours  = Math.floor((diffMs % (1000*60*60*24)) / (1000*60*60));
    var mins   = Math.floor((diffMs % (1000*60*60))    / (1000*60));
    var secs   = Math.floor((diffMs % (1000*60))       / 1000);

    document.getElementById('c-years').textContent  = years;
    document.getElementById('c-months').textContent = months;
    document.getElementById('c-days').textContent   = days;
    document.getElementById('c-hours').textContent  = pad(hours);
    document.getElementById('c-mins').textContent   = pad(mins);
    document.getElementById('c-secs').textContent   = pad(secs);

    document.getElementById('u-years').textContent  = years  === 1 ? 'Ano'  : 'Anos';
    document.getElementById('u-months').textContent = months === 1 ? 'Mês'  : 'Meses';
    document.getElementById('u-days').textContent   = days   === 1 ? 'Dia'  : 'Dias';

    document.getElementById('total-line').innerHTML =
        'Isso são <span>' + totalDays + '</span> dias escolhendo você ❤️';
}}

update();
setInterval(update, 1000);
</script>
</body>
</html>
"""

components.html(counter_html, height=340)

# ── Gallery ───────────────────────────────────────────────────────────────────
images = load_images_from_folder("img")

CAPTIONS = [
    "O primeiro olhar que mudou tudo",
    "Noites que nunca queremos terminar",
    "25 de Janeiro — nosso começo 🌹",
    "A nossa música, só nossa 🎶",
    "Cada dia melhor que o anterior 💫",
    "Os sorrisos que guardo no coração",
    "Momentos que valem uma eternidade",
    "Onde você está, é onde eu quero estar",
    "Tudo fica mais bonito do seu lado",
    "Uma história que não tem fim 🌙",
]

FALLBACK_CARDS = [
    ("🌅", "O primeiro olhar que mudou tudo"),
    ("🌙", "Noites que nunca queremos terminar"),
    ("🌹", "25 de Janeiro — nosso começo"),
    ("🎶", "A nossa música, só nossa"),
    ("💫", "Cada dia melhor que o anterior"),
    ("💕", "Os sorrisos que guardo no coração"),
]

st.markdown("""
<div class="gallery-section">
    <h2 class="section-heading">Nossos Momentos</h2>
    <p class="section-sub">cada memória, um tesouro</p>
    <div class="gallery-grid">
""", unsafe_allow_html=True)

if images:
    for i, img_data in enumerate(images):
        caption = CAPTIONS[i % len(CAPTIONS)]
        st.markdown(f"""
        <div class="photo-card-img">
            <img src="data:image/jpeg;base64,{img_data['b64']}" alt="{caption}" loading="lazy" />
            <div class="overlay"><p>{caption}</p></div>
        </div>
        """, unsafe_allow_html=True)
else:
    for emoji, caption in FALLBACK_CARDS:
        st.markdown(f"""
        <div class="photo-card">
            <span class="photo-emoji">{emoji}</span>
            <p class="photo-caption">{caption}</p>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("""
    </div>
    <p style="text-align:center;font-size:12px;color:rgba(200,40,74,0.5);margin-top:20px;letter-spacing:2px;">
    ✦ Coloque suas fotos na pasta <code style="color:#c8284a;">img/</code> para aparecerem aqui ✦
    </p>
    """, unsafe_allow_html=True)

st.markdown("</div></div>", unsafe_allow_html=True)

# ── Love Letter ───────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="letter-section">
    <h2 class="section-heading">Uma carta pra você</h2>
    <p class="section-sub">do fundo do coração</p>
    <div class="letter-card">
        <p class="letter-text">
            {PARTNER_NAME}, desde aquele 25 de janeiro de 2025, cada manhã ficou mais bonita
            e cada dia ganhou um sentido diferente.<br><br>
            Você é aquela pessoa rara que faz o tempo voar e, ao mesmo tempo,
            faz cada momento valer a pena ser lembrado.
            Com você aprendi que amar é escolher, todo dia, de novo e de novo, com alegria.<br><br>
            Hoje, no nosso Dia dos Namorados, quero que você saiba: você é o melhor capítulo
            da minha história. E mal posso esperar para escrever todos os próximos ao seu lado.
        </p>
        <p class="letter-signature">Com amor, sempre — 12 de Junho 💕</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Timeline ──────────────────────────────────────────────────────────────────
today_days = (date.today() - START_DATE).days
st.markdown(f"""
<div class="memories-section">
    <h2 class="section-heading">Nossa história</h2>
    <p class="section-sub">linha do tempo</p>
    <div class="memory-timeline">
        <div class="memory-item">
            <p class="memory-date">25 Jan 2025</p>
            <p class="memory-title">O começo de tudo ✨</p>
            <p class="memory-desc">O dia em que dissemos "sim" um ao outro e tudo mudou para melhor.</p>
        </div>
        <div class="memory-item">
            <p class="memory-date">Primeiros meses</p>
            <p class="memory-title">Descobrindo cada detalhe 🔍</p>
            <p class="memory-desc">Cada conversa, cada risada, cada silêncio — aprendendo o que é você.</p>
        </div>
        <div class="memory-item">
            <p class="memory-date">Hoje · {today_days} dias</p>
            <p class="memory-title">Mais fortes do que nunca 💪❤️</p>
            <p class="memory-desc">Aqui estamos, felizes, juntos, e com muito mais pela frente.</p>
        </div>
        <div class="memory-item">
            <p class="memory-date">O futuro</p>
            <p class="memory-title">Infinitos capítulos ainda por vir 🌠</p>
            <p class="memory-desc">Cada dia é uma nova página que mal podemos esperar para escrever juntos.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="footer">
    <span class="footer-heart">❤️</span>
    <p class="footer-text">Te amo, <span>{PARTNER_NAME}</span> ♥</p>
</div>
</div>
""", unsafe_allow_html=True)