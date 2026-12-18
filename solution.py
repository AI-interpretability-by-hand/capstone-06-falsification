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
    if len(values) != 8:
        raise ValueError("need all eight masks")
    total = values[7] - values[0]
    singles = sum(values[i]-values[0] for i in (1,2,4))
    pairs = [values[i+j]-values[i]-values[j]+values[0] for i,j in ((1,2),(1,4),(2,4))]
    triple = total - singles - sum(pairs)
    return dict(excess=float(total-singles), pairs=list(map(float,pairs)),
                triple=float(triple), total=float(total), single_sum=float(singles),
                ratio=None if abs(singles) < 1.e-10 else float(total/singles))


def analyze(rows):
    """Sort before forming contrasts. Inputs may be in any order."""
    # TASK 2. Reject duplicated or missing masks. Report gap and probability effects.
    a = rows[np.argsort(rows[:,2])]
    if not np.array_equal(a[:,2], np.arange(8)):
        raise ValueError("missing or duplicated mask")
    if len(np.unique(a[:,:2],axis=0)) != 1:
        raise ValueError("context or model mismatch")
    gap = a[:,3]-a[:,4]
    prob = np.exp(-np.logaddexp(0., -gap))
    return dict(gap=metrics(gap), probability=metrics(prob))


def summarize(rows, model):
    # TASK 3. Test additivity on logit gaps and count probability ratios above one.
    r = rows[rows[:,1] == model]
    cases = [analyze(r[r[:,0] == i]) for i in sorted(set(r[:,0]))]
    interactions = [max(abs(t) for t in (*c["gap"]["pairs"],c["gap"]["triple"]))
                    for c in cases]
    ratios = [c["probability"]["ratio"] for c in cases]
    return dict(n=len(cases), probability_over_one=sum(p is not None and p>1.+1.e-9 for p in ratios),
                gap_interaction=sum(v > 1.e-9 for v in interactions),
                odds7=cases[4], probability_ratios=ratios)


def run(rows):
    return {str(k):summarize(rows,k) for k in (0,1)}

def load():
    return np.loadtxt(ROOT / "data.csv", delimiter=",", skiprows=1)


if __name__ == "__main__":
    print(json.dumps(run(load()), ensure_ascii=False, indent=2, allow_nan=False))
