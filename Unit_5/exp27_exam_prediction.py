# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 5
# Experiment  : 27
# Title       : Student Exam Performance Prediction (attendance + internal marks)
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


import numpy as np
import pandas as pd


def make_data(n=60, seed=5):
    rng = np.random.default_rng(seed)
    attendance = np.clip(rng.normal(74, 16, n), 35, 100).round(1)
    internal = np.clip(rng.normal(52, 17, n), 8, 100).round(1)
    z = 0.07 * (attendance - 68) + 0.06 * (internal - 48) + rng.normal(0, 1.0, n)   # hidden "true" tendency + noise
    passed = (z > 0).astype(int)
    return pd.DataFrame({"Student_ID": [f"S{i:02d}" for i in range(1, n + 1)],
                         "Attendance": attendance, "Internal_Marks": internal, "Result": passed})


def rule_based(att, internal):
    """IF attendance >= 75 AND internal >= 40 THEN pass; also pass on very strong internals with decent attendance."""
    return int((att >= 75 and internal >= 40) or (internal >= 70 and att >= 60))


class LogisticRegression:
    def __init__(self, lr=0.3, epochs=3000):
        self.lr, self.epochs = lr, epochs

    def fit(self, X, y):
        self.mu, self.sd = X.mean(axis=0), X.std(axis=0)
        Xs = (X - self.mu) / self.sd
        self.w, self.b = np.zeros(X.shape[1]), 0.0
        for _ in range(self.epochs):
            p = 1 / (1 + np.exp(-(Xs @ self.w + self.b)))
            self.w -= self.lr * Xs.T @ (p - y) / len(y)
            self.b -= self.lr * (p - y).mean()
        return self

    def proba(self, X):
        return 1 / (1 + np.exp(-(((X - self.mu) / self.sd) @ self.w + self.b)))


def metrics(y, pred):
    tp = int(((y == 1) & (pred == 1)).sum()); tn = int(((y == 0) & (pred == 0)).sum())
    fp = int(((y == 0) & (pred == 1)).sum()); fn = int(((y == 1) & (pred == 0)).sum())
    return tp, tn, fp, fn, (tp + tn) / len(y)


def main():
    df = make_data()
    out("STUDENT EXAM PERFORMANCE PREDICTION")
    out(f"Dataset: {len(df)} students | pass = {df['Result'].sum()}, fail = {(1 - df['Result']).sum()}")
    out(df.head(8).to_string(index=False))
    out()
    train, test = df.iloc[:45], df.iloc[45:]
    X_train, y_train = train[["Attendance", "Internal_Marks"]].to_numpy(), train["Result"].to_numpy()
    X_test, y_test = test[["Attendance", "Internal_Marks"]].to_numpy(), test["Result"].to_numpy()

    rule_pred = np.array([rule_based(a, m) for a, m in X_test])
    model = LogisticRegression().fit(X_train, y_train)
    ml_pred = (model.proba(X_test) >= 0.5).astype(int)

    out(f"Split: {len(train)} training students, {len(test)} test students")
    for name, pred in [("Rule-based classifier", rule_pred), ("Logistic regression (from scratch)", ml_pred)]:
        tp, tn, fp, fn, acc = metrics(y_test, pred)
        out(f"  {name:<36} TP={tp} TN={tn} FP={fp} FN={fn}  accuracy = {acc * 100:.2f}%")
    out()
    out(f"Learned model (on standardized inputs): weight(attendance) = {model.w[0]:.3f}, "
        f"weight(internal) = {model.w[1]:.3f}, bias = {model.b:.3f}")
    out()
    out("Predictions for new students:")
    new = [(88, 72), (80, 35), (55, 80), (45, 30), (70, 50)]
    rows = []
    for att, internal in new:
        p = float(model.proba(np.array([[att, internal]]))[0])
        label = "PASS" if p >= 0.5 else "FAIL"
        out(f"  attendance {att:>3}%, internal {internal:>3} -> {label} (probability of passing {p * 100:5.1f}%) | rule says {'PASS' if rule_based(att, internal) else 'FAIL'}")
        rows.append({"Attendance": att, "Internal_Marks": internal, "Pass_Probability": round(p, 4), "Prediction": label})

    df.to_csv(os.path.join(BASE_DIR, "exp27_student_data.csv"), index=False)
    pd.DataFrame(rows).to_csv(os.path.join(BASE_DIR, "exp27_predictions.csv"), index=False)
    out("Saved: exp27_student_data.csv, exp27_predictions.csv")
    save_output("exp27_exam_prediction_output.txt")


if __name__ == "__main__":
    main()
