# Tasks: Back up the transaction master (DTRB-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 152 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTRB-C01-T1 [business-rules] Implement error handling and messages. Requirements: DTRB-REQ-F-002, DTRB-REQ-F-003. Rules: DTRB-BR-002, DTRB-BR-003.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTRB-C01-T2 [api] Build the scheduled job. Requirements: DTRB-REQ-F-001, DTRB-REQ-N-001. Rules: DTRB-BR-001, DTRB-BR-002. After: DTRB-C01-T1.
  - DTRB-BR-001: A scheduled backup job reads every transaction as a consistent snapshot without locking out other readers or writers. It writes the snapshot to a new, numbered backup version and leaves earlier versions in place. A plain bulk export or database snapshot is enough; the new application does not need to copy the old copy-command setup.
  - DTRB-BR-002: Each backup version holds every transaction field for field, with nothing filtered or changed, and its record count matches the source. Publish it atomically: write to a staging location, then promote it to the current version on success or delete it on failure. Downstream jobs must only ever see complete backups.
- [ ] DTRB-C01-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTRB-REQ-F-001, DTRB-REQ-N-001, DTRB-REQ-F-002, DTRB-REQ-F-003. Criteria: DTRB-C01-AC-01, DTRB-C01-AC-02, DTRB-C01-AC-03, DTRB-C01-AC-04, DTRB-C01-AC-05. Golden cases: DTRB-C01-GD-01, DTRB-C01-GD-02. After: DTRB-C01-T1, DTRB-C01-T2.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C01.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTRB-C01-T4 [compliance] Review the handling of audit, card data. Requirements: DTRB-REQ-F-001, DTRB-REQ-N-001, DTRB-REQ-F-002, DTRB-REQ-F-003. After: DTRB-C01-T1, DTRB-C01-T2.
  - Check storage, logs, screens and audit against the rules.
