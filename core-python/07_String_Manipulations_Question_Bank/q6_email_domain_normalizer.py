# Problem 6: Email Domain Normalizer
# Normalize all email domains to lowercase and trim trailing spaces.

def normalize_emails(email_list):
    return [email.strip().lower() for email in email_list]

emails = ["Alex@Corp.COM ", "sam@corp.com", "neha@Corp.com"]
print(normalize_emails(emails))
