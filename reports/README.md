# FUTURE_CS_02 – Phishing Email Detection Report

## 1. Project Overview
This project focuses on identifying suspicious email messages using a simple Python-based rule detector.

## 2. Objective
- Identify common phishing-related words and phrases.
- Analyze email text using Python.
- Classify email messages based on detected indicators.
- Promote awareness about email security.

## 3. Tools and Technologies
- Python
- Regular Expressions (re module)
- GitHub
- Windows Command Prompt

## 4. Methodology
1. Created a Python program named email_detector.py.
2. Collected safe sample email text for testing.
3. Checked email content for predefined suspicious phrases.
4. Assigned a score based on matched phrases.
5. Displayed the classification and findings.

## 5. Test Cases

### Test Case 1: Suspicious Sample
Input:
"URGENT! Verify your account password. Click here to claim your prize."

Expected Result: Suspicious

Observed Result: Suspicious

### Test Case 2: Normal Sample
Input:
"Hello, Your college assignment submission was received successfully. Thank you."

Expected Result: No strong phishing indicators found

Observed Result: No strong phishing indicators found

## 6. Results
The program successfully processed both sample inputs and displayed the expected classifications.

## 7. Limitations
- Uses keyword-based detection only.
- May produce false positives or false negatives.
- Does not verify sender identity or actual URL destinations.
- Results should not be treated as a guarantee that an email is safe.

## 8. Security Recommendations
- Verify the sender before trusting an email.
- Avoid clicking unexpected or suspicious links.
- Never share passwords or sensitive information through unverified emails.
- Report suspicious messages to the appropriate organization.

## 9. Conclusion
This project demonstrates a basic Python-based approach to identifying common phishing indicators. It provides an educational introduction to email security and phishing awareness.
