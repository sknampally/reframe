# Look up a transaction type (TTRDM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

An administrator enters a transaction type code and sees its stored description, or is told that no such type exists and offered the chance to add it. It must show exactly what is stored for that code. A failed lookup must never pass for a found record.

**User story:** As a transaction type maintainer, I want to enter a transaction type code and see its stored description, so that I can decide whether to change, delete or add it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C09-N-01**: The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against. (restates TTRDM-REQ-F-108, TTRDM-REQ-F-111)
- **TTRDM-C09-N-02**: The system shall tell the administrator 'No record found for this key in database' when the code does not exist, prompting 'Press F05 to add. F12 to cancel' and offering add and cancel. (restates TTRDM-REQ-F-109)
- **TTRDM-C09-N-03**: The system shall report a failed lookup with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error details, and treat the type as not found. (restates TTRDM-REQ-F-110)

## Requirements

### Requirement 1: TTRDM-REQ-F-108 (business rule)

**Business need (TTRDM-C09-N-01):** The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against.

**As built today:** When a user enters a transaction type code that passes the code checks and no details are shown yet, the system shall look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered.

#### Acceptance criteria

1. When a user enters a transaction type code that passes the code checks and no details are shown yet, the system shall look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered. (rules TTRDM-BR-121)
2. GIVEN Type 01 exists with description 'Purchase' and no details are shown yet WHEN the administrator enters type code 01 and submits THEN code 01 and description 'Purchase' are shown, only the description can be edited, and only Delete and Cancel are offered (TTRDM-C09-AC-04; TTRDM-BR-121)

### Requirement 2: TTRDM-REQ-F-109 (business rule)

**Business need (TTRDM-C09-N-02):** The system shall tell the administrator 'No record found for this key in database' when the code does not exist, prompting 'Press F05 to add. F12 to cancel' and offering add and cancel.

**As built today:** When the lookup finds no row for the entered code, the system shall show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12.

#### Acceptance criteria

1. When the lookup finds no row for the entered code, the system shall show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12. (rules TTRDM-BR-122)
2. GIVEN Transaction type code entered: 07; Table row for '07': none WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'No record found for this key in database', state 'X', prompt 'Press F05 to add. F12 to cancel'. (TTRDM-C09-AC-01; TTRDM-BR-122) *Legacy interaction: F05, F12, F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-110 (error handling)

**Business need (TTRDM-C09-N-03):** The system shall report a failed lookup with 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' and the error details, and treat the type as not found.

**As built today:** If the transaction type lookup fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X').

#### Acceptance criteria

1. If the transaction type lookup fails with a database error, then the system shall show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X'). (rules TTRDM-BR-123)
2. GIVEN Reading the transaction type table fails with a database error WHEN the administrator enters type code 01 and submits THEN 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' is shown followed by the error code and database message, and the screen treats the type as not found (TTRDM-C09-AC-05; TTRDM-BR-123)

### Requirement 4: TTRDM-REQ-F-111 (design note)

**Business need (TTRDM-C09-N-01):** The system shall look up the entered transaction type code and, when found, show its code and stored description with only the description editable and delete and cancel offered, keeping those values as the originals to compare changes against.

**As built today:** The system shall clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found.

#### Acceptance criteria

1. The system shall clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found. (rules TTRDM-BR-124)
2. GIVEN Previously shown type: 01 Purchase; New code entered: 03; Table row: 03 Credit WHEN the Transaction Type Lookup processes these inputs THEN Original values become '03' / 'Credit'. (TTRDM-C09-AC-02; TTRDM-BR-124) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Previously shown type: 01 Purchase; New code entered: 07 (not in table) WHEN the Transaction Type Lookup processes these inputs THEN Original values are left empty; nothing from '01' is kept. (TTRDM-C09-AC-03; TTRDM-BR-124) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Transaction type (S-TRAN-TYPE-EDIT)

Look up a transaction type by code to change its description or delete it; add it when the code is new.

Prototype: `ui-reference/index.html#/S-TRAN-TYPE-EDIT`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find | button |  | Unknown code: 'No record found for this key in database'; the page then offers to add it. |  | TTRDM-REQ-F-108, TTRDM-REQ-F-109 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRAN-TYPE-LIST).

## Data models

#### CSMSG02Y

File record of COTRTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### TRANSACTION_TYPE

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters | string | VARCHAR(4) |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRCAT, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTUPC): see data-contracts.md.
- COTTL01Y (working storage of COTRTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTUPC): see data-contracts.md.
- CSSETATY (working storage of COTRTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COTRTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-121 | Look up transaction type on search | business rule | WHEN a user enters a transaction type code that passes the code checks and no details are shown yet, THE Transaction Type Maintenance screen SHALL look the code up in the transaction type table and, if found, show its code and description in state 'S', with only the description editable and F4 (delete) and F12 (cancel) offered. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-122 | Report transaction type not found | business rule | WHEN the lookup finds no row for the entered code, THE Transaction Type Maintenance screen SHALL show 'No record found for this key in database' (unless another message is already pending), set state 'X', show the prompt 'Press F05 to add. F12 to cancel', and offer F5 and F12. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-123 | Report transaction type not found | error handling | WHEN the transaction type lookup fails with a database error, THE Transaction Type Maintenance screen SHALL show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the error code and database message, and treat the type as not found (state 'X'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |
| TTRDM-BR-124 | Look up transaction type by entered code | design note | THE Transaction Type Lookup SHALL clear any previously held original details and information message before each lookup, and keep the fetched code and description (up to the description's stored length) as the original values only when a row is found. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1463, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1469-1511, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1517-1527 |

### Worked examples

- TTRDM-BR-122: Transaction type code entered = 07; Table row for '07' = none → Message 'No record found for this key in database', state 'X', prompt 'Press F05 to add. F12 to cancel'.
- TTRDM-BR-124: Previously shown type = 01 Purchase; New code entered = 03; Table row = 03 Credit → Original values become '03' / 'Credit'.
- TTRDM-BR-124: Previously shown type = 01 Purchase; New code entered = 07 (not in table) → Original values are left empty; nothing from '01' is kept.

## Decision tables

#### Outcome of a transaction type lookup

| Lookup result | Screen state and message | Rule |
|---|---|---|
| Row found | Show code and description in state 'S'; only description editable; F4 and F12 offered | TTRDM-BR-121 |
| No row found | 'No record found for this key in database'; state 'X'; prompt 'Press F05 to add. F12 to cancel' | TTRDM-BR-122 |
| Database error | 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code and message; treated as not found (state 'X') | TTRDM-BR-123 |


## Design notes

- TTRDM-BR-124: A keyed lookup by type code; the response carries the stored code and description as the original values (cleared when not found), which the client sends back with later edits so the service can detect changes.

## Open questions

- SME-197: When looking up a transaction type fails for a reason other than "found" or "not found" (for example, a system error), what should the operator see and be able to do? (Business analyst) On TTRDM-BR-122, TTRDM-BR-123, TTRDM-BR-124.
- DEF-071: Is this intended? The found flag is never cleared before a lookup: on F12 from a pending save or delete it is forced on before the re-read, so a type deleted meanwhile or a failed read still shows state 'S'; on Enter a database error leaves state 'X' and offers 'Press F05 to add. F12 to cancel' as if the type were simply missing. (Subject-matter expert) On TTRDM-BR-122, TTRDM-BR-123, TTRDM-BR-124.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
