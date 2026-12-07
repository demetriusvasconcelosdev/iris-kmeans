import argparse
from pathlib import Path
from analysis.workflow import analyze
from analysis.datasets import load

if __name__ == "__main__":
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="*")
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()
    if len(args.csv) not in (0, 1):
        parser.error("Invalid number of input files")
    analyze(*load(args.csv), out=args.output, plt=plt)
