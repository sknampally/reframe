# Implementation plan: Pause processing for a set interval (UP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 19 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. UP-C07-T1 [api] Build the scheduled job
  - UP-BR-043: A scheduler wait or delay step configured with a duration (the legacy input gives it as up to 8 digits of hundredths of a second); most workflow schedulers provide this natively.
  - UP-BR-044: A non-blocking sleep or timer for the given number of hundredths of a second, returning success when it elapses.
  - _Requirements: UP-REQ-F-040, UP-REQ-F-041_
  - _Rules: UP-BR-043, UP-BR-044_
- [ ] 2. UP-C07-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-040, UP-REQ-F-041_
  - _Criteria: UP-C07-AC-01, UP-C07-AC-02, UP-C07-AC-03_
  - _After: UP-C07-T1_
