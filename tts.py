# tts.py
# This file converts text into speech audio using gTTS.

import io
from gtts import gTTS
from languages import get_language_code

def speak(text, language_name):
    if not text or not text.strip():
        raise ValueError("There is no text to speak.")

    lang_code = get_language_code(language_name)

    audio_buffer = io.BytesIO()
    tts = gTTS(text=text, lang=lang_code)
    tts.write_to_fp(audio_buffer)

    return audio_buffer.getvalue()


if __name__ == "__main__":
    audio = speak("Hello, how are you?", "english")
    with open("test.mp3", "wb") as f:
        f.write(audio)
    print("Saved test.mp3 - open it to hear the audio.")