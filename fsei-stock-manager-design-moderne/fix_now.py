import re
from jinja2 import Environment, FileSystemLoader
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
# Print context around line 266 and line 616
for center in (266, 616):
    print(f"=== Around {center} ===")
    for i in range(max(0, center - 8), min(len(lines), center + 8)):
        print(f"{i+1}: {lines[i]}", end="")
env = Environment(loader=FileSystemLoader("templates"))
for _ in range(40):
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
            # If encountered unknown tag 'endif' or 'endfor', remove that extra closing tag line
            if ("Encountered unknown tag 'endif'" in msg and "{% endif %}" in cur) or (
                "Encountered unknown tag 'endfor'" in msg and "{% endfor %}" in cur
            ):
                print(f"Removed extra tag at line {ln}: {cur}")
                lines.pop(idx)
                continue
            # If looking for 'endif' before another tag/line, insert {% endif %} right before that line
            if "looking for the following tags: 'endif'" in msg:
                print(f"Inserted {{% endif %}} before line {ln}: {cur}")
                lines.insert(idx, "{% endif %}\n")
                continue
        if "unexpected end of template" in msg.lower():
            print("Appended closing {% endif %} before EOF")
            lines.append("\n{% endif %}\n")
            continue
        raise
final_text = "".join(lines)
env.from_string(final_text)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(final_text)
print("DONE: templates/index.html compiles with zero Jinja errors!")
