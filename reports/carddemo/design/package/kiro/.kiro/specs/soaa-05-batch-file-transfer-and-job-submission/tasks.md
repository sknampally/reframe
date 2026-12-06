# Implementation plan: Batch file transfer and job submission (SOAA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 148 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] 1. SOAA-C05-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-N-002, SOAA-REQ-F-057_
  - _Rules: SOAA-BR-058, SOAA-BR-059_
- [ ] 2. SOAA-C05-T2 [api] Build the scheduled job
  - SOAA-BR-057: A scheduled outbound file-transfer step: connect to the configured server (172.31.21.124) as carddemousr using credentials from a secret store, transfer in text mode and change to /ftpfolder. The server address, user and folder come from configuration. Listing the remote folder is diagnostic only.
  - SOAA-BR-060: Start the follow-on job INTRDRJ2 by having the scheduler trigger it as a dependent job after this one, instead of copying job text to a reader.
  - _Requirements: SOAA-REQ-F-056, SOAA-REQ-F-058_
  - _Rules: SOAA-BR-057, SOAA-BR-060_
  - _After: SOAA-C05-T1_
- [ ] 3. SOAA-C05-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C05.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-056, SOAA-REQ-F-057, SOAA-REQ-N-002, SOAA-REQ-F-058_
  - _Criteria: SOAA-C05-AC-01, SOAA-C05-AC-02, SOAA-C05-AC-03, SOAA-C05-AC-04_
  - _Golden cases: SOAA-C05-GD-01_
  - _After: SOAA-C05-T1, SOAA-C05-T2_
- [ ] 4. SOAA-C05-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-056, SOAA-REQ-F-057, SOAA-REQ-N-002, SOAA-REQ-F-058_
  - _After: SOAA-C05-T1, SOAA-C05-T2_
