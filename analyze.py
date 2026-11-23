from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
out = Path("output")
out.mkdir(exist_ok=True)
from sklearn.datasets import load_iris

df = load_iris(as_frame=True).data
if len(sys.argv) > 1:
    df = pd.read_csv(sys.argv[1])
df.describe(include="all").to_csv(out / "summary.csv")
from sklearn.preprocessing import StandardScaler

features = df.drop(
    columns=["cell_type", "target_class", "price", "species"], errors="ignore"
)
features = pd.get_dummies(features).astype(float)
z = StandardScaler().fit_transform(features.fillna(features.median()))
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

for count in range(2, 7):
    labels = KMeans(n_clusters=count, random_state=42, n_init=10).fit_predict(z)
    print(count, silhouette_score(z, labels))
    if count == 3:
        df["cluster"] = labels
plt.scatter(*PCA(2).fit_transform(z).T, c=df.cluster)
df.to_csv(out / "results.csv", index=False)
plt.savefig(out / "chart.png", bbox_inches="tight")
