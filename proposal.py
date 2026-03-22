import streamlit as st
import time
import random

# 1. Setup the Page
st.set_page_config(page_title="For Suprit ❤️", page_icon="💖")

# 2. Add some "Love" Styles
st.markdown("""
    <style>
    .big-font { font-size:100px !important; color: #FF4B4B; text-align: center; font-weight: bold; }
    .micro-text { font-size: 6px; color: #FFB6C1; line-height: 1; word-break: break-all; opacity: 0.8; }
    .heart-btn { font-size: 100px; background: none; border: none; cursor: pointer; }
    </style>
    """, unsafe_allow_html=True)

# Initialize "States" (Memory)
if 'stage' not in st.session_state:
    st.session_state.stage = "start"

# --- STAGE 1: THE START ---
if st.session_state.stage == "start":
    st.write("# ") # Space
    st.write("# ")
    st.columns(3)[1].write("### Click the Heart...")
    if st.columns(3)[1].button("❤️", key="heart"):
        st.session_state.stage = "countdown"
        st.rerun()

# --- STAGE 2: THE 1-2-3 COUNTDOWN ---
elif st.session_state.stage == "countdown":
    placeholder = st.empty()
    for i in ["3...", "2...", "1...", "GO! ❤️"]:
        placeholder.markdown(f"<p class='big-font'>{i}</p>", unsafe_allow_html=True)
        time.sleep(1)
    st.session_state.stage = "reveal"
    st.rerun()

# --- STAGE 3: THE REVEAL ---
elif st.session_state.stage == "reveal":
    st.balloons()
    
    # The "Micro-Text" Magic
    love_msg = "I love you suprit " * 3000
    st.markdown(f"<div class='micro-text'>{love_msg}</div>", unsafe_allow_html=True)
    
    st.markdown("<p class='big-font'>I LOVE YOU SUPRIT</p>", unsafe_allow_html=True)
    
    st.markdown(f"<div class='micro-text'>{love_msg}</div>", unsafe_allow_html=True)
    
    st.write("---")
    st.subheader("Will you be mine forever?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("YES! 😍", use_container_width=True):
            st.session_state.stage = "celebrate"
            st.rerun()
    with col2:
        # The "No" button that moves or changes (optional funny logic)
        if st.button("No 🥺", use_container_width=True):
            st.error("Error: This button is broken. Try the other one! 😉")

# --- STAGE 4: CELEBRATION ---
elif st.session_state.stage == "celebrate":
    st.snow()
    st.markdown("<p class='big-font'>YESS! ❤️💍</p>", unsafe_allow_html=True)
    st.write("### You just made me the happiest person ever!")
    if st.button("See the message again"):
        st.session_state.stage = "reveal"
        st.rerun()
