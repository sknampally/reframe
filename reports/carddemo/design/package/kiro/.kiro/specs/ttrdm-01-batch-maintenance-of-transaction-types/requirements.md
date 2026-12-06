# Requirements: Batch maintenance of transaction types (TTRDM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job lets reference data administrators add, update and delete transaction types in bulk from a file of maintenance records. Each record is acted on or rejected on its own, and the run always goes on to the end of the file. It must never stop part-way because of one bad record, and it must never report a clean run when any record was rejected or failed.

**User story:** As a reference data administrator, I want to add, update and delete transaction types from a batch file of maintenance records, so that the transaction type reference table can be loaded and kept up to date without stopping on individual bad records.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C01-N-01**: The system shall let an administrator maintain transaction types in bulk from a file of maintenance records, where each record adds ('A'), updates ('U') or deletes ('D') the transaction type it names and says which it is doing ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD'), records marked '*' are comments that change nothing ('IGNORING COMMENTED LINE'), and any other action code is rejected with 'ERROR: TYPE NOT VALID'. (restates TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003)
- **TTRDM-C01-N-02**: The system shall add a new transaction type with the record's code and description and report 'RECORD INSERTED SUCCESSFULLY', and shall report an add that cannot be stored (such as a code that already exists) with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error code. (restates TTRDM-REQ-F-004, TTRDM-REQ-F-005)
- **TTRDM-C01-N-03**: The system shall replace an existing transaction type's description with the record's description and report 'RECORD UPDATED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist and 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code when the update fails. (restates TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008)
- **TTRDM-C01-N-04**: The system shall delete an existing transaction type (ignoring any description on the record) and report 'RECORD DELETED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist, and keeping a type that cannot be deleted (such as one still referred to by transaction type categories) while reporting 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code. (restates TTRDM-REQ-F-009, TTRDM-REQ-F-007, TTRDM-REQ-F-010)
- **TTRDM-C01-N-05**: The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed. (restates TTRDM-REQ-N-001, TTRDM-REQ-F-003, TTRDM-REQ-F-005, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-010)

## Requirements

### Requirement 1: TTRDM-REQ-F-001 (business rule)

**Business need (TTRDM-C01-N-01):** The system shall let an administrator maintain transaction types in bulk from a file of maintenance records, where each record adds ('A'), updates ('U') or deletes ('D') the transaction type it names and says which it is doing ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD'), records marked '*' are comments that change nothing ('IGNORING COMMENTED LINE'), and any other action code is rejected with 'ERROR: TYPE NOT VALID'.

**As built today:** When a maintenance record's action code is 'A', 'U' or 'D', the system shall show 'ADDING RECORD', 'UPDATING RECORD' or 'DELETING RECORD' and add, update or delete the transaction type given in the record.

#### Acceptance criteria

1. When a maintenance record's action code is 'A', 'U' or 'D', the system shall show 'ADDING RECORD', 'UPDATING RECORD' or 'DELETING RECORD' and add, update or delete the transaction type given in the record. (rules TTRDM-BR-001)
2. GIVEN action code: 'A'; transaction type: '07'; description: Refund adjustment WHEN the transaction type maintenance batch processes these inputs THEN 'ADDING RECORD' is shown and type 07 is added (TTRDM-C01-AC-01; TTRDM-BR-001)
3. GIVEN action code: 'D'; transaction type: '07' WHEN the transaction type maintenance batch processes these inputs THEN 'DELETING RECORD' is shown and type 07 is deleted (TTRDM-C01-AC-02; TTRDM-BR-001)

### Requirement 2: TTRDM-REQ-F-002 (business rule)

**Business need (TTRDM-C01-N-01):** The system shall let an administrator maintain transaction types in bulk from a file of maintenance records, where each record adds ('A'), updates ('U') or deletes ('D') the transaction type it names and says which it is doing ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD'), records marked '*' are comments that change nothing ('IGNORING COMMENTED LINE'), and any other action code is rejected with 'ERROR: TYPE NOT VALID'.

**As built today:** When a maintenance record's action code is '*', the system shall treat it as a comment, show 'IGNORING COMMENTED LINE' and make no database change.

#### Acceptance criteria

1. When a maintenance record's action code is '*', the system shall treat it as a comment, show 'IGNORING COMMENTED LINE' and make no database change. (rules TTRDM-BR-002)
2. GIVEN action code: '*'; rest of record: any text WHEN the transaction type maintenance batch processes these inputs THEN 'IGNORING COMMENTED LINE' is shown; the table is unchanged (TTRDM-C01-AC-03; TTRDM-BR-002)

### Requirement 3: TTRDM-REQ-F-003 (business rule)

**Business need (TTRDM-C01-N-01, TTRDM-C01-N-05):** The system shall let an administrator maintain transaction types in bulk from a file of maintenance records, where each record adds ('A'), updates ('U') or deletes ('D') the transaction type it names and says which it is doing ('ADDING RECORD', 'UPDATING RECORD', 'DELETING RECORD'), records marked '*' are comments that change nothing ('IGNORING COMMENTED LINE'), and any other action code is rejected with 'ERROR: TYPE NOT VALID'. The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed.

**As built today:** If a maintenance record's action code is anything other than 'A', 'U', 'D' or '*', then the system shall make no database change, show 'ERROR: TYPE NOT VALID', set the job return code to 4 and go on to the next record without stopping the job.

#### Acceptance criteria

1. If a maintenance record's action code is anything other than 'A', 'U', 'D' or '*', then the system shall make no database change, show 'ERROR: TYPE NOT VALID', set the job return code to 4 and go on to the next record without stopping the job. (rules TTRDM-BR-003)
2. GIVEN action code: 'X'; transaction type: '01' WHEN the transaction type maintenance batch processes these inputs THEN 'ERROR: TYPE NOT VALID' is shown, return code 4, next record is processed (TTRDM-C01-AC-04; TTRDM-BR-003)

### Requirement 4: TTRDM-REQ-F-004 (business rule)

**Business need (TTRDM-C01-N-02):** The system shall add a new transaction type with the record's code and description and report 'RECORD INSERTED SUCCESSFULLY', and shall report an add that cannot be stored (such as a code that already exists) with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error code.

**As built today:** When an add record ('A') is processed, the system shall insert the record's type code and description into the transaction type table and show 'RECORD INSERTED SUCCESSFULLY'.

#### Acceptance criteria

1. When an add record ('A') is processed, the system shall insert the record's type code and description into the transaction type table and show 'RECORD INSERTED SUCCESSFULLY'. (rules TTRDM-BR-004)
2. GIVEN Transaction type code 08 does not exist and the maintenance file holds an add record with action 'A', type code 08 and description 'Interest Charge' WHEN the maintenance job processes the record THEN transaction type 08 exists with description 'Interest Charge' and 'RECORD INSERTED SUCCESSFULLY' is shown (TTRDM-C01-AC-10; TTRDM-BR-004)

### Requirement 5: TTRDM-REQ-F-005 (error handling)

**Business need (TTRDM-C01-N-02, TTRDM-C01-N-05):** The system shall add a new transaction type with the record's code and description and report 'RECORD INSERTED SUCCESSFULLY', and shall report an add that cannot be stored (such as a code that already exists) with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error code. The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed.

**As built today:** If the insert of a new transaction type fails with a database error, such as the type code already existing, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If the insert of a new transaction type fails with a database error, such as the type code already existing, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue with the next record. (rules TTRDM-BR-005)
2. GIVEN Transaction type code 01 already exists and the maintenance file holds an add record 'A' for type code 01 followed by a valid update record WHEN the maintenance job processes the file THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' is shown with the error code, type 01 is unchanged, the following update record is still processed, and the job ends with return code 4 (TTRDM-C01-AC-11; TTRDM-BR-005)

### Requirement 6: TTRDM-REQ-F-006 (business rule)

**Business need (TTRDM-C01-N-03):** The system shall replace an existing transaction type's description with the record's description and report 'RECORD UPDATED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist and 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code when the update fails.

**As built today:** When an update record ('U') is processed and its type code exists, the system shall replace that type's description with the record's description and show 'RECORD UPDATED SUCCESSFULLY'.

#### Acceptance criteria

1. When an update record ('U') is processed and its type code exists, the system shall replace that type's description with the record's description and show 'RECORD UPDATED SUCCESSFULLY'. (rules TTRDM-BR-006)
2. GIVEN Transaction type 02 exists with description 'Payment' and the maintenance file holds an update record 'U' for type code 02 with description 'Card Payment' WHEN the maintenance job processes the record THEN type 02's description is 'Card Payment' and 'RECORD UPDATED SUCCESSFULLY' is shown (TTRDM-C01-AC-12; TTRDM-BR-006)

### Requirement 7: TTRDM-REQ-F-007 (business rule)

**Business need (TTRDM-C01-N-03, TTRDM-C01-N-04, TTRDM-C01-N-05):** The system shall replace an existing transaction type's description with the record's description and report 'RECORD UPDATED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist and 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code when the update fails. The system shall delete an existing transaction type (ignoring any description on the record) and report 'RECORD DELETED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist, and keeping a type that cannot be deleted (such as one still referred to by transaction type categories) while reporting 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code. The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed.

**As built today:** If an update record's or a delete record's type code does not exist, then the system shall show 'No records found.', set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If an update record's or a delete record's type code does not exist, then the system shall show 'No records found.', set the job return code to 4 and continue with the next record. (rules TTRDM-BR-007, TTRDM-BR-008)
2. GIVEN action code: 'U'; transaction type: '99'; type 99 on table: no WHEN the transaction type maintenance batch processes these inputs THEN 'No records found.' is shown, return code 4, next record is processed (TTRDM-C01-AC-05; TTRDM-BR-007)
3. GIVEN action code: 'D'; transaction type: '99'; type 99 on table: no WHEN the transaction type maintenance batch processes these inputs THEN 'No records found.' is shown, return code 4, next record is processed (TTRDM-C01-AC-06; TTRDM-BR-008)

### Requirement 8: TTRDM-REQ-F-008 (error handling)

**Business need (TTRDM-C01-N-03, TTRDM-C01-N-05):** The system shall replace an existing transaction type's description with the record's description and report 'RECORD UPDATED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist and 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code when the update fails. The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed.

**As built today:** If an update fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue with the next record.

#### Acceptance criteria

1. If an update fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue with the next record. (rules TTRDM-BR-009)
2. GIVEN Transaction type 02 exists, the update of it fails with a database error, and another record follows in the file WHEN the maintenance job processes the update record 'U' for type 02 THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' is shown with the error code, the next record is processed, and the job ends with return code 4 (TTRDM-C01-AC-13; TTRDM-BR-009)

### Requirement 9: TTRDM-REQ-F-009 (business rule)

**Business need (TTRDM-C01-N-04):** The system shall delete an existing transaction type (ignoring any description on the record) and report 'RECORD DELETED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist, and keeping a type that cannot be deleted (such as one still referred to by transaction type categories) while reporting 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code.

**As built today:** When a delete record ('D') is processed and its type code exists, the system shall delete that transaction type, ignoring the record's description, and show 'RECORD DELETED SUCCESSFULLY'.

#### Acceptance criteria

1. When a delete record ('D') is processed and its type code exists, the system shall delete that transaction type, ignoring the record's description, and show 'RECORD DELETED SUCCESSFULLY'. (rules TTRDM-BR-010)
2. GIVEN action code: 'D'; transaction type: '07'; type 07 on table: yes, no categories WHEN the transaction type maintenance batch processes these inputs THEN Type 07 is removed and 'RECORD DELETED SUCCESSFULLY' is shown (TTRDM-C01-AC-07; TTRDM-BR-010)

### Requirement 10: TTRDM-REQ-F-010 (error handling)

**Business need (TTRDM-C01-N-04, TTRDM-C01-N-05):** The system shall delete an existing transaction type (ignoring any description on the record) and report 'RECORD DELETED SUCCESSFULLY', reporting 'No records found.' when the type code does not exist, and keeping a type that cannot be deleted (such as one still referred to by transaction type categories) while reporting 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code. The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed.

**As built today:** If a delete fails with a database error, such as the type still having transaction type categories that refer to it, then the system shall keep the type, show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue.

#### Acceptance criteria

1. If a delete fails with a database error, such as the type still having transaction type categories that refer to it, then the system shall keep the type, show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with the error code, set the job return code to 4 and continue. (rules TTRDM-BR-011)
2. GIVEN Transaction type 01 exists and transaction type categories still refer to it, and the maintenance file holds a delete record 'D' for type code 01 followed by another record WHEN the maintenance job processes the file THEN type 01 still exists, 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' is shown with the error code, the next record is processed, and the job ends with return code 4 (TTRDM-C01-AC-14; TTRDM-BR-011)

### Requirement 11: TTRDM-REQ-N-001 (error handling)

**Business need (TTRDM-C01-N-05):** The system shall never let one rejected or failed record stop the run: every remaining record is still processed to the end of the file, and the run ends with return code 4 whenever any record was rejected or failed, even if later records succeed.

**As built today:** When any record in a run is rejected or fails, the system shall show the error, still process every remaining record to the end of the file, and end the job with return code 4 even if later records succeed.

#### Acceptance criteria

1. When any record in a run is rejected or fails, the system shall show the error, still process every remaining record to the end of the file, and end the job with return code 4 even if later records succeed. (rules TTRDM-BR-012)
2. GIVEN record 1: 'A','08' (succeeds); record 2: 'U','99' (type not on table); record 3: 'D','08' (succeeds) WHEN the transaction type maintenance batch processes these inputs THEN Type 08 is added then deleted, 'No records found.' is shown for 99, job ends with return code 4 (TTRDM-C01-AC-08; TTRDM-BR-012)
3. GIVEN all records: succeed WHEN the transaction type maintenance batch processes these inputs THEN Job ends with return code 0 (TTRDM-C01-AC-09; TTRDM-BR-012)
