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
FILES = {"background": "Bg.png", "photo": "aaaa.jpg", "music": "aud2.mp3"}


def encode(name: str):
    path = HERE / name
    return base64.b64encode(path.read_bytes()).decode() if path.exists() else None


def load_content() -> dict:
    data = dict(CONTENT)
    for key in ("photo", "music"):
        if encoded := encode(FILES[key]):
            data[key] = encoded
    return data


st.set_page_config(page_title="A Christmas Surprise", page_icon="🎄", layout="wide")

# ---------- Shared style (dark green and berry red on warm cream) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@700&family=Nunito:wght@400;700&display=swap');
[data-testid="stAppViewContainer"] { background: #fbeeda; }
[data-testid="stHeader"] { background: transparent; }
h1.xmas { font-family: 'Mountains of Christmas', cursive; color: #8f1d2c; text-align: center;
          font-size: clamp(2.4rem, 6vw, 4.5rem); text-shadow: 0 2px 14px #fff; }
.card { border-radius: 18px; padding: 24px; color: #1f3d2b; white-space: pre-wrap;
        font: 1.1rem/1.6 'Nunito', sans-serif; }
.card.paper { background: rgb(255 251 242 / .78); border: 2px solid #c59a4a; }
.card.clear { text-align: center; font-weight: 700; text-shadow: 0 0 8px #fff, 0 0 8px #fff; }
.card.note { color: #8f1d2c; }
.photo { width: 100%; max-height: 460px; object-fit: cover; border-radius: 18px;
         border: 6px solid #fffaf0; box-shadow: 0 8px 24px rgb(120 85 30 / .25); }
/* password screen */
[data-testid="stForm"] { background: rgb(255 251 242 / .85); border: 2px solid #c59a4a; }
[data-testid="stForm"] label p { color: #1f3d2b; font-weight: 700; }
[data-testid="stForm"] [data-baseweb="input"], [data-testid="stForm"] [data-baseweb="base-input"],
[data-testid="stForm"] input { background: #fff; color: #1f3d2b; caret-color: #1f3d2b; }
[data-testid="stForm"] [data-testid="stTextInput"] button { color: #1f3d2b; }
[data-testid="stFormSubmitButton"] button { background: #8f1d2c; border-color: #8f1d2c; }
[data-testid="stFormSubmitButton"] button p { color: #fffaf0; }
[data-testid="InputInstructions"] { color: #5c6b5f; }
.snow { position: fixed; top: -5vh; pointer-events: none; z-index: 50; color: #d4a84f;
        animation: fall linear infinite; }
@keyframes fall { to { transform: translate(5vw, 110vh) rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .snow { display: none; } }
</style>
""", unsafe_allow_html=True)

# Background on both the password screen and the gift
if background := encode(FILES["background"]):
    st.markdown(
        '<style>[data-testid="stAppViewContainer"] { background: #fbeeda '
        f'url("data:image/jpeg;base64,{background}") center bottom / cover fixed; }}</style>',
        unsafe_allow_html=True,
    )


def snow():
    rnd = random.Random(25)
    flakes = "".join(
        f'<div class="snow" style="left:{rnd.uniform(0, 100):.1f}vw;'
        f'font-size:{rnd.randint(10, 22)}px;opacity:{rnd.uniform(.4, .8):.2f};'
        f'animation-duration:{rnd.uniform(7, 16):.1f}s;'
        f'animation-delay:-{rnd.uniform(0, 16):.1f}s">❄</div>'
        for _ in range(40)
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
        b.style.cssText = "position:fixed;left:16px;bottom:16px;z-index:9999;width:48px;height:48px;border-radius:50%;border:2px solid #c59a4a;background:#8f1d2c;font-size:22px;cursor:pointer";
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

type_out(message_slot, data["message"], style="paper")
type_out(side_slot, data["side"], style="clear note")
if "photo" in data:  # appears once the two texts are finished
    photo_slot.markdown(f'<img class="photo" src="data:image/jpeg;base64,{data["photo"]}">',
                        unsafe_allow_html=True)
type_out(st.empty(), data["caption"], 0.03, style="clear")
st.session_state.typed = True
st.snow()
