import numpy as np
import pandas as pd


def load(paths):
    rng = np.random.default_rng(42)

    from sklearn.datasets import load_iris

    df = load_iris(as_frame=True).data
    if paths:
        df = pd.read_csv(paths[0])

    return (df,)
