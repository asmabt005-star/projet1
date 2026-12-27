import pymysql
conn = pymysql.connect(host="localhost", user="root", password="1234", database="fsei_stock")
cur = conn.cursor()
cur.execute("DESCRIBE reintegrations")
cols = {r[0] for r in cur.fetchall()}
print("reintegrations cols:", sorted(cols))
date_col = "date_retour" if "date_retour" in cols else "date_reintegration"
motif_col = "motif" if "motif" in cols else ("observations" if "observations" in cols else None)
with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()
html_new = html.replace("{% if user.role=='magasinier' %}", "{% if user.role in ['admin', 'magasinier'] %}")
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html_new)
print("Template updated -> admin can now see operation forms.")
with open("db_mysql_backend.py", "r", encoding="utf-8") as f:
    src = f.read()
old_ins = """        conn.execute(text(\"\"\"INSERT INTO reintegrations
            (numero,detail_decharge_id,date_retour,etat_retour,motif,saisi_par,cle_unique)
            VALUES(:num,:dt,:dd,:etat,:motif,:uid,:cle)\"\"\"),
            {"num": numero, "dt": op_date, "dd": dd_id, "etat": etat_retour,
             "motif": str(data.get("justificatif") or "")[:255] or None, "uid": uid, "cle": cle})"""
if motif_col:
    new_ins = f"""        conn.execute(text(\"\"\"INSERT INTO reintegrations
            (numero,detail_decharge_id,{date_col},etat_retour,{motif_col},saisi_par,cle_unique)
            VALUES(:num,:dd,:dt,:etat,:motif,:uid,:cle)\"\"\"),
            {{"num": numero, "dd": dd_id, "dt": op_date, "etat": etat_retour,
             "motif": str(data.get("justificatif") or "")[:255] or None, "uid": uid, "cle": cle}})"""
else:
    new_ins = f"""        conn.execute(text(\"\"\"INSERT INTO reintegrations
            (numero,detail_decharge_id,{date_col},etat_retour,saisi_par,cle_unique)
            VALUES(:num,:dd,:dt,:etat,:uid,:cle)\"\"\"),
            {{"num": numero, "dd": dd_id, "dt": op_date, "etat": etat_retour, "uid": uid, "cle": cle}})"""
if old_ins in src:
    src = src.replace(old_ins, new_ins, 1)
    with open("db_mysql_backend.py", "w", encoding="utf-8") as f:
        f.write(src)
    print("reintegrations INSERT fixed.")
else:
    print("Could not match old reintegrations INSERT block.")
