import re


class Validator:
    @staticmethod
    def email(email):
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))

    @staticmethod
    def url(url):
        pattern = r"^https?://[^\s]+$"
        return bool(re.match(pattern, url))

    @staticmethod
    def phone(phone):
        pattern = r"^\+?1?\d{9,15}$"
        return bool(re.match(pattern, phone))

    @staticmethod
    def ipv4(ip):
        pattern = r"^(\d{1,3}\.){3}\d{1,3}$"
        if not re.match(pattern, ip):
            return False
        parts = ip.split(".")
        return all(0 <= int(p) <= 255 for p in parts)

    @staticmethod
    def credit_card(card):
        pattern = r"^\d{13,19}$"
        return bool(re.match(pattern, card.replace(" ", "").replace("-", "")))
