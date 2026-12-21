# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 5
# Experiment  : 26
# Title       : Min-Max Scaling and Standardization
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
import pandas as pd

pd.set_option("display.width", 120)


def main():
    df = pd.DataFrame({
        "Student": ["Aarav", "Diya", "Rohan", "Sneha", "Karan", "Ishita", "Vivek", "Meera", "Arjun", "Pooja"],
        "Age": [18, 19, 21, 20, 22, 19, 23, 18, 24, 20],
        "Monthly_Pocket_Money": [2000, 3500, 1500, 5000, 2500, 8000, 3000, 4500, 12000, 3500],
        "Marks": [78, 85, 62, 91, 55, 88, 70, 95, 48, 80],
    }).set_index("Student")
    cols = list(df.columns)
    out("ORIGINAL DATA")
    out(df.to_string())
    out()

    minmax = (df - df.min()) / (df.max() - df.min())              # x' = (x - min) / (max - min)
    standard = (df - df.mean()) / df.std(ddof=0)                  # z = (x - mean) / std
    out("MIN-MAX SCALING  x' = (x - min) / (max - min)   [range 0 to 1]")
    out(minmax.round(4).to_string())
    out()
    out("STANDARDIZATION  z = (x - mean) / std   [mean 0, std 1]")
    out(standard.round(4).to_string())
    out()
    out("Parameters used:")
    out(pd.DataFrame({"min": df.min(), "max": df.max(), "mean": df.mean().round(3), "std": df.std(ddof=0).round(3)}).to_string())
    out()
    out("Checks:")
    out(f"  Min-Max  : min = {minmax.min().round(6).tolist()}, max = {minmax.max().round(6).tolist()}")
    out(f"  Standard : mean = {standard.mean().round(6).tolist()}, std = {standard.std(ddof=0).round(6).tolist()}")
    try:
        from sklearn.preprocessing import MinMaxScaler, StandardScaler
        same1 = abs(MinMaxScaler().fit_transform(df) - minmax.values).max() < 1e-9
        same2 = abs(StandardScaler().fit_transform(df) - standard.values).max() < 1e-9
        out(f"  scikit-learn comparison: MinMaxScaler matches = {same1}, StandardScaler matches = {same2}")
    except ImportError:
        out("  scikit-learn not installed - manual formulas used (they are the same formulas scikit-learn uses).")
    out()
    out("Why scale? Pocket money (thousands) would dominate Age (tens) in distance-based algorithms; "
        "scaling puts all features on a comparable range.")

    minmax.round(6).to_csv(os.path.join(BASE_DIR, "exp26_minmax_scaled.csv"))
    standard.round(6).to_csv(os.path.join(BASE_DIR, "exp26_standardized.csv"))

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))
    for ax, data, title in zip(axes, [df, minmax, standard], ["Original", "Min-Max scaled", "Standardized"]):
        data.plot(kind="box", ax=ax)
        ax.set_title(title, fontweight="bold")
        ax.grid(axis="y", linestyle="--", alpha=0.5)
        ax.tick_params(axis="x", rotation=15)
    fig.suptitle("Effect of feature scaling", fontsize=14, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(BASE_DIR, "exp26_scaling_comparison.png"), dpi=200)
    out("Saved: exp26_minmax_scaled.csv, exp26_standardized.csv, exp26_scaling_comparison.png")
    save_output("exp26_scaling_output.txt")


if __name__ == "__main__":
    main()
