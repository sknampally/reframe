# Tasks: Run batch transaction type maintenance (TTRDM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 69 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C15-T1 [api] Build the scheduled job. Requirements: TTRDM-REQ-F-140, TTRDM-REQ-F-141. Rules: TTRDM-BR-154, TTRDM-BR-155.
  - TTRDM-BR-154: A scheduled or on-demand batch job reads the request file and applies each request to the transaction type table in the application's database. It opens the request file read-only and shared, so other jobs can still read it.
  - TTRDM-BR-155: The job needs a parser for the request file layout: an action code in position 1 (A, D, U or *), a 2-digit numeric type code in positions 2-3, and a description in positions 4-53. The layout can be replaced by a structured import format, as long as each request still carries the same three fields.
- [ ] TTRDM-C15-T2 [test-generation] Write a test for every acceptance criterion. Requirements: TTRDM-REQ-F-140, TTRDM-REQ-F-141. Criteria: TTRDM-C15-AC-01, TTRDM-C15-AC-02, TTRDM-C15-AC-03, TTRDM-C15-AC-04. After: TTRDM-C15-T1.
  - 4 acceptance criteria, each a test named by its ID.
