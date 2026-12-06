# Design: Load transaction types and categories into keyed files (TTRDM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job for the operations team rebuilds the transaction type and transaction category lookups from the latest reference files, so the application can look up a type by its code and a category by its type and category code. It must load every record from the files and leave nothing from the previous version behind.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-164 | Load transaction type master from flat file | design note | THE Transaction Type Reference Load SHALL first delete any existing keyed transaction type file and define a new empty one keyed on the first 2 characters (transaction type code) of each 60-character record, treating the absence of an old file as normal. | medium | app/jcl/TRANTYPE.jcl:22-28, app/jcl/TRANTYPE.jcl:33-50, app/jcl/TRANTYPE.jcl:54-62 |
| TTRDM-BR-165 | Load transaction type master from flat file | design note | THE Transaction Type Reference Load SHALL copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS, read with shared access) into the newly defined keyed transaction type file, held for exclusive use during the load. | medium | app/jcl/TRANTYPE.jcl:22-28, app/jcl/TRANTYPE.jcl:33-50, app/jcl/TRANTYPE.jcl:54-62 |
| TTRDM-BR-166 | Load transaction categories into keyed file | design note | THE Transaction Category Reference Load SHALL first delete any existing keyed transaction category file and define a new empty one keyed on the first 6 characters of each 60-character record (transaction type code and category code), treating the absence of an old file as normal. | medium | app/jcl/TRANCATG.jcl:22-28, app/jcl/TRANCATG.jcl:33-50, app/jcl/TRANCATG.jcl:54-62 |
| TTRDM-BR-167 | Load transaction categories into keyed file | design note | THE Transaction Category Reference Load SHALL copy every record of the transaction category flat file (AWS.M2.CARDDEMO.TRANCATG.PS, read with shared access) into the newly defined keyed transaction category file, held for exclusive use during the load. | medium | app/jcl/TRANCATG.jcl:22-28, app/jcl/TRANCATG.jcl:33-50, app/jcl/TRANCATG.jcl:54-62 |

### Worked examples

- TTRDM-BR-164: existing keyed type file = none → The delete step fails quietly (return code forced to 0) and a new empty keyed file AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS is defined.
- TTRDM-BR-166: existing keyed category file = none → The delete step fails quietly (return code forced to 0) and a new empty keyed file AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS is defined.
- TTRDM-BR-166: existing keyed category file = present with old categories → The old file is deleted and replaced by a new empty one before loading.

## Decision tables

None.

## Design notes

- TTRDM-BR-164: Before loading, the job clears or recreates the transaction type lookup, keyed on the 2-character type code. It treats a missing lookup as normal rather than as an error.
- TTRDM-BR-165: A bulk load copies every record of the transaction type reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes, for example inside one transaction or by swapping in a new table.
- TTRDM-BR-166: Before loading, the job clears or recreates the transaction category lookup, keyed on the type code plus category code (the first 6 characters). It treats a missing lookup as normal rather than as an error.
- TTRDM-BR-167: A bulk load copies every record of the transaction category reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes.

## Open questions

- SME-282: When transaction categories are loaded into the transaction category store, should the store be emptied first? Or should the loaded records be added to, or replace, what is already there? (Reference data owner) On TTRDM-BR-167.
- SME-283: What should happen if the transaction category load fails partway through, or finds a category whose key is already in the store? Can the load safely be run again? (Batch operations) On TTRDM-BR-167.
- SME-291: When transaction types are loaded into the existing transaction type store, what should happen when a type's key is already in the store? Should the record be replaced or kept, or should the load fail? (Reference data owner) On TTRDM-BR-165.
- SME-292: If the transaction type store does not exist, or is in use by someone else when the load starts, should the load fail, wait, or create the store? (Batch operations) On TTRDM-BR-165.
- SME-293: The flat source file and the keyed master store are both called "Transaction type file". What name should each have in the new system? (Data architecture) On TTRDM-BR-165.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).