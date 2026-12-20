
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 1
# Question Number: 1.2
# Program: Text Forensics & Password Policy Auditor

import re
import string

# Accept paragraph and password
paragraph = input("Enter a paragraph: ")
password = input("Enter a password: ")

# Count words and sentences
words = paragraph.split()
sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]

print("\n----- TEXT ANALYSIS REPORT -----")

print("Total words:", len(words))
print("Total sentences:", len(sentences))
print("Total characters:", len(paragraph))

# Character breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

# Find palindrome words
palindrome_words = []

for word in words:
    clean_word = word.strip(string.punctuation).lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome_words.append(clean_word)

print("\nPalindrome words:", palindrome_words)

# Reverse each word
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print("Reversed words:", reversed_words)

# Mask email addresses
def mask_email(match):
    email = match.group()
    username, domain = email.split("@", 1)
    return username[0] + "*" * (len(username) - 1) + "@" + domain

masked_text = re.sub(
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
    mask_email,
    paragraph
)

# Mask phone numbers
def mask_phone(match):
    number = match.group()
    digits_only = re.sub(r'\D', '', number)
    return "*" * (len(digits_only) - 4) + digits_only[-4:]

masked_text = re.sub(
    r'(?<!\w)\+?\d[\d -]{7,}\d(?!\w)',
    mask_phone,
    masked_text
)

print("\nMasked preview:", masked_text)

# Password security checking
print("\n----- PASSWORD SECURITY REPORT -----")

rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and
    any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    not any(ch.isspace() for ch in password)
]

rule_names = [
    "Length at least 10 characters",
    "Contains uppercase and lowercase letters",
    "Contains a digit",
    "Contains a special symbol",
    "Does not contain spaces"
]

score = 0

for i in range(5):
    if rules[i]:
        print(rule_names[i], ": Passed")
        score += 1
    else:
        print(rule_names[i], ": Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Moderate Password")
else:
    print("Weak Password")
