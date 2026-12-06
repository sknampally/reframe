# Feature specification: List the customer master

**Feature:** UP-C04 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C04)

As an operations user, I want a listing of every customer record in customer-id order, so that I can see the full content of the customer master file.

Produces an operations listing of every customer on the customer master, in customer-id order. It is for operations staff checking the content of customer records. It must list every customer unchanged and fail clearly, not silently, if the customer master cannot be read.

**Acceptance scenarios:**

1. **Given** job submitted: READCUST; customer master: AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS with 50 customers, **when** the Customer Master Reading Run (job READCUST) processes these inputs, **then** CBCUS01C runs, reads the customer master without locking out other readers, and the job listing shows 'START OF EXECUTION OF PROGRAM CBCUS01C', the customer records and 'END OF EXECUTION OF PROGRAM CBCUS01C' (UP-C04-AC-01)
2. **Given** customers in file: 000000001, 000000002, **when** the Customer File Listing processes these inputs, **then** 4 lines: customer 000000001 twice, then customer 000000002 twice (UP-C04-AC-02)
3. **Given** customers in file: 2, **when** the Customer Master Listing processes these inputs, **then** 4 customer record lines are printed, each customer twice in a row (UP-C04-AC-03)
4. **Given** customers in file: 0, **when** the Customer Master Listing processes these inputs, **then** no customer record lines are printed (UP-C04-AC-04)
5. **Given** the customer master cannot be opened and the open returns status '35', **when** the customer listing runs, **then** 'ERROR OPENING CUSTFILE', the file status and 'ABENDING PROGRAM' are printed, the run ends abnormally with code 999 and no customer is listed (UP-C04-AC-05)
6. **Given** reading a customer record returns a status other than '00' or '10', **when** the customer listing runs, **then** 'ERROR READING CUSTOMER FILE', the file status and 'ABENDING PROGRAM' are printed and the run ends abnormally with code 999 (UP-C04-AC-06)
7. **Given** all customers are read and closing the customer master returns a status other than '00', **when** the customer listing finishes reading, **then** 'ERROR CLOSING CUSTOMER FILE', the file status and 'ABENDING PROGRAM' are printed and the run ends abnormally with code 999 (UP-C04-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C04-N-01**: The system shall let operations produce a listing of every customer, in ascending customer-id order, without filtering or changing any record, each printed twice one line straight after the other as the current listing does. (restates UP-REQ-F-016, UP-REQ-F-017)
- **UP-C04-N-02**: The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the failing status and then 'ABENDING PROGRAM' when the customer master cannot be opened, read or closed. (restates UP-REQ-F-018)

## Requirements

### Functional requirements

- **UP-REQ-F-016** (design note): The system shall let operations produce a listing of every customer, in ascending customer-id order, without filtering or changing any record, each printed twice one line straight after the other as the current listing does. *As built today:* The system shall run the customer listing program (CBCUS01C) against the customer master file (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and listed records to the job's output listing. Rules: UP-BR-017.
- **UP-REQ-F-017** (formatting): The system shall let operations produce a listing of every customer, in ascending customer-id order, without filtering or changing any record, each printed twice one line straight after the other as the current listing does. *As built today:* When the customer listing job runs, the system shall read every customer record in ascending customer-id order, without filtering or changing any record, and print each successfully read record twice, one line straight after the other, stopping at end of file. Rules: UP-BR-018, UP-BR-019.
- **UP-REQ-F-018** (error handling): The system shall stop the listing with a failure (code 999) and report 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the failing status and then 'ABENDING PROGRAM' when the customer master cannot be opened, read or closed. *As built today:* If the customer file cannot be opened, read (any status other than '00' or end of file '10') or closed, then the system shall print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. Rules: UP-BR-020.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-017 | Run the customer master reader | design note | THE Customer Master Reading Run (job READCUST) SHALL run the customer listing program (CBCUS01C) against the customer master file (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), shared with other jobs for reading only, and send the program's messages and listed records to the job's output listing. | medium | app/jcl/READCUST.jcl:21-27, app/cbl/CBCUS01C.cbl:29-31, app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:118-120 |
| UP-BR-018 | List every customer record until end | formatting | WHEN the customer listing job runs, THE Customer File Listing SHALL read every customer record in ascending customer-id order and print each successfully read record twice, one line straight after the other, stopping at end of file. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |
| UP-BR-019 | Customer master listing prints each record twice | formatting | WHEN the customer listing job runs, THE Customer Master Listing SHALL print every customer record twice, one line straight after the other, in ascending customer-id order, without filtering or changing any record. | medium | app/cbl/CBCUS01C.cbl:29-40, app/cbl/CBCUS01C.cbl:74-81, app/cbl/CBCUS01C.cbl:92-96 |
| UP-BR-020 | List every customer record until end | error handling | WHEN the customer file cannot be opened, read (any status other than '00' or end of file '10') or closed, THE Customer File Listing SHALL print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status, then 'ABENDING PROGRAM', and end abnormally with code 999. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |

### Key entities

- CVCUS01Y (file record)

### Needs clarification

- SME-022: The customer listing shows each customer record twice. Should the new listing show each record once? (Batch operations team) On UP-BR-020.
- DEF-152: Is this intended? The job card's notify parameter names the symbol &SYUID instead of &SYSUID, the one the other jobs use. That symbol is undefined, so the job may fail JCL checking or never notify the person who submitted it. (Subject-matter expert) On UP-BR-017.
- DEF-155: Is this intended? Every customer record is printed twice: once inside the read routine and once in the main loop. This looks like a debugging print that was left in. (Subject-matter expert) On UP-BR-020.
- DEF-179: Is this intended? Every customer record is printed twice: once inside the read routine and once in the main loop. This looks like a debugging print that was left in. (Subject-matter expert) On UP-BR-019.

### Decision table gaps

None.
