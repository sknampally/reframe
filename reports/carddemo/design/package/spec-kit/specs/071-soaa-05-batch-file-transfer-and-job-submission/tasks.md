# Tasks: Batch file transfer and job submission (SOAA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 148 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SOAA-C05-T1 [business-rules] Implement the business rules. Requirements: SOAA-REQ-N-002, SOAA-REQ-F-057. Rules: SOAA-BR-058, SOAA-BR-059.
  - Keep each business rule exactly as specified.
- [ ] SOAA-C05-T2 [api] Build the scheduled job. Requirements: SOAA-REQ-F-056, SOAA-REQ-F-058. Rules: SOAA-BR-057, SOAA-BR-060. After: SOAA-C05-T1.
  - SOAA-BR-057: A scheduled outbound file-transfer step: connect to the configured server (172.31.21.124) as carddemousr using credentials from a secret store, transfer in text mode and change to /ftpfolder. The server address, user and folder come from configuration. Listing the remote folder is diagnostic only.
  - SOAA-BR-060: Start the follow-on job INTRDRJ2 by having the scheduler trigger it as a dependent job after this one, instead of copying job text to a reader.
- [ ] SOAA-C05-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: SOAA-REQ-F-056, SOAA-REQ-F-057, SOAA-REQ-N-002, SOAA-REQ-F-058. Criteria: SOAA-C05-AC-01, SOAA-C05-AC-02, SOAA-C05-AC-03, SOAA-C05-AC-04. Golden cases: SOAA-C05-GD-01. After: SOAA-C05-T1, SOAA-C05-T2.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C05.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] SOAA-C05-T4 [compliance] Review the handling of security. Requirements: SOAA-REQ-F-056, SOAA-REQ-F-057, SOAA-REQ-N-002, SOAA-REQ-F-058. After: SOAA-C05-T1, SOAA-C05-T2.
  - Check storage, logs, screens and audit against the rules.
