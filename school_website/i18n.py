from flask import session

from school_data import get_localized_content
from translations import DEFAULT_LANGUAGE, get_ui_strings, normalize_lang


def get_lang() -> str:
    return normalize_lang(session.get("lang", DEFAULT_LANGUAGE))


def set_lang(lang: str) -> None:
    session["lang"] = normalize_lang(lang)


def translate(key: str, lang: str | None = None, **kwargs) -> str:
    lang = normalize_lang(lang or get_lang())
    strings = get_ui_strings(lang)
    text = strings.get(key, get_ui_strings(DEFAULT_LANGUAGE).get(key, key))
    if kwargs:
        return text.format(**kwargs)
    return text


def template_globals():
    lang = get_lang()
    content = get_localized_content(lang)

    def _(key: str, **kwargs) -> str:
        text = translate(key, lang)
        if kwargs:
            return text.format(**kwargs)
        return text

    return {
        "lang": lang,
        "dir": "rtl" if lang == "ar" else "ltr",
        "is_rtl": lang == "ar",
        "_": _,
        "school": content["school"],
        "about": content["about"],
        "features": content["features"],
        "admission": content["admission"],
    }