---
# LEVEL 6 - schedule, run real commands, open a report issue.
# NEW: on.schedule (fuzzy "weekly on monday"), runtimes, steps (deterministic setup), network allowlist,
#      tools.bash allowlist, safe-outputs.create-issue (title-prefix, labels, close-older-issues, expires)
description: Runs the tests with coverage once a week and files a gap report. Level 6 of 10.
on:
  schedule: weekly on monday
  workflow_dispatch:
permissions:
  contents: read
  issues: read
  copilot-requests: write
engine: copilot
timeout-minutes: 15
runtimes:
  python:
    version: "3.12"
network:
  allowed: [defaults, python]
steps:
  - name: Install dependencies
    run: pip install -r requirements.txt pytest==9.1.1 pytest-cov==4.1.0
tools:
  bash:
    - "pytest:*"
    - "cat"
    - "grep"
    - "ls"
    - "head"
safe-outputs:
  # Disable automatic workflow-failure issues; run failures remain visible in Actions.
  # The create-issue output below can still publish the weekly test gap report.
  report-failure-as-issue: false
  create-issue:
    title-prefix: "[test-gaps] "
    labels: [tests, automated]
    close-older-issues: false
    expires: 14d
    max: 1
---

# Weekly test gap report

Run `pytest -o pythonpath=. --cov=app --cov=routes --cov=services --cov-report=term-missing -q`.
Do not add cd, pipes, redirects, or shell expansions.
Then write one issue:

1. Result: passed, failed, total, and the overall coverage percent.
2. The five least covered files, with missing line ranges.
3. Missing cases, checked against the code. Look for at least these:
   - `GET /api/weather` with an unknown city returns 404.
   - The weather service failing returns 502.
   - A geocode network error: `geocode_city()` runs outside the `try` in `get_weather`, so check
     whether that path can return an unhandled 500.
   - Cache hit and cache expiry in `services/cache.py`.
   - An invalid `unit` value.
4. For each gap, one test name and a one-line description. Do not write the test code.

If a command fails, report the exact error line and stop.
