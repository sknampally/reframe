# Requirements: Navigate the Delete User screen (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Defines what each action on the Delete User screen does: clear the form, go back to where the administrator came from, or cancel to the Admin menu. Administrators use it to move through deletions safely. None of these actions may delete anything.

**User story:** As an administrator, I want each key on the Delete User screen to do a defined action, so that I can clear the screen or leave it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C11-N-01**: The system shall let the administrator clear the Delete User form, including any message. (restates USPM-REQ-F-084)
- **USPM-C11-N-02**: The system shall offer Back, which returns to the screen that opened Delete User (the user list or the Admin menu), or to the Admin menu when none is recorded. (restates USPM-REQ-F-085)
- **USPM-C11-N-03**: The system shall offer Cancel, which goes to the Admin menu wherever the administrator came from. (restates USPM-REQ-F-086)
- **USPM-C11-N-04**: The system shall answer any unsupported action on Delete User with 'Invalid key pressed. Please see below...' and do nothing else. (restates USPM-REQ-F-087)

## Requirements

### Requirement 1: USPM-REQ-F-084 (legacy interaction)

**Business need (USPM-C11-N-01):** The system shall let the administrator clear the Delete User form, including any message.

**As built today:** When the administrator presses PF4 on the Delete User screen, the system shall clear the User ID, name, type and message and put the cursor on the User ID field.

#### Acceptance criteria

1. When the administrator presses PF4 on the Delete User screen, the system shall clear the User ID, name, type and message and put the cursor on the User ID field. (rules USPM-BR-098)
2. GIVEN Delete User shows USER0003 with its name, type and the message 'Press PF5 key to delete this user ...' WHEN the administrator chooses Clear THEN User ID, name, type and message are blank, focus is on User ID, and USER0003 still exists (USPM-C11-AC-01; USPM-BR-098)

### Requirement 2: USPM-REQ-F-085 (legacy interaction)

**Business need (USPM-C11-N-02):** The system shall offer Back, which returns to the screen that opened Delete User (the user list or the Admin menu), or to the Admin menu when none is recorded.

**As built today:** When the operator presses PF3 on the Delete User screen, the system shall return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded.

#### Acceptance criteria

1. When the operator presses PF3 on the Delete User screen, the system shall return to the program that opened it (the User List or the Admin Menu), or to the Admin Menu (COADM01C) if no calling program is recorded. (rules USPM-BR-099)
2. GIVEN Delete User was opened from the user list WHEN the administrator chooses Back THEN the user list is shown (USPM-C11-AC-02; USPM-BR-099)
3. GIVEN Delete User was opened with no calling screen recorded WHEN the administrator chooses Back THEN the Admin menu is shown (USPM-C11-AC-03; USPM-BR-099)

### Requirement 3: USPM-REQ-F-086 (legacy interaction)

**Business need (USPM-C11-N-03):** The system shall offer Cancel, which goes to the Admin menu wherever the administrator came from.

**As built today:** When the operator presses PF12 on the Delete User screen, the system shall go to the Admin Menu (COADM01C), whichever program opened the screen.

#### Acceptance criteria

1. When the operator presses PF12 on the Delete User screen, the system shall go to the Admin Menu (COADM01C), whichever program opened the screen. (rules USPM-BR-100)
2. GIVEN Delete User was opened from the user list WHEN the administrator chooses Cancel THEN the Admin menu is shown (USPM-C11-AC-04; USPM-BR-100)

### Requirement 4: USPM-REQ-F-087 (legacy interaction)

**Business need (USPM-C11-N-04):** The system shall answer any unsupported action on Delete User with 'Invalid key pressed. Please see below...' and do nothing else.

**As built today:** If the operator presses any key other than Enter, PF3, PF4, PF5 or PF12 on the Delete User screen, then the system shall redisplay the Delete User screen with the message 'Invalid key pressed. Please see below...' and take no other action.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.
