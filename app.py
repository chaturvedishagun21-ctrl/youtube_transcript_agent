import streamlit as st
from backend.transcript import get_transcript
from backend.generator import (
    generate_notes,
    generate_summary,
    generate_quiz,
    generate_flashcards
)

st.set_page_config(page_title="YouTube Study Buddy", layout="wide")
st.title("📘 YouTube Study Buddy")
st.write("Turn any YouTube video into notes, summaries, quizzes and flashcards.")

# Input
url = st.text_input("Enter YouTube Video Link")

if url:
    with st.spinner("Fetching transcript..."):
        transcript = get_transcript(url)

    if transcript:
        st.success("Transcript extracted successfully!")

        # different tabs
        tab1, tab2, tab3, tab4 = st.tabs(["📘 Notes", "📝 Summary", "❓ Quiz", "🔠 Flashcards"])

        with tab1:
            with st.spinner("Generating notes..."):
                notes = generate_notes(transcript)
            st.markdown(notes)

        with tab2:
            with st.spinner("Summarizing..."):
                summary = generate_summary(transcript)
            st.markdown(summary)

        with tab3:
            with st.spinner("Creating quiz..."):
                quiz = generate_quiz(transcript)
            st.markdown(quiz)

        with tab4:
            with st.spinner("Generating flashcards..."):
                cards = generate_flashcards(transcript)
            st.markdown(cards)

    else:
        st.error("Could not fetch transcript.")
