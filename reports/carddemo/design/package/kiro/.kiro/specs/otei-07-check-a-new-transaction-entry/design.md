# Design: Check a new transaction entry (OTEI-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Checks a new transaction entry before it can be added. Every field must be filled, the codes and merchant ID must be numeric, the amount must be signed with two decimals, and both dates must be real calendar dates in YYYY-MM-DD. The user is told about one problem at a time, in a fixed order. An incomplete or badly formed transaction must never reach the transaction records.

Runs as online. Journeys: J15.

## Screens and components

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


## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| OTEI-BR-061 | Transaction must be tied to a card/account that exists in the card cross-reference | business rule | WHEN neither an Account ID nor a Card Number is entered, THE Add Transaction screen SHALL reject the entry with 'Account or Card Number must be entered...' and add nothing. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-062 | All transaction detail fields are required | business rule | WHEN a transaction is submitted with Enter, THE Transaction Add screen SHALL check that the detail fields are filled in this order — Type CD, Category CD, Source, Description, Amount, Orig Date, Proc Date, Merchant ID, Merchant Name, Merchant City, Merchant Zip — report only the first empty one (blank or unset), place the cursor on it, and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-063 | Reject missing transaction type code | business rule | WHEN the transaction type code is empty, THE Transaction Add screen SHALL show 'Type CD can NOT be empty...' with the cursor on the type code and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-064 | Reject missing transaction category code | business rule | WHEN the type code is filled but the category code is empty, THE Transaction Add screen SHALL show 'Category CD can NOT be empty...' with the cursor on the category code and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-065 | Reject missing transaction source | business rule | WHEN type and category are filled but the source is empty, THE Transaction Add screen SHALL show 'Source can NOT be empty...' with the cursor on the source and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-066 | Reject missing transaction description | business rule | WHEN type, category and source are filled but the description is empty, THE Transaction Add screen SHALL show 'Description can NOT be empty...' with the cursor on the description and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-067 | Reject missing transaction amount | business rule | WHEN the fields before it are filled but the amount is empty, THE Transaction Add screen SHALL show 'Amount can NOT be empty...' with the cursor on the amount and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-068 | Reject missing origination date | business rule | WHEN the fields before it are filled but the origination date is empty, THE Transaction Add screen SHALL show 'Orig Date can NOT be empty...' with the cursor on the origination date and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-069 | Reject missing processing date | business rule | WHEN the fields before it are filled but the processing date is empty, THE Transaction Add screen SHALL show 'Proc Date can NOT be empty...' with the cursor on the processing date and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-070 | Reject missing merchant ID | business rule | WHEN the fields before it are filled but the merchant ID is empty, THE Transaction Add screen SHALL show 'Merchant ID can NOT be empty...' with the cursor on the merchant ID and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-071 | Reject missing merchant name | business rule | WHEN the fields before it are filled but the merchant name is empty, THE Transaction Add screen SHALL show 'Merchant Name can NOT be empty...' with the cursor on the merchant name and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-072 | Reject missing merchant city | business rule | WHEN the fields before it are filled but the merchant city is empty, THE Transaction Add screen SHALL show 'Merchant City can NOT be empty...' with the cursor on the merchant city and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-073 | Reject missing merchant zip | business rule | WHEN all other fields are filled but the merchant zip is empty, THE Transaction Add screen SHALL show 'Merchant Zip can NOT be empty...' with the cursor on the merchant zip and not add the transaction. | high | app/cbl/COTRN02C.cbl:164-166, app/cbl/COTRN02C.cbl:251-320, app/cbl/COTRN02C.cbl:516-533 |
| OTEI-BR-074 | Require numeric type and category | business rule | WHEN the transaction type code is not entirely digits, THE Transaction Add screen SHALL reject the entry with 'Type CD must be Numeric...' and place the cursor on the type code. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534, app/cpy-bms/COTRN02.CPY:72 |
| OTEI-BR-075 | Require numeric type and category | business rule | WHEN the type code is numeric but the transaction category code is not entirely digits, THE Transaction Add screen SHALL reject the entry with 'Category CD must be Numeric...' and place the cursor on the category code. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534, app/cpy-bms/COTRN02.CPY:72 |
| OTEI-BR-076 | Validate amount format | business rule | WHEN the entered transaction amount is not a sign ('+' or '-') followed by 8 digits, a '.', and 2 digits, THE Transaction Add screen SHALL reject the entry with the message 'Amount should be in format -99999999.99' and place the cursor on the amount. | high | app/cbl/COTRN02C.cbl:339-351, app/cbl/COTRN02C.cbl:383-386, app/cbl/COTRN02C.cbl:456-458, app/cbl/COTRN02C.cbl:516-534 |
| OTEI-BR-077 | Validate origination date format | business rule | WHEN the Orig Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), THE Add Transaction screen SHALL reject the entry with 'Orig Date should be in format YYYY-MM-DD' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-078 | Validate processing date format | business rule | WHEN the Proc Date is not laid out as YYYY-MM-DD (four digits, '-', two digits, '-', two digits), THE Add Transaction screen SHALL reject the entry with 'Proc Date should be in format YYYY-MM-DD' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-079 | Check origination date is a real date | business rule | WHEN the Orig Date has the right layout but the date utility (CSUTLDTC, mask 'YYYY-MM-DD') finds it is not a real calendar date, THE Add Transaction screen SHALL reject the entry with 'Orig Date - Not a valid date...' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-080 | Check processing date is a real date | business rule | WHEN the Proc Date has the right layout but the date utility (CSUTLDTC, mask 'YYYY-MM-DD') finds it is not a real calendar date, THE Add Transaction screen SHALL reject the entry with 'Proc Date - Not a valid date...' and add nothing. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-081 | Check origination date is a real date | business rule | WHEN the date utility rejects the Orig Date or Proc Date only with message number '2513' (date outside the supported range), THE Add Transaction screen SHALL accept that date as valid. | high | app/cbl/COTRN02C.cbl:353-381, app/cbl/COTRN02C.cbl:389-427, app/cbl/COTRN02C.cbl:59, app/cbl/COTRN02C.cbl:65-69 |
| OTEI-BR-082 | Require numeric merchant ID | business rule | WHEN all earlier checks pass but the merchant ID is not entirely digits, THE Transaction Add screen SHALL reject the entry with 'Merchant ID must be Numeric...' and place the cursor on the merchant ID. | high | app/cbl/COTRN02C.cbl:322-337, app/cbl/COTRN02C.cbl:430-436, app/cbl/COTRN02C.cbl:516-534, app/cpy-bms/COTRN02.CPY:72 |

### Worked examples

- OTEI-BR-061: Account ID = (blank); Card Number = (blank) → 'Account or Card Number must be entered...' is shown and no transaction is added
- OTEI-BR-062: Merchant City = (blank); all other fields = filled → 'Merchant City can NOT be empty...' is shown, cursor on Merchant City, no transaction added
- OTEI-BR-062: Description = (blank); Merchant Zip = (blank) → Only 'Description can NOT be empty...' is shown, because Description is checked first
- OTEI-BR-063: Type CD = (blank) → 'Type CD can NOT be empty...' shown; nothing added
- OTEI-BR-064: Type CD = 01; Category CD = (blank) → 'Category CD can NOT be empty...' shown; nothing added
- OTEI-BR-065: Type CD = 01; Category CD = 0001; Source = (blank) → 'Source can NOT be empty...' shown; nothing added
- OTEI-BR-066: Source = POS TERM; Description = (blank) → 'Description can NOT be empty...' shown; nothing added
- OTEI-BR-067: Description = Grocery purchase; Amount = (blank) → 'Amount can NOT be empty...' shown; nothing added
- OTEI-BR-068: Amount = +00000050.00; Orig Date = (blank) → 'Orig Date can NOT be empty...' shown; nothing added
- OTEI-BR-069: Orig Date = 2026-11-30; Proc Date = (blank) → 'Proc Date can NOT be empty...' shown; nothing added
- OTEI-BR-070: Proc Date = 2026-12-01; Merchant ID = (blank) → 'Merchant ID can NOT be empty...' shown; nothing added
- OTEI-BR-071: Merchant ID = 123456789; Merchant Name = (blank) → 'Merchant Name can NOT be empty...' shown; nothing added
- OTEI-BR-072: Merchant Name = Corner Store; Merchant City = (blank) → 'Merchant City can NOT be empty...' shown; nothing added
- OTEI-BR-073: Merchant City = Seattle; Merchant Zip = (blank) → 'Merchant Zip can NOT be empty...' shown; nothing added
- OTEI-BR-077: Orig Date = 2024/03/01 → 'Orig Date should be in format YYYY-MM-DD' is shown and no transaction is added
- OTEI-BR-078: Orig Date = 2024-03-01; Proc Date = 03-01-2024 → 'Proc Date should be in format YYYY-MM-DD' is shown and no transaction is added
- OTEI-BR-079: Orig Date = 2024-02-30; Proc Date = 2024-03-01 → 'Orig Date - Not a valid date...' is shown and no transaction is added
- OTEI-BR-080: Orig Date = 2024-03-01; Proc Date = 2024-13-05 → 'Proc Date - Not a valid date...' is shown and no transaction is added
- OTEI-BR-081: Orig Date = 1500-01-01; Date utility result = message number '2513' (Unsupp. Range) → The Orig Date is accepted and validation continues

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


## Design notes

None.

## Open questions

- SME-178: When adding a transaction: (a) the origination and processing dates are accepted even when the date check flags them with message code 2513 ('outside the supported range') — what does that code mean, and should such dates still be accepted? (b) Should the processing date have to be on or after the origination date? (Card operations SME) On OTEI-BR-076, OTEI-BR-075, OTEI-BR-082, OTEI-BR-077, OTEI-BR-078, OTEI-BR-080, OTEI-BR-081.
- DEF-017: Is this intended? When both an Account ID and a Card Number are entered, the account wins: the typed card number is overwritten with the card that the cross-reference links to the account, and nothing checks that the typed card belongs to that account. If an account has more than one card, the account path always takes the one card that the alternate-index read returns. (Subject-matter expert) On OTEI-BR-061.
- DEF-048: Confirm this is deliberate: A date that the date utility reports with message number 2513 (CEEDAYS 'Unsupp. Range', a date outside the supported calendar range, for example a year before 1582) is accepted as valid. Out-of-range Orig and Proc dates can therefore be posted. (Subject-matter expert) On OTEI-BR-077, OTEI-BR-078, OTEI-BR-080, OTEI-BR-081.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (23 in all).