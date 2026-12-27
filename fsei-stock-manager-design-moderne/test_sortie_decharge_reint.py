import traceback
import db_mysql_backend as db
uid = 1  # admin
# 1. Test sortie consommable (qte = 4 from CONS-01 id=1, magasin=1)
try:
    sid = db.op(uid, "sortie", {
        "cle": "TEST-SORT-001",
        "date": "2026-12-27",
        "magasin_id": "1",
        "article_id": "1",
        "qte": "4",
        "beneficiaire": "Service Scolarite",
        "structure": "Scolarite",
        "justificatif": "BON-SORT-01",
        "notes": "Test sortie consommable"
    })
    print("OK -> sortie id:", sid)
except Exception:
    print("FAIL -> sortie")
    traceback.print_exc()
# 2. Test decharge durable (equipement_id = 1)
try:
    did = db.op(uid, "decharge", {
        "cle": "TEST-DECH-001",
        "date": "2026-12-27",
        "equipement_id": "1",
        "beneficiaire": "Dr. Bensaid",
        "structure": "Departement Info",
        "echeance": "2026-12-30",
        "justificatif": "DCH-TEST-01",
        "notes": "Test decharge"
    })
    print("OK -> decharge id:", did)
except Exception:
    print("FAIL -> decharge")
    traceback.print_exc()
print("\nAFFECTATIONS ACTIVES:", db.query(db.AFF_SQL + " WHERE dd.actif=1"))
affs = db.query(db.AFF_SQL + " WHERE dd.actif=1")
# 3. Test reintegration (using first active affectation id)
if affs:
    aff_id = affs[0]["id"]
    try:
        rid = db.op(uid, "reintegration", {
            "cle": "TEST-REINT-001",
            "date": "2026-12-27",
            "affectation_id": str(aff_id),
            "magasin_id": "1",
            "etat": "bon",
            "justificatif": "Retour normal",
            "notes": "Test reintegration"
        })
        print("OK -> reintegration id:", rid)
    except Exception:
        print("FAIL -> reintegration")
        traceback.print_exc()
print("\nSTOCKS AFTER:", db.query(db.STOCK_SQL))
print("EQUIPEMENTS AFTER:", db.query(db.EQ_SQL))
print("JOURNAL COUNT:", len(db.query(db.OP_SQL)))
