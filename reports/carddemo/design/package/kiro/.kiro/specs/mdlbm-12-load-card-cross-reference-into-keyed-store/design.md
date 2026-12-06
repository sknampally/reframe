# Design: Load card cross-reference into keyed store (MDLBM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds MDLBM-C04 Index the card cross-reference by account**, which only move or prepare data for this capability: their business needs are built here.

## Overview

Rebuilds the card cross-reference store, which links each card number to its customer and account, from a supplied file, along with its by-account lookup. Data administrators use it so cards can be looked up by number. It must hold exactly the links in the file, with no stale ones left over.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| MDLBM-BR-061 | Load card cross-reference into keyed store | design note | THE Card Cross-Reference Load job SHALL delete any existing keyed card cross-reference file and its alternate index, ignoring a failure because they do not exist, and define a new empty keyed file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) with a 16-character card number key and 50-byte records. | medium | app/jcl/XREFFILE.jcl:22-30, app/jcl/XREFFILE.jcl:36-52, app/jcl/XREFFILE.jcl:57-64 |
| MDLBM-BR-062 | Load card cross-reference into keyed store | design note | THE Card Cross-Reference Load job SHALL copy every card cross-reference record from the flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into the newly defined keyed card cross-reference file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), opening both datasets in shared mode. | medium | app/jcl/XREFFILE.jcl:22-30, app/jcl/XREFFILE.jcl:36-52, app/jcl/XREFFILE.jcl:57-64 |

### Worked examples

- MDLBM-BR-061: existing keyed cross-reference file = not present → The delete step ends with return code 0 and the new empty file is defined
- MDLBM-BR-062: flat file records = 50 card cross-reference records → The keyed file holds the same 50 records, found by card number

## Decision tables

None.

## Design notes

- MDLBM-BR-061: A scheduled reload job drops or truncates the cross-reference table and its account index, carrying on if they are absent, and recreates the table keyed on the 16-character card number.
- MDLBM-BR-062: Bulk-insert every record of the cross-reference source file into the new table, using shared (non-exclusive) reads of the source.

## Open questions

- SME-299: While the card cross-reference store is being loaded and its alternate index is being built, should other processes be allowed to read or update it? (Batch operations) On MDLBM-BR-062.
- SME-300: When the card cross-reference store is loaded, what should happen to records already in it? Should they be replaced or rejected as duplicates, or must the store be empty first? (Data migration) On MDLBM-BR-062.
- SME-301: If the card cross-reference load fails or is interrupted, should the alternate index build be skipped? Must the job be restartable? (Batch operations) On MDLBM-BR-062.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).