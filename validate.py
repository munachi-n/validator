import re

class Validator:
    @staticmethod
    def is_email(email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def is_url(url):
        pattern = r'https?://[^\s]+'
        return bool(re.match(pattern, url))
    
    @staticmethod
    def is_empty(value):
        return value is None or str(value).strip() == ""
    
    @staticmethod
    def min_length(value, length):
        return value is not None and len(str(value)) >= length
    
    @staticmethod
    def max_length(value, length):
        return value is not None and len(str(value)) <= length
    
    @staticmethod
    def is_numeric(value):
        try:
            float(value)
            return True
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def is_alpha(value):
        return value is not None and str(value).isalpha()
    
    @staticmethod
    def is_alphanumeric(value):
        return value is not None and str(value).isalnum()
    
    @staticmethod
    def is_phone(phone):
        pattern = r'^\+?1?\d{9,15}$'
        return bool(re.match(pattern, str(phone).replace(" ", "").replace("-", "")))
