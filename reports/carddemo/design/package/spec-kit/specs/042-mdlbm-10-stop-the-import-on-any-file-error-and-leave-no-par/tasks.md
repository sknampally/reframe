# Tasks: Stop the import on any file error and leave no partial files (MDLBM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 97 of 152, money, security and audit. Money, security or audit, so last: it touches audit, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] MDLBM-C10-T1 [data] Model the data the capability reads and writes. Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
- [ ] MDLBM-C10-T2 [business-rules] Implement the business rules. Requirements: MDLBM-REQ-F-038. Rules: MDLBM-BR-032, MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056. After: MDLBM-C10-T1.
  - Keep each business rule exactly as specified.
- [ ] MDLBM-C10-T3 [business-rules] Implement error handling and messages. Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-039. Rules: MDLBM-BR-029, MDLBM-BR-047, MDLBM-BR-048, MDLBM-BR-049, MDLBM-BR-057. After: MDLBM-C10-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] MDLBM-C10-T4 [api] Build the scheduled job. Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039. Rules: MDLBM-BR-029, MDLBM-BR-032, MDLBM-BR-047, MDLBM-BR-048, MDLBM-BR-049, MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-057. After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3.
  - MDLBM-BR-029: Create the import outputs inside a run-scoped staging area or transaction, and publish them only when the run succeeds. If the run fails, drop the customer, account, cross-reference, transaction and error outputs.
- [ ] MDLBM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039. Criteria: MDLBM-C10-AC-01, MDLBM-C10-AC-02, MDLBM-C10-AC-03, MDLBM-C10-AC-04, MDLBM-C10-AC-05, MDLBM-C10-AC-06. Golden cases: MDLBM-C10-GD-01, MDLBM-C10-GD-02, MDLBM-C10-GD-03, MDLBM-C10-GD-04, MDLBM-C10-GD-05, MDLBM-C10-GD-06, MDLBM-C10-GD-07, MDLBM-C10-GD-08. After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3, MDLBM-C10-T4.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C10.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] MDLBM-C10-T6 [compliance] Review the handling of audit. Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039. After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3, MDLBM-C10-T4.
  - Check storage, logs, screens and audit against the rules.
