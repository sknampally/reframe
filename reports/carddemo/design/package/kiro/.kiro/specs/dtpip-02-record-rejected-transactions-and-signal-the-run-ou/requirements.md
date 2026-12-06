# Requirements: Record rejected transactions and signal the run outcome (DTPIP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Processing and Interest Posting · runs as scheduled job · risk high

## Introduction

Every transaction the nightly posting rejects is kept, together with the reason it was rejected, so batch operations can see and follow up what was not posted. The run reports how many transactions it processed and rejected, and signals a warning when any were rejected. It must never lose a rejected transaction: if a reject cannot be recorded the run stops, and a failed run leaves no partial rejects list.

**User story:** As a batch operations analyst, I want rejected transactions written with their reason and the run's counts and return code reported, so that I can see and follow up what was not posted.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTPIP-C02-N-01**: The system shall keep every rejected transaction, unchanged, together with its 4-digit reason code and description, and count it as rejected. (restates DTPIP-REQ-F-007)
- **DTPIP-C02-N-02**: The system shall stop the run with 'ERROR WRITING TO REJECTS FILE' and the cause if a rejected transaction cannot be recorded, so that no reject is lost. (restates DTPIP-REQ-F-008)
- **DTPIP-C02-N-03**: The system shall keep each run's rejected transactions as a separate set for that run, kept when the run completes and discarded when it fails. (restates DTPIP-REQ-F-009)
- **DTPIP-C02-N-04**: The system shall report at the end of each run the number of transactions processed ('TRANSACTIONS PROCESSED :') and rejected ('TRANSACTIONS REJECTED :'). (restates DTPIP-REQ-F-010)
- **DTPIP-C02-N-05**: The system shall end a run in which any transaction was rejected with a warning outcome (return code 4), so operations know to follow up. (restates DTPIP-REQ-F-011)

## Requirements

### Requirement 1: DTPIP-REQ-F-007 (business rule)

**Business need (DTPIP-C02-N-01):** The system shall keep every rejected transaction, unchanged, together with its 4-digit reason code and description, and count it as rejected.

**As built today:** When a daily transaction fails validation, the system shall add one to the reject count and write a reject record holding the original transaction data followed by an 80-character trailer made of the 4-digit failure reason code and its description.

#### Acceptance criteria

1. When a daily transaction fails validation, the system shall add one to the reject count and write a reject record holding the original transaction data followed by an 80-character trailer made of the 4-digit failure reason code and its description. (rules DTPIP-BR-010)
2. GIVEN a daily transaction whose card number is not in the card cross-reference, so it fails validation with reason 100 'INVALID CARD NUMBER FOUND', and a reject count of 0 WHEN the posting run handles the transaction THEN the reject count becomes 1 and a reject record is written holding the original transaction data unchanged followed by an 80-character trailer made of the reason code '0100' and the description 'INVALID CARD NUMBER FOUND' (DTPIP-C02-AC-08; DTPIP-BR-010)
3. GIVEN a daily transaction that fails validation with reason 102 'OVERLIMIT TRANSACTION' after 3 earlier rejects in the run WHEN the posting run handles the transaction THEN the reject count becomes 4 and its reject record holds the original transaction data followed by the 80-character trailer with reason code '0102' and description 'OVERLIMIT TRANSACTION'; the transaction is not posted (DTPIP-C02-AC-09; DTPIP-BR-010)

### Requirement 2: DTPIP-REQ-F-008 (error handling)

**Business need (DTPIP-C02-N-02):** The system shall stop the run with 'ERROR WRITING TO REJECTS FILE' and the cause if a rejected transaction cannot be recorded, so that no reject is lost.

**As built today:** If writing a reject record to the daily rejects file fails, then the system shall display 'ERROR WRITING TO REJECTS FILE' with the file status and abend.

#### Acceptance criteria

1. If writing a reject record to the daily rejects file fails, then the system shall display 'ERROR WRITING TO REJECTS FILE' with the file status and abend. (rules DTPIP-BR-011)
2. GIVEN rejects file write: fails, for example file full WHEN the posting run processes these inputs THEN 'ERROR WRITING TO REJECTS FILE' is displayed and the job abends. (DTPIP-C02-AC-01; DTPIP-BR-011)

### Requirement 3: DTPIP-REQ-F-009 (side effect)

**Business need (DTPIP-C02-N-03):** The system shall keep each run's rejected transactions as a separate set for that run, kept when the run completes and discarded when it fails.

**As built today:** The system shall write a new generation of the daily rejects file of fixed 430-byte records, kept and catalogued when the posting step ends normally and deleted if the step fails.

#### Acceptance criteria

1. The system shall write a new generation of the daily rejects file of fixed 430-byte records, kept and catalogued when the posting step ends normally and deleted if the step fails. (rules DTPIP-BR-012)
2. GIVEN step outcome: ends normally WHEN the Daily Transaction Posting job processes these inputs THEN a new generation AWS.M2.CARDDEMO.DALYREJS(+1) is catalogued (DTPIP-C02-AC-02; DTPIP-BR-012)
3. GIVEN step outcome: abends WHEN the Daily Transaction Posting job processes these inputs THEN the new rejects generation is deleted (DTPIP-C02-AC-03; DTPIP-BR-012)

### Requirement 4: DTPIP-REQ-F-010 (formatting)

**Business need (DTPIP-C02-N-04):** The system shall report at the end of each run the number of transactions processed ('TRANSACTIONS PROCESSED :') and rejected ('TRANSACTIONS REJECTED :').

**As built today:** When the daily file has been processed, the system shall display 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts.

#### Acceptance criteria

1. When the daily file has been processed, the system shall display 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts. (rules DTPIP-BR-013)
2. GIVEN transactions read: 10; transactions rejected: 2 WHEN the posting run processes these inputs THEN The run shows 'TRANSACTIONS PROCESSED :' 10 and 'TRANSACTIONS REJECTED :' 2. (DTPIP-C02-AC-04; DTPIP-BR-013)

### Requirement 5: DTPIP-REQ-F-011 (error handling)

**Business need (DTPIP-C02-N-05):** The system shall end a run in which any transaction was rejected with a warning outcome (return code 4), so operations know to follow up.

**As built today:** When the run ends with a reject count greater than 0, the system shall set the job return code to 4 to signal that some transactions were rejected.

#### Acceptance criteria

1. When the run ends with a reject count greater than 0, the system shall set the job return code to 4 to signal that some transactions were rejected. (rules DTPIP-BR-014, DTPIP-BR-015)
2. GIVEN Daily transactions read: 120; Transactions rejected (WS-REJECT-COUNT): 0 WHEN the Posting Run Outcome Signalling processes these inputs THEN The return code is left unchanged (0) and the run ends normally. (DTPIP-C02-AC-05; DTPIP-BR-014)
3. GIVEN transactions rejected: 2 WHEN the posting run processes these inputs THEN The job step ends with return code 4. (DTPIP-C02-AC-06; DTPIP-BR-015)
4. GIVEN transactions rejected: 0 WHEN the posting run processes these inputs THEN The job step ends normally, without return code 4. (DTPIP-C02-AC-07; DTPIP-BR-015)
