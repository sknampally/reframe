# Feature specification: Record rejected transactions and signal the run outcome

**Feature:** DTPIP-C02 · Daily Transaction Processing and Interest Posting · Transaction Processing

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (DTPIP-C02)

As a batch operations analyst, I want rejected transactions written with their reason and the run's counts and return code reported, so that I can see and follow up what was not posted.

Every transaction the nightly posting rejects is kept, together with the reason it was rejected, so batch operations can see and follow up what was not posted. The run reports how many transactions it processed and rejected, and signals a warning when any were rejected. It must never lose a rejected transaction: if a reject cannot be recorded the run stops, and a failed run leaves no partial rejects list.

**Acceptance scenarios:**

1. **Given** rejects file write: fails, for example file full, **when** the posting run processes these inputs, **then** 'ERROR WRITING TO REJECTS FILE' is displayed and the job abends. (DTPIP-C02-AC-01)
2. **Given** step outcome: ends normally, **when** the Daily Transaction Posting job processes these inputs, **then** a new generation AWS.M2.CARDDEMO.DALYREJS(+1) is catalogued (DTPIP-C02-AC-02)
3. **Given** step outcome: abends, **when** the Daily Transaction Posting job processes these inputs, **then** the new rejects generation is deleted (DTPIP-C02-AC-03)
4. **Given** transactions read: 10; transactions rejected: 2, **when** the posting run processes these inputs, **then** The run shows 'TRANSACTIONS PROCESSED :' 10 and 'TRANSACTIONS REJECTED :' 2. (DTPIP-C02-AC-04)
5. **Given** Daily transactions read: 120; Transactions rejected (WS-REJECT-COUNT): 0, **when** the Posting Run Outcome Signalling processes these inputs, **then** The return code is left unchanged (0) and the run ends normally. (DTPIP-C02-AC-05)
6. **Given** transactions rejected: 2, **when** the posting run processes these inputs, **then** The job step ends with return code 4. (DTPIP-C02-AC-06)
7. **Given** transactions rejected: 0, **when** the posting run processes these inputs, **then** The job step ends normally, without return code 4. (DTPIP-C02-AC-07)
8. **Given** a daily transaction whose card number is not in the card cross-reference, so it fails validation with reason 100 'INVALID CARD NUMBER FOUND', and a reject count of 0, **when** the posting run handles the transaction, **then** the reject count becomes 1 and a reject record is written holding the original transaction data unchanged followed by an 80-character trailer made of the reason code '0100' and the description 'INVALID CARD NUMBER FOUND' (DTPIP-C02-AC-08)
9. **Given** a daily transaction that fails validation with reason 102 'OVERLIMIT TRANSACTION' after 3 earlier rejects in the run, **when** the posting run handles the transaction, **then** the reject count becomes 4 and its reject record holds the original transaction data followed by the 80-character trailer with reason code '0102' and description 'OVERLIMIT TRANSACTION'; the transaction is not posted (DTPIP-C02-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C02-N-01**: The system shall keep every rejected transaction, unchanged, together with its 4-digit reason code and description, and count it as rejected. (restates DTPIP-REQ-F-007)
- **DTPIP-C02-N-02**: The system shall stop the run with 'ERROR WRITING TO REJECTS FILE' and the cause if a rejected transaction cannot be recorded, so that no reject is lost. (restates DTPIP-REQ-F-008)
- **DTPIP-C02-N-03**: The system shall keep each run's rejected transactions as a separate set for that run, kept when the run completes and discarded when it fails. (restates DTPIP-REQ-F-009)
- **DTPIP-C02-N-04**: The system shall report at the end of each run the number of transactions processed ('TRANSACTIONS PROCESSED :') and rejected ('TRANSACTIONS REJECTED :'). (restates DTPIP-REQ-F-010)
- **DTPIP-C02-N-05**: The system shall end a run in which any transaction was rejected with a warning outcome (return code 4), so operations know to follow up. (restates DTPIP-REQ-F-011)

## Requirements

### Functional requirements

- **DTPIP-REQ-F-007** (business rule): The system shall keep every rejected transaction, unchanged, together with its 4-digit reason code and description, and count it as rejected. *As built today:* When a daily transaction fails validation, the system shall add one to the reject count and write a reject record holding the original transaction data followed by an 80-character trailer made of the 4-digit failure reason code and its description. Rules: DTPIP-BR-010.
- **DTPIP-REQ-F-008** (error handling): The system shall stop the run with 'ERROR WRITING TO REJECTS FILE' and the cause if a rejected transaction cannot be recorded, so that no reject is lost. *As built today:* If writing a reject record to the daily rejects file fails, then the system shall display 'ERROR WRITING TO REJECTS FILE' with the file status and abend. Rules: DTPIP-BR-011.
- **DTPIP-REQ-F-009** (side effect): The system shall keep each run's rejected transactions as a separate set for that run, kept when the run completes and discarded when it fails. *As built today:* The system shall write a new generation of the daily rejects file of fixed 430-byte records, kept and catalogued when the posting step ends normally and deleted if the step fails. Rules: DTPIP-BR-012.
- **DTPIP-REQ-F-010** (formatting): The system shall report at the end of each run the number of transactions processed ('TRANSACTIONS PROCESSED :') and rejected ('TRANSACTIONS REJECTED :'). *As built today:* When the daily file has been processed, the system shall display 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts. Rules: DTPIP-BR-013.
- **DTPIP-REQ-F-011** (error handling): The system shall end a run in which any transaction was rejected with a warning outcome (return code 4), so operations know to follow up. *As built today:* When the run ends with a reject count greater than 0, the system shall set the job return code to 4 to signal that some transactions were rejected. Rules: DTPIP-BR-014, DTPIP-BR-015.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-010 | Count and record rejected transactions | business rule | WHEN a daily transaction fails validation, THE posting run SHALL add one to the reject count and write a reject record holding the original transaction data followed by an 80-character trailer made of the 4-digit failure reason code and its description. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-011 | Count and record rejected transactions | error handling | WHEN writing a reject record to the daily rejects file fails, THE posting run SHALL display 'ERROR WRITING TO REJECTS FILE' with the file status and abend. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-012 | Post daily transactions and capture rejects | side effect | THE Daily Transaction Posting job SHALL write a new generation of the daily rejects file (DALYREJS) of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails. | medium | app/jcl/POSTTRAN.jcl:19-42 |
| DTPIP-BR-013 | Valid transactions are posted, invalid ones written to the daily rejects file | formatting | WHEN the daily file has been processed, THE posting run SHALL display 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |
| DTPIP-BR-014 | Signal warning when rejects occurred | error handling | WHEN the run ends with a reject count (`WS-REJECT-COUNT`) greater than 0, THE Posting Run Outcome Signalling SHALL set the job return code to 4 to signal that some transactions were rejected | medium | app/cbl/CBTRN02C.cbl:229-231, app/cbl/CBTRN02C.cbl:227-231 |
| DTPIP-BR-015 | Valid transactions are posted, invalid ones written to the daily rejects file | design note | WHEN at least one transaction was rejected, THE posting run SHALL end with return code 4. | high | app/cbl/CBTRN02C.cbl:176-182, app/cbl/CBTRN02C.cbl:202-233, app/cbl/CBTRN02C.cbl:424-465, app/cbl/CBTRN02C.cbl:562-579 |

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA01Y (file record)
- CVTRA05Y (file record)
- CVTRA06Y (file record)

### Needs clarification

- SME-047: During posting, failure reason 109 is set after the category balance has already been updated. Should the new system undo that balance update, reject the transaction, or both? (Business analyst, card operations) On DTPIP-BR-014, DTPIP-BR-012, DTPIP-BR-010, DTPIP-BR-011.
- SME-048: Posting updates category balances, accounts and transactions one after another, and a failure stops the run without undoing earlier updates. What must count as one unit of work, and how should a partly posted run be restarted? (Batch operations / architecture) On DTPIP-BR-014, DTPIP-BR-012, DTPIP-BR-010, DTPIP-BR-011.
- SME-049: The card-expiry check compares the account's expiration date with the first 10 characters of the transaction's timestamp. Is this meant as a calendar-date comparison, and what date format do both values use? (Data architecture) On DTPIP-BR-014, DTPIP-BR-012, DTPIP-BR-010, DTPIP-BR-011.
- DEF-074: Is this intended? If rewriting the account record fails, the run sets failure reason 109 'ACCOUNT RECORD NOT FOUND' after posting has started, but nothing checks it. The category balance stays updated, the transaction is still written to the master, and it is neither counted as a reject nor written to the rejects file. (Subject-matter expert) On DTPIP-BR-010, DTPIP-BR-011, DTPIP-BR-015.

### Decision table gaps

None.
