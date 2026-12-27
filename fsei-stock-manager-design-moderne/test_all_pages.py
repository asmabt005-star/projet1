import traceback
import db_mysql_backend as db
checks = [
    ("entree", lambda: db.query(db.OP_SQL + " WHERE x.type='entree'")),
    ("sortie", lambda: db.query(db.OP_SQL + " WHERE x.type='sortie'")),
    ("decharge", lambda: db.query(db.OP_SQL + " WHERE x.type='decharge'")),
    ("reintegration", lambda: db.query(db.OP_SQL + " WHERE x.type='reintegration'")),
    ("equipements", lambda: db.query(db.EQ_SQL + " ORDER BY e.numero_inventaire")),
    ("affectations", lambda: db.query(db.AFF_SQL + " WHERE dd.actif=1 ORDER BY d.date_affectation DESC")),
    ("alertes", db.alerts),
    ("journal", lambda: db.query(db.OP_SQL + " ORDER BY x.date_op DESC,x.id DESC")),
]
for name, fn in checks:
    try:
        res = fn()
        print(f"OK -> {name} ({len(res) if isinstance(res, list) else 'ok'})")
    except Exception:
        print(f"FAIL -> {name}")
        traceback.print_exc()
