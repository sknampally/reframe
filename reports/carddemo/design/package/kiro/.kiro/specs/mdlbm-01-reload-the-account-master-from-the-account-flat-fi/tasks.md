# Implementation plan: Reload the account master from the account flat file (MDLBM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 59 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] 1. MDLBM-C01-T1 [api] Build the scheduled job
  - MDLBM-BR-001: A scheduled reload job first empties or recreates the account table, keyed on the 11-character account number. If no previous table or data exists, the job carries on without treating that as an error.
  - MDLBM-BR-002: Bulk-insert every record of the account source file into the emptied account table, without blocking other readers of the source file.
  - _Requirements: MDLBM-REQ-F-001, MDLBM-REQ-F-002_
  - _Rules: MDLBM-BR-001, MDLBM-BR-002_
- [ ] 2. MDLBM-C01-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-001, MDLBM-REQ-F-002_
  - _Criteria: MDLBM-C01-AC-01, MDLBM-C01-AC-02_
  - _After: MDLBM-C01-T1_
