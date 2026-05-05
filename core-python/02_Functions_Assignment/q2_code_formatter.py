# Problem 2: Code Formatter
# Print a message surrounded by 40 dashes on each side.

def format_message(message):
    border = "-" * 40
    print(f"{border}{message}{border}")

format_message("System Started")
