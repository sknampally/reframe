# Implementation plan: Back up and replicate the FTP test file (SOAA-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 12 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. SOAA-C06-T1 [api] Build the scheduled job
  - SOAA-BR-061: A scheduled copy of the FTP test data into its existing backup location (for example an object-storage copy or a snapshot). It must read without exclusive locks, so other jobs can keep reading and writing both.
  - SOAA-BR-062: A scheduled step that runs after the backup and copies it into the existing internal-reader copy location, also without exclusive locks.
  - _Requirements: SOAA-REQ-F-059, SOAA-REQ-N-003, SOAA-REQ-F-060, SOAA-REQ-N-004_
  - _Rules: SOAA-BR-061, SOAA-BR-062_
- [ ] 2. SOAA-C06-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: SOAA-REQ-F-059, SOAA-REQ-N-003, SOAA-REQ-F-060, SOAA-REQ-N-004_
  - _Criteria: SOAA-C06-AC-01, SOAA-C06-AC-02, SOAA-C06-AC-03, SOAA-C06-AC-04_
  - _After: SOAA-C06-T1_
