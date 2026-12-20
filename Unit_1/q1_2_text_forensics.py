# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor

PUNCT = ".,!?;:\"'()[]"


def mask_token(token):
    """Mask e-mails (a***@domain) and phone numbers (******1234) using slicing."""
    if "@" in token:
        local, domain = token.split("@", 1)
        return local[:1] + "*" * (len(local) - 1) + "@" + domain
    digits = "".join(ch for ch in token if ch.isdigit())
    if len(digits) >= 10:
        return "*" * (len(digits) - 4) + digits[-4:]
    return token


def password_report(pw):
    rules = [
        ("Length >= 10", len(pw) >= 10),
        ("Has upper & lower case", any(c.isupper() for c in pw) and any(c.islower() for c in pw)),
        ("Has a digit", any(c.isdigit() for c in pw)),
        ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in pw)),
        ("No spaces", " " not in pw),
    ]
    score = 0
    print("\n--- PASSWORD AUDIT ---")
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        score += ok
    label = ["Very Weak", "Very Weak", "Weak", "Medium", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


def main():
    text = input("Enter a paragraph: ")
    password = input("Enter a candidate password: ")

    words = [w.strip(PUNCT) for w in text.split()]
    words = [w for w in words if w]
    normalized = text.replace("!", ".").replace("?", ".")
    sentences = [s for s in normalized.split(".") if s.strip()]

    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1

    print("\n===== TEXT FORENSICS REPORT =====")
    print(f"Words      : {len(words)}")
    print(f"Sentences  : {len(sentences)}")
    print(f"Uppercase  : {upper}\nLowercase  : {lower}\nDigits     : {digits}")
    print(f"Spaces     : {spaces}\nSpecial    : {special}")

    palins = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    print(f"Palindrome words : {palins if palins else 'None'}")
    print(f"Each word reversed : {' '.join(w[::-1] for w in words)}")
    print(f"Word order reversed: {' '.join(words[::-1])}")
    print(f"First 20 chars     : {text[:20]!r}")
    print(f"Last 10 chars      : {text[-10:]!r}")
    print(f"Masked preview     : {' '.join(mask_token(t) for t in text.split())}")

    password_report(password)


if __name__ == "__main__":
    main()
