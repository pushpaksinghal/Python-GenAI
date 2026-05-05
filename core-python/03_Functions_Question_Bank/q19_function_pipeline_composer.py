# Problem 19: Function Pipeline Composer
# Execute a sequence of functions, passing output from one to the next.

def compose(*functions):
    def pipeline(data):
        result = data
        for func in functions:
            result = func(result)
        return result
    return pipeline

def clean(data):   return data.strip()
def normalize(data): return data.lower()
def aggregate(data): return f"Processed: {data}"

transform = compose(clean, normalize, aggregate)
print(transform("  Raw Data  "))
