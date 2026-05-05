# Problem 2: Filename Formatter
# Replace spaces with underscores and convert to lowercase.

def format_filename(filename):
    return filename.replace(" ", "_").lower()

print(format_filename("My Report FINAL .txt"))  # Expected: my_report_final_.txt
