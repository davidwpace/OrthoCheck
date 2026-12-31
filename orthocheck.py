"""Run the demonstration or check one bundled implementation."""
import argparse
import hashlib
import json
from pathlib import Path

import examples as ex
from checks import audit, TOL

FUNCTIONS = (ex.correct, ex.sample, ex.sign, ex.cancellation, ex.offset)
MODELS = {f.__name__: f for f in FUNCTIONS}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", nargs="?", choices=["demo", *MODELS], default="demo")
    model = parser.parse_args().model
    selected = MODELS if model == "demo" else {model: MODELS[model]}
    results = {k: audit(f) for k, f in selected.items()}
    files = ("checks.py", "examples.py", "orthocheck.py")
    ledger = {
        "contract": "population variance, finite nonempty integer fixtures",
        "absolute_and_relative_tolerance": TOL,
        "reason": "allow rounding on small variance values, retain unit-scale errors",
        "review": "Confirm population denominator and input range before reuse",
        "sha256": {p: hashlib.sha256(Path(__file__).with_name(p).read_bytes()).hexdigest()
                   for p in files},
        "mirrored_sample_test_passes": ex.sample((1, 3)) == ex.mirrored_test((1, 3)),
        "failures": results,
    }
    print(json.dumps(ledger, indent=2))
    if model == "demo":
        return int(not ledger["mirrored_sample_test_passes"] or any(
            bool(errors) != (name != "correct") for name, errors in results.items()))
    return int(bool(results[model]))


if __name__ == "__main__":
    raise SystemExit(main())
