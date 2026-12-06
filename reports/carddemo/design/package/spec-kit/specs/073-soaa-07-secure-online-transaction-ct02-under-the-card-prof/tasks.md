# Tasks: Secure online transaction CT02 under the CARD profile (SOAA-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 149 of 152, money, security and audit. Money, security or audit, so last: it touches audit, security; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SOAA-C07-T1 [business-rules] Implement the business rules. Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062. Rules: SOAA-BR-063.
  - Keep each business rule exactly as specified.
- [ ] SOAA-C07-T2 [api] Build the scheduled job. Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062. Rules: SOAA-BR-063. After: SOAA-C07-T1.
  - Build the scheduled job: RACFCMDS in the legacy source.
- [ ] SOAA-C07-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062. Criteria: SOAA-C07-AC-01. Golden cases: SOAA-C07-GD-01. After: SOAA-C07-T1, SOAA-C07-T2.
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C07.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] SOAA-C07-T4 [compliance] Review the handling of audit, security. Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062. After: SOAA-C07-T1, SOAA-C07-T2.
  - Check storage, logs, screens and audit against the rules.
