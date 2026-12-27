import re
from jinja2 import Environment, FileSystemLoader
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
if len(lines) >= 266 and lines[265].strip() == "{% endif %}":
    lines.pop(265)
env = Environment(loader=FileSystemLoader("templates"))
for _ in range(50):
    try:
        env.from_string("".join(lines))
        break
    except Exception as e:
        msg = str(e)
        m = re.search(r"line (\d+)", msg)
        if not m:
            raise
        ln = int(m.group(1))
        idx = ln - 1
        if 0 <= idx < len(lines):
            cur = lines[idx].strip()
            if ("Encountered unknown tag 'endif'" in msg and "{% endif %}" in cur) or (
                "Encountered unknown tag 'endfor'" in msg and "{% endfor %}" in cur
            ):
                lines.pop(idx)
                continue
            if "looking for the following tags: 'endif'" in msg:
                lines.insert(idx, "{% endif %}\n")
                continue
        if "unexpected end of template" in msg.lower():
            lines.append("\n{% endif %}\n")
            continue
        raise
final_text = "".join(lines)
env.from_string(final_text)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(final_text)
print("OK_TEMPLATE")
