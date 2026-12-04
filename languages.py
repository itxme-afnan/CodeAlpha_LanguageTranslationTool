# This file stores the languages our translator supports.

LANGUAGES = {
    "english": "en",
    "urdu": "ur",
    "hindi": "hi",
    "arabic": "ar",
    "french": "fr",
    "german": "de",
    "spanish": "es",
    "italian": "it",
    "portuguese": "pt",
    "russian": "ru",
    "chinese (simplified)": "zh-CN",
    "japanese": "ja",
    "korean": "ko",
    "turkish": "tr",
    "bengali": "bn",
}


def get_language_names():
    return list(LANGUAGES.keys())


def get_language_code(name):
    return LANGUAGES[name.lower()]


if __name__ == "__main__":
    print(LANGUAGES)
    print(get_language_names())
    print(get_language_code("Urdu"))