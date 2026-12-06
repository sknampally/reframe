# Implementation plan: Batch maintenance of transaction types (TTRDM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

#### TRANSACTION_TYPE

Table of COBTUPDT. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.


## Design notes

None.

## Decision tables

#### Batch maintenance record outcome

| Action code | Type code exists | Database error | Batch result for the record | Rule |
|---|---|---|---|---|
| 'A' | - | No | Insert type code and description; show 'RECORD INSERTED SUCCESSFULLY' | TTRDM-BR-004 |
| 'A' | - | Yes (e.g. type code already exists) | Show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code; return code 4; continue | TTRDM-BR-005 |
| 'U' | Yes | No | Replace description; show 'RECORD UPDATED SUCCESSFULLY' | TTRDM-BR-006 |
| 'U' | No | - | Show 'No records found.'; return code 4; continue | TTRDM-BR-007 |
| 'U' | - | Yes | Show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code; return code 4; continue | TTRDM-BR-009 |
| 'D' | Yes | No | Delete type, ignoring description; show 'RECORD DELETED SUCCESSFULLY' | TTRDM-BR-010 |
| 'D' | No | - | Show 'No records found.'; return code 4; continue | TTRDM-BR-008 |
| 'D' | - | Yes (e.g. categories still refer to it) | Keep type; show 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' with code; return code 4; continue | TTRDM-BR-011 |
| '*' | - | - | Show 'IGNORING COMMENTED LINE'; no database change | TTRDM-BR-002 |
| Any other value | - | - | No database change; show 'ERROR: TYPE NOT VALID'; return code 4; continue | TTRDM-BR-003 |

