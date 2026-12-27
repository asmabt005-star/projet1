from jinja2 import Environment, FileSystemLoader
path = "templates/index.html"
with open(path, "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
print("--- Around line 614 BEFORE ---")
for i in range(max(0, 594), min(len(lines), 625)):
    print(f"{i+1}: {lines[i]}", end="")
# Insert {% endif %} right before {% endfor %} at line 614 if needed
for idx in range(len(lines)):
    if idx + 1 == 614 and "{% endfor %}" in lines[idx]:
        # Check if previous line isn't already {% endif %}
        if idx == 0 or "{% endif %}" not in lines[idx - 1]:
            lines.insert(idx, "                {% endif %}\n")
            print("\nInserted {% endif %} right before line 614's {% endfor %}.")
        break
text = "".join(lines)
env = Environment(loader=FileSystemLoader("templates"))
env.from_string(text)
with open(path, "w", encoding="utf-8") as f:
    f.write(text)
print("SUCCESS: templates/index.html compiled cleanly!")
