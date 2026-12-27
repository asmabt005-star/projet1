import pymysql, db_mysql_backend as db
conn = pymysql.connect(host="localhost", user="root", password="1234", database="fsei_stock")
cur = conn.cursor()
cur.execute("DESCRIBE reintegrations")
cols = {r[0] for r in cur.fetchall()}
print("reintegrations columns:", sorted(cols))
date_col = "r.date_retour" if "date_retour" in cols else "r.date_reintegration"
motif_col = "r.motif" if "motif" in cols else ("r.observations" if "observations" in cols else "NULL")
path = "db_mysql_backend.py"
with open(path, "r", encoding="utf-8") as f:
    src = f.read()
old_part = "DATE_FORMAT(r.date_retour,'%Y-%m-%d'),m.nom,a.reference,a.designation,1,1,\n        e.numero_inventaire,e.numero_serie,d.beneficiaire,st.nom,r.motif"
new_part = f"DATE_FORMAT({date_col},'%Y-%m-%d'),m.nom,a.reference,a.designation,1,1,\n        e.numero_inventaire,e.numero_serie,d.beneficiaire,st.nom,{motif_col}"
if old_part in src:
    src = src.replace(old_part, new_part, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(src)
    print("PATCHED db_mysql_backend.py OK")
else:
    print("PATTERN NOT FOUND, checking OP_SQL...")
res = db.query(db.OP_SQL + " ORDER BY x.date_op DESC,x.id DESC LIMIT 8")
print("OP_SQL TEST OK -> rows:", len(res))
