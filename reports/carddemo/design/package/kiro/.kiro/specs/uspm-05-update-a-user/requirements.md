# Requirements: Update a user (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Covers the Update User screen's handling of actions it does not support, a lookup with no User ID, and a save for a User ID that is not on file. Administrators use it to keep user records correct. It must never save anything for a user who does not exist.

**User story:** As an administrator, I want to look up a user and save changes to their record, so that their security details stay correct.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C05-N-01**: The system shall answer any unsupported action on the Update User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-050)
- **USPM-C05-N-02**: The system shall require a User ID before looking a user up for update ('User ID can NOT be empty...'). (restates USPM-REQ-F-051)
- **USPM-C05-N-03**: The system shall save nothing when the administrator saves changes for a User ID that is not on file, and shall end on 'Unable to Update User...'. (restates USPM-REQ-F-052)

## Requirements

### Requirement 1: USPM-REQ-F-050 (legacy interaction)

**Business need (USPM-C05-N-01):** The system shall answer any unsupported action on the Update User screen with 'Invalid key pressed. Please see below...'.

**As built today:** If the administrator presses a key other than Enter, PF3, PF4, PF5 or PF12 on the Update User screen, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: USPM-REQ-F-051 (business rule)

**Business need (USPM-C05-N-02):** The system shall require a User ID before looking a user up for update ('User ID can NOT be empty...').

**As built today:** If the administrator asks to look up a user with User ID blank on the Update User screen, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and not read the user file.

#### Acceptance criteria

1. If the administrator asks to look up a user with User ID blank on the Update User screen, then the system shall show 'User ID can NOT be empty...' with the cursor on User ID and not read the user file. (rules USPM-BR-059)
2. GIVEN User ID: (blank); Key: Enter WHEN the Update User screen processes these inputs THEN 'User ID can NOT be empty...' is shown, cursor on User ID (USPM-C05-AC-01; USPM-BR-059) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-052 (error handling)

**Business need (USPM-C05-N-03):** The system shall save nothing when the administrator saves changes for a User ID that is not on file, and shall end on 'Unable to Update User...'.

**As built today:** If an administrator saves changes (PF5) for a User ID that is not on the user security file, then the system shall save nothing and end on the message 'Unable to Update User...', the 'User ID NOT found...' message from the lookup being replaced when the save goes ahead anyway.

#### Acceptance criteria

1. If an administrator saves changes (PF5) for a User ID that is not on the user security file, then the system shall save nothing and end on the message 'Unable to Update User...', the 'User ID NOT found...' message from the lookup being replaced when the save goes ahead anyway. (rules USPM-BR-060)
2. GIVEN User ID: NOUSER01 (not on file); First Name: Jane; Last Name: Doe; Password: PASS1234; User Type: U; Key: PF5 WHEN the User Update processes these inputs THEN Nothing is saved; the screen ends showing 'Unable to Update User...' (after 'User ID NOT found...' was sent first) (USPM-C05-AC-02; USPM-BR-060) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
