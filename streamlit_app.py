import streamlit as st
import random
import base64
from PIL import Image

def rain_effect(intensity: int):
    intensity = max(1, intensity)

    drop_count = min(40 * intensity, 800)

    drops_html = ""
    for _ in range(drop_count):
        left = random.uniform(0, 100)
        duration = random.uniform(0.4, max(0.6, 1.8 - intensity * 0.12))
        delay = random.uniform(0, 1.5)
        height = random.uniform(60, 140)
        opacity = random.uniform(0.4, 0.9)

        drops_html += f"""
        <div class="drop" style="
            left:{left}%;
            height:{height}px;
            opacity:{opacity};
            animation-duration:{duration}s;
            animation-delay:{delay}s;">
        </div>
        """

    st.markdown(
        f"""
        <style>
        .rain {{
            pointer-events: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: 9999;
            overflow: hidden;
        }}

        .drop {{
            position: absolute;
            bottom: 100%;
            width: 3px;
            background: linear-gradient(
                to bottom,
                rgba(0,0,0,0),
                rgba(0, 90, 160, 0.9)
            );
            animation: fall linear infinite;
        }}

        @keyframes fall {{
            to {{
                transform: translateY(120vh);
            }}
        }}
        </style>

        <div class="rain">
            {drops_html}
        </div>
        """,
        unsafe_allow_html=True
    )

def thunder_effect(intensity: int):
    intensity = max(1, intensity - 1)

    bolt_count = min(1 + intensity, 6)

    bolts_html = ""
    for _ in range(bolt_count):
        left = random.uniform(5, 95)
        top = random.uniform(0, 30)
        rotation = random.uniform(-30, 30)
        delay = random.uniform(0, 1.2)
        length = random.uniform(250, 500)
        thickness = random.uniform(3, 6)

        bolts_html += f"""
        <div class="lightning-bolt" style="
            left:{left}%;
            top:{top}%;
            height:{length}px;
            width:{thickness}px;
            transform: rotate({rotation}deg);
            animation-delay:{delay}s;">
        </div>
        """

    st.markdown(
        f"""
        <style>
        .thunder-container {{
            pointer-events: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: 9998;
        }}

        .lightning-bolt {{
            position: absolute;
            background: linear-gradient(
                to bottom,
                rgba(255,255,255,0),
                rgba(255,225,120,1),
                rgba(255,255,255,0)
            );
            box-shadow:
                0 0 18px rgba(255,230,150,0.95),
                0 0 55px rgba(255,200,90,0.75),
                0 0 90px rgba(255,180,60,0.6);
            animation: strike 2.4s infinite;
            opacity: 0;
        }}

        @keyframes strike {{
            0% {{ opacity: 0; }}
            2% {{ opacity: 1; }}
            5% {{ opacity: 0; }}
            8% {{ opacity: 0.8; }}
            12% {{ opacity: 0; }}
            100% {{ opacity: 0; }}
        }}
        </style>

        <div class="thunder-container">
            {bolts_html}
        </div>
        """,
        unsafe_allow_html=True
    )

def play_hidden_audio(file_path: str, volume: float):
    with open(file_path, "rb") as audio_file:
        audio_bytes = audio_file.read()
    audio_b64 = base64.b64encode(audio_bytes).decode("ascii")
    volume = min(max(volume, 0.0), 1.0)
    audio_id = f"thunder-audio-{random.randint(0, 1_000_000)}"
    st.markdown(
        f"""
        <audio id="{audio_id}" autoplay style="display:none">
            <source src="data:audio/mpeg;base64,{audio_b64}" type="audio/mpeg">
        </audio>
        <script>
            const audioEl = document.getElementById("{audio_id}");
            if (audioEl) {{
                audioEl.currentTime = 1;
                audioEl.volume = {volume:.2f};
                audioEl.play();
            }}
        </script>
        """,
        unsafe_allow_html=True
    )

def blend_hex(start_hex: str, end_hex: str, t: float) -> str:
    t = max(0.0, min(1.0, t))
    start_hex = start_hex.lstrip("#")
    end_hex = end_hex.lstrip("#")
    start = [int(start_hex[i:i + 2], 16) for i in range(0, 6, 2)]
    end = [int(end_hex[i:i + 2], 16) for i in range(0, 6, 2)]
    blended = [round(s + (e - s) * t) for s, e in zip(start, end)]
    return "#" + "".join(f"{c:02x}" for c in blended)

st.set_page_config(page_title="Wifey's Valentine", page_icon="❤️")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700&family=Source+Sans+3:wght@400;600&display=swap');

    :root {
        --rose-ink: #3b0f1e;
        --rose-accent: #f0a4b2;
        --rose-soft: #fff1f4;
        --rose-card: #ffffffcc;
        --rose-shadow: 0 12px 30px rgba(83, 14, 33, 0.15);
    }

    .stApp {
        background: radial-gradient(circle at top left, #f6cdd7, #f3e4da 50%, #f3d7e4 100%);
    }

    .main, .block-container {
        position: relative;
        z-index: 1;
    }

    .main .block-container {
        padding-top: 3.5rem;
        padding-bottom: 3rem;
        max-width: 860px;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif;
        color: var(--rose-ink);
        letter-spacing: 0.3px;
    }

    p, label, div, span {
        font-family: 'Source Sans 3', sans-serif;
        color: var(--rose-ink);
    }

    .stAlert {
        border-radius: 18px;
        background: var(--rose-card);
        box-shadow: var(--rose-shadow);
    }

    .stImage img {
        border-radius: 18px;
        box-shadow: var(--rose-shadow);
    }

    .final-card {
        background: var(--rose-card);
        border-radius: 22px;
        padding: 2.2rem 2.4rem;
        box-shadow: var(--rose-shadow);
        text-align: center;
        margin-top: 1.5rem;
    }

    .final-title {
        font-size: 2.2rem;
        margin-bottom: 0.6rem;
    }

    .final-note {
        font-size: 1.2rem;
        margin: 0;
    }

    div[data-testid="column"] .stButton > button,
    .stButton > button {
        font-size: 2.35rem;
        padding: 0.9rem 2.1rem;
        min-height: 3.4rem;
        border-radius: 999px;
        background: var(--rose-accent);
        color: #fff;
        border: 2px solid transparent;
        box-shadow: 0 12px 24px rgba(231, 106, 128, 0.25);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="column"] .stButton > button:hover,
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 16px 30px rgba(231, 106, 128, 0.35);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Add custom CSS for highlighted button
if "response" in st.session_state and st.session_state.response == "yes":
    st.markdown(
        """
        <style>
        /* Target the Yes button and keep it highlighted */
        div[data-testid="column"]:first-child button {
            background-color: #ff4b4b !important;
            color: white !important;
            border: 2px solid #ff4b4b !important;
            box-shadow: 0 0 10px rgba(255, 75, 75, 0.5) !important;
        }
        div[data-testid="column"]:first-child button:hover {
            background-color: #ff6b6b !important;
            border-color: #ff6b6b !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

st.title("Valentine's Day Special 💌")

# Initialize state
if "no_count" not in st.session_state:
    st.session_state.no_count = 0

if "response" not in st.session_state:
    st.session_state.response = None

if "rain_active" not in st.session_state:
    st.session_state.rain_active = False

if "proposal_accepted" not in st.session_state:
    st.session_state.proposal_accepted = False

if "last_thunder_no_count" not in st.session_state:
    st.session_state.last_thunder_no_count = 0

if "bride_played" not in st.session_state:
    st.session_state.bride_played = False

darken_steps = 5
if st.session_state.response == "yes":
    darken_progress = 0.0
else:
    darken_progress = min(st.session_state.no_count, darken_steps) / darken_steps
bg_start = blend_hex("#f6cdd7", "#b57a89", darken_progress)
bg_mid = blend_hex("#f3e4da", "#a88e8a", darken_progress)
bg_end = blend_hex("#f3d7e4", "#9d6f84", darken_progress)
st.markdown(
    f"""
    <style>
    .stApp {{
        background: radial-gradient(circle at top left, {bg_start}, {bg_mid} 50%, {bg_end} 100%);
    }}
    </style>
    """,
    unsafe_allow_html=True
)

if st.session_state.response != "yes":
    st.session_state.bride_played = False

# No button variants so its label/state changes every time
no_variants = [
    "No 💔",
    "Are you sure???",
    "Really no? 😢",
    "Last chance❗❗❗❗",
]

# Display rain effect if active
if st.session_state.rain_active:
    rain_effect(st.session_state.no_count)
    # Add thunder effect after second "No" click (no_count >= 2)
    if st.session_state.no_count >= 2:
        thunder_effect(st.session_state.no_count)
        if st.session_state.last_thunder_no_count != st.session_state.no_count:
            max_variants = max(1, len(no_variants))
            progress = min(st.session_state.no_count, max_variants) / max_variants
            volume = 0.3 + 0.7 * progress
            play_hidden_audio("thunder.mp3", volume)
            st.session_state.last_thunder_no_count = st.session_state.no_count

# Display subheader based on response
if st.session_state.response == "yes" and not st.session_state.proposal_accepted:
    st.subheader("Will you marry me? 💍")
else:
    st.subheader("Adrita, will you be my valentine?")

# Clamp to show the next variant immediately; stay on last variant after it is reached
no_index = min(st.session_state.no_count, len(no_variants) - 1)
no_label = no_variants[no_index]

col1, col2 = st.columns(2)

with col1:
    if st.button("Yes ❤️"):
        if st.session_state.response == "yes":
            # Second yes - accepting the proposal
            st.session_state.proposal_accepted = True
            st.session_state.rain_active = False
        else:
            # First yes - accepting valentine
            st.session_state.response = "yes"
            st.session_state.rain_active = False
        st.rerun()

with col2:
    if st.button(no_label):
        st.session_state.no_count += 1
        st.session_state.rain_active = True
        # Only trigger final "no" on the last variant; otherwise keep asking
        if st.session_state.no_count >= len(no_variants):
            st.session_state.response = "no"
        else:
            st.session_state.response = None
        st.rerun()

# Reactions

if st.session_state.proposal_accepted:
    st.balloons()
    st.markdown(
        """
        <div class="final-card">
            <div class="final-title">Happy valeniversary Adrita</div>
            <p class="final-note">Thank you for choosing to be my valentines and celebrating
            this day with me<br>I love you forever noona ❤️</p>
        </div>
        """,
        unsafe_allow_html=True
    )
elif st.session_state.response == "yes":
    st.success("HEHEH that's what I thought buddy 🎉❤️💍")
    st.balloons()
    if not st.session_state.bride_played:
        play_hidden_audio("bride.mp3", 0.6)
        st.session_state.bride_played = True
    image_col_1, image_col_2 = st.columns(2)
    with image_col_1:
        st.image("swim.gif", use_container_width=True)
    with image_col_2:
        kiss_image = Image.open("kiss.jpg")
        kiss_image = kiss_image.rotate(-90, expand=True)
        st.image(kiss_image, use_container_width=True)
    
if st.session_state.response == "no":
    st.image("bug.jpg", caption="You make me angry 😡💔")
