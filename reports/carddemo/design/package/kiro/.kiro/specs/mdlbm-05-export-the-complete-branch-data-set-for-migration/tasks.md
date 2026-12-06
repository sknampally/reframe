# Implementation plan: Export the complete branch data set for migration (MDLBM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 92 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. MDLBM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-009, MDLBM-REQ-F-010, MDLBM-REQ-F-011, MDLBM-REQ-F-012, MDLBM-REQ-F-013, MDLBM-REQ-F-014, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
- [ ] 2. MDLBM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-009, MDLBM-REQ-F-011, MDLBM-REQ-F-013, MDLBM-REQ-F-014_
  - _Rules: MDLBM-BR-009, MDLBM-BR-011, MDLBM-BR-013, MDLBM-BR-014_
  - _After: MDLBM-C05-T1_
- [ ] 3. MDLBM-C05-T3 [api] Build the scheduled job
  - MDLBM-BR-008: A scheduled export job first clears or recreates its output, then reads the customer, account, cross-reference, transaction and card data without locking other users out. It writes one export file or object and logs its messages to the job log.
  - MDLBM-BR-010: Take the current date and time once when the job starts, format it as 'YYYY-MM-DD HH:MM:SS.00', and pass that one value to every record writer.
  - MDLBM-BR-012: Read each entity with an ORDER BY on its key: customer ID, account ID, card number (cross-reference), transaction ID, card number (card). Streaming or paged reads keep memory bounded.
  - MDLBM-BR-015: Map each customer row to a type 'C' export record holding the listed customer fields, behind the common header (type, timestamp, sequence, branch, region).
  - MDLBM-BR-016: Map each account row to a type 'A' export record holding the listed account fields, behind the common header.
  - MDLBM-BR-017: Map each cross-reference row to a type 'X' export record holding card number, customer ID and account ID, behind the common header.
  - MDLBM-BR-018: Map each transaction row to a type 'T' export record holding the listed transaction fields and both timestamps, behind the common header.
  - MDLBM-BR-019: Map each card row to a type 'D' export record holding card number, account ID, CVV, embossed name, expiry date and active status, behind the common header.
  - MDLBM-BR-020: Copy the account and card active status fields straight through, with no translation or defaulting.
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-010, MDLBM-REQ-F-012, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
  - _Rules: MDLBM-BR-008, MDLBM-BR-010, MDLBM-BR-012, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019, MDLBM-BR-020_
  - _After: MDLBM-C05-T1, MDLBM-C05-T2_
- [ ] 4. MDLBM-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C05.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-009, MDLBM-REQ-F-010, MDLBM-REQ-F-011, MDLBM-REQ-F-012, MDLBM-REQ-F-013, MDLBM-REQ-F-014, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
  - _Criteria: MDLBM-C05-AC-01, MDLBM-C05-AC-02, MDLBM-C05-AC-03, MDLBM-C05-AC-04, MDLBM-C05-AC-05, MDLBM-C05-AC-06, MDLBM-C05-AC-07, MDLBM-C05-AC-08, MDLBM-C05-AC-09, MDLBM-C05-AC-10, MDLBM-C05-AC-11, MDLBM-C05-AC-12, MDLBM-C05-AC-13, MDLBM-C05-AC-14, MDLBM-C05-AC-15, MDLBM-C05-AC-16_
  - _Golden cases: MDLBM-C05-GD-01, MDLBM-C05-GD-02, MDLBM-C05-GD-03, MDLBM-C05-GD-04, MDLBM-C05-GD-05_
  - _After: MDLBM-C05-T1, MDLBM-C05-T2, MDLBM-C05-T3_
- [ ] 5. MDLBM-C05-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-009, MDLBM-REQ-F-010, MDLBM-REQ-F-011, MDLBM-REQ-F-012, MDLBM-REQ-F-013, MDLBM-REQ-F-014, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
  - _After: MDLBM-C05-T1, MDLBM-C05-T2, MDLBM-C05-T3_
