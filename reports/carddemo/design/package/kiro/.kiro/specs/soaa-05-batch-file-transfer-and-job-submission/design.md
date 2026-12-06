# Design: Batch file transfer and job submission (SOAA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Scheduled operations work that delivers the FTP test data to the file-transfer server and then starts a follow-on job, so that the transfer and the job chain run without anyone stepping in. The file must arrive as welcome.txt in /ftpfolder. The sign-on to the server must not expose its password.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SOAA-BR-057 | Send test dataset to remote folder | design note | THE Outbound File Delivery SHALL log on to the FTP server at 172.31.21.124 as user carddemousr, switch to text (ASCII) transfer, list the current folder and its contents, and change to the remote folder /ftpfolder. | medium | app/jcl/FTPJCL.JCL:30-41, app/jcl/FTPJCL.JCL:22-28, app/jcl/INTRDRJ1.JCL:8 |
| SOAA-BR-058 | Send test dataset to remote folder | side effect | WHEN the session is in the remote folder /ftpfolder, THE Outbound File Delivery SHALL send the mainframe dataset 'AWS.M2.CARDEMO.FTP.TEST' to the server as the file welcome.txt and then end the session (QUIT). | medium | app/jcl/FTPJCL.JCL:30-41, app/jcl/FTPJCL.JCL:22-28, app/jcl/INTRDRJ1.JCL:8 |
| SOAA-BR-059 | Send test dataset to remote folder | business rule | THE Outbound File Delivery SHALL sign on to the FTP server with a user ID and password written in plain text in the job's input (user carddemousr). | medium | app/jcl/FTPJCL.JCL:30-41, app/jcl/FTPJCL.JCL:22-28, app/jcl/INTRDRJ1.JCL:8 |
| SOAA-BR-060 | Submit the follow-on job for execution | design note | THE follow-on job submission step SHALL copy the stored job INTRDRJ2 from the job library (AWS.M2.CARDDEMO.JCL) unchanged to the internal reader in output class A as 80-byte records, so that INTRDRJ2 is submitted as a new job. | medium | app/jcl/INTRDRJ1.JCL:14-18, app/jcl/INTRDRJ2.JCL:1-13 |

### Worked examples

- SOAA-BR-057: FTP server = 172.31.21.124; User = carddemousr → The session is opened in ASCII mode and positioned in /ftpfolder
- SOAA-BR-059: Job input lines 2 and 3 = carddemousr / its password → Anyone who can read the job's source or its listing can see the FTP credentials
- SOAA-BR-060: job run = INTRDRJ1 submitted; library member = AWS.M2.CARDDEMO.JCL(INTRDRJ2) → Job INTRDRJ2 is placed on the input queue and runs as a separate job.

## Decision tables

None.

## Design notes

- SOAA-BR-057: A scheduled outbound file-transfer step: connect to the configured server (172.31.21.124) as carddemousr using credentials from a secret store, transfer in text mode and change to /ftpfolder. The server address, user and folder come from configuration. Listing the remote folder is diagnostic only.
- SOAA-BR-060: Start the follow-on job INTRDRJ2 by having the scheduler trigger it as a dependent job after this one, instead of copying job text to a reader.

## Open questions

- SME-248: How should the file transfer to the remote server open its session, authenticate, select the folder /ftpfolder, and manage its credentials? (System operations / security team) On SOAA-BR-059.
- SME-249: If the remote session cannot be opened, the folder cannot be selected, or the send of welcome.txt fails, what should happen: retry, alert, or fail the job? (System operations team) On SOAA-BR-059.
- SME-250: On repeated runs, should an existing welcome.txt in /ftpfolder be overwritten or kept? (Receiving system owner) On SOAA-BR-059.
- SME-251: Is the test-file transfer to the remote folder needed in the new system, or does it exist only to test connectivity? (Application administration team) On SOAA-BR-059.
- SME-255: The follow-on job is submitted under output class A. What class, queue or schedule should submitted jobs use on the new platform? (Batch operations team) On SOAA-BR-060.
- DEF-113: Confirm this is deliberate: The FTP password is held in plain text in the job input, and the header says the job receives a file although the PUT command sends one. (Subject-matter expert) On SOAA-BR-059.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).