import re
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    html = f.read()
new_html, count = re.subn(
    r'\s*<a[^>]*href=["\']/audit["\'][^>]*>.*?</a>\s*',
    '\n',
    html,
    flags=re.IGNORECASE | re.DOTALL,
)
if count == 0:
    lines = html.splitlines(keepends=True)
    filtered = [ln for ln in lines if "/audit" not in ln and ">Audit<" not in ln]
    count = len(lines) - len(filtered)
    new_html = "".join(filtered)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(new_html)
print(f"Audit link removed from nav ({count} match(es)).")
