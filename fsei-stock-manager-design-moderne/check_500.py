import traceback
import db_mysql_backend as db
for label, fn in [
    ("STOCK_SQL", lambda: db.query(db.STOCK_SQL)),
    ("OP_SQL", lambda: db.query(db.OP_SQL + " ORDER BY x.date_op DESC,x.id DESC LIMIT 8")),
    ("alerts", db.alerts),
    ("dashboard_counts", db.dashboard_counts),
]:
    try:
        r = fn()
        print("OK ->", label)
    except Exception:
        print("FAIL ->", label)
        traceback.print_exc()
