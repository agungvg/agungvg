---
title: Canary Marker
input: full_diff
model: gpt-6-luna
reasoning: off
requiredStatusCheck: true
conclusion: failure
---

Review every file added or modified in this pull request.

If any added or modified file contains the exact string MACROSCOPE_CANARY_MARKER, report a finding on that file stating that the canary marker is present and must be removed before merging.

If no added or modified file contains that exact string, report no findings.
