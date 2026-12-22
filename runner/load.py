import importlib.util
import os
from pathlib import Path


def solution(proof_file):
    """Load broken/ or fixed/ (chosen by KATA_TARGET) next to a proof file."""
    target = os.environ.get("KATA_TARGET", "fixed")
    if target not in ("fixed", "broken"):
        raise ValueError("KATA_TARGET must be fixed or broken")
    path = Path(proof_file).resolve().parent.parent / target / "solution.py"
    spec = importlib.util.spec_from_file_location("kata_solution", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
