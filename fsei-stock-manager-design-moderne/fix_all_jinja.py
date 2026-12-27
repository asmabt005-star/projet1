import re
from jinja2 import Environment, FileSystemLoader
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    text = f.read()
# 1) Fix nav loop cleanly: hide 'audit' without leaving orphan tags
nav_pattern = re.compile(
    r'(\{%\s*for\s+key,\s*label\s+in\s+nav\.items\(\)\s*%\})(.*?)(\{%\s*endfor\s*%\})',
    re.DOTALL,
)
def fix_nav(m):
    for_open, body, for_close = m.group(1), m.group(2), m.group(3)
    # Remove any old key != 'audit' or orphan endif inside nav
    body_clean = re.sub(r"\{%\s*if\s+key\s*!=\s*['\"]audit['\"]\s*%\}", "", body)
    body_clean = re.sub(r"\{%\s*endif\s*%\}", "", body_clean)
    body_clean = body_clean.strip()
    return (
        f"{for_open}\n"
        f"            {{% if key != 'audit' %}}\n"
        f"              {body_clean}\n"
        f"            {{% endif %}}\n"
        f"          {for_close}"
    )
text, n_nav = nav_pattern.subn(fix_nav, text, count=1)
print(f"Nav loop normalized ({n_nav}).")
# 2) Check all if/elif/endif and for/endfor line by line
lines = text.splitlines(keepends=True)
stack = []
for idx, ln in enumerate(lines, 1):
    for tag in re.findall(r"\{%\s*(if|elif|else|endif|for|endfor)\b[^%]*%\}", ln):
        kind = re.match(r"\{%\s*(if|elif|else|endif|for|endfor)\b", tag).group(1)
        if kind in ("if", "for"):
            stack.append((kind, idx, tag.strip()))
        elif kind == "endif":
            # pop back to nearest 'if'
            while stack and stack[-1][0] != "if":
                print(f"Unclosed '{stack[-1][0]}' opened at line {stack[-1][1]} before endif at {idx}")
                stack.pop()
            if stack and stack[-1][0] == "if":
                stack.pop()
            else:
                print(f"Extra endif at line {idx}")
        elif kind == "endfor":
            while stack and stack[-1][0] != "for":
                print(f"Unclosed '{stack[-1][0]}' opened at line {stack[-1][1]} before endfor at {idx}")
                stack.pop()
            if stack and stack[-1][0] == "for":
                stack.pop()
            else:
                print(f"Extra endfor at line {idx}")
for rem in stack:
    print(f"Still open at EOF: {rem}")
# Try compiling with Jinja2; if still unclosed 'if' at EOF, close before final endif/endfor/html
env = Environment(loader=FileSystemLoader("templates"))
while True:
    try:
        env.from_string("".join(lines))
        break
    except Exception as e:
        msg = str(e)
        print("Compile check:", msg)
        # If EOF reached while looking for endif, append {% endif %} before closing </body> or EOF
        if "unexpected end of template" in msg.lower() or "looking for 'endif'" in msg.lower():
            inserted = False
            for i in range(len(lines) - 1, -1, -1):
                if "</body>" in lines[i].lower() or "</html>" in lines[i].lower():
                    lines.insert(i, "{% endif %}\n")
                    inserted = True
                    break
            if not inserted:
                lines.append("\n{% endif %}\n")
        else:
            break
final_text = "".join(lines)
env.from_string(final_text)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(final_text)
print("ALL GOOD: templates/index.html compiled cleanly with Jinja2!")
