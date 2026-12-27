import glob
files = glob.glob("templates/**/*.html", recursive=True) + glob.glob("templates/*.html")
total_removed = 0
for fp in sorted(set(files)):
    with open(fp, "r", encoding="utf-8", errors="replace") as f:
        lines = f.readlines()
    new_lines = []
    for ln in lines:
        if "audit" in ln.lower() and ("href" in ln.lower() or "<a" in ln.lower() or "<li" in ln.lower() or "audit" in ln.strip().lower()):
            print(f"[{fp}] removed: {ln.strip()}")
            total_removed += 1
        else:
            new_lines.append(ln)
    if total_removed > 0:
        with open(fp, "w", encoding="utf-8") as f:
            f.writelines(new_lines)
print(f"Total removed lines: {total_removed}")
