# Problem 8: Nested Function Pipeline
# Perform transform -> clean -> load steps using nested functions.

def pipeline(raw):
    def transform(data):
        return data.strip()

    def clean(data):
        return "_".join(data.split())

    def load(data):
        return data.upper()

    return load(clean(transform(raw)))

print(pipeline("  raw data  \n\n"))  # Expected: RAW_DATA
