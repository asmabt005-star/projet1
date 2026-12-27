with open("main.py", "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
print("--- main.py lines 30-46 ---")
print("".join(lines[29:46]))
print("--- main.py lines 200-275 ---")
print("".join(lines[199:275]))
print("\n--- db_mysql_backend.py functions ---")
with open("db_mysql_backend.py", "r", encoding="utf-8", errors="replace") as f:
    for i, line in enumerate(f, 1):
        if line.startswith("def ") or "_SQL =" in line:
            print(f"{i}: {line.rstrip()}")
print("\n--- templates/index.html page checks ---")
with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    for i, line in enumerate(f, 1):
        if "page ==" in line or "page in" in line or "<form" in line or "table" in line.lower():
            print(f"{i}: {line.rstrip()[:120]}")
