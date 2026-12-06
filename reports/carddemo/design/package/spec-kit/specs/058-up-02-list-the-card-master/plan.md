# Implementation plan: List the card master (UP-C02)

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

#### CVACT02Y

File record of CBACT02C. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(59) | text, 59 characters | string | VARCHAR(59) |  |


## Design notes

- UP-BR-005: An on-demand or scheduled read-only report over the card store, run without parameters; it must not lock cards against online use, and its output (which includes CVVs) goes to a restricted report destination.

## Decision tables

#### Card file status handling

| File operation | File status | Job action | Rule |
|---|---|---|---|
| Read | '10' (end of file) | Stop reading, close the file and end normally | UP-BR-009 |
| Open | Other than '00' | Print 'ERROR OPENING CARDFILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-010 |
| Read | Other than '00' or '10' | Print 'ERROR READING CARDFILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-010 |
| Close | Other than '00' | Print 'ERROR CLOSING CARDFILE', the file status and 'ABENDING PROGRAM'; abend with code 999 | UP-BR-010 |

