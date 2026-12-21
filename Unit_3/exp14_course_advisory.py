# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 3
# Experiment  : 14
# Title       : University Course Advisory System (elective recommender)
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


ELECTIVES = {
    "CS401": {"name": "Machine Learning",       "topics": {"ai", "data", "maths"},       "needs": {"python", "maths"}},
    "CS402": {"name": "Deep Learning",          "topics": {"ai", "data"},                "needs": {"python", "maths", "ml-basics"}},
    "CS403": {"name": "Web Development",        "topics": {"web", "design", "software"}, "needs": {"programming"}},
    "CS404": {"name": "Cyber Security",         "topics": {"security", "networks"},      "needs": {"programming", "networks"}},
    "CS405": {"name": "Data Visualization",     "topics": {"data", "design"},           "needs": {"python"}},
    "CS406": {"name": "Cloud Computing",        "topics": {"cloud", "networks", "software"}, "needs": {"programming"}},
    "CS407": {"name": "Mobile App Development", "topics": {"mobile", "design", "software"}, "needs": {"programming"}},
    "CS408": {"name": "Natural Language Processing", "topics": {"ai", "language", "data"}, "needs": {"python", "ml-basics"}},
}

STUDENTS = [
    {"name": "Ankush", "interests": {"ai", "data", "web"},        "skills": {"python", "programming", "maths", "ml-basics"}},
    {"name": "Riya",   "interests": {"design", "mobile", "web"},  "skills": {"programming"}},
    {"name": "Karan",  "interests": {"security", "networks", "cloud"}, "skills": {"programming", "networks"}},
    {"name": "Meera",  "interests": {"language", "ai"},           "skills": {"python"}},
]

INTEREST_WEIGHT = 3
SKILL_WEIGHT = 1


def evaluate(student, code, course):
    missing = course["needs"] - student["skills"]
    matched = student["interests"] & course["topics"]
    skill_overlap = student["skills"] & (course["needs"] | course["topics"])
    score = INTEREST_WEIGHT * len(matched) + SKILL_WEIGHT * len(skill_overlap)
    return {"code": code, "name": course["name"], "score": score, "matched": matched, "missing": missing}


def advise(student, top_n=3):
    results = [evaluate(student, code, course) for code, course in ELECTIVES.items()]
    eligible = sorted((r for r in results if not r["missing"] and r["matched"]), key=lambda r: (-r["score"], r["code"]))
    blocked = [r for r in results if r["missing"] and r["matched"]]
    return eligible[:top_n], blocked


def main():
    out("UNIVERSITY COURSE ADVISORY SYSTEM")
    out(f"Score = {INTEREST_WEIGHT} x (matching interests) + {SKILL_WEIGHT} x (relevant skills); "
        "a course is recommended only if all prerequisite skills are present.")
    out("=" * 78)
    for student in STUDENTS:
        out(f"Student  : {student['name']}")
        out(f"Interests: {', '.join(sorted(student['interests']))}")
        out(f"Skills   : {', '.join(sorted(student['skills']))}")
        recommended, blocked = advise(student)
        if recommended:
            out("Recommended electives:")
            for rank, r in enumerate(recommended, 1):
                out(f"  {rank}. {r['code']} {r['name']:<28} score={r['score']:<3} because of interest in: "
                    f"{', '.join(sorted(r['matched']))}")
        else:
            out("Recommended electives: none - build more foundation skills first.")
        for r in sorted(blocked, key=lambda r: -r["score"]):
            out(f"  (not yet eligible) {r['code']} {r['name']}: needs {', '.join(sorted(r['missing']))}")
        out("-" * 78)
    save_output("exp14_course_advisory_output.txt")


if __name__ == "__main__":
    main()
