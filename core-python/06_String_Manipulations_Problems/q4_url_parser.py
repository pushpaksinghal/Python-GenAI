# Problem 4: URL Parser
# Separate base URL and path segments from a URL string.

from urllib.parse import urlparse

def parse_url(url):
    parsed = urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"
    path = parsed.path
    return base, path

url = "https://example.com/products/item1"
base, path = parse_url(url)
print(f'Base URL: "{base}"')
print(f'Path: "{path}"')
