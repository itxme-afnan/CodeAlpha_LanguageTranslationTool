# translator.py
# This file contains the translation logic (no user interface here).

from deep_translator import GoogleTranslator, MyMemoryTranslator
from languages import get_language_code


def translate(text, source, target):
    # Step 1: check the input
    if not text or not text.strip():
        raise ValueError("Please enter some text to translate.")

    if source == target:
        raise ValueError("Source and target languages are the same.")

    # Step 2: convert language names to codes
    target_code = get_language_code(target)
    if source == "auto":
        source_code = "auto"
    else:
        source_code = get_language_code(source)

    # Step 3: try Google first
    try:
        return GoogleTranslator(source=source_code, target=target_code).translate(text)
    except Exception as google_error:
        # Step 4: if Google fails, try MyMemory (needs a real source language)
        if source == "auto":
            raise ConnectionError(f"Google failed: {google_error}")
        try:
            return MyMemoryTranslator(source=source.lower(), target=target.lower()).translate(text)
        except Exception as backup_error:
            raise ConnectionError(f"Both services failed. {backup_error}")

