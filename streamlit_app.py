import streamlit as st
import random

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

def heart_effect(intensity: int = 1):
    intensity = max(1, intensity)
    heart_count = min(20 + intensity * 10, 90)

    hearts_html = ""
    for _ in range(heart_count):
        left = random.uniform(0, 100)
        size = random.uniform(16, 36)
        duration = random.uniform(4.5, 8.5)
        delay = random.uniform(0, 2.5)
        opacity = random.uniform(0.5, 0.95)
        drift = random.uniform(-25, 25)

        hearts_html += f"""
        <div class="heart" style="
            left:{left}%;
            font-size:{size}px;
            opacity:{opacity};
            animation-duration:{duration}s;
            animation-delay:{delay}s;
            --drift:{drift}px;">
            ♥
        </div>
        """

    st.markdown(
        f"""
        <style>
        .hearts-container {{
            pointer-events: none;
            position: fixed;
            left: 0;
            bottom: -10vh;
            width: 100vw;
            height: 120vh;
            z-index: 10000;
            overflow: hidden;
        }}

        .heart {{
            position: absolute;
            color: #ff4b6e;
            text-shadow:
                0 0 8px rgba(255, 75, 110, 0.6),
                0 0 18px rgba(255, 120, 150, 0.5);
            animation-name: float-heart;
            animation-timing-function: ease-in;
            animation-iteration-count: infinite;
        }}

        @keyframes float-heart {{
            0% {{
                transform: translate3d(0, 0, 0) scale(0.8);
            }}
            100% {{
                transform: translate3d(var(--drift), -120vh, 0) scale(1.1);
            }}
        }}
        </style>

        <div class="hearts-container">
            {hearts_html}
        </div>
        """,
        unsafe_allow_html=True
    )

st.set_page_config(page_title="Wifey's Valentine", page_icon="❤️")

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

# Display rain effect if active
if st.session_state.rain_active:
    rain_effect(st.session_state.no_count)
    # Add thunder effect after second "No" click (no_count >= 2)
    if st.session_state.no_count >= 2:
        thunder_effect(st.session_state.no_count)

# Display subheader based on response
if st.session_state.response == "yes" and not st.session_state.proposal_accepted:
    st.subheader("Will you marry me? 💍")
else:
    st.subheader("Adrita, will you be my valentine?")

# No button variants so its label/state changes every time
no_variants = [
    "No 💔",
    "Are you sure???",
    "Really no? 😢",
    "Last chance❗❗❗❗",
]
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

if st.session_state.response == "yes":
    st.success("HEHEH that's what I thought buddy 🎉❤️💍")
    heart_effect(3)
    
if st.session_state.response == "no":
    st.image("bug.jpg", caption="You make me angry 😡💔")