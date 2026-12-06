# Tasks: Control the report by its date range (DTRB-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 2 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share CVACT03Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTRB-C03-T1 [data] Model the data the capability reads and writes. Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-012, DTRB-REQ-F-013, DTRB-REQ-F-014.
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA03Y, CVTRA04Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: CVTRA07Y.
- [ ] DTRB-C03-T2 [business-rules] Implement the business rules. Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-013, DTRB-REQ-F-014. Rules: DTRB-BR-009, DTRB-BR-010, DTRB-BR-012, DTRB-BR-013. After: DTRB-C03-T1.
  - Keep each business rule exactly as specified.
- [ ] DTRB-C03-T3 [business-rules] Implement error handling and messages. Requirements: DTRB-REQ-F-012. Rules: DTRB-BR-011. After: DTRB-C03-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTRB-C03-T4 [api] Build the scheduled job. Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-012, DTRB-REQ-F-013, DTRB-REQ-F-014. Rules: DTRB-BR-009, DTRB-BR-010, DTRB-BR-011, DTRB-BR-012, DTRB-BR-013. After: DTRB-C03-T1, DTRB-C03-T2, DTRB-C03-T3.
  - Build the scheduled job: CBTRN03C in the legacy source.
- [ ] DTRB-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-012, DTRB-REQ-F-013, DTRB-REQ-F-014. Criteria: DTRB-C03-AC-01, DTRB-C03-AC-02, DTRB-C03-AC-03, DTRB-C03-AC-04, DTRB-C03-AC-05, DTRB-C03-AC-06. Golden cases: DTRB-C03-GD-01, DTRB-C03-GD-02, DTRB-C03-GD-03, DTRB-C03-GD-04, DTRB-C03-GD-05, DTRB-C03-GD-06. After: DTRB-C03-T1, DTRB-C03-T2, DTRB-C03-T3, DTRB-C03-T4.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C03.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
