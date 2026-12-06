# Design: Back up and replicate the FTP test file (SOAA-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job copies all of the FTP test data into its backup, then copies the backup into a second copy kept for the internal-reader job. No record may be lost in either copy. Other jobs must still be able to use the files while the copies run.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-061 | Back up the FTP test file | design note | THE FTP test file backup step SHALL copy every record of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), opening both files shared so other jobs can use them during the copy. | medium | app/jcl/INTRDRJ1.JCL:6-11 |
| SOAA-BR-062 | Copy FTP test backup to internal-reader copy | design note | THE FTP test backup replication job SHALL copy every record of the FTP test backup data set (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy data set (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR), opening both in shared mode. | medium | app/jcl/INTRDRJ2.JCL:7-12, app/jcl/INTRDRJ1.JCL:14-18 |

### Worked examples

- SOAA-BR-061: FTP test file = 120 records; backup file = already exists → The 120 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.
- SOAA-BR-062: FTP test backup records = 250; Internal-reader copy = already catalogued → The 250 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR.

## Decision tables

None.

## Design notes

- SOAA-BR-061: A scheduled copy of the FTP test data into its existing backup location (for example an object-storage copy or a snapshot). It must read without exclusive locks, so other jobs can keep reading and writing both.
- SOAA-BR-062: A scheduled step that runs after the backup and copies it into the existing internal-reader copy location, also without exclusive locks.

## Open questions

- SME-252: The INTRDRJ1 job is documented as triggering another job, but only a record copy is described. Should the new flow start a downstream job, and if so, which one and under what conditions? (Batch operations team) On SOAA-BR-061.
- SME-253: When the FTP test file is backed up, should existing records in the FTP test backup file be replaced or kept alongside the new copy? (Application administration team) On SOAA-BR-061.
- SME-254: Is a backup of the FTP test file that may include other jobs' updates made during the copy acceptable, or must the new system guarantee a consistent copy taken at a single point in time? (Application administration team) On SOAA-BR-061.
- SME-256: The INTRDRJ2 job's header says it creates files for the IMS database DEMODB and its index DEMODX, but the job only copies the FTP test backup file. Should the new job do only the copy, or is creating the database files an intended function that is missing? (System operations team) On SOAA-BR-062.
- SME-257: When the FTP test backup is copied into the FTP backup internal-reader file, should existing records in that file be replaced or kept? (System operations team) On SOAA-BR-062.
- SME-258: May another job read the FTP backup internal-reader file while it is only partly written, or must the new job protect readers from a partial copy? (System operations team) On SOAA-BR-062.
- DEF-112: Is this intended? The job's header comment says it creates the physical VSAM file for IMS DEMODB and index DEMODX, but the job only copies the FTP test backup. The comment looks copied from another job and doesn't match what the job does. (Subject-matter expert) On SOAA-BR-062.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).