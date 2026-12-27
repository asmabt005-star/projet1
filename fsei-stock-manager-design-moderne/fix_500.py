with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    text = f.read()
# Remove the earlier injected lines if present so we can clean properly
text = text.replace("{% for key, label in nav_items %}\n          {% if key != 'audit' %}", "{% for key, label in nav_items %}")
# Also hide 'audit' cleanly inside the nav loop if nav_items exists
nav_loop = "{% for key, label in nav_items %}"
if nav_loop in text and "key != 'audit'" not in text:
    start = text.find(nav_loop)
    end = text.find("{% endfor %}", start)
    if end != -1:
        block = text[start:end]
        # Wrap the <a> tag inside an if key != 'audit'
        a_start = block.find("<a ")
        a_end = block.find("</a>", a_start)
        if a_start != -1 and a_end != -1:
            a_end += len("</a>")
            new_block = (
                block[:a_start]
                + "{% if key != 'audit' %}\n            "
                + block[a_start:a_end]
                + "\n            {% endif %}"
                + block[a_end:]
            )
            text = text[:start] + new_block + text[end:]
# Validate Jinja syntax using Flask/Jinja2 directly before saving
from jinja2 import Environment, FileSystemLoader
env = Environment(loader=FileSystemLoader("templates"))
env.from_string(text)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(text)
print("FIXED templates/index.html and verified Jinja2 syntax OK!")
