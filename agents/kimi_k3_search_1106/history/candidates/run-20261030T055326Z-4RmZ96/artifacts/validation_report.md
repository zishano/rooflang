# Validation report

- Preflight: PASS; only the allowlisted pre-existing `programs/experiments/find_pareto_frontier.py` differs from the reviewed 04B manifest.
- Syntax: PASS for six relevant allowlisted model/experiment files using in-memory `compile()`.
- Targeted regression: 91 passed in 45.83 seconds with bytecode and pytest cache writes disabled.
- Initial `py_compile` attempt: not executed to completion because the source tree is read-only and bytecode output was refused (`Errno 30`); no source or result changed.
- Full-model simulations: 12/12 status `ok`, 12/12 hybrid contract PASS, no OOM/INVALID/ERROR/TIMEOUT.
- Decode unit equations: 12/12 passed independently at tight floating-point tolerance.
- Process audit: no simulation process left running.
