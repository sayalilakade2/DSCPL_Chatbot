from youtube_search import search_youtube
import streamlit as st
from openai_chat import ask_openai

st.set_page_config(page_title="DSCPL - Spiritual Assistant", layout="centered")
st.title("📖 DSCPL - Your Spiritual Companion")

st.sidebar.title("DSCPL Menu")
choice = st.sidebar.radio("What do you need today?", [
    "Daily Devotion",
    "Daily Prayer",
    "Daily Meditation",
    "Daily Accountability",
    "Watch Video Verses",
    "Just Chat"
])

st.divider()

if choice == "Daily Devotion":
    st.subheader("📖 Today's Devotion")
    st.markdown("**Scripture:** Philippians 4:6-7")
    st.markdown("**Prayer:** Lord, help me release my anxieties and trust in You.")
    st.markdown("**Declaration:** God is my refuge, and I will not be shaken.")
    st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")  # Placeholder video

elif choice == "Daily Prayer":
    st.subheader("🙏 Daily Prayer (ACTS Model)")
    st.markdown("**Adoration:** God, You are holy and worthy.")
    st.markdown("**Confession:** Forgive me for my doubts.")
    st.markdown("**Thanksgiving:** Thank You for another day.")
    st.markdown("**Supplication:** Help me trust You in tough times.")

elif choice == "Daily Meditation":
    st.subheader("🧘 Meditation on Psalm 46:10")
    st.markdown("> Be still and know that I am God.")
    st.markdown("**Breathing Guide:** Inhale 4s → Hold 4s → Exhale 4s")

elif choice == "Daily Accountability":
    st.subheader("🛡️ Accountability Check")
    st.markdown("**Scripture for Strength:** I am not a slave to temptation.")
    st.markdown("**Try This:** Instead of [vice], try [healthy action].")
    if st.button("🚨 I need help now!"):
        st.info("You're not alone. Reach out to a friend or mentor. 🙏")

elif choice == "Watch Video Verses":
    user_input = st.text_input("Enter topic or verse:")
    if st.button("Search Video"):
        video_url, video_title = search_youtube(user_input)
        if video_url:
            st.video(video_url)
            st.success(f"Now playing: {video_title}")
        else:
            st.error(f"Couldn't find video for '{user_input}'")

elif choice == "Just Chat":
    st.subheader("💬 Talk to your spiritual companion")
    prompt = st.text_input("Ask anything:")
    if st.button("Get response"):
        if prompt:
            response = ask_openai(prompt)
            st.success(response)
        else:
            st.warning("Please enter a question.")
