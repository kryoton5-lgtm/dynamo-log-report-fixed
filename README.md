# Log Report

This Harbor task asks an agent to summarize a fixed Apache-style access log as a
small JSON report. The environment contains only the input log and pinned runtime
and verifier dependencies. The Oracle solution is mounted separately by Harbor,
and the tests are overlaid only during verification.

From this repository's task root, run:

```bash
harbor run -p . -a oracle
harbor run -p . --agent nop
```

When using the original extracted bundle from its parent directory, replace `.`
with `log-report`.

The Oracle must receive reward `1`; the nop agent must receive reward `0`.
