# OrthoCheck • scientific verification prototype

For measurements **1 and 3**, the population variance is **1**. A function that divides by the sample denominator returns **2**. A test that repeats that assumption also expects **2**, so it passes. OrthoCheck checks the same result using pairwise distances and tests what happens when every observation is duplicated.

## Reproduce in under a minute

Run from this folder with Python 3.10+ and the standard library. No installation, network, AI account or API key is needed.

```sh
python3 -m unittest -v
python3 orthocheck.py
python3 orthocheck.py correct
python3 orthocheck.py sample
```

The demo exits zero if the control passes and every seeded error is detected. A single candidate exits 1 if any check fails. The final command intentionally exits 1. See the [recorded run](ledger.json) for input values, failed rules, observed and expected values, tolerances and source hashes.

| Bundled implementation | Failed checks | Interpretation |
| --- | ---: | --- |
| correct | 0 | Centered population variance |
| sample | 6 | Uses the sample denominator for multiple observations |
| sign | 6 | Negates variance |
| cancellation | 2 | Loses precision on large offsets |
| offset | 10 | Adds a constant bias |

## How the checks work

1. [The contract and checks](checks.py) receive a callable. They use five integer fixtures and never inspect candidate source.
2. The exact reference sums squared differences over all ordered pairs and divides by twice the squared count. Each observation contributes equally. Translation and replication preserve variance, and tripling all inputs multiplies variance by nine.
3. [The examples](examples.py) contain one control and four hand-written mutations. [The CLI](orthocheck.py) records exceptions and discrepancies in JSON. [The tests](test_orthocheck.py) cover the circular test, reference, control, mutants, exceptions and nonfinite values.

To evaluate another trusted function, call `checks.audit(your_function)` with a callable accepting one tuple. Review any failures against the intended scientific definition. Sample variance is appropriate for some questions.

## Boundaries and review

This small AI-assisted demonstration measures detection on deliberately selected cases. The same authoring session produced the checks and examples. Independent blinded evaluation, automated test generation, broader benchmarks and GitHub Action integration remain future work. There is no sandbox. Run only trusted code. Passing these fixtures cannot establish correctness for arbitrary inputs.

Reviewers can suggest a missed fault by providing a minimal input, the expected population variance and an independent derivation. Please use synthetic examples only.

This folder is licensed under [Apache 2.0](LICENSE).

## Companion example · Biological Decipher Key

Run `python3 evidence_demo.py` to see [five synthetic cases](evidence_demo.py). The question is whether a fictional drug changes an endpoint under fixed conditions. A genetic result alone leaves that drug question unanswered.

| Available evidence | Output |
|---|---|
| Missing or genetic only | UNKNOWN_ABSTAIN |
| Positive simulation alone | POSITIVE at model level only |
| Explicit trial null plus positive simulation | NEGATIVE_NULL |
| Opposing trial findings | CONTRADICTORY |

This teaching example selects the strongest available tier for the same claim (1 human randomized trial, 4 genetic perturbation, 6 simulation). It assumes comparable studies and preclassified results. A null requires affirmative evidence of no meaningful effect. Inconclusive findings do not count. The output describes the selected evidence only. The example cannot establish clinical benefit and does not implement the full research engine.

## Provenance

The [original OBRC demonstration](https://github.com/davidwpace/open-biomedical-resource-center/tree/86485b37ffb1a387054c98cf744179c72e035119/tools/orthocheck) supplies the variance checks and ledger. The standalone edition adds the synthetic evidence example and its tests.
