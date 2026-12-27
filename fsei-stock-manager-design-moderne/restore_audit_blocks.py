with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    content = f.read()
# 1) Print lines around nav loop and around audit table to confirm exact context
lines = content.splitlines()
print("=== CHECK NAV / AUDIT CONTEXT ===")
for i, ln in enumerate(lines, 1):
    if "comptes" in ln or "Journal d'audit" in ln or "for key," in ln or "nav" in ln.lower():
        if i <= 120 or "comptes" in ln or "audit" in ln.lower():
            print(f"{i}: {ln}")
