# app.py
# This file is only the user interface. All logic lives in the other files.

import streamlit as st
from languages import get_language_names
from translator import translate
from tts import speak

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")
st.title("🌐 Welcome to Language Translation Tool")

names = get_language_names()

text = st.text_area("Enter text to translate", height=150)

col1, col2 = st.columns(2)
source = col1.selectbox("From", ["auto"] + names, index=1)
target = col2.selectbox("To", names, index=names.index("english"))

if st.button("Translate"):
    try:
        with st.spinner("Translating..."):
            result = translate(text, source, target)
        st.subheader("Translation")
        st.code(result, language=None)

        try:
            audio = speak(result, target)
            st.audio(audio, format="audio/mp3")
        except Exception:
            st.info("Text-to-speech isn't available for this language right now.")
    except ValueError as e:
        st.warning(str(e))
    except ConnectionError as e:
        st.error(f"Translation service problem: {e}")
    except Exception as e:
        st.error(f"Something went wrong: {e}")