# Tasks: Post valid transactions to the transaction master (DTPIP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 113 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] DTPIP-C03-T1 [data] Model the data the capability reads and writes. Requirements: DTPIP-REQ-F-012, DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015, DTPIP-REQ-F-016.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
- [ ] DTPIP-C03-T2 [business-rules] Implement the business rules. Requirements: DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015. Rules: DTPIP-BR-017, DTPIP-BR-018, DTPIP-BR-019, DTPIP-BR-020. After: DTPIP-C03-T1.
  - Keep each business rule exactly as specified.
- [ ] DTPIP-C03-T3 [business-rules] Implement error handling and messages. Requirements: DTPIP-REQ-F-016. Rules: DTPIP-BR-021, DTPIP-BR-022. After: DTPIP-C03-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] DTPIP-C03-T4 [api] Build the scheduled job. Requirements: DTPIP-REQ-F-012. Rules: DTPIP-BR-016. After: DTPIP-C03-T1, DTPIP-C03-T2, DTPIP-C03-T3.
  - DTPIP-BR-016: A nightly scheduled posting job. It reads the day's transactions, looks up the card cross-reference by card number, and updates accounts, category balances and the transaction history while other work may still read them. Each transaction's balance updates and history record belong in one unit of work.
  - DTPIP-BR-019: A straight field-for-field mapping from the incoming daily transaction to the posted transaction; only the processing timestamp is added.
  - DTPIP-BR-020: Take the processing time from the server clock at the moment of posting. Store it as a timestamp, and render it as 'YYYY-MM-DD-HH.MM.SS.hh0000' (hundredths followed by '0000') wherever the legacy format must be kept.
- [ ] DTPIP-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: DTPIP-REQ-F-012, DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015, DTPIP-REQ-F-016. Criteria: DTPIP-C03-AC-01, DTPIP-C03-AC-02, DTPIP-C03-AC-03, DTPIP-C03-AC-04, DTPIP-C03-AC-05, DTPIP-C03-AC-06, DTPIP-C03-AC-07. Golden cases: DTPIP-C03-GD-01, DTPIP-C03-GD-02, DTPIP-C03-GD-03, DTPIP-C03-GD-04. After: DTPIP-C03-T1, DTPIP-C03-T2, DTPIP-C03-T3, DTPIP-C03-T4.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C03.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] DTPIP-C03-T6 [compliance] Review the handling of card data, money. Requirements: DTPIP-REQ-F-012, DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015, DTPIP-REQ-F-016. After: DTPIP-C03-T1, DTPIP-C03-T2, DTPIP-C03-T3, DTPIP-C03-T4.
  - Check storage, logs, screens and audit against the rules.
