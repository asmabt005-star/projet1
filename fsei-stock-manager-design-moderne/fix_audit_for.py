from jinja2 import Environment, FileSystemLoader
path = "templates/index.html"
with open(path, "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
# Remove the {% endif %} that fix_614 added before line 614 if present
lines = [ln for ln in lines if ln.strip() != "{% endif %}" or "for r in audit" in "".join(lines)]
# Restore {% for r in audit %} right before {{ r.date_op }} row if missing
out = []
for i, ln in enumerate(lines):
    if "{{ r.date_op }}" in ln:
        prev_window = "".join(lines[max(0, i-4):i])
        if "{% for r in audit %}" not in prev_window:
            out.append("                {% for r in audit %}\n")
    out.append(ln)
text = "".join(out)
env = Environment(loader=FileSystemLoader("templates"))
env.from_string(text)
with open(path, "w", encoding="utf-8") as f:
    f.write(text)
print("OK_FIXED_ALL")
