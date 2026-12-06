# Tasks: Reload the customer master from the customer flat file (MDLBM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 61 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] MDLBM-C03-T1 [api] Build the scheduled job. Requirements: MDLBM-REQ-F-005, MDLBM-REQ-F-006. Rules: MDLBM-BR-005, MDLBM-BR-006.
  - MDLBM-BR-005: A scheduled reload job empties or recreates the customer table, keyed on the 9-character customer ID, and bulk-inserts every record from the customer source file.
  - MDLBM-BR-006: Before the load, the job switches online customer access to maintenance (or takes an exclusive lock). It switches access back on after the load, and the online application must handle the unavailable state.
- [ ] MDLBM-C03-T2 [test-generation] Write a test for every acceptance criterion. Requirements: MDLBM-REQ-F-005, MDLBM-REQ-F-006. Criteria: MDLBM-C03-AC-01, MDLBM-C03-AC-02, MDLBM-C03-AC-03. After: MDLBM-C03-T1.
  - 3 acceptance criteria, each a test named by its ID.
- [ ] MDLBM-C03-T3 [compliance] Review the handling of personal data. Requirements: MDLBM-REQ-F-005, MDLBM-REQ-F-006. After: MDLBM-C03-T1.
  - Check storage, logs, screens and audit against the rules.
