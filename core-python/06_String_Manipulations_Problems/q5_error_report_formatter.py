# Problem 5: Error Report Formatter
# Convert raw error logs into a formatted, human-readable summary.

def format_error_log(raw_log):
    lines = raw_log.strip().split("\n")
    formatted = []
    for line in lines:
        line = line.strip()
        if line.lower().startswith("error"):
            parts = line.split(":", 1)
            location = parts[0].replace("ERROR at ", "").strip()
            msg = parts[1].strip() if len(parts) > 1 else ""
            formatted.append(f"Error: {location} - {msg}")
        elif line.lower().startswith("warning"):
            parts = line.split(":", 1)
            location = parts[0].replace("WARNING at ", "").strip()
            msg = parts[1].strip() if len(parts) > 1 else ""
            formatted.append(f"Warning: {location} - {msg}")
    return "\n".join(formatted)

raw = "ERROR at line12: missing ; \nWARNING at line15: unused variable"
print(format_error_log(raw))
