# Implementation plan: Build the transaction alternate index (UP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 22 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] 1. UP-C10-T1 [api] Build the scheduled job
  - UP-BR-057: A non-unique database index on the transaction processed-timestamp column, maintained automatically on insert and update.
  - UP-BR-058: Programs query transactions through that index (ordered or ranged by processed timestamp); no separate access object is needed.
  - UP-BR-059: Build the index over all existing transactions as part of the schema migration and record the outcome in the migration log.
  - _Requirements: UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053_
  - _Rules: UP-BR-057, UP-BR-058, UP-BR-059_
- [ ] 2. UP-C10-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053_
  - _Criteria: UP-C10-AC-01, UP-C10-AC-02, UP-C10-AC-03_
  - _After: UP-C10-T1_
