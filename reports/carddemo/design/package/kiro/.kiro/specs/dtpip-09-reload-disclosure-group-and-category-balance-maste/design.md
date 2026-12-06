# Design: Reload disclosure group and category balance masters (DTPIP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of DTPIP-C06 Calculate monthly interest per category balance.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

## Overview

Before interest is calculated, the interest rates for each disclosure group and the category balances are fully replaced from their latest source data, so the calculation reads current rates and balances. It must never leave a mix of old and new rates or balances.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| DTPIP-BR-055 | Load disclosure groups into keyed file | design note | THE Disclosure Group Master Load SHALL first delete any existing keyed disclosure group file (AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS), treating a missing file as success, and then define it again empty, keyed on the first 16 characters of each 50-character record. | medium | app/jcl/DISCGRP.jcl:22-28, app/jcl/DISCGRP.jcl:33-49, app/jcl/DISCGRP.jcl:54-61 |
| DTPIP-BR-056 | Load disclosure groups into keyed file | design note | THE Disclosure Group Master Load SHALL copy every record from the disclosure group flat file (AWS.M2.CARDDEMO.DISCGRP.PS), read under shared access, into the newly defined keyed disclosure group file, held for exclusive use during the copy. | medium | app/jcl/DISCGRP.jcl:22-28, app/jcl/DISCGRP.jcl:33-49, app/jcl/DISCGRP.jcl:54-61 |
| DTPIP-BR-057 | Load category balances into the keyed master | design note | THE Transaction Category Balance Refresh job SHALL delete any existing transaction category balance master (AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS) and recreate it empty, keyed on the first 17 bytes of 50-byte records, ignoring a 'not found' result when there is no master to delete. | medium | app/jcl/TCATBALF.jcl:22-28, app/jcl/TCATBALF.jcl:33-50, app/jcl/TCATBALF.jcl:54-61 |
| DTPIP-BR-058 | Load category balances into the keyed master | design note | THE Transaction Category Balance Refresh job SHALL copy every record of the flat category balance file (AWS.M2.CARDDEMO.TCATBALF.PS), read in shared mode, into the newly defined keyed master, which the job holds for exclusive use during the load. | medium | app/jcl/TCATBALF.jcl:22-28, app/jcl/TCATBALF.jcl:33-50, app/jcl/TCATBALF.jcl:54-61 |

### Worked examples

- DTPIP-BR-055: Keyed disclosure group file = exists from last week's run → The old file is deleted and a new empty keyed file is defined before the load
- DTPIP-BR-055: Keyed disclosure group file = does not exist → The delete fails quietly, the job carries on, and a new empty keyed file is defined
- DTPIP-BR-056: Flat file records = 51 disclosure group records → The keyed disclosure group file holds the same 51 records, retrievable by their 16-character key
- DTPIP-BR-057: existing master = present with 120 balance records → The master is deleted and redefined empty before the load, so none of the 120 old records remain.
- DTPIP-BR-057: existing master = absent → The delete fails quietly (return code forced to 0) and the job goes on to define the master.
- DTPIP-BR-058: flat file records = 50 category balance records → The keyed master holds the same 50 records after the job, and they can be looked up by account, type and category key.

## Decision tables

None.

## Design notes

- DTPIP-BR-055: Clear the disclosure group rates (an already-empty store is not an error) and keep them keyed by group, transaction type and category.
- DTPIP-BR-056: Bulk-load all disclosure group rates from the source extract in one transaction, with no other writer during the load.
- DTPIP-BR-057: Clear the category balances (an already-empty store is not an error) and keep them keyed by account, transaction type and category.
- DTPIP-BR-058: Bulk-load all category balances from the source extract in one transaction, with no other writer during the load.

## Open questions

- SME-240: When disclosure groups are loaded into the keyed store, what should happen to records already there: replace them, reject duplicates, or require an empty store? (Batch operations team) On DTPIP-BR-056.
- SME-241: Is the correct business name for this keyed store 'disclosure group' or 'discount group'? (Data architecture team) On DTPIP-BR-056.
- SME-242: If the disclosure group load fails partway through, should the records already loaded stay in the store, and must the load be safe to rerun? (Batch operations team) On DTPIP-BR-056.
- SME-279: When category balances are loaded into the category balance store, what should happen to records already in the store? Should they be replaced or merged with the new ones, or must the store be empty before the load? (Batch operations / data owner) On DTPIP-BR-058.
- SME-280: During the category balance load, a record's key may already exist in the store, or a record may fail to be written. Should the load stop, skip the record, or report it? (Batch operations / data owner) On DTPIP-BR-058.
- SME-281: If the category balance load stops partway through, should it be possible to run it again from the beginning? What recovery is expected? (Batch operations) On DTPIP-BR-058.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).