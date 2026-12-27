import re
from jinja2 import Environment, FileSystemLoader
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    text = f.read()
# 1) Normalize nav loop and hide 'audit' cleanly
nav_pattern = re.compile(
    r'(\{%\s*for\s+key,\s*label\s+in\s+nav\.items\(\)\s*%\})(.*?)(\{%\s*endfor\s*%\})',
    re.DOTALL,
)
def fix_nav(m):
    for_open, body, for_close = m.group(1), m.group(2), m.group(3)
    body_clean = re.sub(r"\{%\s*if\s+key\s*!=\s*['\"]audit['\"]\s*%\}", "", body)
    body_clean = re.sub(r"\{%\s*endif\s*%\}", "", body_clean).strip()
    return (
        f"{for_open}\n"
        f"            {{% if key != 'audit' %}}\n"
        f"              {body_clean}\n"
        f"            {{% endif %}}\n"
        f"          {for_close}"
    )
text = nav_pattern.sub(fix_nav, text, count=1)
# 2) Auto-balance unclosed 'if' or stray 'endif' tags using Jinja2 compiler
env = Environment(loader=FileSystemLoader("templates"))
lines = text.splitlines(keepends=True)
for _ in range(30):
    try:
        env.from_string("".join(lines))
        break
    except Exception as e:
        msg = str(e)
        # Case A: stray endif
        m_extra = re.search(r"Encountered unknown tag 'endif'.*?line (\d+)", msg)
        if m_extra:
            ln_no = int(m_extra.group(1))
            if 1 <= ln_no <= len(lines) and "endif" in lines[ln_no - 1]:
                lines.pop(ln_no - 1)
                continue
        # Case B: unclosed if before endfor/elif/else or EOF
        m_unclosed = re.search(r"looking for the following tags: 'endif'.*?line (\d+)", msg)
        if m_unclosed:
            ln_no = int(m_unclosed.group(1))
            if 1 <= ln_no <= len(lines):
                lines.insert(ln_no - 1, "{% endif %}\n")
                continue
        if "unexpected end of template" in msg.lower() or "looking for 'endif'" in msg.lower():
            inserted = False
            for i in range(len(lines) - 1, -1, -1):
                if "</body>" in lines[i].lower() or "</html>" in lines[i].lower():
                    lines.insert(i, "{% endif %}\n")
                    inserted = True
                    break
            if not inserted:
                lines.append("\n{% endif %}\n")
            continue
        raise
final_text = "".join(lines)
env.from_string(final_text)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(final_text)
print("SUCCESS: templates/index.html fixed and verified with Jinja2!")
