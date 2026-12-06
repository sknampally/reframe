# Implementation plan: Mark or unmark an authorization as fraud (CAPAM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Authorization details (S-AUTH-DETAIL)

Review one pending authorization (card, amount, response and reason, merchant, fraud status), mark or unmark it as fraud, and step to the account's next authorization.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Mark as fraud / Remove fraud mark | button | Label follows the current status; asks to confirm first |  |  | CAPAM-REQ-F-128, CAPAM-REQ-F-129 |
| Confirm fraud change | dialog | Says whether the authorization will be marked or unmarked; Confirm / Cancel |  |  |  |
| Fraud change result | message | Success (e.g. 'AUTH FRAUD REMOVED...') or the failure; on failure nothing is changed |  |  | CAPAM-REQ-F-137, CAPAM-REQ-F-140 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-PENDING-AUTHS).

## Data model

#### AUTHFRDS

Table of COPAUS2C. Source: `app/app-authorization-ims-db2-mq/ddl/AUTHFRDS.ddl`.

Table `AUTHFRDS`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD_NUM | primary | CHAR(16) NOT NULL | text, 16 characters | string | VARCHAR(16) |  |
| AUTH_TS | primary | TIMESTAMP NOT NULL | date and time |  |  |  |
| AUTH_TYPE |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| CARD_EXPIRY_DATE |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| MESSAGE_TYPE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| MESSAGE_SOURCE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| AUTH_ID_CODE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| AUTH_RESP_CODE |  | CHAR(2) | text, 2 characters | string | VARCHAR(2) |  |
| AUTH_RESP_REASON |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| PROCESSING_CODE |  | CHAR(6) | text, 6 characters | string | VARCHAR(6) |  |
| TRANSACTION_AMT |  | DECIMAL(12,2) | decimal, 10 integer and 2 fraction digits | decimal | NUMERIC(12,2) |  |
| APPROVED_AMT |  | DECIMAL(12,2) | decimal, 10 integer and 2 fraction digits | decimal | NUMERIC(12,2) |  |
| MERCHANT_CATAGORY_CODE |  | CHAR(4) | text, 4 characters | string | VARCHAR(4) |  |
| ACQR_COUNTRY_CODE |  | CHAR(3) | text, 3 characters | string | VARCHAR(3) |  |
| POS_ENTRY_MODE |  | SMALLINT | integer, 5 digits | int | INTEGER |  |
| MERCHANT_ID |  | CHAR(15) | text, 15 characters | string | VARCHAR(15) |  |
| MERCHANT_NAME |  | VARCHAR(22) | text, 22 characters | string | VARCHAR(22) |  |
| MERCHANT_CITY |  | CHAR(13) | text, 13 characters | string | VARCHAR(13) |  |
| MERCHANT_STATE |  | CHAR(02) | text, 2 characters | string | VARCHAR(2) |  |
| MERCHANT_ZIP |  | CHAR(09) | text, 9 characters | string | VARCHAR(9) |  |
| TRANSACTION_ID |  | CHAR(15) | text, 15 characters | string | VARCHAR(15) |  |
| MATCH_STATUS |  | CHAR(1) | text, 1 characters | string | VARCHAR(1) |  |
| AUTH_FRAUD |  | CHAR(1) | text, 1 characters | string | VARCHAR(1) |  |
| FRAUD_RPT_DATE |  | DATE | date |  |  |  |
| ACCT_ID |  | DECIMAL(11) | integer, 11 digits | long | BIGINT |  |
| CUST_ID |  | DECIMAL(9) | integer, 9 digits | int | INTEGER |  |

Host variables: copybook AUTHFRDS, declared as the table is.

- CIPAUDTY (working storage of COPAUS1C, COPAUS2C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Design notes

- CAPAM-BR-144: The fraud log is keyed by card number and authorization timestamp. Store the authorization's real date and time (to the millisecond) on the authorization itself, so the fraud log key can be taken directly. Only data migrated from the old store needs the time recovered as 999999999 minus the complemented time key.

## Decision tables

#### Outcome of a fraud toggle

| Fraud program call completes normally | Fraud program status | Saving the authorization detail | What the screen does | Rule |
|---|---|---|---|---|
| Yes | 'S' | Succeeds | Detail replaced with returned record and committed with the fraud update; success message shown | CAPAM-BR-148 |
| Yes | 'S' | Fails | Roll back all changes; show ' System error while FRAUD Tagging, ROLLBACK\|\|' with status code; details blank | CAPAM-BR-151 |
| Yes | 'F' | not attempted | Show fraud program's message; roll back unit of work | CAPAM-BR-149 |
| No | none | not attempted | Roll back unit of work without a message | CAPAM-BR-150 |
| Yes | any status other than 'S' or 'F' | not attempted | **Gap:** No rule says what happens if the fraud program completes normally but returns a status other than 'S' or 'F'. | |

#### Recording the fraud row

| Fraud row exists for card and authorization time | Database write result | Fraud program status and message | Rule |
|---|---|---|---|
| No | Add succeeds | 'S' with 'ADD SUCCESS' | CAPAM-BR-145 |
| Yes (add refused as duplicate) | Update succeeds | 'S' with 'UPDT SUCCESS' | CAPAM-BR-146 |
| No | Add fails (not duplicate) | 'F' with ' SYSTEM ERROR DB2: CODE:' plus code and state | CAPAM-BR-147 |
| Yes (add refused as duplicate) | Update fails | 'F' with ' UPDT ERROR DB2: CODE:' plus code and state | CAPAM-BR-147 |

