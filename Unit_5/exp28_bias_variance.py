# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 5
# Experiment  : 28
# Title       : Bias-Variance tradeoff using k-NN with varying complexity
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


def make_data(n_per_class, rng):
    """Two overlapping classes in 2D, so no classifier can be perfect (irreducible noise)."""
    a = rng.normal([0.0, 0.0], 1.1, size=(n_per_class, 2))
    b = rng.normal([1.6, 1.6], 1.1, size=(n_per_class, 2))
    X = np.vstack([a, b])
    y = np.array([0] * n_per_class + [1] * n_per_class)
    order = rng.permutation(len(y))
    return X[order], y[order]


def knn_predict(X_train, y_train, X_query, k, exclude_self=False):
    d = ((X_query[:, None, :] - X_train[None, :, :]) ** 2).sum(axis=2)
    if exclude_self:
        np.fill_diagonal(d, np.inf)
    idx = np.argpartition(d, k - 1, axis=1)[:, :k] if k < d.shape[1] else np.argsort(d, axis=1)
    votes = y_train[idx].sum(axis=1)
    return (votes * 2 > k).astype(int)


def main():
    rng = np.random.default_rng(42)
    X_train, y_train = make_data(75, rng)
    X_test, y_test = make_data(300, rng)
    ks = [1, 3, 5, 7, 9, 15, 25, 41, 61, 91, 121, 149]
    out("BIAS-VARIANCE TRADEOFF with k-NN (complexity is controlled by k)")
    out(f"Training set: {len(y_train)} points | Test set: {len(y_test)} points | classes overlap (noisy problem)")
    out("Small k = flexible model (low bias, high variance); large k = rigid model (high bias, low variance).")
    out("=" * 72)
    out(f"{'k':>5}{'Train error %':>16}{'Test error %':>16}{'Gap (test-train)':>20}   Regime")
    train_err, test_err = [], []
    for k in ks:
        tr = (knn_predict(X_train, y_train, X_train, k) != y_train).mean() * 100
        te = (knn_predict(X_train, y_train, X_test, k) != y_test).mean() * 100
        train_err.append(tr)
        test_err.append(te)
    best = int(np.argmin(test_err))
    for i, k in enumerate(ks):
        gap = test_err[i] - train_err[i]
        if i == best:
            regime = "<-- best balance"
        elif gap > 12:
            regime = "overfitting (high variance)"
        elif train_err[i] > test_err[best] + 8:
            regime = "underfitting (high bias)"
        else:
            regime = ""
        out(f"{k:>5}{train_err[i]:>16.2f}{test_err[i]:>16.2f}{gap:>20.2f}   {regime}")
    out("=" * 72)
    out(f"Best k on the test set: {ks[best]} (test error {test_err[best]:.2f}%)")
    out("Observation: with k = 1 the training error is 0% but the test error is much higher (memorising noise). "
        "With very large k the model predicts almost the majority class everywhere, so both errors are high.")

    # Variance demonstration: how much do predictions change across different training samples?
    out()
    out("Variance demonstration: 30 different training sets, one fixed separate test set")
    fixed_test = make_data(300, np.random.default_rng(7))
    out(f"{'k':>5}{'mean test err %':>18}{'std of test err %':>20}")
    spread = {}
    for k in [1, 15, 91]:
        errs = []
        for seed in range(30):
            Xt, yt = make_data(75, np.random.default_rng(100 + seed))
            errs.append((knn_predict(Xt, yt, fixed_test[0], k) != fixed_test[1]).mean() * 100)
        spread[k] = (np.mean(errs), np.std(errs))
        out(f"{k:>5}{spread[k][0]:>18.2f}{spread[k][1]:>20.2f}")

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(ks, train_err, "o-", color="#2e8b57", linewidth=2, label="Training error")
    ax.plot(ks, test_err, "s-", color="#d9534f", linewidth=2, label="Test error")
    ax.axvline(ks[best], color="gray", linestyle="--", label=f"Best k = {ks[best]}")
    ax.set_xscale("log")
    ax.set_xlabel("k (number of neighbours, log scale)  -  model gets simpler ->")
    ax.set_ylabel("Error (%)")
    ax.set_title("Bias-Variance tradeoff with k-NN", fontweight="bold")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(BASE_DIR, "exp28_bias_variance.png"), dpi=200)
    out("Saved: exp28_bias_variance.png")
    save_output("exp28_bias_variance_output.txt")


if __name__ == "__main__":
    main()
