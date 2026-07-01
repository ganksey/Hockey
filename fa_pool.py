import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="🔥 FA Blind Pool 🔥", layout="wide")
st.markdown("<h1 style='color:#00FF00; text-align:center;'>🔥 NHL Free Agency Blind Pool 🔥</h1>", unsafe_allow_html=True)

FA_OPEN = datetime.now() + timedelta(hours=36)

if 'submissions' not in st.session_state:
    st.session_state.submissions = {}

if 'custom_players' not in st.session_state:
    st.session_state.custom_players = []

name = st.text_input("🔑 Your name")

picks = {}

if st.button("➕ Add Player", key="add1"):
    st.session_state.custom_players.append({"name": "New Player"})

player_list = ["Mantha", "P. Kane", "Ovi", "Zuccarello", "Ardvanson", "Johanson", "Girioux", "Tarrensenko", "Marchment", "Lee", "Anderson", "Cole", "Jenson", "The bob", "Murray", "Ingram"]

nhl_teams = ["ANA", "BOS", "BUF", "CGY", "CAR", "CHI", "COL", "CBJ", "DAL", "DET", "EDM", "FLA", "LAK", "MIN", "MTL", "NSH", "NJD", "NYI", "NYR", "OTT", "PHI", "PIT", "SEA", "SJS", "STL", "TBL", "TOR", "UTA", "VAN", "VGK", "WSH", "WPG", "Other"]

for fa in player_list:
    col1, col2, col3 = st.columns([2, 3, 3])
    with col1:
        st.write(f"**{fa}**")
    with col2:
        picks[fa] = st.selectbox("🏒 NHL Team", nhl_teams, key=f"team_{fa}")
    with col3:
        picks[f"other_{fa}"] = st.text_input("🌍 Other league", key=f"other_{fa}")

for i, cp in enumerate(st.session_state.custom_players):
    col1, col2, col3 = st.columns([2, 3, 3])
    with col1:
        cp["name"] = st.text_input("New player name", value=cp.get("name", ""), key=f"name_{i}")
    with col2:
        picks[cp["name"]] = st.selectbox("🏒 NHL Team", nhl_teams, key=f"team_custom_{i}")
    with col3:
        picks[f"other_{cp['name']}"] = st.text_input("🌍 Other league", key=f"other_custom_{i}")

if st.button("🚀 Submit & Lock Picks", key="submit"):
    if name:
        st.session_state.submissions[name] = picks.copy()
        st.success(f"✅ Locked for {name} 🎉")

st.metric("🔒 Locked", f"{len(st.session_state.submissions)}")

delta = FA_OPEN - datetime.now()
st.metric("⏳ Reveal in", f"{delta.days}d {delta.seconds//3600}h")

if datetime.now() > FA_OPEN or st.button("🔓 Host Override Reveal", key="reveal"):
    st.write(st.session_state.submissions)
else:
    st.warning("👁️ Picks hidden from everyone until 36 hours from now")

# ── FIXED HOST ADMIN ──
st.subheader("🔐 Host Admin - Delete Any Submission")
host_pass = st.text_input("Host Password", type="password", key="host_pass_key")

if host_pass == "admin123":
    if st.session_state.submissions:
        name_to_delete = st.selectbox("Choose name to delete", options=list(st.session_state.submissions.keys()), key="delete_select")
        if st.button("🗑️ Confirm Delete " + (name_to_delete or "")):
            if name_to_delete in st.session_state.submissions:
                del st.session_state.submissions[name_to_delete]
                st.success(f"✅ Deleted {name_to_delete}")
                st.rerun()
    else:
        st.info("No submissions yet")
else:
    st.caption("Enter password 'admin123' to unlock delete tools")

st.caption("Share the URL with friends.")

st.button("➕ Add Player", key="add2")