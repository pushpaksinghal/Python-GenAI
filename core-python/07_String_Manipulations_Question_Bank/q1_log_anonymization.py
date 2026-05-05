# Problem 1: Log Anonymization Engine
# Replace email addresses and IP addresses with masked tokens.

import re

def anonymize_log(log):
    log = re.sub(r'[\w.-]+@[\w.-]+\.\w+', '[EMAIL_MASKED]', log)
    log = re.sub(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', '[IP_MASKED]', log)
    return log

log = "Error reported by user john.doe@corp.com from 192.168.0.21"
print(anonymize_log(log))
