import re

def analyze_email(email_text):
    suspicious_words = [
        "urgent",
        "verify your account",
        "password",
        "bank details",
        "click here",
        "claim your prize"
    ]

    text = email_text.lower()
    score = 0
    findings = []

    for word in suspicious_words:
        if word in text:
            score += 1
            findings.append(f"Suspicious phrase: {word}")

    if re.search(r'https?://', text):
        findings.append("Contains a URL for review")

    print("\n--- Email Analysis ---")

    if score >= 2:
        print("Classification: Suspicious")
    else:
        print("Classification: No strong phishing indicators found")

    for finding in findings:
        print("-", finding)


sample_email = """
URGENT! Verify your account password.
Click here to claim your prize.
"""

analyze_email(sample_email)
