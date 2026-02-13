import streamlit as st
import random
import datetime

# --- SET PAGE CONFIG ---
st.set_page_config(page_title="Gentle Coach", page_icon="🌿", layout="centered")

# --- CUSTOM BEAUTIFICATION (CSS) ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background: linear-gradient(to bottom, #fdfcfb, #e2d1c3);
    }
    
    /* Center the main container and add padding */
    .block-container {
        padding-top: 2rem;
        max-width: 500px;
    }

    /* Style the Buttons */
    div.stButton > button:first-child {
        background-color: #8da399;
        color: white;
        border-radius: 30px;
        border: none;
        padding: 15px 30px;
        font-size: 18px;
        font-weight: 300;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    
    div.stButton > button:hover {
        background-color: #6b7d75;
        transform: translateY(-2px);
    }

    /* Style the Cards */
    .support-card {
        background-color: rgba(255, 255, 255, 0.7);
        padding: 25px;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        margin-bottom: 20px;
        backdrop-filter: blur(10px);
    }

    /* Text Styling */
    h1 { color: #4e5a54; font-weight: 200; text-align: center; }
    h3 { color: #6b7d75; font-weight: 400; }
    </style>
    """, unsafe_allow_html=True)

# --- APP CONTENT ---

st.markdown("<h1>For My Daughter</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #8da399;'>A safe space to breathe.</p>", unsafe_allow_html=True)

# 1. Daily Message Card
st.markdown(f"""
<div class="support-card">
    <h3>Note from Dad</h3>
    <p>“You don't have to see the whole staircase, just take the first step. I'm right here with you today.”</p>
</div>
""", unsafe_allow_html=True)

# 2. Mood & Energy Check-in
st.markdown("### How are you arriving today?")
vibe = st.select_slider(
    "Your current vibe:",
    options=["Heavy", "Stuck", "Steady", "Okay", "Better"]
)

# 3. Interactive Coaching
if st.button("I need a small focus"):
    missions = {
        "Heavy": ["Just notice 3 things you can hear.", "Step outside for 1 minute.", "Drink a glass of cold water."],
        "Stuck": ["Stretch your arms to the ceiling.", "Play one song that feels 'safe'.", "Write one word about how you feel."],
        "Steady": ["Take a 5-minute walk.", "Text one friend an emoji.", "Doodle for 2 minutes."],
        "Okay": ["Tidy up 3 small items.", "Write down one tiny win.", "Plan one thing for tomorrow."],
        "Better": ["Go for a longer walk.", "Call someone you love.", "Do something creative."]
    }
    mission = random.choice(missions[vibe])
    st.balloons()
    st.info(f"**Your gentle mission:** {mission}")

# 4. Emergency Footer
st.markdown("<br><br>", unsafe_allow_html=True)
with st.expander("Emergency Resources"):
    st.write("📞 **988** - Suicide & Crisis Lifeline")
    st.write("💬 **Text HOME to 741741** - Crisis Text Line")
