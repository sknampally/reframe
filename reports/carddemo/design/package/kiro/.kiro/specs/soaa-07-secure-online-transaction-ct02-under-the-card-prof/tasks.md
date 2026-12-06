# Implementation plan: Secure online transaction CT02 under the CARD profile (SOAA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 149 of 152, money, security and audit. Money, security or audit, so last: it touches audit, security; high risk.

- [ ] 1. SOAA-C07-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _Rules: SOAA-BR-063_
- [ ] 2. SOAA-C07-T2 [api] Build the scheduled job
  - Build the scheduled job: RACFCMDS in the legacy source.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _Rules: SOAA-BR-063_
  - _After: SOAA-C07-T1_
- [ ] 3. SOAA-C07-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C07.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _Criteria: SOAA-C07-AC-01_
  - _Golden cases: SOAA-C07-GD-01_
  - _After: SOAA-C07-T1, SOAA-C07-T2_
- [ ] 4. SOAA-C07-T4 [compliance] Review the handling of audit, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _After: SOAA-C07-T1, SOAA-C07-T2_
