# Implementation plan: Extract account master into account extract file (ADER-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds ADER-C02 Build account balance array record, ADER-C03 Write variable-length account status and balance records**, which only move or prepare data for this capability: their business needs are built here.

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

#### CVACT01Y

File record of CBACT01C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |

- CODATECN (working storage of CBACT01C): see data-contracts.md.

## Design notes

- ADER-BR-001: Each run replaces the previous extract outputs: clear or supersede the earlier extract before writing the new one, so consumers never see a mix of old and new data.
- ADER-BR-002: A scheduled batch job that reads all accounts read-only (without blocking online use) and writes three outputs: the account extract, the balance array extract and the status/balance extract. Write them atomically, e.g. to staging and publish on success, so a failed run leaves no partial outputs.
- ADER-BR-004: Iterate over all accounts in key order and finish normally when none remain; release the account source at the end.
- ADER-BR-006: Map each account's attributes field for field into the extract record, with no recalculation or rounding.
- ADER-BR-007: Format the reissue date as YYYYMMDD in the extract with an ordinary date formatter. No separate date-conversion service is needed; keep the field 10 characters wide if consumers expect that layout.
- ADER-BR-008: Agreed behaviour: when the account's current-cycle debit is zero, the extract's current-cycle debit is the constant 2525.00. Put it in a named, documented constant so it can be found and confirmed.

## Decision tables

#### Account master read outcome

| Account master read status | Batch action | Rule |
|---|---|---|
| '00' | Write one extract record, one array record and two variable-length records, then read the next account | ADER-BR-003 |
| '10' (end of file) | Stop reading, close the account master and end normally | ADER-BR-004 |
| any other status | Display 'ERROR READING ACCOUNT FILE' and the formatted file status, then abend with code 999 | ADER-BR-005 |

