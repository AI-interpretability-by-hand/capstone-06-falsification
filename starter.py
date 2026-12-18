"""Can a large probability gain diagnose interaction between patches?"""
from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parent

HEADER = "context,model,mask,score_A,score_B"


def generate():
    rows = []
    for i, odds in enumerate((1., 2., 3., 5., 7., 9., 12., 16.)):
        for model in (0,1):
            for mask in range(8):
                bits = [(mask >> j) & 1 for j in range(3)]
                gap = -np.log(odds) + sum(bits)*np.log(2.)
                if model:
                    gap += np.log(1.5)*bits[0]*bits[1]
                # A condition-specific offset must cancel in logit differences.
                shift = (mask-2)*.17
                rows.append([i, model, mask, gap+shift, shift])
    return np.array(rows)


def metrics(values):
    """Input index is the integer bit mask. Require a complete 3-factor cube."""
    # TASK 1. Compute the joint effect, single sum, excess, ratio, and all contrasts.
    raise NotImplementedError("Complete TASK 1")


def analyze(rows):
    """Sort before forming contrasts. Inputs may be in any order."""
    # TASK 2. Reject duplicated or missing masks. Report gap and probability effects.
    raise NotImplementedError("Complete TASK 2")


def summarize(rows, model):
    # TASK 3. Test additivity on logit gaps and count probability ratios above one.
    raise NotImplementedError("Complete TASK 3")


def run(rows):
    return {str(k):summarize(rows,k) for k in (0,1)}

def load():
    return np.loadtxt(ROOT / "data.csv", delimiter=",", skiprows=1)


if __name__ == "__main__":
    print(json.dumps(run(load()), ensure_ascii=False, indent=2, allow_nan=False))
