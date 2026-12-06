# Tasks: Load transaction types and categories into keyed files (TTRDM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 71 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C17-T1 [api] Build the scheduled job. Requirements: TTRDM-REQ-F-150, TTRDM-REQ-F-151, TTRDM-REQ-F-152, TTRDM-REQ-F-153. Rules: TTRDM-BR-164, TTRDM-BR-165, TTRDM-BR-166, TTRDM-BR-167.
  - TTRDM-BR-164: Before loading, the job clears or recreates the transaction type lookup, keyed on the 2-character type code. It treats a missing lookup as normal rather than as an error.
  - TTRDM-BR-165: A bulk load copies every record of the transaction type reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes, for example inside one transaction or by swapping in a new table.
  - TTRDM-BR-166: Before loading, the job clears or recreates the transaction category lookup, keyed on the type code plus category code (the first 6 characters). It treats a missing lookup as normal rather than as an error.
  - TTRDM-BR-167: A bulk load copies every record of the transaction category reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes.
- [ ] TTRDM-C17-T2 [test-generation] Write a test for every acceptance criterion. Requirements: TTRDM-REQ-F-150, TTRDM-REQ-F-151, TTRDM-REQ-F-152, TTRDM-REQ-F-153. Criteria: TTRDM-C17-AC-01, TTRDM-C17-AC-02, TTRDM-C17-AC-03, TTRDM-C17-AC-04, TTRDM-C17-AC-05. After: TTRDM-C17-T1.
  - 5 acceptance criteria, each a test named by its ID.
