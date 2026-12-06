# Implementation plan: Check a new transaction entry (OTEI-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Add transaction (S-TRANSACTION-ADD)

Enter a new transaction for an account or card, check every field, confirm and save it; copy the last transaction to save typing.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| New transaction | form |  | All detail fields are required and checked in tab order; the first error gets focus and all errors are listed above the form. |  | OTEI-REQ-F-062 |
| Account ID | text | 11 digits; fill this or the card number | 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'. |  |  |
| Type | select |  | 'Type CD can NOT be empty...'; 'Type CD must be Numeric...'. |  | OTEI-REQ-F-063, OTEI-REQ-F-074 |
| Category code | text |  | 'Category CD can NOT be empty...'; 'Category CD must be Numeric...'. |  | OTEI-REQ-F-064, OTEI-REQ-F-075 |
| Source | text |  | 'Source can NOT be empty...'. |  | OTEI-REQ-F-065 |
| Description | text |  | 'Description can NOT be empty...'. |  | OTEI-REQ-F-066 |
| Amount | money | Signed, up to 8 digits and 2 decimals | 'Amount can NOT be empty...'; 'Amount should be in format -99999999.99'. |  | OTEI-REQ-F-067, OTEI-REQ-F-076 |
| Original date | date | YYYY-MM-DD | 'Orig Date can NOT be empty...'; 'Orig Date should be in format YYYY-MM-DD'; 'Orig Date - Not a valid date...' (a date rejected only as outside the supported range is accepted). |  | OTEI-REQ-F-068, OTEI-REQ-F-077, OTEI-REQ-F-079 |
| Processed date | date | YYYY-MM-DD | 'Proc Date can NOT be empty...'; 'Proc Date should be in format YYYY-MM-DD'; 'Proc Date - Not a valid date...'. |  | OTEI-REQ-F-069, OTEI-REQ-F-078, OTEI-REQ-F-080 |
| Merchant ID | text |  | 'Merchant ID can NOT be empty...'; 'Merchant ID must be Numeric...'. |  | OTEI-REQ-F-070, OTEI-REQ-F-082 |
| Merchant name | text |  | 'Merchant Name can NOT be empty...'. |  | OTEI-REQ-F-071 |
| Merchant city | text |  | 'Merchant City can NOT be empty...'. |  | OTEI-REQ-F-072 |
| Merchant ZIP | text |  | 'Merchant Zip can NOT be empty...'. |  | OTEI-REQ-F-073 |


## Data model

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Design notes

None.

## Decision tables

#### First empty detail field on Enter

| First empty detail field (checked in order Type CD, Category CD, Source, Description, Amount, Orig Date, Proc Date, Merchant ID, Merchant Name, Merchant City, Merchant Zip) | Message shown, cursor placed on that field, transaction not added | Rule |
|---|---|---|
| Type CD | 'Type CD can NOT be empty...' | OTEI-BR-063 |
| Category CD | 'Category CD can NOT be empty...' | OTEI-BR-064 |
| Source | 'Source can NOT be empty...' | OTEI-BR-065 |
| Description | 'Description can NOT be empty...' | OTEI-BR-066 |
| Amount | 'Amount can NOT be empty...' | OTEI-BR-067 |
| Orig Date | 'Orig Date can NOT be empty...' | OTEI-BR-068 |
| Proc Date | 'Proc Date can NOT be empty...' | OTEI-BR-069 |
| Merchant ID | 'Merchant ID can NOT be empty...' | OTEI-BR-070 |
| Merchant Name | 'Merchant Name can NOT be empty...' | OTEI-BR-071 |
| Merchant City | 'Merchant City can NOT be empty...' | OTEI-BR-072 |
| Merchant Zip | 'Merchant Zip can NOT be empty...' | OTEI-BR-073 |

#### Origination and processing date acceptance

| Date field | Laid out as YYYY-MM-DD | Date validation service result | Entry rejected or date accepted | Rule |
|---|---|---|---|---|
| Orig Date | No | - | Reject with 'Orig Date should be in format YYYY-MM-DD', add nothing | OTEI-BR-077 |
| Proc Date | No | - | Reject with 'Proc Date should be in format YYYY-MM-DD', add nothing | OTEI-BR-078 |
| Orig Date | Yes | Not a real calendar date | Reject with 'Orig Date - Not a valid date...', add nothing | OTEI-BR-079 |
| Proc Date | Yes | Not a real calendar date | Reject with 'Proc Date - Not a valid date...', add nothing | OTEI-BR-080 |
| Orig Date or Proc Date | Yes | Rejected only with message number '2513' (date outside the supported range) | Accept the date as valid | OTEI-BR-081 |

