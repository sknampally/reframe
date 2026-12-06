# Back up the transaction master (DTRB-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Daily Transaction Reporting and Backup · runs as scheduled job · risk high

## Introduction

Each scheduled run takes a complete copy of the transaction master and keeps it as a new backup version for audit and recovery, without stopping other use of the transactions. The operations team relies on it as the source for the daily transaction report. It must never leave a partial backup behind, and it must never replace the previous good backup with a failed one.

**User story:** As an operations team member, I want each run to copy the transaction master into a new backup generation, so that a complete copy of transactions is kept for audit and recovery.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **DTRB-C01-N-01**: The system shall keep, on each run, a complete and unchanged copy of every transaction as a new backup version, taken while the transactions stay available to other users. (restates DTRB-REQ-F-001, DTRB-REQ-N-001)
- **DTRB-C01-N-02**: The system shall make a new backup the current one only when the copy finishes successfully. If the copy fails, it shall discard the new backup so that no partial backup remains and the previous backup stays current. (restates DTRB-REQ-F-002, DTRB-REQ-F-003)

## Requirements

### Requirement 1: DTRB-REQ-F-001 (design note)

**Business need (DTRB-C01-N-01):** The system shall keep, on each run, a complete and unchanged copy of every transaction as a new backup version, taken while the transactions stay available to other users.

**As built today:** The system shall copy every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) unchanged into a new generation of the transaction backup (AWS.M2.CARDDEMO.TRANSACT.BKUP) of fixed-length 350-byte records.

#### Acceptance criteria

1. The system shall copy every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) unchanged into a new generation of the transaction backup (AWS.M2.CARDDEMO.TRANSACT.BKUP) of fixed-length 350-byte records. (rules DTRB-BR-001, DTRB-BR-002)
2. GIVEN job submitted: REPRTEST; transaction master records: 1,200; latest backup generation: AWS.M2.CARDDEMO.TRANSACT.BKUP.G0073V00 WHEN the Transaction Backup Test Run (job REPRTEST) processes these inputs THEN A new backup generation (G0074V00) is created holding the same 1,200 records, each 350 bytes long (DTRB-C01-AC-01; DTRB-BR-001)
3. GIVEN transaction master records: 1,250 WHEN the Transaction Master Backup processes these inputs THEN a new TRANSACT.BKUP(+1) generation holding 1,250 350-byte records is catalogued (DTRB-C01-AC-02; DTRB-BR-002)

### Requirement 2: DTRB-REQ-N-001 (design note)

**Business need (DTRB-C01-N-01):** The system shall keep, on each run, a complete and unchanged copy of every transaction as a new backup version, taken while the transactions stay available to other users.

**As built today:** The system shall read the transaction master in shared mode while taking the backup in the Transaction Backup Test Run (job REPRTEST), using the copy command 'REPRO INFILE(FILEIN) OUTFILE(FILEOUT)' from control member REPROCT in AWS.M2.CARDDEMO.CNTL, run through procedure REPROC.

#### Acceptance criteria

1. The system shall read the transaction master in shared mode while taking the backup in the Transaction Backup Test Run (job REPRTEST), using the copy command 'REPRO INFILE(FILEIN) OUTFILE(FILEOUT)' from control member REPROCT in AWS.M2.CARDDEMO.CNTL, run through procedure REPROC. (rules DTRB-BR-001)
2. GIVEN job submitted: REPRTEST; transaction master records: 1,200; latest backup generation: AWS.M2.CARDDEMO.TRANSACT.BKUP.G0073V00 WHEN the Transaction Backup Test Run (job REPRTEST) processes these inputs THEN A new backup generation (G0074V00) is created holding the same 1,200 records, each 350 bytes long (DTRB-C01-AC-01; DTRB-BR-001)

### Requirement 3: DTRB-REQ-F-002 (error handling)

**Business need (DTRB-C01-N-02):** The system shall make a new backup the current one only when the copy finishes successfully. If the copy fails, it shall discard the new backup so that no partial backup remains and the previous backup stays current.

**As built today:** When the backup copy step ends normally, the system shall keep and catalog the new backup generation.

#### Acceptance criteria

1. When the backup copy step ends normally, the system shall keep and catalog the new backup generation. (rules DTRB-BR-003, DTRB-BR-002)
2. GIVEN transaction master records: 1,250 WHEN the Transaction Master Backup processes these inputs THEN a new TRANSACT.BKUP(+1) generation holding 1,250 350-byte records is catalogued (DTRB-C01-AC-02; DTRB-BR-002)
3. GIVEN copy step outcome: ends normally WHEN the Transaction Backup Test Run processes these inputs THEN The new generation AWS.M2.CARDDEMO.TRANSACT.BKUP(+1) is cataloged and becomes the current backup (DTRB-C01-AC-04; DTRB-BR-003)

### Requirement 4: DTRB-REQ-F-003 (error handling)

**Business need (DTRB-C01-N-02):** The system shall make a new backup the current one only when the copy finishes successfully. If the copy fails, it shall discard the new backup so that no partial backup remains and the previous backup stays current.

**As built today:** If the backup copy step fails, then the system shall delete the new backup generation so that no partial backup remains.

#### Acceptance criteria

1. If the backup copy step fails, then the system shall delete the new backup generation so that no partial backup remains. (rules DTRB-BR-003, DTRB-BR-002)
2. GIVEN copy step: fails WHEN the Transaction Master Backup processes these inputs THEN the new backup generation is deleted (DTRB-C01-AC-03; DTRB-BR-002)
3. GIVEN copy step outcome: abends partway through WHEN the Transaction Backup Test Run processes these inputs THEN The partly written generation is deleted and the previous backup stays the current one (DTRB-C01-AC-05; DTRB-BR-003)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTRB-BR-001 | Back up transaction master to new generation | design note | THE Transaction Backup Test Run (job REPRTEST) SHALL copy every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), read in shared mode, into a new generation of the transaction backup (AWS.M2.CARDDEMO.TRANSACT.BKUP) of fixed-length 350-byte records, using the copy command 'REPRO INFILE(FILEIN) OUTFILE(FILEOUT)' (control member REPROCT in AWS.M2.CARDDEMO.CNTL, run through procedure REPROC). | medium | samples/jcl/REPRTEST.jcl:22-33, app/proc/REPROC.prc:21-28, app/ctl/REPROCT.ctl:15, app/app-transaction-type-db2/ctl/REPROCT.ctl:15 |
| DTRB-BR-002 | Back up the transaction master | design note | THE Transaction Master Backup SHALL copy every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) unchanged into a new generation of AWS.M2.CARDDEMO.TRANSACT.BKUP with fixed-length 350-byte records, keeping the generation on success and deleting it if the step fails. | medium | app/jcl/TRANREPT.jcl:20-33, app/proc/REPROC.prc:21-28, app/app-transaction-type-db2/ctl/REPROCT.ctl:15 |
| DTRB-BR-003 | Back up transaction master to new generation | error handling | WHEN the copy step ends normally, THE Transaction Backup Test Run SHALL catalog the new backup generation; WHEN the step fails, IT SHALL delete the new generation so no partial backup remains. | medium | samples/jcl/REPRTEST.jcl:22-33, app/proc/REPROC.prc:21-28, app/ctl/REPROCT.ctl:15, app/app-transaction-type-db2/ctl/REPROCT.ctl:15 |

### Worked examples

- DTRB-BR-001: job submitted = REPRTEST; transaction master records = 1,200; latest backup generation = AWS.M2.CARDDEMO.TRANSACT.BKUP.G0073V00 → A new backup generation (G0074V00) is created holding the same 1,200 records, each 350 bytes long
- DTRB-BR-002: transaction master records = 1,250 → a new TRANSACT.BKUP(+1) generation holding 1,250 350-byte records is catalogued
- DTRB-BR-002: copy step = fails → the new backup generation is deleted
- DTRB-BR-003: copy step outcome = ends normally → The new generation AWS.M2.CARDDEMO.TRANSACT.BKUP(+1) is cataloged and becomes the current backup
- DTRB-BR-003: copy step outcome = abends partway through → The partly written generation is deleted and the previous backup stays the current one

## Decision tables

None.

## Design notes

- DTRB-BR-001: A scheduled backup job reads every transaction as a consistent snapshot without locking out other readers or writers. It writes the snapshot to a new, numbered backup version and leaves earlier versions in place. A plain bulk export or database snapshot is enough; the new application does not need to copy the old copy-command setup.
- DTRB-BR-002: Each backup version holds every transaction field for field, with nothing filtered or changed, and its record count matches the source. Publish it atomically: write to a staging location, then promote it to the current version on success or delete it on failure. Downstream jobs must only ever see complete backups.

## Open questions

- SME-051: What defines the transaction report's period, and what happens to transactions outside it? Today the selection step uses fixed dates (2022-01-01 to 2022-07-06) while the report step reads dates from a parameter file, and the first out-of-range transaction ends the report even though input is sorted by card. Should both come from one run-date parameter, and should out-of-range transactions be skipped rather than ending the report? (Finance reporting owner) On DTRB-BR-002.
- SME-052: At the end of the transaction report, the last transaction's amount is added to the page and account totals a second time. Is this double-counting, and should it be corrected? (Finance reporting owner) On DTRB-BR-002.
- SME-053: Should the transaction report print an account total line for the last card at the end of the report? (Finance reporting owner) On DTRB-BR-002.
- SME-054: What page length and header lines does the transaction report need? (Finance reporting owner) On DTRB-BR-002.
- SME-274: Each legacy backup of the transaction master holds fixed-length 350-byte records. Must the new backup keep exactly this record layout, for example so that downstream users can still restore from it, or can it use a different format? (Data migration) On DTRB-BR-003.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
