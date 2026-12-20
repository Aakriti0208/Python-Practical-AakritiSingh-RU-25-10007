# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 1 | Question: 1.2
import re

para = input("Enter a multi-word paragraph: ")
pwd = input("Enter a candidate password: ")

# ---- Text report ----
words = para.split()
sentences = [s for s in re.split(r'[.!?]+', para) if s.strip()]
print("\n=== TEXT FORENSICS REPORT ===")
print("Words     :", len(words))
print("Sentences :", len(sentences))

upper = sum(c.isupper() for c in para)
lower = sum(c.islower() for c in para)
digits = sum(c.isdigit() for c in para)
spaces = sum(c.isspace() for c in para)
special = len(para) - upper - lower - digits - spaces
print(f"Uppercase: {upper} | Lowercase: {lower} | Digits: {digits} | Special: {special} | Spaces: {spaces}")

cleaned = [w.strip(".,!?;:\"'").lower() for w in words]
palins = sorted({w for w in cleaned if len(w) > 1 and w == w[::-1]})
print("Palindrome words :", palins if palins else "None")
print("Reversed words   :", " ".join(w[::-1] for w in words))

# ---- Masking (email / phone) ----
def mask_email(m):
    e = m.group()
    name, domain = e.split("@")
    return name[0] + "*" * (len(name) - 1) + "@" + domain

def mask_phone(m):
    p = m.group()
    return "*" * (len(p) - 4) + p[-4:]

masked = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', mask_email, para)
masked = re.sub(r'\b\d{10}\b', mask_phone, masked)
print("Masked preview   :", masked)

# ---- Password audit ----
rules = {
    "Length >= 10": len(pwd) >= 10,
    "Has upper & lower case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
    "Has a digit": any(c.isdigit() for c in pwd),
    "Has a symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
    "No spaces": " " not in pwd,
}
score = 0
print("\n=== PASSWORD AUDIT ===")
for rule, ok in rules.items():
    print(f"{'PASS' if ok else 'FAIL'}  {rule}")
    score += ok
label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
print(f"Strength score: {score}/5 ({label})")
