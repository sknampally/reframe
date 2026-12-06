# Tasks: Reload the card master and its account index (MDLBM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 60 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] MDLBM-C02-T1 [api] Build the scheduled job. Requirements: MDLBM-REQ-F-003, MDLBM-REQ-F-004. Rules: MDLBM-BR-003, MDLBM-BR-004.
  - MDLBM-BR-003: A scheduled job puts card access in the online application into maintenance (or takes a lock) and empties or recreates the card table, keyed on the 16-character card number. It then bulk-loads every record from the card source file and re-enables online card access.
  - MDLBM-BR-004: Give the card table a non-unique secondary index on account ID, built or refreshed after the load, so that cards can be listed by account.
- [ ] MDLBM-C02-T2 [test-generation] Write a test for every acceptance criterion. Requirements: MDLBM-REQ-F-003, MDLBM-REQ-F-004. Criteria: MDLBM-C02-AC-01, MDLBM-C02-AC-02. After: MDLBM-C02-T1.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] MDLBM-C02-T3 [compliance] Review the handling of card data. Requirements: MDLBM-REQ-F-003, MDLBM-REQ-F-004. After: MDLBM-C02-T1.
  - Check storage, logs, screens and audit against the rules.
