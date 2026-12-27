import db_mysql_backend as db
print("=== MAGASINS ===")
print(db.query("SELECT id, code, nom, localisation, actif FROM magasins"))
print("\n=== ARTICLES ===")
print(db.query("SELECT id, reference, designation, type, unite, actif FROM articles"))
print("\n=== STOCKS ===")
print(db.query(db.STOCK_SQL))
print("\n=== EQUIPEMENTS ===")
print(db.query(db.EQ_SQL))
