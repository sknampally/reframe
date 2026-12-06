# Implementation plan: Answer account inquiries over the message queue (CAPAM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as online.

## Data model

#### CVACT01Y

File record of COACCT01. Source: `app/cpy/CVACT01Y.cpy`.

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


## Design notes

- CAPAM-BR-037: A message consumer on the account inquiry request queue that handles one message per transaction and commits the reply before taking the next.
- CAPAM-BR-038: A 5-second receive timeout. With no message in that time, the consumer releases its connections and ends; it is restarted when new requests arrive.
- CAPAM-BR-046: Publish replies to the fixed destination CARD.DEMO.REPLY.ACCT and ignore the request's reply-to field.
- CAPAM-BR-047: The reply message contract: 1000-character text, sent within the same transaction as the request was consumed, with the request's message id and correlation id copied so the requester can match it.

## Decision tables

#### Account inquiry reply

| Function code | Request key | Account read result | Reply sent | Rule |
|---|---|---|---|---|
| Not 'INQA' | Any | Not read | Invalid-parameters reply echoing account key and function code | CAPAM-BR-040 |
| 'INQA' | Not greater than zero | Not read | Invalid-parameters reply echoing account key and function code | CAPAM-BR-040 |
| 'INQA' | Greater than zero | Found | Reply with labelled account details | CAPAM-BR-041 |
| 'INQA' | Greater than zero | Not found | Reply 'INVALID REQUEST PARAMETERS ACCT ID : ' with the requested key | CAPAM-BR-042 |
| 'INQA' | Greater than zero | Other error | No reply; 'ERROR WHILE READING ACCTFILE' to CARD.DEMO.ERROR and the service ends | CAPAM-BR-043 |

