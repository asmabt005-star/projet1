from jinja2 import Environment, FileSystemLoader
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
print("--- Around line 266 BEFORE ---")
for idx in range(max(0, 255), min(len(lines), 275)):
    print(f"{idx+1}: {lines[idx]}", end="")
# Remove orphan {% endif %} around line 266 if it has no matching {% if %}
cleaned = []
for i, ln in enumerate(lines):
    if 260 <= i <= 272 and "{% endif %}" in ln and "key != 'audit'" not in "".join(lines[max(0, i-10):i+1]):
        print(f"\nRemoved orphan endif at line {i+1}: {ln.strip()}")
        continue
    cleaned.append(ln)
text = "".join(cleaned)
env = Environment(loader=FileSystemLoader("templates"))
env.from_string(text)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(text)
print("SUCCESS: Jinja2 syntax is now 100% valid!")
