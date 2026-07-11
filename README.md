# Log Report

This Harbor task asks an agent to summarize a fixed Apache-style access log as a
small JSON report. The environment contains only the input log and pinned runtime
and verifier dependencies. The Oracle solution is mounted separately by Harbor,
and the tests are overlaid only during verification.

Run the task from the directory containing `log-report/`:

```bash
harbor run -p log-report -a oracle
harbor run -p log-report --agent nop
```

The Oracle must receive reward `1`; the nop agent must receive reward `0`.
