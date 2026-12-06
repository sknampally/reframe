# Implementation plan: Require a signed-on session (OTEI-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 118 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. OTEI-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
- [ ] 2. OTEI-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _Rules: OTEI-BR-001, OTEI-BR-002, OTEI-BR-003_
  - _After: OTEI-C01-T1_
- [ ] 3. OTEI-C01-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _Rules: OTEI-BR-001, OTEI-BR-002, OTEI-BR-003_
  - _After: OTEI-C01-T1, OTEI-C01-T2_
- [ ] 4. OTEI-C01-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C01.json: 6 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _Criteria: OTEI-C01-AC-01, OTEI-C01-AC-02, OTEI-C01-AC-03_
  - _Golden cases: OTEI-C01-GD-01, OTEI-C01-GD-02, OTEI-C01-GD-03, OTEI-C01-GD-04, OTEI-C01-GD-05, OTEI-C01-GD-06_
  - _After: OTEI-C01-T1, OTEI-C01-T2, OTEI-C01-T3_
- [ ] 5. OTEI-C01-T5 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _After: OTEI-C01-T1, OTEI-C01-T2, OTEI-C01-T3_
