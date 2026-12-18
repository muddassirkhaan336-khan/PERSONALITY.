"""Insight360 - train everything from the Big Five dataset (data-final.csv, IPIP 50 items).
Usage:  python train_model.py data-final.csv
Creates:  insight360_model.json   (norms, country stats, archetypes, quick-model coefficients)
          insight360_quick.joblib (best 'Quick Insight' regression model)
          model_comparison.csv"""
import json, sys, time
import numpy as np, pandas as pd, joblib
from sklearn.cluster import KMeans
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import r2_score, silhouette_score
from sklearn.model_selection import train_test_split
from sklearn.multioutput import MultiOutputRegressor

DOM = ["E", "S", "A", "C", "O"]   # Extraversion, Emotional Stability, Agreeableness, Conscientiousness, Openness
PREFIX = {"E": "EXT", "S": "EST", "A": "AGR", "C": "CSN", "O": "OPN"}
NEG = {"E": [2, 4, 6, 8, 10], "S": [1, 3, 5, 6, 7, 8, 9, 10], "A": [1, 3, 5, 7], "C": [2, 4, 6, 8], "O": [2, 4, 6]}   # reverse-keyed for the domain score
ITEMS = {d: [f"{PREFIX[d]}{i}" for i in range(1, 11)] for d in DOM}
ALL = [c for d in DOM for c in ITEMS[d]]
SIGN = {f"{PREFIX[d]}{i}": (-1 if i in NEG[d] else 1) for d in DOM for i in range(1, 11)}


def domain_scores(X):
    """X: DataFrame of raw 1-5 answers -> DataFrame of 0-100 domain scores (higher = more of the trait)."""
    out = {}
    for d in DOM:
        cols = []
        for c in ITEMS[d]:
            v = (X[c] - 1) / 4 * 100
            cols.append(v if SIGN[c] > 0 else 100 - v)
        out[d] = pd.concat(cols, axis=1).mean(axis=1)
    return pd.DataFrame(out)


NOUN = {("E", 1): "Connector", ("E", -1): "Observer", ("A", 1): "Caregiver", ("A", -1): "Challenger", ("C", 1): "Planner", ("C", -1): "Free Spirit",
        ("S", 1): "Anchor", ("S", -1): "Feeler", ("O", 1): "Explorer", ("O", -1): "Realist"}
ADJ = {("E", 1): "Outgoing", ("E", -1): "Reserved", ("A", 1): "Warm", ("A", -1): "Candid", ("C", 1): "Organised", ("C", -1): "Spontaneous",
       ("S", 1): "Calm", ("S", -1): "Sensitive", ("O", 1): "Curious", ("O", -1): "Grounded"}
TAG = {("E", 1): "Energised by people and always ready to start a conversation.", ("E", -1): "Thoughtful and independent – you recharge in quiet moments.",
       ("A", 1): "Kind, trusting and happiest when helping others.", ("A", -1): "Direct and independent – you say what you think.",
       ("C", 1): "Reliable, organised and driven to finish what you start.", ("C", -1): "Flexible and spontaneous – you go with the flow.",
       ("S", 1): "Steady under pressure – a calm presence for others.", ("S", -1): "Deeply feeling and alert to emotions, yours and others'.",
       ("O", 1): "Imaginative and curious – always chasing new ideas.", ("O", -1): "Practical and down-to-earth – you trust what works."}


def main(path):
    t0 = time.time()
    cols = ALL + ["IPC", "country", "testelapse"]
    df = pd.read_csv(path, sep="\t", usecols=cols)
    n0 = len(df)
    df = df[(df[ALL] >= 1).all(axis=1) & (df[ALL] <= 5).all(axis=1) & (df.IPC == 1) & (df.testelapse.between(60, 3600))].reset_index(drop=True)
    print(f"rows {n0:,} -> clean {len(df):,}  ({time.time()-t0:.0f}s)")
    S = domain_scores(df[ALL]); S["country"] = df.country.values
    norms = {d: {"hist": np.histogram(S[d], bins=25, range=(0, 100), density=True)[0].tolist(), "mean": float(S[d].mean()), "std": float(S[d].std()), "pct": [float(x) for x in np.percentile(S[d], range(101))]} for d in DOM}

    # ---- country stats
    try:
        import pycountry; nm = lambda c: (pycountry.countries.get(alpha_2=c).name if pycountry.countries.get(alpha_2=c) else c)
    except Exception:
        nm = lambda c: c
    cn = {}
    for c, g in S.groupby("country"):
        if c in ("NONE", "(nodata)") or len(g) < 1000: continue
        cn[c] = {"name": nm(c), "n": int(len(g)), "mean": {d: float(g[d].mean()) for d in DOM}, "std": {d: float(g[d].std()) for d in DOM},
                 "pct": {d: [float(x) for x in np.percentile(g[d], range(0, 101, 1))] for d in DOM},
                 "hist": {d: np.histogram(g[d], bins=20, range=(0, 100), density=True)[0].tolist() for d in DOM}}
    print("countries with 1000+ people:", len(cn))

    # ---- archetypes (KMeans on the 5 domain scores)
    rng = np.random.RandomState(42); Z = S[DOM].values
    mu, sd = Z.mean(0), Z.std(0); Zs = (Z - mu) / sd
    samp = Zs[rng.choice(len(Zs), 150000, replace=False)]; sil_idx = rng.choice(len(samp), 12000, replace=False)
    sil = {}
    for k in range(5, 9):
        km = KMeans(k, n_init=3, random_state=42).fit(samp); sil[k] = float(silhouette_score(samp[sil_idx], km.labels_[sil_idx]))
    K = max(k for k in sil if sil[k] >= max(sil.values()) - 0.005); print("silhouette", {k: round(v, 3) for k, v in sil.items()}, "-> k =", K)
    km = KMeans(K, n_init=5, random_state=42).fit(samp); lab = km.predict(Zs); sizes = np.bincount(lab, minlength=K) / len(lab)
    arche, used = [], set()
    for ci, c in enumerate(km.cluster_centers_):
        order = np.argsort(-np.abs(c)); d1, d2 = DOM[order[0]], DOM[order[1]]; s1, s2 = int(np.sign(c[order[0]])), int(np.sign(c[order[1]]))
        name = f"The {ADJ[(d2, s2)]} {NOUN[(d1, s1)]}"
        if name in used: name = f"The {ADJ[(d2, s2)]} {NOUN[(d1, s1)]} II"
        used.add(name)
        arche.append({"name": name, "tagline": TAG[(d1, s1)], "second": TAG[(d2, s2)], "share": float(sizes[ci]), "center_z": [float(x) for x in c],
                      "center": [float(x * sd[i] + mu[i]) for i, x in enumerate(c)], "top": [d1, d2]})
    cl_arr = S.country.values
    for c in cn:
        m_ = cl_arr == c; cn[c]["arche_share"] = [float(x) for x in np.bincount(lab[m_], minlength=K) / m_.sum()]
    for c in cn:   # share of each archetype inside every country
        m = S.country.values == c; cn[c]["arch_share"] = (np.bincount(lab[m], minlength=K) / m.sum()).tolist()
    clusters = {"k": K, "silhouette": sil, "mu": mu.tolist(), "sd": sd.tolist(), "domains": DOM, "archetypes": arche}

    # ---- Quick Insight: predict 5 domain scores from 10 questions
    Sd = S[DOM].values; quick = []
    for d in DOM:
        corr = []
        for c in ITEMS[d]:
            others = [x for x in ITEMS[d] if x != c]
            sc = pd.concat([((df[x] - 1) / 4 * 100) if SIGN[x] > 0 else (100 - (df[x] - 1) / 4 * 100) for x in others], axis=1).mean(axis=1)
            corr.append(abs(np.corrcoef(df[c].values[:100000], sc.values[:100000])[0, 1]))
        quick += [ITEMS[d][i] for i in np.argsort(corr)[::-1][:2]]
    print("quick items:", quick)
    idx = rng.choice(len(df), 90000, replace=False); Xq = df.loc[idx, quick].values.astype(float); Yq = Sd[idx]
    Xtr, Xte, Ytr, Yte = train_test_split(Xq, Yq, test_size=0.25, random_state=42)
    models = {"Linear Regression": LinearRegression(), "Ridge": Ridge(alpha=1.0),
              "Random Forest": RandomForestRegressor(60, min_samples_leaf=10, n_jobs=-1, random_state=42),
              "Gradient Boosting": MultiOutputRegressor(GradientBoostingRegressor(n_estimators=80, max_depth=3, random_state=42))}
    rows, fitted = [], {}
    for nme, m in models.items():
        s = time.time(); m.fit(Xtr, Ytr); p = m.predict(Xte); fitted[nme] = m
        rows.append({"model": nme, "R2": round(r2_score(Yte, p), 4), "MAE_points": round(float(np.abs(Yte - p).mean()), 2), "seconds": round(time.time() - s)})
        print(rows[-1])
    comp = pd.DataFrame(rows).sort_values("R2", ascending=False).reset_index(drop=True); comp.to_csv("model_comparison.csv", index=False)
    best = comp.model[0]; print("best:", best)
    lin = Ridge(alpha=1.0).fit(Xq, Yq)
    joblib.dump({"model": fitted[best], "name": best, "items": quick}, "insight360_quick.joblib")
    out = {"items": ALL, "sign": SIGN, "domains": DOM, "norm": norms, "country": cn, "clusters": clusters,
           "quick": {"items": quick, "best": best, "table": comp.to_dict("records"),
                     "linear": {"coef": lin.coef_.tolist(), "intercept": lin.intercept_.tolist()}},
           "n_clean": int(len(df)), "n_raw": int(n0)}
    json.dump(out, open("insight360_model.json", "w"))
    print("saved. total", round(time.time() - t0), "s")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data-final.csv")
