# Implementation plan: Run statement production and write the statement reports (ASGD-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 13 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] 1. ASGD-C05-T1 [api] Build the scheduled job
  - ASGD-BR-033: A scheduled job step that starts statement generation only after the preparation steps report success, reading transactions by card, card cross-references, accounts and customers.
  - ASGD-BR-034: Write the text and HTML statement outputs to new files or objects per run, published atomically on success and removed on failure; the 80- and 100-byte record lengths need not be kept.
  - _Requirements: ASGD-REQ-F-029, ASGD-REQ-F-030_
  - _Rules: ASGD-BR-033, ASGD-BR-034_
- [ ] 2. ASGD-C05-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: ASGD-REQ-F-029, ASGD-REQ-F-030_
  - _Criteria: ASGD-C05-AC-01, ASGD-C05-AC-02, ASGD-C05-AC-03, ASGD-C05-AC-04_
  - _After: ASGD-C05-T1_
