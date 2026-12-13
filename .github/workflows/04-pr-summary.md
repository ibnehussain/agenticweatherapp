---
# LEVEL 4 - pull request trigger, filters and a GitHub toolset.
# NEW: on.pull_request (types, branches), on.skip-bots, top-level if, tools.github.toolsets
# Fork pull requests are blocked by default (on.pull_request.forks).
description: Summarizes each pull request for reviewers. Level 4 of 10.
on:
  pull_request:
    types: [opened, synchronize, ready_for_review]
    branches: [main, demo,demo3,demno4]
  skip-bots: ["dependabot[bot]"]
if: ${{ github.event.pull_request.draft == false }}
permissions:
  contents: read
  pull-requests: read
  copilot-requests: write
engine: copilot
timeout-minutes: 8
tools:
  github:
    toolsets: [repos, pull_requests]
safe-outputs:
  add-comment:
    max: 1
    hide-older-comments: true
---

# Pull request summary

Read the pull request: title, description, changed files and diff.

Post one comment with these parts:

**What changed** - two or three bullets, one per behavior change, not one per file.

**Risk** - one of `low`, `medium`, `high`, with one sentence of reason.
Mark `high` when the change touches `services/weather_service.py`, `services/geocode_service.py`,
`.github/workflows/`, or `requirements.txt`.

**Tests** - did the pull request add or change anything under `tests/`? If it changes
`routes/` or `services/` and adds no test, say so.

Stay under 150 words. Do not approve or request changes.
