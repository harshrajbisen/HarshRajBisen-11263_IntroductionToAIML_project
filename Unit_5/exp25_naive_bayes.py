# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 5
# Experiment  : 25
# Title       : Naive Bayes classifier on a small dataset (Play Tennis)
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


from collections import Counter, defaultdict

FEATURES = ["Outlook", "Temperature", "Humidity", "Wind"]
DATA = [
    ("Sunny", "Hot", "High", "Weak", "No"), ("Sunny", "Hot", "High", "Strong", "No"),
    ("Overcast", "Hot", "High", "Weak", "Yes"), ("Rain", "Mild", "High", "Weak", "Yes"),
    ("Rain", "Cool", "Normal", "Weak", "Yes"), ("Rain", "Cool", "Normal", "Strong", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"), ("Sunny", "Mild", "High", "Weak", "No"),
    ("Sunny", "Cool", "Normal", "Weak", "Yes"), ("Rain", "Mild", "Normal", "Weak", "Yes"),
    ("Sunny", "Mild", "Normal", "Strong", "Yes"), ("Overcast", "Mild", "High", "Strong", "Yes"),
    ("Overcast", "Hot", "Normal", "Weak", "Yes"), ("Rain", "Mild", "High", "Strong", "No"),
]


class NaiveBayes:
    def __init__(self, alpha=0.0):
        self.alpha = alpha          # Laplace smoothing (0 = plain maximum likelihood)

    def fit(self, rows):
        self.classes = Counter(r[-1] for r in rows)
        self.total = len(rows)
        self.counts = defaultdict(Counter)          # (feature index, class) -> value counts
        self.values = defaultdict(set)
        for *x, y in rows:
            for i, v in enumerate(x):
                self.counts[(i, y)][v] += 1
                self.values[i].add(v)
        return self

    def prior(self, c):
        return self.classes[c] / self.total

    def likelihood(self, i, v, c):
        return (self.counts[(i, c)][v] + self.alpha) / (self.classes[c] + self.alpha * len(self.values[i]))

    def scores(self, x):
        result = {}
        for c in self.classes:
            p = self.prior(c)
            for i, v in enumerate(x):
                p *= self.likelihood(i, v, c)
            result[c] = p
        return result

    def predict(self, x):
        s = self.scores(x)
        total = sum(s.values())
        probs = {c: (v / total if total else 0.0) for c, v in s.items()}
        return max(probs, key=probs.get), probs


def main():
    out("NAIVE BAYES CLASSIFIER - Play Tennis dataset (14 examples)")
    out("=" * 70)
    model = NaiveBayes(alpha=0.0).fit(DATA)
    out("Class priors:")
    for c in sorted(model.classes):
        out(f"  P({c}) = {model.classes[c]}/{model.total} = {model.prior(c):.4f}")
    out()
    out("Conditional probabilities P(feature value | class):")
    for i, name in enumerate(FEATURES):
        for v in sorted(model.values[i]):
            out(f"  P({name}={v:<8}| Yes) = {model.likelihood(i, v, 'Yes'):.4f}    P({name}={v:<8}| No) = {model.likelihood(i, v, 'No'):.4f}")
    out()
    query = ("Sunny", "Cool", "High", "Strong")
    out(f"Query: {dict(zip(FEATURES, query))}")
    for c in sorted(model.classes):
        terms = " x ".join(f"{model.likelihood(i, v, c):.4f}" for i, v in enumerate(query))
        out(f"  P({c}) x {terms} = {model.scores(query)[c]:.6f}")
    label, probs = model.predict(query)
    out(f"  Normalised: " + ", ".join(f"P({c}|x) = {p:.4f}" for c, p in sorted(probs.items())))
    out(f"  Prediction: PlayTennis = {label}")
    out()
    out("More predictions (Laplace smoothing alpha = 1, avoids zero probabilities):")
    smooth = NaiveBayes(alpha=1.0).fit(DATA)
    for q in [("Overcast", "Cool", "Normal", "Weak"), ("Rain", "Hot", "High", "Strong"), ("Sunny", "Hot", "Normal", "Weak")]:
        label, probs = smooth.predict(q)
        out(f"  {q} -> {label}  (Yes: {probs['Yes']:.3f}, No: {probs['No']:.3f})")
    out()
    correct = sum(smooth.predict(r[:-1])[0] == r[-1] for r in DATA)
    out(f"Training accuracy (alpha = 1): {correct}/{len(DATA)} = {correct / len(DATA) * 100:.2f}%")
    save_output("exp25_naive_bayes_output.txt")


if __name__ == "__main__":
    main()
