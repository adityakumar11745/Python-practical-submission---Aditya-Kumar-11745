# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 1 - Python Fundamentals, Strings & Tuples
# Question   : 1.2 - Text Forensics & Password Policy Auditor
import re
import string


def mask_token(word):
    """Mask e-mail ids and phone numbers using slicing."""
    core = word.strip(string.punctuation.replace("@", "").replace("+", ""))
    if "@" in core:
        local, _, domain = core.partition("@")
        return local[:2] + "*" * max(len(local) - 2, 1) + "@" + domain
    digits = core.replace("-", "").replace(" ", "")
    if digits.lstrip("+").isdigit() and len(digits) >= 10:
        return digits[:2] + "*" * (len(digits) - 4) + digits[-2:]
    return word


def password_score(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Mixed case (upper + lower)", pwd != pwd.lower() and pwd != pwd.upper()),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(c in string.punctuation for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    return rules, sum(1 for _, ok in rules if ok)


def main():
    text = input("Enter a multi-word paragraph:\n> ").strip()
    pwd = input("Enter a candidate password: ")

    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+(?:\s|$)", text) if s.strip()]

    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    digits = sum(c.isdigit() for c in text)
    spaces = sum(c.isspace() for c in text)
    special = len(text) - upper - lower - digits - spaces

    pals = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in words]
    masked = " ".join(mask_token(w) for w in text.split())

    print("\n" + "=" * 50)
    print("TEXT FORENSICS REPORT")
    print("=" * 50)
    print(f"Word count      : {len(words)}")
    print(f"Sentence count  : {len(sentences)}")
    print(f"Uppercase       : {upper}")
    print(f"Lowercase       : {lower}")
    print(f"Digits          : {digits}")
    print(f"Special symbols : {special}")
    print(f"Spaces          : {spaces}")
    print(f"Palindrome words: {', '.join(pals) if pals else 'None'}")
    print(f"Reversed words  : {' '.join(reversed_words)}")
    print(f"Masked preview  : {masked}")

    rules, score = password_score(pwd)
    print("\n" + "=" * 50)
    print("PASSWORD POLICY AUDIT")
    print("=" * 50)
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    main()
