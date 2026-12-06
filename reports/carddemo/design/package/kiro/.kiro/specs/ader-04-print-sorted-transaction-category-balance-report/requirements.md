# Requirements: Print sorted transaction category balance report (ADER-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Data Extraction and Reporting · runs as scheduled job · risk high

## Introduction

A scheduled job that keeps a backup of every transaction category balance and prints a report of those balances, ordered by account, transaction type and category, for operations analysts to review. The report must list every balance from the backup, in exactly that order and in the fixed line layout, and must not be kept if the job fails.

**User story:** As an operations analyst, I want a backup of the category balance master and a report of its balances sorted by account, type and category, so that category balances can be reviewed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ADER-C04-N-01**: The system shall keep a new backup of all transaction category balances each time the category balance report runs, and replace the previous report with the new one. (restates ADER-REQ-F-016)
- **ADER-C04-N-02**: The system shall report every category balance from that backup in ascending order of account number, then transaction type code, then transaction category code. (restates ADER-REQ-F-017)
- **ADER-C04-N-03**: The system shall show each balance as one report line of the 11-digit account number, type code and 4-digit category code, separated by single spaces, followed by the balance as 'TTTTTTTTT.TT' without a sign, and keep the report only if the job succeeds. (restates ADER-REQ-F-018)

## Requirements

### Requirement 1: ADER-REQ-F-016 (design note)

**Business need (ADER-C04-N-01):** The system shall keep a new backup of all transaction category balances each time the category balance report runs, and replace the previous report with the new one.

**As built today:** When the category balance print job runs, the system shall first delete any earlier category balance report (AWS.M2.CARDDEMO.TCATBALF.REPT) and copy the full category balance master into a new backup generation (AWS.M2.CARDDEMO.TCATBALF.BKUP(+1)) of 50-byte records.

#### Acceptance criteria

1. When the category balance print job runs, the system shall first delete any earlier category balance report (AWS.M2.CARDDEMO.TCATBALF.REPT) and copy the full category balance master into a new backup generation (AWS.M2.CARDDEMO.TCATBALF.BKUP(+1)) of 50-byte records. (rules ADER-BR-016)
2. GIVEN existing report: AWS.M2.CARDDEMO.TCATBALF.REPT from yesterday; category balance master: 3 balance records WHEN the Transaction Category Balance Reporting processes these inputs THEN Yesterday's report is deleted and a new backup generation holding the same 3 records is created. (ADER-C04-AC-01; ADER-BR-016)

### Requirement 2: ADER-REQ-F-017 (formatting)

**Business need (ADER-C04-N-02):** The system shall report every category balance from that backup in ascending order of account number, then transaction type code, then transaction category code.

**As built today:** The system shall list the balances from the new backup generation in ascending order of account number, then transaction type code, then transaction category code.

#### Acceptance criteria

1. The system shall list the balances from the new backup generation in ascending order of account number, then transaction type code, then transaction category code. (rules ADER-BR-017)
2. GIVEN record 1: account 00000000002, type '01', category 0001; record 2: account 00000000001, type '02', category 0001; record 3: account 00000000001, type '01', category 0005 WHEN the Transaction Category Balance Reporting processes these inputs THEN The report lists account 1 type '01' cat 0005, then account 1 type '02' cat 0001, then account 2 type '01' cat 0001. (ADER-C04-AC-02; ADER-BR-017)

### Requirement 3: ADER-REQ-F-018 (formatting)

**Business need (ADER-C04-N-03):** The system shall show each balance as one report line of the 11-digit account number, type code and 4-digit category code, separated by single spaces, followed by the balance as 'TTTTTTTTT.TT' without a sign, and keep the report only if the job succeeds.

**As built today:** The system shall write each report line as the 11-digit account number, type code and 4-digit category code separated by single spaces, followed by the balance edited as 'TTTTTTTTT.TT' (no sign) and 9 trailing spaces, into a new fixed-length 40-byte report file that is kept on success and deleted if the step fails.

#### Acceptance criteria

1. The system shall write each report line as the 11-digit account number, type code and 4-digit category code separated by single spaces, followed by the balance edited as 'TTTTTTTTT.TT' (no sign) and 9 trailing spaces, into a new fixed-length 40-byte report file that is kept on success and deleted if the step fails. (rules ADER-BR-018)
2. GIVEN A category balance for account 00000000001, transaction type code '01', category code 0001 and balance 1234.56 WHEN The category balance report job runs successfully THEN The report holds a 40-character line made up of '00000000001 01 0001', then the balance edited as '000001234.56' with no sign, then 9 trailing spaces, and the report is kept (ADER-C04-AC-03; ADER-BR-018)
3. GIVEN The category balance report job is running WHEN The report-writing step fails THEN No new report is kept (ADER-C04-AC-04; ADER-BR-018)
