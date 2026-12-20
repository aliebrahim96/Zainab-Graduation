"""Academic stage keys (Egyptian system: primary, preparatory, secondary)."""

VALID_STAGES = ("primary", "preparatory", "secondary")

STAGE_LABELS = {
    "en": {
        "primary": "Primary",
        "preparatory": "Preparatory",
        "secondary": "Secondary",
    },
    "ar": {
        "primary": "ابتدائي",
        "preparatory": "إعدادي",
        "secondary": "ثانوي",
    },
}


def normalize_stage(stage: str | None) -> str:
    if stage in VALID_STAGES:
        return stage
    return "primary"


def stage_label(stage: str, lang: str) -> str:
    lang = "ar" if lang == "ar" else "en"
    return STAGE_LABELS[lang].get(stage, stage)