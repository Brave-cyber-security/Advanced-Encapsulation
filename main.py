from secure_user import SecureUser


def print_section(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)


def main():
    print("\n" + "="*70)
    print("  FINTECH USER IDENTITY & ACCESS CONTROL SYSTEM DEMO")
    print("="*70)
    
    # ========================================================================
    # SECTION 1: Creating a SecureUser
    # ========================================================================
    print_section("SECTION 1: Creating a SecureUser")
    
    user = SecureUser(
        username="john_doe",
        email="john.doe@example.com",
        phone_number="+998901234567"
    )
    
    print(f"\nUser created successfully!")
    print(user)
    print(f"\nIdentity Status: {user.identity_status()}")
    
    
    # ========================================================================
    # SECTION 2: Attempting Illegal Direct Access
    # ========================================================================
    print_section("SECTION 2: Attempting Illegal Direct Access")
    
    print("\nAttempt 1: Directly accessing private __phone_number")
    try:
        phone = user.__phone_number
        print(f"Phone: {phone}")
    except AttributeError as e:
        print(f"BLOCKED: {e}")
    
    print("\nAttempt 2: Directly accessing private __verification_status")
    try:
        status = user._identity.__verification_status
        print(f"Status: {status}")
    except AttributeError as e:
        print(f"BLOCKED: {e}")
    
    print("\nAttempt 3: Directly modifying private __permissions list")
    try:
        user.__access.__permissions.append("TRANSFER")
        print("Permissions modified!")
    except AttributeError as e:
        print(f"BLOCKED: {e}")
    
    print("\nAttempt 4: Trying to modify returned permissions list")
    permissions = user.get_permissions()
    permissions.append("HACKED_PERMISSION")
    print(f"Modified external list: {permissions}")
    print(f"Actual user permissions: {user.get_permissions()}")
    print("SAFE: Modifications don't affect internal state")
    
    
    # ========================================================================
    # SECTION 3: Granting Non-Restricted Permissions
    # ========================================================================
    print_section("SECTION 3: Granting Non-Restricted Permissions")
    
    print("\nGranting VIEW_BALANCE permission...")
    user.grant_permission("VIEW_BALANCE")
    print(f"Current permissions: {user.get_permissions()}")
    
    print("\nGranting VIEW_TRANSACTIONS permission...")
    user.grant_permission("VIEW_TRANSACTIONS")
    print(f"Current permissions: {user.get_permissions()}")
    
    print("\nGranting DEPOSIT permission...")
    user.grant_permission("DEPOSIT")
    print(f"Current permissions: {user.get_permissions()}")
    
    
    # ========================================================================
    # SECTION 4: Attempting to Grant Restricted Permissions (BEFORE Verification)
    # ========================================================================
    print_section("SECTION 4: Restricted Permissions BEFORE Verification")
    
    print(f"\nCurrent verification status: {user.identity_status()['verification_status']}")
    
    print("\nAttempt: Granting TRANSFER permission (restricted)...")
    try:
        user.grant_permission("TRANSFER")
        print("Permission granted!")
    except RuntimeError as e:
        print(f"BLOCKED: {e}")
    
    print("\nAttempt: Granting WITHDRAW permission (restricted)...")
    try:
        user.grant_permission("WITHDRAW")
        print("Permission granted!")
    except RuntimeError as e:
        print(f"BLOCKED: {e}")
    
    
    # ========================================================================
    # SECTION 5: Illegal State Transitions
    # ========================================================================
    print_section("SECTION 5: Illegal State Transitions")
    
    print(f"\nCurrent status: {user.identity_status()['verification_status']}")
    
    print("\nAttempt: Calling verify() without requesting verification first...")
    try:
        user.verify_identity()
        print("Verification completed!")
    except RuntimeError as e:
        print(f"BLOCKED: {e}")
    
    
    # ========================================================================
    # SECTION 6: Valid State Transitions
    # ========================================================================
    print_section("SECTION 6: Valid State Transitions")
    
    print("\nStep 1: Requesting verification...")
    user.request_verification()
    print(f"Status: {user.identity_status()['verification_status']}")
    
    print("\nAttempt: Requesting verification again (already PENDING)...")
    try:
        user.request_verification()
    except RuntimeError as e:
        print(f"BLOCKED: {e}")
    
    print("\nStep 2: Completing verification...")
    user.verify_identity()
    print(f"Status: {user.identity_status()['verification_status']}")
    
    print("\nAttempt: Verifying again (already VERIFIED)...")
    try:
        user.verify_identity()
    except RuntimeError as e:
        print(f"BLOCKED: {e}")
    
    
    # ========================================================================
    # SECTION 7: Granting Restricted Permissions (AFTER Verification)
    # ========================================================================
    print_section("SECTION 7: Restricted Permissions AFTER Verification")
    
    print(f"\nCurrent verification status: {user.identity_status()['verification_status']}")
    
    print("\nGranting TRANSFER permission (now allowed)...")
    user.grant_permission("TRANSFER")
    print(f"Current permissions: {user.get_permissions()}")
    
    print("\nGranting WITHDRAW permission (now allowed)...")
    user.grant_permission("WITHDRAW")
    print(f"Current permissions: {user.get_permissions()}")
    
    print("\nAttempt: Granting duplicate permission...")
    try:
        user.grant_permission("TRANSFER")
    except ValueError as e:
        print(f"BLOCKED: {e}")
    
    
    # ========================================================================
    # SECTION 8: Permission Checks
    # ========================================================================
    print_section("SECTION 8: Permission Checks")
    
    print("\nChecking if user has TRANSFER permission...")
    has_transfer = user.has_permission("TRANSFER")
    print(f"Result: {has_transfer}")
    
    print("\nChecking if user has UPDATE_PROFILE permission...")
    has_update = user.has_permission("UPDATE_PROFILE")
    print(f"Result: {has_update}")
    
    
    # ========================================================================
    # SECTION 9: Revoking Permissions
    # ========================================================================
    print_section("SECTION 9: Revoking Permissions")
    
    print(f"\nCurrent permissions: {user.get_permissions()}")
    
    print("\nRevoking DEPOSIT permission...")
    user.revoke_permission("DEPOSIT")
    print(f"Current permissions: {user.get_permissions()}")
    
    print("\nAttempt: Revoking non-existent permission...")
    try:
        user.revoke_permission("CLOSE_ACCOUNT")
    except ValueError as e:
        print(f"BLOCKED: {e}")
    
    
    # ========================================================================
    # SECTION 10: Email Update with Validation
    # ========================================================================
    print_section("SECTION 10: Email Update with Validation")
    
    print(f"\nCurrent email: {user.identity_status()['email']}")
    
    print("\nUpdating email to valid address...")
    user.update_email("john.doe.new@example.com")
    print(f"New email: {user.identity_status()['email']}")
    
    print("\nAttempt: Setting invalid email...")
    try:
        user.update_email("invalid-email-format")
    except ValueError as e:
        print(f"BLOCKED: {e}")
    
    
    # ========================================================================
    # SECTION 11: Audit Log
    # ========================================================================
    print_section("SECTION 11: Complete Audit Log")
    
    user.print_audit_log()
    
    
    # ========================================================================
    # SECTION 12: Final System State
    # ========================================================================
    print_section("SECTION 12: Final System State")
    
    print("\nFinal User State:")
    print(user)
    
    print("\nDetailed Identity Status:")
    status = user.identity_status()
    for key, value in status.items():
        print(f"   {key}: {value}")
    
    print("\nFinal Permissions:")
    for perm in user.get_permissions():
        print(f"   {perm}")
    
    
    # ========================================================================
    # SECTION 13: Creating Another User (Quick Demo)
    # ========================================================================
    print_section("SECTION 13: Creating Another User")
    
    print("\nCreating user with invalid email...")
    try:
        invalid_user = SecureUser(
            username="jane_smith",
            email="not-an-email",
            phone_number="+998901111111"
        )
    except ValueError as e:
        print(f"BLOCKED: {e}")
    
    print("\nCreating user with invalid phone...")
    try:
        invalid_user = SecureUser(
            username="jane_smith",
            email="jane@example.com",
            phone_number="123"
        )
    except ValueError as e:
        print(f"BLOCKED: {e}")
    
    print("\nCreating valid second user...")
    user2 = SecureUser(
        username="jane_smith",
        email="jane@example.com",
        phone_number="+998902345678"
    )
    print(user2)
    
    print("\n" + "="*70)
    print("  END OF DEMONSTRATION")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
