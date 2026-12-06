# Data contracts

The copybooks, tables or entities the capabilities' code uses, as typed records, read from the legacy source.

#### AUTHFRDS

Source: `app/app-authorization-ims-db2-mq/ddl/AUTHFRDS.ddl`.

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

#### CCPAUERY

Source: `app/app-authorization-ims-db2-mq/cpy/CCPAUERY.cpy`.

Record `ERROR-LOG-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ERR-DATE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |
| ERR-TIME |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |
| ERR-APPLICATION |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| ERR-PROGRAM |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| ERR-LOCATION |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| ERR-LEVEL |  | X(01) | text, 1 character | string | VARCHAR(1) | ERR-LOG = L; ERR-INFO = I; ERR-WARNING = W; ERR-CRITICAL = C |
| ERR-SUBSYSTEM |  | X(01) | text, 1 character | string | VARCHAR(1) | ERR-APP = A; ERR-CICS = C; ERR-IMS = I; ERR-DB2 = D; ERR-MQ = M; ERR-FILE = F |
| ERR-CODE-1 |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |
| ERR-CODE-2 |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |
| ERR-MESSAGE |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ERR-EVENT-KEY |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

#### CCPAURLY

Source: `app/app-authorization-ims-db2-mq/cpy/CCPAURLY.cpy`.

Record `PA-RL-CARD-NUM`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RL-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |

Record `PA-RL-TRANSACTION-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RL-TRANSACTION-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

Record `PA-RL-AUTH-ID-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RL-AUTH-ID-CODE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RL-AUTH-RESP-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RL-AUTH-RESP-CODE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |

Record `PA-RL-AUTH-RESP-REASON`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RL-AUTH-RESP-REASON |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RL-APPROVED-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RL-APPROVED-AMT |  | +9(10).99 | formatted text, 14 characters (a number shown with 12 digits) | string | VARCHAR(14) |  |

#### CCPAURQY

Source: `app/app-authorization-ims-db2-mq/cpy/CCPAURQY.cpy`.

Record `PA-RQ-AUTH-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-DATE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-AUTH-TIME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-TIME |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-CARD-NUM`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |

Record `PA-RQ-AUTH-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-TYPE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RQ-CARD-EXPIRY-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-CARD-EXPIRY-DATE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RQ-MESSAGE-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MESSAGE-TYPE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-MESSAGE-SOURCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MESSAGE-SOURCE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-RQ-PROCESSING-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-PROCESSING-CODE |  | 9(06) | unsigned integer, 6 digits (zoned decimal) | int | INTEGER |  |

Record `PA-RQ-TRANSACTION-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-TRANSACTION-AMT |  | +9(10).99 | formatted text, 14 characters (a number shown with 12 digits) | string | VARCHAR(14) |  |

Record `PA-RQ-MERCHANT-CATAGORY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-CATAGORY-CODE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-RQ-ACQR-COUNTRY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-ACQR-COUNTRY-CODE |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |

Record `PA-RQ-POS-ENTRY-MODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-POS-ENTRY-MODE |  | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |

Record `PA-RQ-MERCHANT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

Record `PA-RQ-MERCHANT-NAME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-NAME |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

Record `PA-RQ-MERCHANT-CITY`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-CITY |  | X(13) | text, 13 characters | string | VARCHAR(13) |  |

Record `PA-RQ-MERCHANT-STATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-STATE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |

Record `PA-RQ-MERCHANT-ZIP`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-ZIP |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |

Record `PA-RQ-TRANSACTION-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-TRANSACTION-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

#### CIPAUDTY

Source: `app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy`.

Record `PA-AUTHORIZATION-KEY`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-DATE-9C |  | S9(05) COMP-3 | signed integer, 5 digits (packed decimal) | int | INTEGER |  |
| PA-AUTH-TIME-9C |  | S9(09) COMP-3 | signed integer, 9 digits (packed decimal) | int | INTEGER |  |

Record `PA-AUTH-ORIG-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-ORIG-DATE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-AUTH-ORIG-TIME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-ORIG-TIME |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-CARD-NUM`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |

Record `PA-AUTH-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-TYPE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-CARD-EXPIRY-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CARD-EXPIRY-DATE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-MESSAGE-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MESSAGE-TYPE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-MESSAGE-SOURCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MESSAGE-SOURCE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-AUTH-ID-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-ID-CODE |  | X(06) | text, 6 characters | string | VARCHAR(6) |  |

Record `PA-AUTH-RESP-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-RESP-CODE |  | X(02) | text, 2 characters | string | VARCHAR(2) | PA-AUTH-APPROVED = 00 |

Record `PA-AUTH-RESP-REASON`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-RESP-REASON |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-PROCESSING-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-PROCESSING-CODE |  | 9(06) | unsigned integer, 6 digits (zoned decimal) | int | INTEGER |  |

Record `PA-TRANSACTION-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-TRANSACTION-AMT |  | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |

Record `PA-APPROVED-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AMT |  | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |

Record `PA-MERCHANT-CATAGORY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MERCHANT-CATAGORY-CODE |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

Record `PA-ACQR-COUNTRY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACQR-COUNTRY-CODE |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |

Record `PA-POS-ENTRY-MODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-POS-ENTRY-MODE |  | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |

Record `PA-MERCHANT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MERCHANT-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

Record `PA-MERCHANT-NAME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MERCHANT-NAME |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

Record `PA-MERCHANT-CITY`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MERCHANT-CITY |  | X(13) | text, 13 characters | string | VARCHAR(13) |  |

Record `PA-MERCHANT-STATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MERCHANT-STATE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |

Record `PA-MERCHANT-ZIP`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MERCHANT-ZIP |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |

Record `PA-TRANSACTION-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-TRANSACTION-ID |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |

Record `PA-MATCH-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-MATCH-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) | PA-MATCH-PENDING = P; PA-MATCH-AUTH-DECLINED = D; PA-MATCH-PENDING-EXPIRED = E; PA-MATCHED-WITH-TRAN = M |

Record `PA-AUTH-FRAUD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-FRAUD |  | X(01) | text, 1 character | string | VARCHAR(1) | PA-FRAUD-CONFIRMED = F; PA-FRAUD-REMOVED = R |

Record `PA-FRAUD-RPT-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-FRAUD-RPT-DATE |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |

Record `FILLER`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(17) | text, 17 characters | string | VARCHAR(17) |  |

#### CIPAUSMY

Source: `app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy`.

Record `PA-ACCT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCT-ID |  | S9(11) COMP-3 | signed integer, 11 digits (packed decimal) | long | BIGINT |  |

Record `PA-CUST-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |

Record `PA-AUTH-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |

Record `PA-ACCOUNT-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCOUNT-STATUS |  | X(02) | text, 2 characters | string | VARCHAR(2) | occurs 5 |

Record `PA-CREDIT-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-CASH-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-CREDIT-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-CASH-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-APPROVED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) | int | INTEGER |  |

Record `PA-DECLINED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) | int | INTEGER |  |

Record `PA-APPROVED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `PA-DECLINED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |

Record `FILLER`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(34) | text, 34 characters | string | VARCHAR(34) |  |

#### COADM02Y

Source: `app/cpy/COADM02Y.cpy`.

Record `CARDDEMO-ADMIN-MENU-OPTIONS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CDEMO-ADMIN-OPT-COUNT |  | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| CDEMO-ADMIN-OPTIONS-DATA |  |  | group |  |  |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-ADMIN-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| CDEMO-ADMIN-OPTIONS |  |  | group |  |  | redefines CDEMO-ADMIN-OPTIONS-DATA |
| CDEMO-ADMIN-OPT | CDEMO-ADMIN-OPTIONS |  | group |  |  | occurs 9 |
| CDEMO-ADMIN-OPT-NUM | CDEMO-ADMIN-OPTIONS/CDEMO-ADMIN-OPT | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| CDEMO-ADMIN-OPT-NAME | CDEMO-ADMIN-OPTIONS/CDEMO-ADMIN-OPT | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| CDEMO-ADMIN-OPT-PGMNAME | CDEMO-ADMIN-OPTIONS/CDEMO-ADMIN-OPT | X(08) | text, 8 characters | string | VARCHAR(8) |  |

#### COCOM01Y

Source: `app/cpy/COCOM01Y.cpy`.

Record `CARDDEMO-COMMAREA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CDEMO-GENERAL-INFO |  |  | group |  |  |  |
| CDEMO-FROM-TRANID | CDEMO-GENERAL-INFO | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| CDEMO-FROM-PROGRAM | CDEMO-GENERAL-INFO | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| CDEMO-TO-TRANID | CDEMO-GENERAL-INFO | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| CDEMO-TO-PROGRAM | CDEMO-GENERAL-INFO | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| CDEMO-USER-ID | CDEMO-GENERAL-INFO | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| CDEMO-USER-TYPE | CDEMO-GENERAL-INFO | X(01) | text, 1 character | string | VARCHAR(1) | CDEMO-USRTYP-ADMIN = A; CDEMO-USRTYP-USER = U |
| CDEMO-PGM-CONTEXT | CDEMO-GENERAL-INFO | 9(01) | unsigned integer, 1 digit (zoned decimal) | int | INTEGER | CDEMO-PGM-ENTER = 0; CDEMO-PGM-REENTER = 1 |
| CDEMO-CUSTOMER-INFO |  |  | group |  |  |  |
| CDEMO-CUST-ID | CDEMO-CUSTOMER-INFO | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CDEMO-CUST-FNAME | CDEMO-CUSTOMER-INFO | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CDEMO-CUST-MNAME | CDEMO-CUSTOMER-INFO | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CDEMO-CUST-LNAME | CDEMO-CUSTOMER-INFO | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CDEMO-ACCOUNT-INFO |  |  | group |  |  |  |
| CDEMO-ACCT-ID | CDEMO-ACCOUNT-INFO | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| CDEMO-ACCT-STATUS | CDEMO-ACCOUNT-INFO | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CDEMO-CARD-INFO |  |  | group |  |  |  |
| CDEMO-CARD-NUM | CDEMO-CARD-INFO | 9(16) | unsigned integer, 16 digits (zoned decimal) | long | BIGINT |  |
| CDEMO-MORE-INFO |  |  | group |  |  |  |
| CDEMO-LAST-MAP | CDEMO-MORE-INFO | X(7) | text, 7 characters | string | VARCHAR(7) |  |
| CDEMO-LAST-MAPSET | CDEMO-MORE-INFO | X(7) | text, 7 characters | string | VARCHAR(7) |  |

#### CODATECN

Source: `app/cpy/CODATECN.cpy`.

Record `CODATECN-REC`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CODATECN-IN-REC |  |  | group |  |  |  |
| CODATECN-TYPE | CODATECN-IN-REC | X | text, 1 character | string | VARCHAR(1) | YYYYMMDD-IN = 1; YYYY-MM-DD-IN = 2 |
| CODATECN-INP-DATE | CODATECN-IN-REC | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CODATECN-1INP | CODATECN-IN-REC |  | group |  |  | redefines CODATECN-INP-DATE |
| CODATECN-1YYYY | CODATECN-IN-REC/CODATECN-1INP | XXXX | text, 4 characters | string | VARCHAR(4) |  |
| CODATECN-1MM | CODATECN-IN-REC/CODATECN-1INP | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-1DD | CODATECN-IN-REC/CODATECN-1INP | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-1FIL | CODATECN-IN-REC/CODATECN-1INP | X(12) | text, 12 characters | string | VARCHAR(12) |  |
| CODATECN-2INP | CODATECN-IN-REC |  | group |  |  | redefines CODATECN-INP-DATE |
| CODATECN-1O-YYYY | CODATECN-IN-REC/CODATECN-2INP | XXXX | text, 4 characters | string | VARCHAR(4) |  |
| CODATECN-1I-S1 | CODATECN-IN-REC/CODATECN-2INP | X | text, 1 character | string | VARCHAR(1) |  |
| CODATECN-1MM | CODATECN-IN-REC/CODATECN-2INP | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-1I-S2 | CODATECN-IN-REC/CODATECN-2INP | X | text, 1 character | string | VARCHAR(1) |  |
| CODATECN-2YY | CODATECN-IN-REC/CODATECN-2INP | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-2FIL | CODATECN-IN-REC/CODATECN-2INP | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CODATECN-OUT-REC |  |  | group |  |  |  |
| CODATECN-OUTTYPE | CODATECN-OUT-REC | X | text, 1 character | string | VARCHAR(1) | YYYY-MM-DD-OP = 1; YYYYMMDD-OP = 2 |
| CODATECN-0UT-DATE | CODATECN-OUT-REC | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CODATECN-1OUT | CODATECN-OUT-REC |  | group |  |  | redefines CODATECN-0UT-DATE |
| CODATECN-1O-YYYY | CODATECN-OUT-REC/CODATECN-1OUT | XXXX | text, 4 characters | string | VARCHAR(4) |  |
| CODATECN-1O-S1 | CODATECN-OUT-REC/CODATECN-1OUT | X | text, 1 character | string | VARCHAR(1) |  |
| CODATECN-1O-MM | CODATECN-OUT-REC/CODATECN-1OUT | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-1O-S2 | CODATECN-OUT-REC/CODATECN-1OUT | X | text, 1 character | string | VARCHAR(1) |  |
| CODATECN-1O-DD | CODATECN-OUT-REC/CODATECN-1OUT | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-1OFIL | CODATECN-OUT-REC/CODATECN-1OUT | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CODATECN-2OUT | CODATECN-OUT-REC |  | group |  |  | redefines CODATECN-0UT-DATE |
| CODATECN-2O-YYYY | CODATECN-OUT-REC/CODATECN-2OUT | XXXX | text, 4 characters | string | VARCHAR(4) |  |
| CODATECN-2O-MM | CODATECN-OUT-REC/CODATECN-2OUT | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-2O-DD | CODATECN-OUT-REC/CODATECN-2OUT | XX | text, 2 characters | string | VARCHAR(2) |  |
| CODATECN-2OFIL | CODATECN-OUT-REC/CODATECN-2OUT | X(12) | text, 12 characters | string | VARCHAR(12) |  |
| CODATECN-ERROR-MSG |  | X(38) | text, 38 characters | string | VARCHAR(38) |  |

#### COMEN02Y

Source: `app/cpy/COMEN02Y.cpy`.

Record `CARDDEMO-MAIN-MENU-OPTIONS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CDEMO-MENU-OPT-COUNT |  | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| CDEMO-MENU-OPTIONS-DATA |  |  | group |  |  |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| FILLER | CDEMO-MENU-OPTIONS-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CDEMO-MENU-OPTIONS |  |  | group |  |  | redefines CDEMO-MENU-OPTIONS-DATA |
| CDEMO-MENU-OPT | CDEMO-MENU-OPTIONS |  | group |  |  | occurs 12 |
| CDEMO-MENU-OPT-NUM | CDEMO-MENU-OPTIONS/CDEMO-MENU-OPT | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| CDEMO-MENU-OPT-NAME | CDEMO-MENU-OPTIONS/CDEMO-MENU-OPT | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| CDEMO-MENU-OPT-PGMNAME | CDEMO-MENU-OPTIONS/CDEMO-MENU-OPT | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| CDEMO-MENU-OPT-USRTYPE | CDEMO-MENU-OPTIONS/CDEMO-MENU-OPT | X(01) | text, 1 character | string | VARCHAR(1) |  |

#### COSTM01

Source: `app/cpy/COSTM01.CPY`.

Record `TRNX-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRNX-KEY |  |  | group |  |  |  |
| TRNX-CARD-NUM | TRNX-KEY | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRNX-ID | TRNX-KEY | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| TRNX-REST |  |  | group |  |  |  |
| TRNX-TYPE-CD | TRNX-REST | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRNX-CAT-CD | TRNX-REST | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRNX-SOURCE | TRNX-REST | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRNX-DESC | TRNX-REST | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| TRNX-AMT | TRNX-REST | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| TRNX-MERCHANT-ID | TRNX-REST | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| TRNX-MERCHANT-NAME | TRNX-REST | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRNX-MERCHANT-CITY | TRNX-REST | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| TRNX-MERCHANT-ZIP | TRNX-REST | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| TRNX-ORIG-TS | TRNX-REST | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| TRNX-PROC-TS | TRNX-REST | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER | TRNX-REST | X(20) | text, 20 characters | string | VARCHAR(20) |  |

#### COTTL01Y

Source: `app/cpy/COTTL01Y.cpy`.

Record `CCDA-SCREEN-TITLE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CCDA-TITLE01 |  | X(40) | text, 40 characters | string | VARCHAR(40) |  |
| CCDA-TITLE02 |  | X(40) | text, 40 characters | string | VARCHAR(40) |  |
| CCDA-THANK-YOU |  | X(40) | text, 40 characters | string | VARCHAR(40) |  |

#### CSDAT01Y

Source: `app/cpy/CSDAT01Y.cpy`.

Record `WS-DATE-TIME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-CURDATE-DATA |  |  | group |  |  |  |
| WS-CURDATE | WS-CURDATE-DATA |  | group |  |  |  |
| WS-CURDATE-YEAR | WS-CURDATE-DATA/WS-CURDATE | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| WS-CURDATE-MONTH | WS-CURDATE-DATA/WS-CURDATE | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURDATE-DAY | WS-CURDATE-DATA/WS-CURDATE | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURDATE-N | WS-CURDATE-DATA | 9(08) | unsigned integer, 8 digits (zoned decimal) | int | INTEGER | redefines WS-CURDATE |
| WS-CURTIME | WS-CURDATE-DATA |  | group |  |  |  |
| WS-CURTIME-HOURS | WS-CURDATE-DATA/WS-CURTIME | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURTIME-MINUTE | WS-CURDATE-DATA/WS-CURTIME | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURTIME-SECOND | WS-CURDATE-DATA/WS-CURTIME | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURTIME-MILSEC | WS-CURDATE-DATA/WS-CURTIME | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURTIME-N | WS-CURDATE-DATA | 9(08) | unsigned integer, 8 digits (zoned decimal) | int | INTEGER | redefines WS-CURTIME |
| WS-CURDATE-MM-DD-YY |  |  | group |  |  |  |
| WS-CURDATE-MM | WS-CURDATE-MM-DD-YY | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-CURDATE-MM-DD-YY | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-CURDATE-DD | WS-CURDATE-MM-DD-YY | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-CURDATE-MM-DD-YY | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-CURDATE-YY | WS-CURDATE-MM-DD-YY | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-CURTIME-HH-MM-SS |  |  | group |  |  |  |
| WS-CURTIME-HH | WS-CURTIME-HH-MM-SS | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-CURTIME-HH-MM-SS | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-CURTIME-MM | WS-CURTIME-HH-MM-SS | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-CURTIME-HH-MM-SS | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-CURTIME-SS | WS-CURTIME-HH-MM-SS | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| WS-TIMESTAMP |  |  | group |  |  |  |
| WS-TIMESTAMP-DT-YYYY | WS-TIMESTAMP | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-TIMESTAMP | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-TIMESTAMP-DT-MM | WS-TIMESTAMP | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-TIMESTAMP | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-TIMESTAMP-DT-DD | WS-TIMESTAMP | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-TIMESTAMP | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-TIMESTAMP-TM-HH | WS-TIMESTAMP | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-TIMESTAMP | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-TIMESTAMP-TM-MM | WS-TIMESTAMP | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-TIMESTAMP | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-TIMESTAMP-TM-SS | WS-TIMESTAMP | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER |  |
| FILLER | WS-TIMESTAMP | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-TIMESTAMP-TM-MS6 | WS-TIMESTAMP | 9(06) | unsigned integer, 6 digits (zoned decimal) | int | INTEGER |  |

#### CSDB2RPY

Source: `app/app-transaction-type-db2/cpy/CSDB2RPY.cpy`.

#### CSDB2RWY

Source: `app/app-transaction-type-db2/cpy/CSDB2RWY.cpy`.

Record `WS-DB2-COMMON-VARS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-DISP-SQLCODE |  | ----9 | formatted text, 5 characters (a number shown with 1 digit) | string | VARCHAR(5) |  |
| WS-DUMMY-DB2-INT |  | S9(4) COMP-3 | signed integer, 4 digits (packed decimal) | int | INTEGER |  |
| WS-DB2-PROCESSING-FLAG |  | X(1) | text, 1 character | string | VARCHAR(1) | WS-DB2-OK = 0; WS-DB2-ERROR = 1 |
| WS-DB2-CURRENT-ACTION |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

Record `WS-DSNTIAC-FORMATTED`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-DSNTIAC-MESG-LEN |  | S9(4) COMP | signed integer, 4 digits (binary) | int | INTEGER |  |
| WS-DSNTIAC-FMTD-TEXT |  |  | group |  |  |  |
| WS-DSNTIAC-FMTD-TEXT-LINE | WS-DSNTIAC-FMTD-TEXT | X(72) | text, 72 characters | string | VARCHAR(72) | occurs 10 |

Record `WS-DSNTIAC-LRECL`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-DSNTIAC-LRECL |  | S9(4) COMP | signed integer, 4 digits (binary) | int | INTEGER |  |

Record `WS-DSNTIAC-ERROR`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-DSNTIAC-ERR-MSG |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| WS-DSNTIAC-ERR-CD-X |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| WS-DSNTIAC-ERR-CD |  | 9(02) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER | redefines WS-DSNTIAC-ERR-CD-X |

#### CSLKPCDY

Source: `app/cpy/CSLKPCDY.cpy`.

Record `WS-US-PHONE-AREA-CODE-TO-EDIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-US-PHONE-AREA-CODE-TO-EDIT |  | XXX | text, 3 characters | string | VARCHAR(3) | VALID-PHONE-AREA-CODE = 201; VALID-GENERAL-PURP-CODE = 201; VALID-EASY-RECOG-AREA-CODE = 200 |

Record `US-STATE-CODE-TO-EDIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| US-STATE-CODE-TO-EDIT |  | X(2) | text, 2 characters | string | VARCHAR(2) | VALID-US-STATE-CODE = AL |

Record `US-STATE-ZIPCODE-TO-EDIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| US-STATE-AND-FIRST-ZIP2 |  | X(4) | text, 4 characters | string | VARCHAR(4) | VALID-US-STATE-ZIP-CD2-COMBO = AA34 |
| LAST-3-OF-ZIP |  | X(3) | text, 3 characters | string | VARCHAR(3) |  |

#### CSMSG01Y

Source: `app/cpy/CSMSG01Y.cpy`.

Record `CCDA-COMMON-MESSAGES`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CCDA-MSG-THANK-YOU |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CCDA-MSG-INVALID-KEY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |

#### CSMSG02Y

Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| ABEND-REASON |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| ABEND-MSG |  | X(72) | text, 72 characters | string | VARCHAR(72) |  |

#### CSSETATY

Source: `app/cpy/CSSETATY.cpy`.

#### CSSTRPFY

Source: `app/cpy/CSSTRPFY.cpy`.

#### CSUSR01Y

Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters | string | VARCHAR(23) |  |

#### CSUTLDPY

Source: `app/cpy/CSUTLDPY.cpy`.

#### CSUTLDWY

Source: `app/cpy/CSUTLDWY.cpy`.

Record `WS-EDIT-DATE-CCYYMMDD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-EDIT-DATE-CCYY |  |  | group |  |  |  |
| WS-EDIT-DATE-CC | WS-EDIT-DATE-CCYY | X(2) | text, 2 characters | string | VARCHAR(2) |  |
| WS-EDIT-DATE-CC-N | WS-EDIT-DATE-CCYY | 9(2) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER | redefines WS-EDIT-DATE-CC; THIS-CENTURY = 20; LAST-CENTURY = 19 |
| WS-EDIT-DATE-YY | WS-EDIT-DATE-CCYY | X(2) | text, 2 characters | string | VARCHAR(2) |  |
| WS-EDIT-DATE-YY-N | WS-EDIT-DATE-CCYY | 9(2) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER | redefines WS-EDIT-DATE-YY |
| WS-EDIT-DATE-CCYY-N |  | 9(4) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER | redefines WS-EDIT-DATE-CCYY |
| WS-EDIT-DATE-MM |  | X(2) | text, 2 characters | string | VARCHAR(2) |  |
| WS-EDIT-DATE-MM-N |  | 9(2) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER | redefines WS-EDIT-DATE-MM; WS-VALID-MONTH = 1; WS-31-DAY-MONTH = 1; WS-FEBRUARY = 2 |
| WS-EDIT-DATE-DD |  | X(2) | text, 2 characters | string | VARCHAR(2) |  |
| WS-EDIT-DATE-DD-N |  | 9(2) | unsigned integer, 2 digits (zoned decimal) | int | INTEGER | redefines WS-EDIT-DATE-DD; WS-VALID-DAY = 1; WS-DAY-31 = 31; WS-DAY-30 = 30; WS-DAY-29 = 29; WS-VALID-FEB-DAY = 1 |

Record `WS-EDIT-DATE-CCYYMMDD-N`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-EDIT-DATE-CCYYMMDD-N |  | 9(8) | unsigned integer, 8 digits (zoned decimal) | int | INTEGER | redefines WS-EDIT-DATE-CCYYMMDD |

Record `WS-EDIT-DATE-BINARY`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-EDIT-DATE-BINARY |  | S9(9) BINARY | signed integer, 9 digits (binary) | int | INTEGER |  |

Record `WS-CURRENT-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-CURRENT-DATE-YYYYMMDD |  | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| WS-CURRENT-DATE-YYYYMMDD-N |  | 9(8) | unsigned integer, 8 digits (zoned decimal) | int | INTEGER | redefines WS-CURRENT-DATE-YYYYMMDD |
| WS-CURRENT-DATE-BINARY |  | S9(9) BINARY | signed integer, 9 digits (binary) | int | INTEGER |  |

Record `WS-EDIT-DATE-FLGS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-EDIT-YEAR-FLG |  | X(01) | text, 1 character | string | VARCHAR(1) | FLG-YEAR-ISVALID = ; FLG-YEAR-NOT-OK = 0; FLG-YEAR-BLANK = B |
| WS-EDIT-MONTH |  | X(01) | text, 1 character | string | VARCHAR(1) | FLG-MONTH-ISVALID = ; FLG-MONTH-NOT-OK = 0; FLG-MONTH-BLANK = B |
| WS-EDIT-DAY |  | X(01) | text, 1 character | string | VARCHAR(1) | FLG-DAY-ISVALID = ; FLG-DAY-NOT-OK = 0; FLG-DAY-BLANK = B |

Record `WS-DATE-FORMAT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-DATE-FORMAT |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |

Record `WS-DATE-VALIDATION-RESULT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| WS-SEVERITY |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| WS-SEVERITY-N |  | 9(4) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER | redefines WS-SEVERITY |
| FILLER |  | X(11) | text, 11 characters | string | VARCHAR(11) |  |
| WS-MSG-NO |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| WS-MSG-NO-N |  | 9(4) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER | redefines WS-MSG-NO |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| WS-RESULT |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(09) | text, 9 characters | string | VARCHAR(9) |  |
| WS-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| WS-DATE-FMT |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |

#### CUSTREC

Source: `app/cpy/CUSTREC.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYYMMDD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

#### CVACT01Y

Source: `app/cpy/CVACT01Y.cpy`.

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

#### CVACT02Y

Source: `app/cpy/CVACT02Y.cpy`.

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

#### CVACT03Y

Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |

#### CVCRD01Y

Source: `app/cpy/CVCRD01Y.cpy`.

Record `CC-WORK-AREAS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CC-WORK-AREA |  |  | group |  |  |  |
| CCARD-AID | CC-WORK-AREA | X(5) | text, 5 characters | string | VARCHAR(5) | CCARD-AID-ENTER = ENTER; CCARD-AID-CLEAR = CLEAR; CCARD-AID-PA1 = PA1 ; CCARD-AID-PA2 = PA2 ; CCARD-AID-PFK01 = PFK01; CCARD-AID-PFK02 = PFK02; CCARD-AID-PFK03 = PFK03; CCARD-AID-PFK04 = PFK04; CCARD-AID-PFK05 = PFK05; CCARD-AID-PFK06 = PFK06; CCARD-AID-PFK07 = PFK07; CCARD-AID-PFK08 = PFK08; CCARD-AID-PFK09 = PFK09; CCARD-AID-PFK10 = PFK10; CCARD-AID-PFK11 = PFK11; CCARD-AID-PFK12 = PFK12 |
| CCARD-NEXT-PROG | CC-WORK-AREA | X(8) | text, 8 characters | string | VARCHAR(8) |  |
| CCARD-NEXT-MAPSET | CC-WORK-AREA | X(7) | text, 7 characters | string | VARCHAR(7) |  |
| CCARD-NEXT-MAP | CC-WORK-AREA | X(7) | text, 7 characters | string | VARCHAR(7) |  |
| CCARD-ERROR-MSG | CC-WORK-AREA | X(75) | text, 75 characters | string | VARCHAR(75) |  |
| CCARD-RETURN-MSG | CC-WORK-AREA | X(75) | text, 75 characters | string | VARCHAR(75) | CCARD-RETURN-MSG-OFF = |
| CC-ACCT-ID | CC-WORK-AREA | X(11) | text, 11 characters | string | VARCHAR(11) |  |
| CC-ACCT-ID-N | CC-WORK-AREA | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT | redefines CC-ACCT-ID |
| CC-CARD-NUM | CC-WORK-AREA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| CC-CARD-NUM-N | CC-WORK-AREA | 9(16) | unsigned integer, 16 digits (zoned decimal) | long | BIGINT | redefines CC-CARD-NUM |
| CC-CUST-ID | CC-WORK-AREA | X(09) | text, 9 characters | string | VARCHAR(9) |  |
| CC-CUST-ID-N | CC-WORK-AREA | 9(9) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER | redefines CC-CUST-ID |

#### CVCUS01Y

Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(168) | text, 168 characters | string | VARCHAR(168) |  |

#### CVEXPORT

Source: `app/cpy/CVEXPORT.cpy`.

Record `EXPORT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| EXPORT-REC-TYPE |  | X(1) | text, 1 character | string | VARCHAR(1) |  |
| EXPORT-TIMESTAMP |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| EXPORT-TIMESTAMP-R |  |  | group |  |  | redefines EXPORT-TIMESTAMP |
| EXPORT-DATE | EXPORT-TIMESTAMP-R | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXPORT-DATE-TIME-SEP | EXPORT-TIMESTAMP-R | X(1) | text, 1 character | string | VARCHAR(1) |  |
| EXPORT-TIME | EXPORT-TIMESTAMP-R | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| EXPORT-SEQUENCE-NUM |  | 9(9) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXPORT-BRANCH-ID |  | X(4) | text, 4 characters | string | VARCHAR(4) |  |
| EXPORT-REGION-CODE |  | X(5) | text, 5 characters | string | VARCHAR(5) |  |
| EXPORT-RECORD-DATA |  | X(460) | text, 460 characters | string | VARCHAR(460) |  |
| EXPORT-CUSTOMER-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CUST-ID | EXPORT-CUSTOMER-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXP-CUST-FIRST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-MIDDLE-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-LAST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters | string | VARCHAR(25) |  |
| EXP-CUST-ADDR-LINES | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 3 |
| EXP-CUST-ADDR-LINE | EXPORT-CUSTOMER-DATA/EXP-CUST-ADDR-LINES | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-CUST-ADDR-STATE-CD | EXPORT-CUSTOMER-DATA | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| EXP-CUST-ADDR-COUNTRY-CD | EXPORT-CUSTOMER-DATA | X(03) | text, 3 characters | string | VARCHAR(3) |  |
| EXP-CUST-ADDR-ZIP | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-PHONE-NUMS | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 2 |
| EXP-CUST-PHONE-NUM | EXPORT-CUSTOMER-DATA/EXP-CUST-PHONE-NUMS | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| EXP-CUST-SSN | EXPORT-CUSTOMER-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| EXP-CUST-GOVT-ISSUED-ID | EXPORT-CUSTOMER-DATA | X(20) | text, 20 characters | string | VARCHAR(20) |  |
| EXP-CUST-DOB-YYYY-MM-DD | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-EFT-ACCOUNT-ID | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CUST-PRI-CARD-HOLDER-IND | EXPORT-CUSTOMER-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| EXP-CUST-FICO-CREDIT-SCORE | EXPORT-CUSTOMER-DATA | 9(03) COMP-3 | unsigned integer, 3 digits (packed decimal) | int | INTEGER |  |
| FILLER | EXPORT-CUSTOMER-DATA | X(134) | text, 134 characters | string | VARCHAR(134) |  |
| EXPORT-ACCOUNT-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-ACCT-ID | EXPORT-ACCOUNT-DATA | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| EXP-ACCT-ACTIVE-STATUS | EXPORT-ACCOUNT-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| EXP-ACCT-CURR-BAL | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CASH-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-OPEN-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-EXPIRAION-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-REISSUE-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-CURR-CYC-CREDIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-CURR-CYC-DEBIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP | signed decimal, 10 integer and 2 fraction digits (binary) | decimal | NUMERIC(12,2) |  |
| EXP-ACCT-ADDR-ZIP | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-ACCT-GROUP-ID | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER | EXPORT-ACCOUNT-DATA | X(352) | text, 352 characters | string | VARCHAR(352) |  |
| EXPORT-TRANSACTION-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-TRAN-ID | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-TRAN-TYPE-CD | EXPORT-TRANSACTION-DATA | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| EXP-TRAN-CAT-CD | EXPORT-TRANSACTION-DATA | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| EXP-TRAN-SOURCE | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-TRAN-DESC | EXPORT-TRANSACTION-DATA | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| EXP-TRAN-AMT | EXPORT-TRANSACTION-DATA | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) | decimal | NUMERIC(11,2) |  |
| EXP-TRAN-MERCHANT-ID | EXPORT-TRANSACTION-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) | int | INTEGER |  |
| EXP-TRAN-MERCHANT-NAME | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-TRAN-MERCHANT-CITY | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-TRAN-MERCHANT-ZIP | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-TRAN-CARD-NUM | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-TRAN-ORIG-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| EXP-TRAN-PROC-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER | EXPORT-TRANSACTION-DATA | X(140) | text, 140 characters | string | VARCHAR(140) |  |
| EXPORT-CARD-XREF-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-XREF-CARD-NUM | EXPORT-CARD-XREF-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-XREF-CUST-ID | EXPORT-CARD-XREF-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| EXP-XREF-ACCT-ID | EXPORT-CARD-XREF-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) | long | BIGINT |  |
| FILLER | EXPORT-CARD-XREF-DATA | X(427) | text, 427 characters | string | VARCHAR(427) |  |
| EXPORT-CARD-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CARD-NUM | EXPORT-CARD-DATA | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| EXP-CARD-ACCT-ID | EXPORT-CARD-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) | long | BIGINT |  |
| EXP-CARD-CVV-CD | EXPORT-CARD-DATA | 9(03) COMP | unsigned integer, 3 digits (binary) | int | INTEGER |  |
| EXP-CARD-EMBOSSED-NAME | EXPORT-CARD-DATA | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| EXP-CARD-EXPIRAION-DATE | EXPORT-CARD-DATA | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| EXP-CARD-ACTIVE-STATUS | EXPORT-CARD-DATA | X(01) | text, 1 character | string | VARCHAR(1) |  |
| FILLER | EXPORT-CARD-DATA | X(373) | text, 373 characters | string | VARCHAR(373) |  |

#### CVTRA01Y

Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| FILLER |  | X(22) | text, 22 characters | string | VARCHAR(22) |  |

#### CVTRA02Y

Source: `app/cpy/CVTRA02Y.cpy`.

Record `DIS-GROUP-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DIS-GROUP-KEY |  |  | group |  |  |  |
| DIS-ACCT-GROUP-ID | DIS-GROUP-KEY | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DIS-TRAN-TYPE-CD | DIS-GROUP-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| DIS-TRAN-CAT-CD | DIS-GROUP-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| DIS-INT-RATE |  | S9(04)V99 | signed decimal, 4 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(6,2) |  |
| FILLER |  | X(28) | text, 28 characters | string | VARCHAR(28) |  |

#### CVTRA03Y

Source: `app/cpy/CVTRA03Y.cpy`.

Record `TRAN-TYPE-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-TYPE |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-TYPE-DESC |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| FILLER |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |

#### CVTRA04Y

Source: `app/cpy/CVTRA04Y.cpy`.

Record `TRAN-CAT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRAN-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| TRAN-CAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| TRAN-CAT-TYPE-DESC |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| FILLER |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |

#### CVTRA05Y

Source: `app/cpy/CVTRA05Y.cpy`.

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

#### CVTRA06Y

Source: `app/cpy/CVTRA06Y.cpy`.

Record `DALYTRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DALYTRAN-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| DALYTRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-DESC |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |
| DALYTRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(11,2) |  |
| DALYTRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) | int | INTEGER |  |
| DALYTRAN-MERCHANT-NAME |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-CITY |  | X(50) | text, 50 characters | string | VARCHAR(50) |  |
| DALYTRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| DALYTRAN-CARD-NUM |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| DALYTRAN-ORIG-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| DALYTRAN-PROC-TS |  | X(26) | text, 26 characters | string | VARCHAR(26) |  |
| FILLER |  | X(20) | text, 20 characters | string | VARCHAR(20) |  |

#### CVTRA07Y

Source: `app/cpy/CVTRA07Y.cpy`.

Record `REPORT-NAME-HEADER`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| REPT-SHORT-NAME |  | X(38) | text, 38 characters | string | VARCHAR(38) |  |
| REPT-LONG-NAME |  | X(41) | text, 41 characters | string | VARCHAR(41) |  |
| REPT-DATE-HEADER |  | X(12) | text, 12 characters | string | VARCHAR(12) |  |
| REPT-START-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| REPT-END-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |

Record `TRANSACTION-DETAIL-REPORT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-REPORT-TRANS-ID |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| TRAN-REPORT-ACCOUNT-ID |  | X(11) | text, 11 characters | string | VARCHAR(11) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| TRAN-REPORT-TYPE-CD |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| TRAN-REPORT-TYPE-DESC |  | X(15) | text, 15 characters | string | VARCHAR(15) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| TRAN-REPORT-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) | int | INTEGER |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| TRAN-REPORT-CAT-DESC |  | X(29) | text, 29 characters | string | VARCHAR(29) |  |
| FILLER |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| TRAN-REPORT-SOURCE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| TRAN-REPORT-AMT |  | -ZZZ,ZZZ,ZZZ.ZZ | formatted text, 15 characters (a number shown with 11 digits) | string | VARCHAR(15) |  |
| FILLER |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |

Record `TRANSACTION-HEADER-1`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(17) | text, 17 characters | string | VARCHAR(17) |  |
| FILLER |  | X(12) | text, 12 characters | string | VARCHAR(12) |  |
| FILLER |  | X(19) | text, 19 characters | string | VARCHAR(19) |  |
| FILLER |  | X(35) | text, 35 characters | string | VARCHAR(35) |  |
| FILLER |  | X(14) | text, 14 characters | string | VARCHAR(14) |  |
| FILLER |  | X | text, 1 character | string | VARCHAR(1) |  |
| FILLER |  | X(16) | text, 16 characters | string | VARCHAR(16) |  |

Record `TRANSACTION-HEADER-2`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRANSACTION-HEADER-2 |  | X(133) | text, 133 characters | string | VARCHAR(133) |  |

Record `REPORT-PAGE-TOTALS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(11) | text, 11 characters | string | VARCHAR(11) |  |
| FILLER |  | X(86) | text, 86 characters | string | VARCHAR(86) |  |
| REPT-PAGE-TOTAL |  | +ZZZ,ZZZ,ZZZ.ZZ | formatted text, 15 characters (a number shown with 11 digits) | string | VARCHAR(15) |  |

Record `REPORT-ACCOUNT-TOTALS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(13) | text, 13 characters | string | VARCHAR(13) |  |
| FILLER |  | X(84) | text, 84 characters | string | VARCHAR(84) |  |
| REPT-ACCOUNT-TOTAL |  | +ZZZ,ZZZ,ZZZ.ZZ | formatted text, 15 characters (a number shown with 11 digits) | string | VARCHAR(15) |  |

Record `REPORT-GRAND-TOTALS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(11) | text, 11 characters | string | VARCHAR(11) |  |
| FILLER |  | X(86) | text, 86 characters | string | VARCHAR(86) |  |
| REPT-GRAND-TOTAL |  | +ZZZ,ZZZ,ZZZ.ZZ | formatted text, 15 characters (a number shown with 11 digits) | string | VARCHAR(15) |  |

#### IMSFUNCS

Source: `app/app-authorization-ims-db2-mq/cpy/IMSFUNCS.cpy`.

Record `FUNC-CODES`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FUNC-GU |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-GHU |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-GN |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-GHN |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-GNP |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-GHNP |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-REPL |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-ISRT |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FUNC-DLET |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| PARMCOUNT |  | S9(05) COMP-5 | signed integer, 5 digits (native binary) | int | INTEGER |  |

#### PADFLPCB

Source: `app/app-authorization-ims-db2-mq/cpy/PADFLPCB.CPY`.

Record `PADFLPCB`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PADFL-DBDNAME |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| PADFL-SEG-LEVEL |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| PADFL-PCB-STATUS |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| PADFL-PCB-PROCOPT |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FILLER |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PADFL-SEG-NAME |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| PADFL-KEYFB-NAME |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PADFL-NUM-SENSEGS |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PADFL-KEYFB |  | X(255) | text, 255 characters | string | VARCHAR(255) |  |

#### PASFLPCB

Source: `app/app-authorization-ims-db2-mq/cpy/PASFLPCB.CPY`.

Record `PASFLPCB`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PASFL-DBDNAME |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| PASFL-SEG-LEVEL |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| PASFL-PCB-STATUS |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| PASFL-PCB-PROCOPT |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FILLER |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PASFL-SEG-NAME |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| PASFL-KEYFB-NAME |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PASFL-NUM-SENSEGS |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PASFL-KEYFB |  | X(100) | text, 100 characters | string | VARCHAR(100) |  |

#### PAUTBPCB

Source: `app/app-authorization-ims-db2-mq/cpy/PAUTBPCB.CPY`.

Record `PAUTBPCB`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PAUT-DBDNAME |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| PAUT-SEG-LEVEL |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| PAUT-PCB-STATUS |  | X(02) | text, 2 characters | string | VARCHAR(2) |  |
| PAUT-PCB-PROCOPT |  | X(04) | text, 4 characters | string | VARCHAR(4) |  |
| FILLER |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PAUT-SEG-NAME |  | X(08) | text, 8 characters | string | VARCHAR(8) |  |
| PAUT-KEYFB-NAME |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PAUT-NUM-SENSEGS |  | S9(05) COMP | signed integer, 5 digits (binary) | int | INTEGER |  |
| PAUT-KEYFB |  | X(255) | text, 255 characters | string | VARCHAR(255) |  |

#### TRANSACTION_TYPE

Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters | string | VARCHAR(2) |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters | string | VARCHAR(4) |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters | string | VARCHAR(50) |  |

Host variables: copybook DCLTRCAT, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.
