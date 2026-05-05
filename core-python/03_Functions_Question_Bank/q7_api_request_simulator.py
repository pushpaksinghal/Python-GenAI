# Problem 7: API Request Simulator with Default Params
# Simulate GET/POST requests with default parameters.

def api_call(url, method="GET", timeout=30, headers=None):
    if headers is None:
        headers = {}
    return f"Request: {method} {url} | Timeout: {timeout}s"

print(api_call("https://corp.com/api"))
