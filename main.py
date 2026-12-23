"""Annual appraisal, dictated leaf by leaf from the windowsill."""

import os

# Supervisor's notes, kept in a little personnel folder of observations.
appraisal_notes = {
    "quarter": "Q4 review",
    "strength": "talks to me like a therapist",
    "quirky_habit": "rotates my pot for 'morale,'",
    "staffing_decision": "promoted the cat to sunbeam manager",
    "development_area": "needs improvement in respecting boundaries",
}

verdict_line = (
    "{quarter}: {strength}, {quirky_habit} and {staffing_decision}; "
    "{development_area}."
).format(**appraisal_notes)


def file_the_review() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as personnel_file:
        personnel_file.write(verdict_line + "\n")
    print(verdict_line)


if __name__ == "__main__":
    # HR policy: exactly one line on the form, within the 200-character box.
    if verdict_line.count("\n") or not 0 < len(verdict_line) <= 200:
        raise ValueError("review must be a single line within 200 characters")
    file_the_review()
