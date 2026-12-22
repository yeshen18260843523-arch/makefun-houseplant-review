"""Your houseplant submits your annual performance review."""

import pathlib

APPRAISAL = "Exceeds expectations at apologizing to a fern; needs improvement in watering before vacations, rotating toward light, and noticing three yellow leaves filed as decor."
APPRAISAL_CEILING = 200
REVIEW_THEMES = {"fern": "the apology", "watering": "hydration", "yellow leaves": "the warning signs"}


def grade_appraisal(text):
    score = {}
    score["length_ok"] = len(text) <= APPRAISAL_CEILING
    for keyword, theme in REVIEW_THEMES.items():
        score[theme] = keyword in text
    failed = [name for name, passed in score.items() if not passed]
    if failed:
        raise ValueError(f"appraisal failed checks: {failed} (length {len(text)})")
    return score


def submit_appraisal():
    grade_appraisal(APPRAISAL)
    here = pathlib.Path(__file__).resolve().parent
    for candidate in (pathlib.Path("/output/entry.txt"), here / "entry.txt"):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(APPRAISAL, encoding="utf-8")
        except OSError:
            continue
        print(f"houseplant-review: {len(APPRAISAL)} chars -> {candidate}")
        return candidate
    raise OSError("could not write the appraisal anywhere")


if __name__ == "__main__":
    submit_appraisal()
