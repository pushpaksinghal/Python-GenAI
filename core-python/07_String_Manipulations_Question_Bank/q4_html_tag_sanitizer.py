# Problem 4: HTML Tag Sanitizer
# Remove all tags except <b>, <i>, and <u>.

import re

def sanitize_html(html):
    allowed = {"b", "i", "u"}
    def replacer(match):
        tag = match.group(1).lower().split()[0].strip("/")
        if tag in allowed:
            return match.group(0)
        return ""
    return re.sub(r'<(/?\w[^>]*)>', replacer, html)

html = "<div><b>Bold</b><script>alert('X')</script></div>"
print(sanitize_html(html))  # Expected: <b>Bold</b>
