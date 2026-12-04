# CodeAlpha Language Translation Tool

A web app that translates text between 15 languages and reads the translation aloud. Built for the CodeAlpha AI Internship (Task 1).

## Features
- Enter text and choose the source and target languages
- Auto-detect option for the source language
- Google Translate with an automatic MyMemory fallback if Google blocks requests
- Copy button on the translated text
- Text-to-speech audio of the translation
- Input validation and clear error messages

## Tech Stack
- Python 3
- Streamlit (user interface)
- deep-translator (translation)
- gTTS (text-to-speech)

## Project Structure
```
├── app.py            # Streamlit user interface
├── translator.py     # Translation logic with fallback
├── tts.py            # Text-to-speech
├── languages.py      # Supported languages
├── requirements.txt  # Dependencies
└── screenshots/      # App screenshots
```

## How to Run
1. Clone the repository
```bash
git clone https://github.com/itxme-afnan/CodeAlpha_LanguageTranslationTool.git
cd CodeAlpha_LanguageTranslationTool
```
2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```
3. Install the dependencies
```bash
pip install -r requirements.txt
```
4. Start the app
```bash
streamlit run app.py
```
The app opens at http://localhost:8501

## Screenshot
![Language Translation Tool](screenshots/app.png)

## Author
Muhammad Afnan
CodeAlpha AI Intern