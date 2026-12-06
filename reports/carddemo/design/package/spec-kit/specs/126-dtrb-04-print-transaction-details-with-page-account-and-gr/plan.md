# Implementation plan: Print transaction details with page, account and grand totals (DTRB-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds DTRB-C02 Select the period's transactions sorted by card**, which only move or prepare data for this capability: their business needs are built here.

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

#### CVACT03Y

File record of CBTRN03C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA03Y

File record of CBTRN03C. Source: `app/cpy/CVTRA03Y.cpy`.

Record `TRAN-TYPE-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-TYPE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-TYPE-DESC |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| FILLER |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |

#### CVTRA04Y

File record of CBTRN03C. Source: `app/cpy/CVTRA04Y.cpy`.

Record `TRAN-CAT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRAN-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-TYPE-DESC |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| FILLER |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

#### CVTRA05Y

File record of CBTRN03C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

- CVTRA07Y (working storage of CBTRN03C): see data-contracts.md.

## Design notes

- DTRB-BR-014: Enriching each transaction needs three keyed lookups: card number to account, type code to type description, and type code plus category code to category description. The account lookup is needed only when the card number changes, so the current card's account can be held in memory. A missing reference record fails the whole run, which is reported as abend 999 with 'INVALID CARD NUMBER : ', 'INVALID TRANSACTION TYPE : ' or 'INVALID TRAN CATG KEY : ' and the key.

## Decision tables

#### Report events and the totals printed

| First transaction reported | Card number differs from previous | Line count a multiple of 20 before detail line | End of transaction input | Headers and totals printed | Rule |
|---|---|---|---|---|---|
| Yes | n/a | n/a | No | Print header block once before any page-break check; look up the card's account | DTRB-BR-018 |
| No | Yes | any | No | Print 'Account Total' for the previous card, reset it to zero, print dashed separator; look up the new card's account | DTRB-BR-021 |
| any | any | Yes | No | Print 'Page Total' and separator, add page total to grand total, reset page total, reprint header block before the detail line | DTRB-BR-019 |
| n/a | n/a | n/a | Yes | Add last transaction's amount to page and account totals a second time, print final 'Page Total', add it to grand total, print 'Grand Total' | DTRB-BR-022 |
| n/a | n/a | n/a | Yes | **Gap:** No rule prints an 'Account Total' for the last card at end of input; confirm whether it should be printed. | |
| n/a | n/a | n/a | Yes | **Gap:** At end of input the last transaction's amount is added to the page and account totals a second time; confirm whether this double count is intended. | |

