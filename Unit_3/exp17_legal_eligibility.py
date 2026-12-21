# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 3
# Experiment  : 17
# Title       : Legal Eligibility Checker (rule-based reasoning)
# ===============================================================
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_LINES = []


def out(*parts):
    text = " ".join(str(p) for p in parts)
    print(text)
    _LINES.append(text)


def save_output(filename):
    with open(os.path.join(BASE_DIR, filename), "w", encoding="utf-8") as f:
        f.write("\n".join(_LINES) + "\n")
    print(f"[Output saved to {os.path.join(BASE_DIR, filename)}]")


# Simplified Indian rules, written only for this academic exercise.
# Each right has IF-conditions; the person is eligible only when ALL of them hold.
RULES = {
    "Voting": [
        ("age >= 18", lambda p: p["age"] >= 18),
        ("is an Indian citizen", lambda p: p["citizen"]),
        ("is registered in the electoral roll", lambda p: p["registered_voter"]),
    ],
    "Driving a car (4-wheeler licence)": [
        ("age >= 18", lambda p: p["age"] >= 18),
        ("has passed the driving test", lambda p: p["passed_driving_test"]),
        ("is medically fit to drive", lambda p: p["medically_fit"]),
    ],
    "Driving a gearless scooter up to 50cc": [
        ("age >= 16", lambda p: p["age"] >= 16),
        ("has passed the driving test", lambda p: p["passed_driving_test"]),
        ("is medically fit to drive", lambda p: p["medically_fit"]),
    ],
    "Full-time employment": [
        ("age >= 18", lambda p: p["age"] >= 18),
        ("has valid ID proof (Aadhaar/PAN)", lambda p: p["has_id_proof"]),
        ("has completed at least 10th standard", lambda p: p["education_years"] >= 10),
    ],
}

PEOPLE = [
    {"name": "Aarav",  "age": 25, "citizen": True,  "registered_voter": True,  "passed_driving_test": True,  "medically_fit": True,  "has_id_proof": True,  "education_years": 16},
    {"name": "Diya",   "age": 17, "citizen": True,  "registered_voter": False, "passed_driving_test": True,  "medically_fit": True,  "has_id_proof": True,  "education_years": 11},
    {"name": "Rohan",  "age": 19, "citizen": True,  "registered_voter": False, "passed_driving_test": False, "medically_fit": True,  "has_id_proof": True,  "education_years": 12},
    {"name": "Sneha",  "age": 34, "citizen": False, "registered_voter": False, "passed_driving_test": True,  "medically_fit": False, "has_id_proof": True,  "education_years": 8},
    {"name": "Karan",  "age": 16, "citizen": True,  "registered_voter": False, "passed_driving_test": True,  "medically_fit": True,  "has_id_proof": False, "education_years": 9},
]


def check(person, right):
    """Apply every IF-condition of the rule; return (eligible, list of failed conditions)."""
    failed = [text for text, test in RULES[right] if not test(person)]
    return not failed, failed


def main():
    out("LEGAL ELIGIBILITY CHECKER (rule-based)")
    out("Rules (educational, simplified):")
    for right, conditions in RULES.items():
        out(f"  IF {' AND '.join(text for text, _ in conditions)} THEN eligible for: {right}")
    out("=" * 84)
    summary = {right: 0 for right in RULES}
    for person in PEOPLE:
        out(f"{person['name']} (age {person['age']})")
        for right in RULES:
            ok, failed = check(person, right)
            summary[right] += ok
            reason = "all conditions satisfied" if ok else "fails: " + "; ".join(failed)
            out(f"  {right:<42}: {'ELIGIBLE' if ok else 'NOT ELIGIBLE':<12} ({reason})")
        out("-" * 84)
    out("Summary of eligible people:")
    for right, count in summary.items():
        out(f"  {right:<42}: {count} of {len(PEOPLE)}")
    save_output("exp17_legal_eligibility_output.txt")


if __name__ == "__main__":
    main()
