# Tasks: Reload disclosure group and category balance masters (DTPIP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTPIP-C06 Calculate monthly interest per category balance.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 151 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C09-T1 [api] Within DTPIP-C06 Calculate monthly interest per category balance: build the scheduled job. Requirements: DTPIP-REQ-F-050, DTPIP-REQ-F-051, DTPIP-REQ-F-052, DTPIP-REQ-F-053. Rules: DTPIP-BR-055, DTPIP-BR-056, DTPIP-BR-057, DTPIP-BR-058.
  - Build this inside DTPIP-C06 Calculate monthly interest per category balance, not as a step of its own: this capability only moves or prepares data for it.
  - DTPIP-BR-055: Clear the disclosure group rates (an already-empty store is not an error) and keep them keyed by group, transaction type and category.
  - DTPIP-BR-056: Bulk-load all disclosure group rates from the source extract in one transaction, with no other writer during the load.
  - DTPIP-BR-057: Clear the category balances (an already-empty store is not an error) and keep them keyed by account, transaction type and category.
  - DTPIP-BR-058: Bulk-load all category balances from the source extract in one transaction, with no other writer during the load.
- [ ] DTPIP-C09-T2 [test-generation] Within DTPIP-C06 Calculate monthly interest per category balance: write a test for every acceptance criterion. Requirements: DTPIP-REQ-F-050, DTPIP-REQ-F-051, DTPIP-REQ-F-052, DTPIP-REQ-F-053. Criteria: DTPIP-C09-AC-01, DTPIP-C09-AC-02, DTPIP-C09-AC-03, DTPIP-C09-AC-04, DTPIP-C09-AC-05, DTPIP-C09-AC-06. After: DTPIP-C09-T1.
  - Build this inside DTPIP-C06 Calculate monthly interest per category balance, not as a step of its own: this capability only moves or prepares data for it.
  - 6 acceptance criteria, each a test named by its ID.
- [ ] DTPIP-C09-T3 [compliance] Within DTPIP-C06 Calculate monthly interest per category balance: review the handling of money. Requirements: DTPIP-REQ-F-050, DTPIP-REQ-F-051, DTPIP-REQ-F-052, DTPIP-REQ-F-053. After: DTPIP-C09-T1.
  - Build this inside DTPIP-C06 Calculate monthly interest per category balance, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
