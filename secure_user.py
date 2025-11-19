from datetime import datetime
from user_identity import UserIdentity
from account_access import AccountAccess


class SecureUser:
    
    def __init__(self, username, email, phone_number):
        self._identity = UserIdentity(username, email, phone_number)
        self.__access = AccountAccess()
        self.__audit_log = []
        self.__log_action("SecureUser created", f"Username: {username}")
    
    def grant_permission(self, permission):
        if self.__access.is_restricted_permission(permission):
            if self._identity.get_verification_status() != "VERIFIED":
                error_msg = (
                    f"Cannot grant '{permission}' permission. "
                    f"User must be VERIFIED. Current status: "
                    f"{self._identity.get_verification_status()}"
                )
                self.__log_action("Permission grant FAILED", error_msg)
                raise RuntimeError(error_msg)
        
        try:
            self.__access.add_permission(permission)
            self.__log_action(
                "Permission granted",
                f"Permission '{permission}' granted to {self._identity.username}"
            )
        except ValueError as e:
            self.__log_action("Permission grant FAILED", str(e))
            raise
    
    def revoke_permission(self, permission):
        try:
            self.__access.remove_permission(permission)
            self.__log_action(
                "Permission revoked",
                f"Permission '{permission}' revoked from {self._identity.username}"
            )
        except ValueError as e:
            self.__log_action("Permission revoke FAILED", str(e))
            raise
    
    def has_permission(self, permission):
        return self.__access.has_permission(permission)
    
    def get_permissions(self):
        return self.__access.get_permissions()
    
    def identity_status(self):
        return {
            "username": self._identity.username,
            "email": self._identity.get_email(),
            "phone": self._identity.get_phone_number(),
            "verification_status": self._identity.get_verification_status(),
            "permissions_count": self.__access.get_permission_count()
        }
    
    def request_verification(self):
        try:
            self._identity.request_verification()
            self.__log_action(
                "Verification requested",
                f"User {self._identity.username} requested verification"
            )
        except RuntimeError as e:
            self.__log_action("Verification request FAILED", str(e))
            raise
    
    def verify_identity(self):
        try:
            self._identity.verify()
            self.__log_action(
                "Identity verified",
                f"User {self._identity.username} is now VERIFIED"
            )
        except RuntimeError as e:
            self.__log_action("Verification FAILED", str(e))
            raise
    
    def update_email(self, new_email):
        try:
            old_email = self._identity.get_email()
            self._identity.set_email(new_email)
            self.__log_action(
                "Email updated",
                f"Email changed from {old_email} to {new_email}"
            )
        except ValueError as e:
            self.__log_action("Email update FAILED", str(e))
            raise
    
    def get_audit_log(self):
        return self.__audit_log.copy()
    
    def __log_action(self, action, details):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = {
            "timestamp": timestamp,
            "action": action,
            "details": details
        }
        self.__audit_log.append(log_entry)
    
    def print_audit_log(self):
        print("\n" + "="*70)
        print(f"AUDIT LOG FOR USER: {self._identity.username}")
        print("="*70)
        
        if not self.__audit_log:
            print("No audit entries.")
        else:
            for i, entry in enumerate(self.__audit_log, 1):
                print(f"\n[{i}] {entry['timestamp']}")
                print(f"    Action: {entry['action']}")
                print(f"    Details: {entry['details']}")
        
        print("="*70 + "\n")
    
    def __str__(self):
        status = self.identity_status()
        permissions = ', '.join(self.get_permissions()) if self.get_permissions() else 'None'
        return (
            f"SecureUser(\n"
            f"  username='{status['username']}',\n"
            f"  email='{status['email']}',\n"
            f"  status='{status['verification_status']}',\n"
            f"  permissions=[{permissions}],\n"
            f"  audit_entries={len(self.__audit_log)}\n"
            f")"
        )
    
    def __repr__(self):
        return self.__str__()
