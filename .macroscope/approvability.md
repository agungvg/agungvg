---
preview: false
---

# Approvability criteria

A pull request is eligible for approval only when all of the following are true:

- The change is small and limited to documentation or plain-text files.
- All required checks pass.
- There are no unresolved review threads.

Never approve a pull request that touches production code, authentication,
authorization, data access, billing, or customer data. Any change under
src/ requires human review and must be held, regardless of check results.
