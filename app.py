import streamlit as st
import random
import time

# --- APP CONFIG ---
st.set_page_config(page_title="Project Title Fight", page_icon="🥊", layout="centered")

# --- CUSTOM CSS FOR MOBILE LOOK ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #ff4b4b; color: white; border: none; }
    .stProgress > div > div > div > div { background-color: #ff4b4b; }
    .stat-card { padding: 10px; border-radius: 10px; background: #1a1c24; border: 1px solid #333; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE (The "Gym Locker" Save System) ---
if 'xp' not in st.session_state:
    st.session_state.xp = {"Striking": 50, "Defense": 90, "Agility": 90, "Stamina": 50}
if 'purse' not in st.session_state:
    st.session_state.purse = 0
if 'tier' not in st.session_state:
    st.session_state.tier = "Prospect"

# --- HELPER FUNCTIONS ---
def update_tier():
    total = sum(st.session_state.xp.values())
    if total > 500: st.session_state.tier = "Elite"
    elif total > 300: st.session_state.tier = "Contender"

# --- SIDEBAR (Character Sheet) ---
with st.sidebar:
    st.header(f"👤 {st.session_state.tier}")
    st.metric("Fight Purse", f"${st.session_state.purse}")
    st.write("---")
    for stat, val in st.session_state.xp.items():
        st.write(f"**{stat}**")
        st.progress(min(val/500, 1.0))

# --- MAIN INTERFACE ---
st.title("🥊 Project Title Fight")
st.subheader(f"Welcome back, {st.session_state.tier}")

tab1, tab2, tab3 = st.tabs(["🏋️ Train", "🏟️ Fight", "📜 Quests"])

with tab1:
    st.write("### Daily Camp")
    col1, col2 = st.columns(2)
    
    if col1.button("Pushups (+10 STR)"):
        st.session_state.xp["Striking"] += 10
        st.toast("💪 Knuckles getting harder!")
        update_tier()
        
    if col2.button("Plank (+10 DEF)"):
        st.session_state.xp["Defense"] += 10
        st.toast("🛡️ Core of steel!")

    if col1.button("Squats (+10 AGI)"):
        st.session_state.xp["Agility"] += 10
        st.toast("⚡ Footwork improving!")

    if col2.button("Burpees (+10 STA)"):
        st.session_state.xp["Stamina"] += 10
        st.toast("🫁 Gas tank growing!")

with tab2:
    st.write("### The Octagon")
    boss = {"name": "The Gatekeeper", "hp": 100, "str": 80}
    
    if st.button(f"Challenge {boss['name']}"):
        with st.status("Fight in progress...", expanded=True) as status:
            st.write("🔔 Round 1: Exchanging jabs...")
            time.sleep(1)
            st.write("🔔 Round 2: Battling for position...")
            time.sleep(1)
            
            # Simple Win Logic based on your Striking vs Boss
            if st.session_state.xp["Striking"] + random.randint(1, 50) > boss["str"]:
                status.update(label="🏆 VICTORY!", state="complete")
                st.balloons()
                st.session_state.purse += 500
                st.success(f"You defeated {boss['name']}! +$500 earned.")
            else:
                status.update(label="❌ DEFEAT", state="error")
                st.error("You were outworked. Back to the gym, kid.")

with tab3:
    st.write("### Career Milestones")
    st.info("Coming Soon: Unlock the 'Granby Roll' at 200 Grappling XP.")
