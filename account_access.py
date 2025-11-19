class AccountAccess:
    
    RESTRICTED_PERMISSIONS = ["TRANSFER", "WITHDRAW"]
    
    AVAILABLE_PERMISSIONS = [
        "VIEW_BALANCE",
        "VIEW_TRANSACTIONS",
        "TRANSFER",
        "WITHDRAW",
        "DEPOSIT",
        "UPDATE_PROFILE",
        "CLOSE_ACCOUNT"
    ]
    
    def __init__(self):
        self.__permissions = []
    
    def get_permissions(self):
        return self.__permissions.copy()
    
    def add_permission(self, permission):
        if permission not in self.AVAILABLE_PERMISSIONS:
            raise ValueError(
                f"Invalid permission '{permission}'. "
                f"Available permissions: {', '.join(self.AVAILABLE_PERMISSIONS)}"
            )
        
        if permission in self.__permissions:
            raise ValueError(f"Permission '{permission}' already granted")
        
        self.__permissions.append(permission)
    
    def remove_permission(self, permission):
        if permission not in self.__permissions:
            raise ValueError(f"Permission '{permission}' not found")
        
        self.__permissions.remove(permission)
    
    def has_permission(self, permission):
        return permission in self.__permissions
    
    def clear_all_permissions(self):
        self.__permissions.clear()
    
    def get_permission_count(self):
        return len(self.__permissions)
    
    def is_restricted_permission(self, permission):
        return permission in self.RESTRICTED_PERMISSIONS
    
    def __str__(self):
        permissions_str = ', '.join(self.__permissions) if self.__permissions else 'None'
        return f"AccountAccess(permissions=[{permissions_str}], count={len(self.__permissions)})"
    
    def __repr__(self):
        return self.__str__()
