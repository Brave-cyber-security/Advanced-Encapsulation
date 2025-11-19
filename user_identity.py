import re
from datetime import datetime


class UserIdentity:
    
    VALID_STATES = ["UNVERIFIED", "PENDING", "VERIFIED"]
    
    def __init__(self, username, email, phone_number):
        self.username = username
        self.__verification_status = "UNVERIFIED"
        self._email = None
        self.__phone_number = None
        
        self.set_email(email)
        self.__set_phone_number(phone_number)
    
    def get_email(self):
        return self._email
    
    def set_email(self, new_email):
        if self.__validate_email(new_email):
            old_email = self._email
            self._email = new_email
            self.__log_state_change(f"Email changed from {old_email} to {new_email}")
        else:
            raise ValueError(f"Invalid email format: {new_email}")
    
    def get_phone_number(self):
        return self.__phone_number
    
    def __set_phone_number(self, new_phone):
        if self.__validate_phone(new_phone):
            self.__phone_number = new_phone
            self.__log_state_change(f"Phone number set to {new_phone}")
        else:
            raise ValueError(f"Invalid phone number format: {new_phone}")
    
    def get_verification_status(self):
        return self.__verification_status
    
    def request_verification(self):
        if self.__verification_status == "UNVERIFIED":
            self.__verification_status = "PENDING"
            self.__log_state_change("Verification requested: UNVERIFIED -> PENDING")
        elif self.__verification_status == "PENDING":
            raise RuntimeError("Verification already pending. Cannot request again.")
        elif self.__verification_status == "VERIFIED":
            raise RuntimeError("User already verified. Cannot request verification again.")
        else:
            raise RuntimeError(f"Invalid state: {self.__verification_status}")
    
    def verify(self):
        if self.__verification_status == "PENDING":
            self.__verification_status = "VERIFIED"
            self.__log_state_change("Verification completed: PENDING -> VERIFIED")
        elif self.__verification_status == "UNVERIFIED":
            raise RuntimeError("Cannot verify: User must request verification first.")
        elif self.__verification_status == "VERIFIED":
            raise RuntimeError("User already verified.")
        else:
            raise RuntimeError(f"Invalid state: {self.__verification_status}")
    
    def __validate_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def __validate_phone(self, phone):
        pattern = r'^\+?[0-9]{9,15}$'
        return re.match(pattern, phone) is not None
    
    def __log_state_change(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] UserIdentity Log: {message}")
    
    def __str__(self):
        return (f"UserIdentity(username='{self.username}', "
                f"email='{self._email}', "
                f"phone='{self.__phone_number}', "
                f"status='{self.__verification_status}')")
    
    def __repr__(self):
        return self.__str__()
