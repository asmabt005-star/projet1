from pathlib import Path
# 1. Update templates/index.html sidebar loop
tpl_path = Path("templates/index.html")
tpl = tpl_path.read_text(encoding="utf-8")
old_nav = """          {% for key, label in nav.items() %}
              <a href="/{{ key }}" class="{{ 'active' if page==key else '' }}">{{ label }}</a>
          {% endfor %}"""
new_nav = """          {% for key, label in nav.items() %}
            {% if key != 'audit' and (key != 'comptes' or user.role == 'admin') %}
              <a href="/{{ key }}" class="{{ 'active' if page==key else '' }}">{{ label }}</a>
            {% endif %}
          {% endfor %}"""
if old_nav not in tpl:
    raise RuntimeError("Could not find expected nav loop in templates/index.html")
tpl_path.write_text(tpl.replace(old_nav, new_nav, 1), encoding="utf-8")
print("Updated templates/index.html")
# 2. Update main.py to block /audit for everyone and restrict /comptes to admin only
main_path = Path("main.py")
main_src = main_path.read_text(encoding="utf-8")
old_guard = '    current = access(request, ("admin",) if page in ("comptes", "audit") else None)'
new_guard = """    if page == "audit":
        raise HTTPException(403, "Accès interdit.")
    current = access(request, ("admin",) if page == "comptes" else None)"""
if old_guard not in main_src:
    raise RuntimeError("Could not find expected access guard in main.py")
main_src = main_src.replace(old_guard, new_guard, 1)
old_post_guard = '        elif page == "comptes":'
new_post_guard = '        elif page == "comptes":\n            access(request, ("admin",))'
if old_post_guard not in main_src:
    raise RuntimeError("Could not find comptes POST branch in main.py")
main_src = main_src.replace(old_post_guard, new_post_guard, 1)
main_path.write_text(main_src, encoding="utf-8")
print("Updated main.py")
