"""Batched PyTorch companion. Try python gpu.py --device auto --check."""
import argparse
import json
import math
import time

import numpy as np
import torch

import solution as ref

DTYPE = torch.float64


def device_for(name):
    if name == "auto":
        name = "cuda" if torch.cuda.is_available() else "cpu"
    if name == "cpu":
        return torch.device("cpu")
    if name == "cuda":
        name = "cuda:0"
    if not (name.startswith("cuda:") and name[5:].isdigit()):
        raise ValueError("choose auto, cpu, cuda, or cuda:N")
    if not torch.cuda.is_available():
        raise ValueError("CUDA requested but unavailable. Check the driver and PyTorch wheel or select --device cpu.")
    i = int(name[5:])
    if i >= torch.cuda.device_count():
        raise ValueError(f"CUDA device {i} is outside the visible device list")
    return torch.device("cuda", i)


def check_result(result, expected, path="result"):
    """Recurse over the entire NumPy output. Reject missing fields and nonfinite values."""
    if isinstance(expected, dict):
        if not isinstance(result, dict) or result.keys() != expected.keys():
            raise AssertionError(f"field mismatch at {path}")
        return max((check_result(result[k], v, f"{path}.{k}") for k, v in expected.items()), default=0.)
    if isinstance(expected, (list, tuple)):
        if not isinstance(result, (list, tuple)) or len(result) != len(expected):
            raise AssertionError(f"length mismatch at {path}")
        return max((check_result(a, b, f"{path}[{i}]")
                    for i, (a, b) in enumerate(zip(result, expected))), default=0.)
    if isinstance(expected, (float, np.floating)):
        if not math.isfinite(result) or not math.isclose(result, expected, rel_tol=RTOL, abs_tol=ATOL):
            raise AssertionError(f"{path}: torch={result} numpy={expected}")
        return abs(result-expected)
    if result != expected:
        raise AssertionError(f"{path}: torch={result} numpy={expected}")
    return 0.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", default="auto", help="auto, cpu, cuda or cuda:N")
    parser.add_argument("--batch-size", type=int, default=256, help=BATCH_HELP)
    parser.add_argument("--check", action="store_true", help="also run the independent NumPy experiment")
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("--batch-size must be positive")
    try:
        device = device_for(args.device)
    except ValueError as exc:
        parser.error(str(exc))
    torch.set_num_threads(1)
    rows = ref.load()
    cuda = device.type == "cuda"
    if cuda:
        torch.cuda.reset_peak_memory_stats(device)
        torch.cuda.synchronize(device)
    start = time.perf_counter()
    with torch.no_grad():
        result = run(rows, device, args.batch_size)
    if cuda:
        torch.cuda.synchronize(device)
    report = dict(device=str(device), gpu=torch.cuda.get_device_name(device) if cuda else None,
                  torch_version=str(torch.__version__), cuda_build=torch.version.cuda,
                  batch_size=args.batch_size, batch_unit=BATCH_HELP, dtype=str(DTYPE),
                  rows=len(rows), elapsed_seconds=time.perf_counter()-start,
                  peak_allocated_bytes=torch.cuda.max_memory_allocated(device) if cuda else None)
    if args.check:
        error = check_result(result, ref.run(rows.copy()))
        report["check"] = dict(reference="solution.run", passed=True,
                               max_abs_error=error, rtol=RTOL, atol=ATOL)
    print(json.dumps(dict(runtime=report, result=result), ensure_ascii=False, allow_nan=False, indent=2))



RTOL, ATOL = 1e-8, 1e-10
BATCH_HELP = "complete three-bit cubes per scoring chunk"


def cubes(rows):
    a = rows[np.lexsort((rows[:, 2], rows[:, 0], rows[:, 1]))]
    if len(a) % 8:
        raise ValueError("incomplete 3-factor cube")
    a = a.reshape(-1, 8, 5)
    if not np.all(a[:, :, 2] == np.arange(8)):
        raise ValueError("missing or duplicated mask")
    if not np.all(a[:, :, :2] == a[:, :1, :2]):
        raise ValueError("mixed contexts or models")
    if not np.array_equal(a[:, 0, :2], np.array([(c, m) for m in (0, 1) for c in range(8)])):
        raise ValueError("expected eight contexts per model")
    return a


def contrasts(device):
    # Rows give the joint effect, sum of singles and three pure pair effects.
    return torch.tensor([[-1,0,0,0,0,0,0,1], [-3,1,1,0,1,0,0,0],
                         [1,-1,-1,1,0,0,0,0], [1,-1,0,0,-1,1,0,0],
                         [1,0,-1,0,-1,0,1,0]], dtype=DTYPE, device=device)


def describe(row):
    total, singles, *pairs = row
    return dict(total=total, single_sum=singles, pairs=pairs, excess=total-singles,
                triple=total-singles-sum(pairs),
                ratio=None if abs(singles)<1.e-10 else total/singles)


def run(rows, device, batch):
    x = torch.as_tensor(cubes(rows), dtype=DTYPE, device=device)
    basis = contrasts(device)
    summaries = []
    for a in x.split(batch):
        gap = a[:, :, 3]-a[:, :, 4]
        scores = torch.stack((gap, torch.sigmoid(gap)), dim=1)
        summaries.append(scores @ basis.T)
    fitted = torch.cat(summaries, dim=0).reshape(2, 8, 2, 5)
    result = {}
    for model, stat in enumerate(fitted):
        gap = stat[:, 0]
        delta3 = gap[:, 0]-gap[:, 1]-gap[:, 2:].sum(1)
        interaction = torch.maximum(delta3.abs(), gap[:, 2:].abs().amax(1))
        valid = stat[:, 1, 1].abs() >= 1.e-10
        ratios = stat[:, 1, 0]/torch.where(valid, stat[:, 1, 1], torch.nan)
        result[str(model)] = dict(
            n=len(gap), gap_interaction=int((interaction > 1.e-9).sum().item()),
            probability_over_one=int((ratios > 1.+1.e-9).sum().item()),
            odds7=dict(gap=describe(gap[4].tolist()), probability=describe(stat[4, 1].tolist())),
            probability_ratios=[r if math.isfinite(r) else None for r in ratios.tolist()])
    return result


if __name__ == "__main__":
    main()
