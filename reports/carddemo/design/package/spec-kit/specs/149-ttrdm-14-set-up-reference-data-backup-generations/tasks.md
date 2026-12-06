# Tasks: Set up reference data backup generations (TTRDM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 68 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C14-T1 [api] Build the scheduled job. Requirements: TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139. Rules: TTRDM-BR-151, TTRDM-BR-152, TTRDM-BR-153.
  - TTRDM-BR-151: A step in the scheduled backup job copies the current disclosure group reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
  - TTRDM-BR-152: A step in the scheduled backup job copies the current transaction category reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
  - TTRDM-BR-153: The job sets up versioned backup storage for transaction types that keeps up to 5 versions, then copies the current transaction type reference data into a new version. The copy runs only if setting up the storage succeeded and is skipped otherwise.
- [ ] TTRDM-C14-T2 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139. Criteria: TTRDM-C14-AC-01, TTRDM-C14-AC-02, TTRDM-C14-AC-03, TTRDM-C14-AC-04, TTRDM-C14-AC-05, TTRDM-C14-AC-06. Golden cases: TTRDM-C14-GD-01, TTRDM-C14-GD-02, TTRDM-C14-GD-03. After: TTRDM-C14-T1.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C14.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
