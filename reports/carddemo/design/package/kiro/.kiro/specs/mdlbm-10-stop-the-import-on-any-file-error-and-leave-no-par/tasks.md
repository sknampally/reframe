# Implementation plan: Stop the import on any file error and leave no partial files (MDLBM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 97 of 152, money, security and audit. Money, security or audit, so last: it touches audit, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
- [ ] 2. MDLBM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-038_
  - _Rules: MDLBM-BR-032, MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056_
  - _After: MDLBM-C10-T1_
- [ ] 3. MDLBM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-039_
  - _Rules: MDLBM-BR-029, MDLBM-BR-047, MDLBM-BR-048, MDLBM-BR-049, MDLBM-BR-057_
  - _After: MDLBM-C10-T1_
- [ ] 4. MDLBM-C10-T4 [api] Build the scheduled job
  - MDLBM-BR-029: Create the import outputs inside a run-scoped staging area or transaction, and publish them only when the run succeeds. If the run fails, drop the customer, account, cross-reference, transaction and error outputs.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
  - _Rules: MDLBM-BR-029, MDLBM-BR-032, MDLBM-BR-047, MDLBM-BR-048, MDLBM-BR-049, MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-057_
  - _After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3_
- [ ] 5. MDLBM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C10.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
  - _Criteria: MDLBM-C10-AC-01, MDLBM-C10-AC-02, MDLBM-C10-AC-03, MDLBM-C10-AC-04, MDLBM-C10-AC-05, MDLBM-C10-AC-06_
  - _Golden cases: MDLBM-C10-GD-01, MDLBM-C10-GD-02, MDLBM-C10-GD-03, MDLBM-C10-GD-04, MDLBM-C10-GD-05, MDLBM-C10-GD-06, MDLBM-C10-GD-07, MDLBM-C10-GD-08_
  - _After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3, MDLBM-C10-T4_
- [ ] 6. MDLBM-C10-T6 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
  - _After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3, MDLBM-C10-T4_
