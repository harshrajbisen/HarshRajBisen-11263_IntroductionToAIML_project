# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 4
# Experiment  : 21
# Title       : Uncertain reasoning with confidence factors / probability weights
# ===============================================================
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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


# Rule: IF symptom THEN disease with confidence factor (CF) between 0 and 1
RULES = {
    "Flu":         {"fever": 0.60, "body_ache": 0.50, "cough": 0.40, "fatigue": 0.30},
    "Common Cold": {"sneezing": 0.60, "runny_nose": 0.55, "cough": 0.35, "sore_throat": 0.40},
    "Allergy":     {"sneezing": 0.50, "itchy_eyes": 0.70, "runny_nose": 0.40},
    "Dengue":      {"fever": 0.45, "body_ache": 0.35, "rash": 0.60, "fatigue": 0.30},
}

# How sure we are that each symptom is really present (patient evidence CF)
PATIENTS = {
    "Patient 1": {"fever": 0.9, "body_ache": 0.8, "cough": 0.7, "fatigue": 0.6},
    "Patient 2": {"sneezing": 1.0, "runny_nose": 0.9, "itchy_eyes": 0.5, "cough": 0.3},
    "Patient 3": {"fever": 0.8, "rash": 0.7, "body_ache": 0.6, "fatigue": 0.9, "sore_throat": 0.2},
}


def combine(cf1, cf2):
    """MYCIN rule for two positive pieces of evidence for the same conclusion."""
    return cf1 + cf2 * (1 - cf1)


def diagnose(evidence):
    results = {}
    for disease, rules in RULES.items():
        cf, steps = 0.0, []
        for symptom, rule_cf in rules.items():
            if symptom in evidence:
                contribution = rule_cf * evidence[symptom]          # CF(rule) x CF(evidence)
                new_cf = combine(cf, contribution)
                steps.append(f"{symptom}: {rule_cf:.2f} x {evidence[symptom]:.2f} = {contribution:.3f}; combined CF {cf:.3f} -> {new_cf:.3f}")
                cf = new_cf
        results[disease] = (cf, steps)
    return results


def main():
    out("UNCERTAIN REASONING WITH CONFIDENCE FACTORS (MYCIN-style)")
    out("CF(rule evidence) = CF(rule) x CF(symptom);  CF(combined) = CF1 + CF2 x (1 - CF1)")
    out("=" * 92)
    chart_data = {}
    for patient, evidence in PATIENTS.items():
        out(f"{patient}: symptoms with certainty -> {evidence}")
        results = diagnose(evidence)
        for disease, (cf, steps) in results.items():
            out(f"  {disease}")
            if steps:
                for step in steps:
                    out("     " + step)
            else:
                out("     no supporting symptoms")
            out(f"     => final CF = {cf:.3f}")
        total = sum(cf for cf, _ in results.values())
        ranked = sorted(results.items(), key=lambda kv: -kv[1][0])
        out("  Ranking (CF and normalised probability weight):")
        for disease, (cf, _) in ranked:
            weight = cf / total if total else 0
            out(f"     {disease:<12} CF = {cf:.3f}   weight = {weight * 100:5.1f}%")
        verdict = ranked[0]
        level = "strongly suggested" if verdict[1][0] >= 0.7 else "moderately suggested" if verdict[1][0] >= 0.4 else "weakly suggested"
        out(f"  Most likely: {verdict[0]} ({level}, CF = {verdict[1][0]:.3f})")
        out("-" * 92)
        chart_data[patient] = [results[d][0] for d in RULES]

    diseases = list(RULES)
    width = 0.25
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for k, (patient, values) in enumerate(chart_data.items()):
        bars = ax.bar([i + (k - 1) * width for i in range(len(diseases))], values, width, label=patient, edgecolor="black")
        for bar, v in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width() / 2, v + 0.01, f"{v:.2f}", ha="center", fontsize=8)
    ax.set_xticks(range(len(diseases)))
    ax.set_xticklabels(diseases)
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Final confidence factor")
    ax.set_title("Confidence factor of each diagnosis", fontweight="bold")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    chart = os.path.join(BASE_DIR, "exp21_confidence_chart.png")
    fig.savefig(chart, dpi=200)
    out(f"Chart saved: exp21_confidence_chart.png")
    save_output("exp21_confidence_factors_output.txt")


if __name__ == "__main__":
    main()
