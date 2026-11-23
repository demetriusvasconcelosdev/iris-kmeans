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
