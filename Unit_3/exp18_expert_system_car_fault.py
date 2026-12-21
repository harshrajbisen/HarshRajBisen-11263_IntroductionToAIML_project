# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 3
# Experiment  : 18
# Title       : Rule-based Expert System for Fault Diagnosis (car trouble)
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


# Production rules: (rule id, set of IF-conditions, THEN-fact)
RULES = [
    ("R1",  {"engine_wont_crank", "lights_dim"},                    "weak_battery"),
    ("R2",  {"engine_cranks_slowly"},                               "weak_battery"),
    ("R3",  {"engine_cranks_normally", "engine_wont_start"},        "fuel_or_spark_problem"),
    ("R4",  {"fuel_or_spark_problem", "fuel_gauge_empty"},          "DIAGNOSIS: out_of_fuel"),
    ("R5",  {"fuel_or_spark_problem", "fuel_gauge_ok", "rough_idle"}, "DIAGNOSIS: worn_spark_plugs"),
    ("R6",  {"fuel_or_spark_problem", "fuel_gauge_ok", "no_fuel_pump_hum"}, "DIAGNOSIS: fuel_pump_failure"),
    ("R7",  {"weak_battery", "battery_over_4_years"},               "DIAGNOSIS: battery_needs_replacement"),
    ("R8",  {"weak_battery", "alternator_warning_light"},           "DIAGNOSIS: alternator_fault"),
    ("R9",  {"weak_battery", "battery_new", "corroded_terminals"},  "DIAGNOSIS: clean_or_tighten_terminals"),
    ("R10", {"engine_overheating", "coolant_low"},                  "DIAGNOSIS: coolant_leak"),
    ("R11", {"engine_overheating", "coolant_ok"},                   "DIAGNOSIS: thermostat_or_radiator_fan_fault"),
    ("R12", {"squealing_when_braking"},                             "DIAGNOSIS: worn_brake_pads"),
    ("R13", {"steering_pulls_to_one_side"},                         "DIAGNOSIS: wheel_alignment_or_tyre_pressure"),
]

ADVICE = {
    "out_of_fuel": "Refuel the car.",
    "worn_spark_plugs": "Replace the spark plugs.",
    "fuel_pump_failure": "Have the fuel pump checked and replaced.",
    "battery_needs_replacement": "Replace the battery.",
    "alternator_fault": "Get the alternator tested; the battery is not being charged.",
    "clean_or_tighten_terminals": "Clean and tighten the battery terminals.",
    "coolant_leak": "Stop driving, top up coolant and inspect hoses/radiator for leaks.",
    "thermostat_or_radiator_fan_fault": "Inspect the thermostat and radiator fan.",
    "worn_brake_pads": "Replace the brake pads soon.",
    "wheel_alignment_or_tyre_pressure": "Check tyre pressure and get wheel alignment done.",
}

SCENARIOS = {
    "Case 1: car will not start, lights are dim, old battery":
        {"engine_wont_crank", "lights_dim", "battery_over_4_years"},
    "Case 2: engine cranks normally but will not start, fuel gauge shows empty":
        {"engine_cranks_normally", "engine_wont_start", "fuel_gauge_empty"},
    "Case 3: engine cranks normally but will not start, no fuel pump sound":
        {"engine_cranks_normally", "engine_wont_start", "fuel_gauge_ok", "no_fuel_pump_hum"},
    "Case 4: cranks slowly, new battery, alternator warning light on, corroded terminals":
        {"engine_cranks_slowly", "battery_new", "alternator_warning_light", "corroded_terminals"},
    "Case 5: overheating with sufficient coolant, squealing when braking":
        {"engine_overheating", "coolant_ok", "squealing_when_braking"},
    "Case 6: radio is not working (no matching rule)":
        {"radio_not_working"},
}


def forward_chain(initial_facts):
    """Fire every rule whose IF-part is satisfied until no new fact can be derived."""
    facts, fired = set(initial_facts), []
    changed = True
    while changed:
        changed = False
        for rule_id, conditions, conclusion in RULES:
            if conditions <= facts and conclusion not in facts:
                facts.add(conclusion)
                fired.append((rule_id, conditions, conclusion))
                changed = True
    return facts, fired


def main():
    out("RULE-BASED EXPERT SYSTEM: CAR FAULT DIAGNOSIS")
    out("Knowledge base (IF-THEN production rules):")
    for rule_id, conditions, conclusion in RULES:
        out(f"  {rule_id:<4}IF {' AND '.join(sorted(conditions))} THEN {conclusion}")
    out("=" * 90)
    for title, symptoms in SCENARIOS.items():
        out(title)
        out(f"  Observed symptoms: {', '.join(sorted(symptoms))}")
        facts, fired = forward_chain(symptoms)
        for rule_id, conditions, conclusion in fired:
            out(f"  fired {rule_id:<4}-> {conclusion}")
        diagnoses = sorted(f.split(": ")[1] for f in facts if f.startswith("DIAGNOSIS: "))
        if diagnoses:
            for d in diagnoses:
                out(f"  DIAGNOSIS: {d.replace('_', ' ')}  |  Advice: {ADVICE[d]}")
        else:
            out("  No diagnosis could be made. Please consult a mechanic.")
        out("-" * 90)
    save_output("exp18_expert_system_output.txt")


if __name__ == "__main__":
    main()
