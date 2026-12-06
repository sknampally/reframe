# Tasks: Combine and reload the transaction master (DTPIP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 66 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C08-T1 [business-rules] Implement error handling and messages. Requirements: DTPIP-REQ-F-045, DTPIP-REQ-F-047. Rules: DTPIP-BR-050, DTPIP-BR-052.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTPIP-C08-T2 [api] Build the scheduled job. Requirements: DTPIP-REQ-F-044, DTPIP-REQ-F-046, DTPIP-REQ-F-048, DTPIP-REQ-F-049. Rules: DTPIP-BR-049, DTPIP-BR-051, DTPIP-BR-053, DTPIP-BR-054. After: DTPIP-C08-T1.
  - DTPIP-BR-049: A scheduled step that takes the latest backup of posted transactions and the latest system-generated (interest) transactions and merges them in transaction ID order. In a database this is an insert of the system transactions into the transaction table keyed by transaction ID.
  - DTPIP-BR-051: Load every combined transaction into the transaction store keyed by transaction ID, as one transactional bulk load.
  - DTPIP-BR-053: A one-off initial load (data migration) of the transaction store from the initial daily transaction data, keyed by transaction ID.
  - DTPIP-BR-054: A non-unique secondary index on the transaction's processed timestamp, kept up to date by the database rather than rebuilt after each load.
- [ ] DTPIP-C08-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTPIP-REQ-F-044, DTPIP-REQ-F-045, DTPIP-REQ-F-046, DTPIP-REQ-F-047, DTPIP-REQ-F-048, DTPIP-REQ-F-049. Criteria: DTPIP-C08-AC-01, DTPIP-C08-AC-02, DTPIP-C08-AC-03, DTPIP-C08-AC-04, DTPIP-C08-AC-05, DTPIP-C08-AC-06. Golden cases: DTPIP-C08-GD-01, DTPIP-C08-GD-02. After: DTPIP-C08-T1, DTPIP-C08-T2.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C08.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTPIP-C08-T4 [compliance] Review the handling of card data. Requirements: DTPIP-REQ-F-044, DTPIP-REQ-F-045, DTPIP-REQ-F-046, DTPIP-REQ-F-047, DTPIP-REQ-F-048, DTPIP-REQ-F-049. After: DTPIP-C08-T1, DTPIP-C08-T2.
  - Check storage, logs, screens and audit against the rules.
