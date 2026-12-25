"""Print the runtime stack and verify whether CUDA is usable by PyTorch."""

from __future__ import annotations

import argparse
import platform
import sys
from importlib import metadata

PACKAGES = (
    "torch",
    "numpy",
    "pandas",
    "scipy",
    "netCDF4",
    "openpyxl",
    "scikit-learn",
    "matplotlib",
    "PyYAML",
    "tqdm",
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--require-cuda",
        action="store_true",
        help="return a non-zero status when PyTorch cannot access CUDA",
    )
    args = parser.parse_args()

    print(f"Python  {sys.version.split()[0]}")
    print(f"Platform  {platform.platform()}")
    print(f"Executable  {sys.executable}")
    for name in PACKAGES:
        try:
            version = metadata.version(name)
        except metadata.PackageNotFoundError:
            version = "NOT INSTALLED"
        print(f"{name:<14}{version}")

    import torch

    print(f"torch CUDA build  {torch.version.cuda}")
    cuda_available = torch.cuda.is_available()
    print(f"CUDA available  {cuda_available}")
    if cuda_available:
        for index in range(torch.cuda.device_count()):
            props = torch.cuda.get_device_properties(index)
            memory_gib = props.total_memory / 1024**3
            print(
                f"GPU {index}  {props.name} | {memory_gib:.2f} GiB | "
                f"compute capability {props.major}.{props.minor}"
            )
    elif args.require_cuda:
        print("ERROR: CUDA is required but not available.", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
