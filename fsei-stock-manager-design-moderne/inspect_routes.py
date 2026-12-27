import glob
print("=== ROUTES IN main.py ===")
with open("main.py", "r", encoding="utf-8", errors="replace") as f:
    for i, line in enumerate(f, 1):
        if "@app." in line or "page ==" in line or "LABELS" in line:
            print(f"{i}: {line.rstrip()}")
print("\n=== TEMPLATES ===")
print(glob.glob("templates/**/*.*", recursive=True) + glob.glob("templates/*.*"))
