
import re

def password_strength(password: str) -> str:
    length_error  = len(password) < 8
    upper_error   = re.search(r"[A-Z]", password) is None
    lower_error   = re.search(r"[a-z]", password) is None
    digit_error   = re.search(r"\d", password) is None
    special_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None
    score = 5 - sum([length_error, upper_error, lower_error, digit_error, special_error])
    return "Strong ✅" if score == 5 else ("Medium ⚠️" if score >= 3 else "Weak ❌")

if __name__ == "__main__":
    pwd = input("Enter your password: ")
    print("🔐 Password Strength:", password_strength(pwd))
