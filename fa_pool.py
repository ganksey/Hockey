import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="🔥 FA Blind Pool 🔥", layout="wide")
st.markdown("<h1 style='color:#00FF00; text-align:center;'>🔥 NHL Free Agency Blind Pool 🔥</h1>", unsafe_allow_html=True)

# ── Initialize everything ──
if 'submissions' not in st.session_state:
    st.session_state.submissions = {}
if 'custom_players' not in st.session_state:
    st.session_state.custom_players = {}
if 'player_name' not in st.session_state:
    st.session_state.player_name = ""

st.markdown("### 🚀 **3 EASY STEPS** (follow exactly)")
st.markdown("**STEP 1** → Type your name below → click the big button")
st.markdown("**STEP 2** → Pick a team for each player in the dropdowns")
st.markdown("**STEP 3** → Scroll down and lock your picks")

name_input = st.text_input("🔑 STEP 1: Type your name", key="name_input")

if st.button("🚀 JUMP IN THE POOL!", type="primary", use_container_width=True):
    if name_input.strip():
        st.session_state.player_name = name_input
        st.success(f"✅ Welcome {name_input}! You're in the pool. Now do Step 2 👇")
    else:
        st.error("Type your name first!")

picks = {}

player_list = ["Mantha", "P. Kane", "Ovi", "Zuccarello", "Ardvanson", "Johanson", "Girioux", "Tarrensenko", "Marchment", "Lee", "Anderson", "Cole", "Jenson", "The bob", "Murray", "Ingram"]
nhl_teams = ["ANA", "BOS", "BUF", "CGY", "CAR", "CHI", "COL", "CBJ", "DAL", "DET", "EDM", "FLA", "LAK", "MIN", "MTL", "NSH", "NJD", "NYI", "NYR", "OTT", "PHI", "PIT", "SEA", "SJS", "STL", "TBL", "TOR", "UTA", "VAN", "VGK", "WSH", "WPG", "Other"]

for fa in player_list:
    col1, col2, col3 = st.columns([2, 3, 3])
    with col1:
        st.write(f"**{fa}**")
    with col2:
        picks[fa] = st.selectbox("🏒 STEP 2: Pick Team", nhl_teams, key=f"team_{fa}")
    with col3:
        picks[f"other_{fa}"] = st.text_input("🌍 Other league", key=f"other_{fa}")

st.markdown("**STEP 3** → Scroll down and lock 👇")
if st.button("🚀 SUBMIT & LOCK PICKS (irreversible)", type="primary", use_container_width=True):
    if not st.session_state.player_name:
        st.error("You skipped Step 1 — click the big Jump button first!")
    else:
        if st.warning("⚠️ Are you 100% sure? This is irreversible!"):
            if st.button("✅ YES, LOCK IT FOREVER"):
                st.session_state.submissions[st.session_state.player_name] = picks.copy()
                st.success(f"🎉 Locked forever for {st.session_state.player_name}!")
                st.balloons()

st.metric("🔒 Locked", f"{len(st.session_state.submissions)}")

delta = datetime.now() + timedelta(hours=36) - datetime.now()
st.metric("⏳ Reveal in", f"{delta.days}d {delta.seconds//3600}h")

if st.button("🔓 Host Override Reveal"):
    st.write(st.session_state.submissions or "No submissions yet")

st.caption("Share this page with your friends.")

# Host admin
st.subheader("🔐 Host Admin")
host_pass = st.text_input("Host Password", type="password")
if host_pass == "admin123":
    if st.session_state.submissions:
        name_to_delete = st.selectbox("Delete a submission", options=list(st.session_state.submissions.keys()))
        if st.button("🗑️ Delete this one"):
            del st.session_state.submissions[name_to_delete]
            st.success("Deleted")
            st.rerun()

st.button("➕ Add Player", key="add2")