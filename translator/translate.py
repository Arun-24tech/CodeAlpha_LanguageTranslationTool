
import requests


def translate_text(text, source_lang, target_lang):
    if not text.strip():
        raise ValueError("Please enter some text to translate.")

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_lang}|{target_lang}"
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()

        if data.get("responseStatus") != 200:
            raise Exception(data.get("responseDetails", "Translation failed."))

        translated_text = data["responseData"]["translatedText"]

        return translated_text

    except requests.exceptions.Timeout:
        raise Exception("Translation request timed out.")

    except requests.exceptions.RequestException:
        raise Exception("Unable to connect to translation service.")
