import traceback
import db_mysql_backend as db
uid = 1  # admin
cats = db.query("SELECT id, libelle, actif FROM categories")
existing = {c["libelle"] for c in cats}
for n in ("Bureau", "Informatique"):
    if n not in existing:
        db.execute("INSERT INTO categories (libelle, actif) VALUES (:n, 1)", {"n": n})
print("CATEGORIES NOW:", db.query("SELECT id, libelle, actif FROM categories"))
try:
    db.add_article(uid, "CONS-01", "Ramette Papier A4", "Bureau", "Unite", "consommable")
    print("OK -> added consommable article")
except Exception as e:
    print("add consommable note:", e)
try:
    db.add_article(uid, "DUR-01", "PC Portable Dell", "Informatique", "Unite", "durable")
    print("OK -> added durable article")
except Exception as e:
    print("add durable note:", e)
arts = db.query("SELECT id, reference, designation, type FROM articles")
print("ARTICLES NOW:", arts)
c_art = next((a["id"] for a in arts if a["type"] == "consommable"), None)
d_art = next((a["id"] for a in arts if a["type"] == "durable"), None)
if c_art:
    try:
        oid = db.op(uid, "entree", {
            "cle": "TEST-ENT-CONS-001",
            "date": "2026-12-27",
            "magasin_id": "1",
            "article_id": str(c_art),
            "qte": "20",
            "justificatif": "FAC-TEST-01",
            "prix": "1200",
            "notes": "Test entree consommable"
        })
        print("OK -> entree consommable id:", oid)
    except Exception:
        print("FAIL -> entree consommable")
        traceback.print_exc()
if d_art:
    try:
        oid = db.op(uid, "entree", {
            "cle": "TEST-ENT-DUR-001",
            "date": "2026-12-27",
            "magasin_id": "1",
            "article_id": str(d_art),
            "qte": "1",
            "justificatif": "FAC-TEST-02",
            "prix": "95000",
            "inventaire": "INV-PC-001",
            "serie": "SN-DELL-001",
            "etat": "bon",
            "notes": "Test entree durable"
        })
        print("OK -> entree durable id:", oid)
    except Exception:
        print("FAIL -> entree durable")
        traceback.print_exc()
print("\nSTOCKS:", db.query(db.STOCK_SQL))
print("EQUIPEMENTS:", db.query(db.EQ_SQL))
