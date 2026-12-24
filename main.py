"""Christmas surprise, all in one file.
Run:  streamlit run app.py
"""
import base64
import html
import random
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

HERE = Path(__file__).parent
PASSWORD = "jojo"

# ----- Edit your words here -----
CONTENT = {
    "title": "Happy Christmas, Jojo!",
    "message": "\n".join([
        "This website runs on friendship, happiness, Christmas magic, and a little bit of Python 🎄✨",
        "All to celebrate you, my amazing Euler identity Jojo 🐇💕",
        "You're one of the best people in my life, and you make so many ordinary days feel special.",
        "Thank you for all the laughs, crazy moments, beautiful memories, and endless fun we've shared 🥹❤️",
        "May your Christmas be warm, bright, and filled with happiness, sweet surprises, and unforgettable moments 🎅🏻🎁❄️",
        "May the coming year bring you endless smiles, success, and everything your heart wishes for 🌟",
        "And no matter what life brings, you'll always be one of my favorite people and have a special place in my life. Happy Christmas, bestie! ❤️🐰",
    ]),
    "side": "All I want for Christmas is to see you smile ❤️\n"
            "Stay cozy, laugh loud, and make me the cake you make with nesquik 😝😝",
    "caption": "Software engineer powered by algorithms, hot chocolate, "
               "and questionable programming skills 😝",
}

# Your files, placed next to this script. Missing ones are skipped.
FILES = {"background": "bg.jpg", "photo": "aaaa.jpg", "photo2": "jojo1.jpg",
         "photo3": "jojo2.jpg", "music": "aud2.mp3"}


def load_content() -> dict:
    data = dict(CONTENT)
    for key, name in FILES.items():
        path = HERE / name
        if path.exists():
            data[key] = base64.b64encode(path.read_bytes()).decode()
    return data


st.set_page_config(page_title="A Christmas Surprise", page_icon="🎄", layout="wide")

# ---------- Shared style ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@700&family=Nunito:wght@400;700&display=swap');
[data-testid="stAppViewContainer"] { background: linear-gradient(#0b1d3a, #14345c 70%, #1f4a6e); }
[data-testid="stHeader"] { background: transparent; }
h1.xmas { font-family: 'Mountains of Christmas', cursive; color: #ffd166; text-align: center;
          font-size: clamp(2.4rem, 6vw, 4.5rem); text-shadow: 0 0 18px rgb(255 209 102 / .6); }
.card { background: rgb(14 59 46 / .85); border: 3px solid #c8102e; border-radius: 18px;
        padding: 24px; color: #fffaf0; font: 1.1rem/1.6 'Nunito', sans-serif; white-space: pre-wrap; }
.card.blue { background: rgb(30 90 200 / .3); border: none; }  /* .3 = 70% see-through */
.card.clear { background: none; border: none; text-shadow: 0 2px 6px rgb(0 0 0 / .8); }
.photo { width: 100%; max-height: 460px; object-fit: cover; border-radius: 18px; }
.snow, .tree { position: fixed; pointer-events: none; z-index: 50; }
.snow { top: -5vh; color: white; animation: fall linear infinite; }
@keyframes fall { to { transform: translate(5vw, 110vh) rotate(360deg); } }
.tree { right: 2vw; bottom: 8px; text-align: center; font-size: 17px; line-height: 1.1; }
.tree b { display: block; margin: 0 auto; height: 3em; width: var(--w);
          background: #1b7a4b; clip-path: polygon(50% 0, 100% 100%, 0 100%); margin-top: -1em; }
.tree span { display: block; color: #ffd166; font-size: 2rem; margin-bottom: .4em;
             animation: twinkle 1.5s ease-in-out infinite alternate; }
.tree i { display: block; margin: -.9em auto 0; position: relative; font-style: normal;
          letter-spacing: .5em; font-size: .6em; animation: twinkle .9s infinite alternate; }
.tree u { display: block; width: 22px; height: 24px; margin: auto; background: #7b4a2d; }
@keyframes twinkle { from { opacity: .45; } to { opacity: 1; } }
@media (max-width: 700px) { .tree { display: none; } }
@media (prefers-reduced-motion: reduce) { .snow { display: none; } }
</style>
""", unsafe_allow_html=True)


def snow():
    rnd = random.Random(25)
    flakes = "".join(
        f'<div class="snow" style="left:{rnd.uniform(0, 100):.1f}vw;'
        f'font-size:{rnd.randint(10, 26)}px;opacity:{rnd.uniform(.4, .9):.2f};'
        f'animation-duration:{rnd.uniform(7, 16):.1f}s;'
        f'animation-delay:-{rnd.uniform(0, 16):.1f}s">❄</div>'
        for _ in range(60)
    )
    st.markdown(flakes, unsafe_allow_html=True)


# ---------- Password gate ----------
if "data" not in st.session_state:
    snow()
    st.markdown('<h1 class="xmas">Santa left something for you 🎁</h1>', unsafe_allow_html=True)
    _, middle, _ = st.columns([1, 1, 1])
    with middle:
        with st.form("gate"):
            password = st.text_input("Password", type="password")
            opened = st.form_submit_button("Open your gift", use_container_width=True)
    if opened:
        if password == PASSWORD:
            st.session_state.data = load_content()
            st.rerun()
        middle.error("That password didn't open the gift. Try again.")
    st.stop()

data = st.session_state.data

if "background" in data:
    st.markdown(
        '<style>[data-testid="stAppViewContainer"] { background: '
        'linear-gradient(rgb(11 29 58 / .45), rgb(11 29 58 / .45)), '
        f'url("data:image/jpeg;base64,{data["background"]}") center / cover fixed; }}</style>',
        unsafe_allow_html=True,
    )

# ---------- Music (loops, with an on/off button) ----------
if "music" in data:
    components.html("""
<script>
const doc = window.parent.document;
if (!doc.getElementById("xm-btn")) {
    const s = doc.createElement("script");
    s.textContent = `(() => {
        const a = new Audio("data:audio/mpeg;base64,__B64__");
        a.loop = true;
        const b = document.createElement("button");
        b.id = "xm-btn";
        b.title = "Music on/off";
        b.style.cssText = "position:fixed;left:16px;bottom:16px;z-index:9999;width:48px;height:48px;border-radius:50%;border:2px solid #ffd166;background:#c8102e;font-size:22px;cursor:pointer";
        const icon = () => b.textContent = a.paused ? "🔇" : "🔊";
        a.onplay = a.onpause = icon;
        b.onclick = () => a.paused ? a.play() : a.pause();
        document.body.appendChild(b);
        icon();
        a.play().catch(() => {});
    })();`;
    doc.head.appendChild(s);
}
</script>
""".replace("__B64__", data["music"]), height=0)

# ---------- The show ----------
snow()
tree = "".join(
    f'<b style="--w:{w}px"></b><i>{lights}</i>'
    for w, lights in [(70, "🔴"), (110, "🟡🔵"), (150, "🔴🟡🔴"), (190, "🔵🔴🟡🔵")]
)
st.markdown(f'<div class="tree"><span>★</span>{tree}<u></u></div>', unsafe_allow_html=True)
st.markdown(f'<h1 class="xmas">{html.escape(data["title"])}</h1>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)


def type_out(slot, text: str, delay: float = 0.1, style: str = ""):
    if not st.session_state.get("typed"):
        for i in range(1, len(text)):
            slot.markdown(f'<div class="card {style}">{html.escape(text[:i])}|</div>',
                          unsafe_allow_html=True)
            time.sleep(delay)
    slot.markdown(f'<div class="card {style}">{html.escape(text)}</div>', unsafe_allow_html=True)


# Reserve the slots first so the layout doesn't jump while typing
with col1:
    message_slot = st.empty()
with col2:
    side_slot = st.empty()
with col3:
    photo_slot = st.empty()

type_out(message_slot, data["message"], style="blue")
type_out(side_slot, data["side"], style="clear")
# ---------- Fantasy photo carousel (appears once the two texts are finished) ----------
photos = [data[k] for k in ("photo", "photo2", "photo3") if k in data]
if photos:
    cards = "".join(
        f'<figure><b><i style="background-image:url(data:image/jpeg;base64,{p})"></i>'
        f'<img src="data:image/jpeg;base64,{p}"></b></figure>' for p in photos)
    with photo_slot.container():
        components.html("""
<style>
body { margin: 0; overflow: hidden; }
.stage { position: relative; height: 460px; perspective: 900px; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
figure { position: absolute; left: 50%; top: 50%; margin: 0;
         box-sizing: border-box; padding: 5px; border-radius: 26px;
         background: linear-gradient(135deg, #ffd166, #fff6d5, #c8102e, #ffd166);
         background-size: 300% 300%; cursor: pointer;
         transition: transform .9s cubic-bezier(.2,.8,.2,1), filter .9s, opacity .9s;
         animation: shine 6s linear infinite alternate; }
img { display: block; width: 100%; height: 100%; object-fit: cover; border-radius: 21px;
      position: relative; pointer-events: none; }
b { display: block; position: relative; height: 100%; overflow: hidden; border-radius: 21px;
    background: #0b1d3a; }
/* a soft blurred copy fills the empty space, so nothing is cut */
i { position: absolute; inset: -30px; background: center / cover; filter: blur(18px) brightness(.7); }
.star { position: absolute; z-index: 20; color: #fff6d5; text-shadow: 0 0 8px #ffd166;
        pointer-events: none; animation: twinkle 2s ease-in-out infinite alternate; }
@keyframes shine { to { background-position: 100% 100%; } }
@keyframes twinkle { from { opacity: 0; transform: scale(.4); }
                     to { opacity: 1; transform: scale(1.2) rotate(40deg); } }
@media (prefers-reduced-motion: reduce) { figure, .star { animation: none; transition: none; } }
</style>
<div class="stage">__CARDS__
</div>
<script>
const stage = document.querySelector(".stage");
const cards = [...document.querySelectorAll("figure")];
const n = cards.length;
let i = 0, timer, startX = 0, swiped = false;
// every frame has the same width and height
function fit() {
    const w = Math.min(460, stage.clientWidth * .83), h = 440;
    cards.forEach(c => {
        c.style.width = `${w}px`;
        c.style.height = `${h}px`;
        c.style.marginLeft = `${8 - stage.clientWidth / 2}px`;   // main photo sits on the left
        c.style.marginTop = `${-h / 2}px`;
    });
}
window.addEventListener("resize", () => { fit(); show(i); });
function show(k) {
    i = (k + n) % n;
    cards.forEach((c, j) => {
        let d = (j - i + n) % n;
        if (d > n / 2) d -= n;
        // only the next photo peeks in, on the right; the others are hidden
        const S = stage.clientWidth, w = parseFloat(c.style.width);
        const peek = (S / 2 - 2 - .335 * w) / .85 + S / 2 - 8 - w / 2;
        c.style.transform = d === 0 ? "none"
            : `translateX(${d === 1 ? peek : -w}px) translateZ(-160px) rotateY(${d === 1 ? -38 : 38}deg)`;
        c.style.opacity = d === 0 || d === 1 ? 1 : 0;
        c.style.pointerEvents = d === 0 || d === 1 ? "auto" : "none";
        c.style.zIndex = 10 - Math.abs(d);
        c.style.filter = d ? "brightness(.5) saturate(.7)" : "none";
        c.classList.toggle("on", d === 0);
    });
    clearInterval(timer);
    timer = setInterval(() => show(i + 1), 4000);
}
cards.forEach((c, j) => c.onclick = () => { if (!swiped) show(j === i ? i + 1 : j); });
// drag with a finger or the mouse
let x0 = null, x0s = 0;
function start(x) { x0 = x; swiped = false; }
function end(x) {
    if (x0 === null) return;
    const move = x - x0;
    x0 = null;
    swiped = Math.abs(move) > 40;
    if (swiped) show(move < 0 ? i + 1 : i - 1);
}
// up/down swipes scroll the page; only sideways swipes change the photo
let y0 = 0;
stage.addEventListener("touchstart", e => {
    start(e.touches[0].clientX);
    y0 = e.touches[0].screenY;
    x0s = e.touches[0].screenX;
}, { passive: true });
stage.addEventListener("touchend", e => {
    const t = e.changedTouches[0];
    if (Math.abs(t.screenY - y0) > Math.abs(t.screenX - x0s)) x0 = null;
    end(t.clientX);
});
stage.addEventListener("touchcancel", () => x0 = null);
stage.addEventListener("mousedown", e => start(e.clientX));
window.addEventListener("mouseup", e => end(e.clientX));
stage.ondragstart = e => e.preventDefault();
for (let k = 0; k < 18; k++) {
    const star = document.createElement("span");
    star.className = "star";
    star.textContent = "✦";
    star.style.cssText = `left:${Math.random() * 95}%;top:${Math.random() * 93}%;` +
        `font-size:${8 + Math.random() * 14}px;animation-delay:-${Math.random() * 2}s`;
    stage.appendChild(star);
}
fit();
show(0);
</script>
""".replace("__CARDS__", cards), height=465)

type_out(st.empty(), data["caption"], 0.03, style="clear")
st.session_state.typed = True
st.snow()

# ---------- Capricorn section ----------
goat_svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none" '
    'stroke="#ffd166" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M26 23C23 9 8 5 5 17c-2 9 9 13 12 6"/>'
    '<path d="M38 23C41 9 56 5 59 17c2 9-9 13-12 6"/>'
    '<path d="M22 26h20l-5 20-5 6-5-6z"/>'
    '<path d="M22 28l-10 5 12 3M42 28l10 5-12 3"/>'
    '<path d="M27 34h1M36 34h1M29 45l3 2 3-2M32 52v8"/>'
    '</svg>'
)
goat_icon = base64.b64encode(goat_svg.encode()).decode()

traits = [
    ("✈️ Loves to travel", "Always ready to discover new places and make new memories."),
    ("🤍 Kind and pure", "Has a caring, sincere heart that makes people feel loved."),
    ("🐐 Stubborn", "Once her mind is made up, good luck changing it 😝"),
]
items = "".join(
    f'<div style="border-top:1px solid rgb(255 255 255 / .2);padding:12px 0">'
    f'<b style="color:#ffd166">{name}</b><br>{text}</div>'
    for name, text in traits
)

st.markdown(
    '<div class="card blue" style="max-width:560px;margin:32px auto;white-space:normal">'
    '<div style="display:flex;align-items:center;gap:16px;margin-bottom:16px">'
    f'<img src="data:image/svg+xml;base64,{goat_icon}" width="72" height="72" alt="Capricorn icon">'
    '<b style="font-size:1.4rem">Jojo, the Capricorn ♑</b>'
    '</div>'
    f'{items}'
    '</div>',
    unsafe_allow_html=True,
)

# ---------- Friendship video button ----------
st.markdown("""
<style>
[data-testid="stButton"] { display: flex; justify-content: center; margin-top: 24px; }
[data-testid="stButton"] button { background: rgb(30 90 200 / .3); border: none;
    border-radius: 18px; padding: 14px 30px; transition: background .2s; }
[data-testid="stButton"] button { max-width: 100%; height: auto; }
[data-testid="stButton"] button * { white-space: normal !important; overflow: visible !important;
    text-overflow: clip !important; overflow-wrap: break-word; text-align: center; }
[data-testid="stButton"] button p { color: #fffaf0; font: 700 1.15rem 'Nunito', sans-serif; }
[data-testid="stButton"] button:hover, [data-testid="stButton"] button:focus-visible,
[data-testid="stButton"] button:active { background: rgb(30 90 200 / .55); }
</style>
""", unsafe_allow_html=True)

_, center, _ = st.columns([1, 1, 1])
with center:
    if st.button("🎁 Click to see what our crazy friendship looks like 😝",
                 key="friend_btn", use_container_width=True):
        st.session_state.show_video = True

    if st.session_state.get("show_video"):
        video = HERE / "friendship.mp4"
        if video.exists():
            st.video(str(video), autoplay=True)
            # pause the Christmas music so the video can be heard
            components.html("""<script>
            const b = window.parent.document.getElementById("xm-btn");
            if (b && b.textContent === "🔊") b.click();
            </script>""", height=0)
        else:
            st.warning("Put friendship.mp4 in the same folder as app.py")
