# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 5
# Experiment  : 30
# Title       : Loan approval: distance-based (k-NN) and rule-based classifiers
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

FEATURES = ["Income_k", "Credit_Score", "Loan_Lakh", "Job_Years"]


def make_data(n=80, seed=3):
    rng = np.random.default_rng(seed)
    income = np.clip(rng.normal(65, 30, n), 15, 160).round(0)          # monthly income in thousand Rs
    credit = np.clip(rng.normal(680, 90, n), 400, 900).round(0)
    loan = np.clip(rng.normal(15, 9, n), 1, 45).round(1)               # loan amount in lakh Rs
    years = np.clip(rng.normal(6, 4, n), 0, 20).round(0)
    z = 0.012 * (credit - 650) + 0.025 * (income - 55) - 0.08 * (loan - 12) + 0.06 * (years - 4) + rng.normal(0, 0.8, n)
    return pd.DataFrame({"Applicant": [f"A{i:03d}" for i in range(1, n + 1)], "Income_k": income, "Credit_Score": credit,
                         "Loan_Lakh": loan, "Job_Years": years, "Approved": (z > 0).astype(int)})


def rule_based(row):
    """IF credit >= 650 AND income >= 40 AND loan <= 30 AND job_years >= 1 THEN approve."""
    return int(row["Credit_Score"] >= 650 and row["Income_k"] >= 40 and row["Loan_Lakh"] <= 30 and row["Job_Years"] >= 1)


def knn_classify(X_train, y_train, x, k=5):
    dist = np.sqrt(((X_train - x) ** 2).sum(axis=1))
    nearest = np.argsort(dist)[:k]
    return int(y_train[nearest].sum() * 2 > k)


def evaluate(y, pred):
    tp = int(((y == 1) & (pred == 1)).sum()); tn = int(((y == 0) & (pred == 0)).sum())
    fp = int(((y == 0) & (pred == 1)).sum()); fn = int(((y == 1) & (pred == 0)).sum())
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn, "accuracy": (tp + tn) / len(y),
            "precision": precision, "recall": recall, "f1": f1}


def show(name, m):
    out(f"{name}")
    out(f"  Confusion matrix: TP={m['TP']} TN={m['TN']} FP={m['FP']} FN={m['FN']}")
    out(f"  Accuracy = {m['accuracy'] * 100:.2f}% | Precision = {m['precision'] * 100:.2f}% | "
        f"Recall = {m['recall'] * 100:.2f}% | F1-score = {m['f1'] * 100:.2f}%")


def main():
    df = make_data()
    out("LOAN APPROVAL SYSTEM - distance-based (k-NN) vs rule-based classifier")
    out(f"Dataset: {len(df)} applicants, approved = {df['Approved'].sum()}, rejected = {(1 - df['Approved']).sum()}")
    out(df.head(6).to_string(index=False))
    out("=" * 78)
    train, test = df.iloc[:60].reset_index(drop=True), df.iloc[60:].reset_index(drop=True)
    X_train, y_train = train[FEATURES].to_numpy(float), train["Approved"].to_numpy()
    X_test, y_test = test[FEATURES].to_numpy(float), test["Approved"].to_numpy()

    lo, hi = X_train.min(axis=0), X_train.max(axis=0)         # min-max scaling learned from training data only
    scale = lambda X: (X - lo) / (hi - lo)
    Xs_train, Xs_test = scale(X_train), scale(X_test)

    knn_pred = np.array([knn_classify(Xs_train, y_train, x, k=5) for x in Xs_test])
    rule_pred = np.array([rule_based(r) for _, r in test.iterrows()])

    out(f"Train = {len(train)} applicants, Test = {len(test)} applicants (features min-max scaled for k-NN, k = 5)")
    out()
    show("Distance-based classifier (k-NN, Euclidean distance)", evaluate(y_test, knn_pred))
    out()
    show("Rule-based classifier (IF credit>=650 AND income>=40k AND loan<=30L AND job>=1yr THEN approve)", evaluate(y_test, rule_pred))
    out("=" * 78)

    out("Decisions for new applicants (k-NN with the training data):")
    new = pd.DataFrame([
        {"Income_k": 90, "Credit_Score": 760, "Loan_Lakh": 10, "Job_Years": 8},
        {"Income_k": 30, "Credit_Score": 580, "Loan_Lakh": 25, "Job_Years": 1},
        {"Income_k": 55, "Credit_Score": 690, "Loan_Lakh": 20, "Job_Years": 3},
        {"Income_k": 120, "Credit_Score": 620, "Loan_Lakh": 40, "Job_Years": 10},
    ])
    for _, r in new.iterrows():
        decision = knn_classify(Xs_train, y_train, scale(r[FEATURES].to_numpy(float)), 5)
        out(f"  income {r['Income_k']:.0f}k, credit {r['Credit_Score']:.0f}, loan {r['Loan_Lakh']:.0f}L, job {r['Job_Years']:.0f}y"
            f" -> k-NN: {'APPROVE' if decision else 'REJECT'} | rule: {'APPROVE' if rule_based(r) else 'REJECT'}")

    result = test.copy()
    result["kNN_Prediction"], result["Rule_Prediction"] = knn_pred, rule_pred
    result.to_csv(os.path.join(BASE_DIR, "exp30_test_predictions.csv"), index=False)
    df.to_csv(os.path.join(BASE_DIR, "exp30_loan_data.csv"), index=False)
    out("Saved: exp30_loan_data.csv, exp30_test_predictions.csv")
    save_output("exp30_loan_approval_output.txt")


if __name__ == "__main__":
    main()
