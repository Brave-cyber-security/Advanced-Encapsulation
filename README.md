# Advanced Encapsulation Assignment

## Project Overview
A fintech user identity and access control system demonstrating encapsulation, data integrity, and composition patterns in Python.

## Project Structure
```
├── user_identity.py      # User identity management with state transitions
├── account_access.py     # Permission management with encapsulation
├── secure_user.py        # Composition of identity and access control
├── main.py              # System demonstration
└── README.md
```

## Implementation Summary

### UserIdentity Class
- **Public attribute**: `username`
- **Protected attribute**: `_email` (validated)
- **Private attributes**: `__phone_number`, `__verification_status`
- **State machine**: UNVERIFIED → PENDING → VERIFIED
- Validation for email and phone formats
- Private helper methods for logging

### AccountAccess Class
- **Private attribute**: `__permissions` list
- Returns copies of data to prevent external modification
- Permission validation and duplicate prevention
- Tracks restricted permissions (TRANSFER, WITHDRAW)

### SecureUser Class
- Uses composition (HAS-A relationship)
- **Protected**: `_identity` (UserIdentity instance)
- **Private**: `__access` (AccountAccess instance), `__audit_log`
- Enforces business rules: restricted permissions require verification
- Maintains audit trail of all actions

## Running the Demo
```bash
python main.py
```

**Name Mangling**: Private attributes (`__attribute`) are name-mangled to `_ClassName__attribute` by Python, preventing direct external access.

```python
self.__verification_status = "UNVERIFIED"
user.__verification_status  # AttributeError
```

**Controlled Access**: Methods validate data and enforce rules before allowing changes.

**State Machine**: Verification states must transition in order: UNVERIFIED → PENDING → VERIFIED. Invalid transitions are blocked.

### 2. Defensive Copying

Methods return copies of internal lists to prevent external modification:

```python
def get_permissions(self):
    return self.__permissions.copy()  # Returns copy, not reference
```

This prevents external code from bypassing validation by directly modifying internal state.

### 3. Composition Over Inheritance

SecureUser uses composition (HAS-A) rather than inheritance (IS-A):

```python
class SecureUser:
    def __init__(self, username, email, phone):
        self._identity = UserIdentity(...)    # HAS-A identity
        self.__access = AccountAccess(...)    # HAS-A access control
```

Benefits:
- Independent, reusable components
- Multiple layers of encapsulation
- Business rules enforced across objects
- Easier testing and maintenance
- Reduced coupling between classes

### 4. Business Rule Enforcement

Restricted permissions (TRANSFER, WITHDRAW) can only be granted to verified users:

```python
if self.__access.is_restricted_permission(permission):
    if self._identity.get_verification_status() != "VERIFIED":
        raise RuntimeError("User must be verified")
```

### 5. Audit Trail

All actions are logged with timestamps for compliance and debugging. The audit log is also protected by defensive copying.
