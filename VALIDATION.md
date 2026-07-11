# Validation Evidence

The task was validated on 2026-07-11 with Docker 29.6.1 and Harbor 0.5.0.

## Harbor calibration

The required commands were run twice from the directory containing `log-report/`.

| Run | Agent | Reward | Exceptions |
|---|---|---:|---:|
| 1 | oracle | 1.0 | 0 |
| 1 | nop | 0.0 | 0 |
| 2 | oracle | 1.0 | 0 |
| 2 | nop | 0.0 | 0 |

The first Oracle CTRF report contains six passing tests. The first nop CTRF report
contains five failing output tests and one passing input-integrity test, producing
reward 0 as intended.

## Image isolation

The final image was searched for `solve.sh`, `solve.py`, `test.sh`,
`test_outputs.py`, and `solution_hint.py`. None were present. The only regular file
under `/app` was `/app/access.log`.

The Docker history contains only the pinned dependency installation, `/app`
creation, working-directory declaration, and the narrow copy of
`data/access.log`.

## Dependency lock

The final image contains exactly these Python packages beyond the pinned base:

```text
iniconfig==2.3.0
packaging==26.2
pluggy==1.6.0
Pygments==2.20.0
pytest==8.4.1
pytest-json-ctrf==0.3.5
```

## Adversarial verifier checks

One correct minified JSON object with a different key order received reward 1.
Each of the following received reward 0:

- empty output
- malformed JSON
- wrong request count
- floating-point values in place of JSON integers
- a Boolean in place of a JSON integer
- an additional key
- a duplicate key
- the wrong top path
- a modified input log paired with otherwise correct output
- a stale prewritten reward of 1 with no report

The input fixture SHA-256 is
`e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e`.
