# Tasks: Load card cross-reference into keyed store (MDLBM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds MDLBM-C04 Index the card cross-reference by account**, which only move or prepare data for this capability: their business needs are built here.

**Order of replacement:** 63 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] MDLBM-C12-T1 [api] Build the scheduled job. Requirements: MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045, MDLBM-REQ-N-004. Rules: MDLBM-BR-061, MDLBM-BR-062.
  - MDLBM-BR-061: A scheduled reload job drops or truncates the cross-reference table and its account index, carrying on if they are absent, and recreates the table keyed on the 16-character card number.
  - MDLBM-BR-062: Bulk-insert every record of the cross-reference source file into the new table, using shared (non-exclusive) reads of the source.
- [ ] MDLBM-C12-T2 [test-generation] Write a test for every acceptance criterion. Requirements: MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045, MDLBM-REQ-N-004. Criteria: MDLBM-C12-AC-01, MDLBM-C12-AC-02, MDLBM-C12-AC-03, MDLBM-C12-AC-04. After: MDLBM-C12-T1.
  - 4 acceptance criteria, each a test named by its ID.
- [ ] MDLBM-C12-T3 [compliance] Review the handling of card data. Requirements: MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045, MDLBM-REQ-N-004. After: MDLBM-C12-T1.
  - Check storage, logs, screens and audit against the rules.
