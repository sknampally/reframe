# Requirements: Batch file transfer and job submission (SOAA-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · System Operations and Application Administration · runs as scheduled job · risk high

## Introduction

Scheduled operations work that delivers the FTP test data to the file-transfer server and then starts a follow-on job, so that the transfer and the job chain run without anyone stepping in. The file must arrive as welcome.txt in /ftpfolder. The sign-on to the server must not expose its password.

**User story:** As an operations team member, I want batch jobs to send a dataset to the FTP server and submit follow-on jobs, so that data transfers and job chains run without manual steps.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SOAA-C05-N-01**: The system shall deliver the FTP test data as the text file welcome.txt into the folder /ftpfolder on the file-transfer server at 172.31.21.124. (restates SOAA-REQ-F-056, SOAA-REQ-F-057)
- **SOAA-C05-N-02**: The system shall sign on to the file-transfer server as user carddemousr with credentials kept securely, never written in plain text in the job. (restates SOAA-REQ-N-002)
- **SOAA-C05-N-03**: The system shall start the stored follow-on job INTRDRJ2, unchanged, as a new job. (restates SOAA-REQ-F-058)

## Requirements

### Requirement 1: SOAA-REQ-F-056 (design note)

**Business need (SOAA-C05-N-01):** The system shall deliver the FTP test data as the text file welcome.txt into the folder /ftpfolder on the file-transfer server at 172.31.21.124.

**As built today:** The system shall log on to the FTP server at 172.31.21.124 as user carddemousr, switch to text (ASCII) transfer, list the current folder and its contents, and change to the remote folder /ftpfolder.

#### Acceptance criteria

1. The system shall log on to the FTP server at 172.31.21.124 as user carddemousr, switch to text (ASCII) transfer, list the current folder and its contents, and change to the remote folder /ftpfolder. (rules SOAA-BR-057)
2. GIVEN FTP server: 172.31.21.124; User: carddemousr WHEN the Outbound File Delivery processes these inputs THEN The session is opened in ASCII mode and positioned in /ftpfolder (SOAA-C05-AC-01; SOAA-BR-057)

### Requirement 2: SOAA-REQ-F-057 (side effect)

**Business need (SOAA-C05-N-01):** The system shall deliver the FTP test data as the text file welcome.txt into the folder /ftpfolder on the file-transfer server at 172.31.21.124.

**As built today:** While the session is in the remote folder /ftpfolder, the system shall send the mainframe dataset 'AWS.M2.CARDEMO.FTP.TEST' to the server as the file welcome.txt and then end the session (QUIT).

#### Acceptance criteria

1. While the session is in the remote folder /ftpfolder, the system shall send the mainframe dataset 'AWS.M2.CARDEMO.FTP.TEST' to the server as the file welcome.txt and then end the session (QUIT). (rules SOAA-BR-058)
2. GIVEN A session signed on to the file-transfer server and positioned in /ftpfolder, and the FTP test data AWS.M2.CARDEMO.FTP.TEST exists WHEN The transfer step runs THEN The file welcome.txt in /ftpfolder holds the FTP test data and the session is ended (SOAA-C05-AC-04; SOAA-BR-058)

### Requirement 3: SOAA-REQ-N-002 (business rule)

**Business need (SOAA-C05-N-02):** The system shall sign on to the file-transfer server as user carddemousr with credentials kept securely, never written in plain text in the job.

**As built today:** The system shall sign on to the FTP server with a user ID and password written in plain text in the job's input (user carddemousr).

#### Acceptance criteria

1. The system shall sign on to the FTP server with a user ID and password written in plain text in the job's input (user carddemousr). (rules SOAA-BR-059)
2. GIVEN Job input lines 2 and 3: carddemousr / its password WHEN the Outbound File Delivery processes these inputs THEN Anyone who can read the job's source or its listing can see the FTP credentials (SOAA-C05-AC-02; SOAA-BR-059)

### Requirement 4: SOAA-REQ-F-058 (design note)

**Business need (SOAA-C05-N-03):** The system shall start the stored follow-on job INTRDRJ2, unchanged, as a new job.

**As built today:** The system shall copy the stored job INTRDRJ2 from the job library (AWS.M2.CARDDEMO.JCL) unchanged to the internal reader in output class A as 80-byte records, so that INTRDRJ2 is submitted as a new job.

#### Acceptance criteria

1. The system shall copy the stored job INTRDRJ2 from the job library (AWS.M2.CARDDEMO.JCL) unchanged to the internal reader in output class A as 80-byte records, so that INTRDRJ2 is submitted as a new job. (rules SOAA-BR-060)
2. GIVEN job run: INTRDRJ1 submitted; library member: AWS.M2.CARDDEMO.JCL(INTRDRJ2) WHEN the follow-on job submission step processes these inputs THEN Job INTRDRJ2 is placed on the input queue and runs as a separate job. (SOAA-C05-AC-03; SOAA-BR-060)
