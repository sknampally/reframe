# Tasks: Set up transaction file generation groups (UP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 20 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C08-T1 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-047, UP-REQ-F-048. Rules: UP-BR-050, UP-BR-051, UP-BR-052, UP-BR-053, UP-BR-054.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C08-T2 [api] Build the scheduled job. Requirements: UP-REQ-F-042, UP-REQ-F-043, UP-REQ-F-044, UP-REQ-F-045, UP-REQ-F-046. Rules: UP-BR-045, UP-BR-046, UP-BR-047, UP-BR-048, UP-BR-049. After: UP-C08-T1.
  - UP-BR-045: A retention policy on daily transaction file versions: keep the latest 5 and delete the oldest when a new one is written (e.g. versioned object storage with a lifecycle rule or dated partitions with a cleanup).
  - UP-BR-046: The same keep-latest-5 retention policy on transaction backups.
  - UP-BR-047: The same keep-latest-5 retention policy on combined transaction files.
  - UP-BR-048: The same keep-latest-5 retention policy on transaction reports.
  - UP-BR-049: The same keep-latest-5 retention policy on system transaction files.
- [ ] UP-C08-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-042, UP-REQ-F-043, UP-REQ-F-044, UP-REQ-F-045, UP-REQ-F-046, UP-REQ-F-047, UP-REQ-F-048. Criteria: UP-C08-AC-01, UP-C08-AC-02, UP-C08-AC-03, UP-C08-AC-04, UP-C08-AC-05, UP-C08-AC-06, UP-C08-AC-07, UP-C08-AC-08, UP-C08-AC-09, UP-C08-AC-10. Golden cases: UP-C08-GD-01, UP-C08-GD-02, UP-C08-GD-03, UP-C08-GD-04, UP-C08-GD-05, UP-C08-GD-06, UP-C08-GD-07, UP-C08-GD-08, UP-C08-GD-09, UP-C08-GD-10. After: UP-C08-T1, UP-C08-T2.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C08.json: 10 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
