# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 5
# Experiment  : 29
# Title       : Classifier accuracy using a confusion matrix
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


import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def confusion_counts(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    return tp, tn, fp, fn


def report(tp, tn, fp, fn, title):
    total = tp + tn + fp + fn
    accuracy = (tp + tn) / total          # correct predictions / all predictions
    out(title)
    out("                    Predicted +   Predicted -")
    out(f"  Actual +  (P)     TP = {tp:<7}   FN = {fn:<7}")
    out(f"  Actual -  (N)     FP = {fp:<7}   TN = {tn:<7}")
    out(f"  Accuracy    = (TP + TN) / (TP + TN + FP + FN) = ({tp} + {tn}) / {total} = {accuracy:.4f} = {accuracy * 100:.2f}%")
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    specificity = tn / (tn + fp) if tn + fp else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    out(f"  Precision   = TP / (TP + FP) = {precision * 100:.2f}%")
    out(f"  Recall      = TP / (TP + FN) = {recall * 100:.2f}%")
    out(f"  Specificity = TN / (TN + FP) = {specificity * 100:.2f}%")
    out(f"  F1-score    = {f1 * 100:.2f}%")
    out(f"  Error rate  = {(1 - accuracy) * 100:.2f}%")
    return accuracy


def main():
    out("ACCURACY FROM A CONFUSION MATRIX")
    out("=" * 70)
    tp, tn, fp, fn = 80, 50, 10, 10
    acc = report(tp, tn, fp, fn, "Case 1: given counts TP = 80, TN = 50, FP = 10, FN = 10")
    out()

    # Case 2: build the same matrix from raw label lists to show the counting step
    y_true = [1] * 90 + [0] * 60
    y_pred = [1] * 80 + [0] * 10 + [1] * 10 + [0] * 50
    counts = confusion_counts(y_true, y_pred)
    out(f"Case 2: counts obtained from actual vs predicted label lists -> TP, TN, FP, FN = {counts}")
    report(*counts, "        (should match Case 1)")
    out()
    report(40, 5, 3, 52, "Case 3: an imbalanced / poor classifier (TP=40, TN=5, FP=3, FN=52)")
    out("  Note: accuracy alone can hide weak recall, so precision / recall / F1 are also reported.")
    out()
    out(f"Final answer for Case 1: accuracy = {acc * 100:.2f}%")

    matrix = np.array([[tp, fn], [fp, tn]])
    fig, ax = plt.subplots(figsize=(5.8, 5))
    ax.imshow(matrix, cmap="Blues")
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Predicted +", "Predicted -"])
    ax.set_yticks([0, 1]); ax.set_yticklabels(["Actual +", "Actual -"])
    for (i, j), label in zip([(0, 0), (0, 1), (1, 0), (1, 1)], ["TP", "FN", "FP", "TN"]):
        ax.text(j, i, f"{label}\n{matrix[i, j]}", ha="center", va="center", fontsize=14, fontweight="bold",
                color="white" if matrix[i, j] > 45 else "black")
    ax.set_title(f"Confusion matrix - accuracy {acc * 100:.2f}%", fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(BASE_DIR, "exp29_confusion_matrix.png"), dpi=200)
    out("Saved: exp29_confusion_matrix.png")
    save_output("exp29_confusion_matrix_output.txt")


if __name__ == "__main__":
    main()
