import hashlib, secrets, pymysql
salt = secrets.token_hex(16)
val = hashlib.pbkdf2_hmac("sha256", b"Admin123456!", bytes.fromhex(salt), 600000).hex()
h = f"{salt}${val}"
conn = pymysql.connect(host="localhost", user="root", password="1234", database="fsei_stock", autocommit=True)
cur = conn.cursor()
cur.execute("UPDATE utilisateurs SET mot_de_passe_hash=%s, actif=1 WHERE email='admin@fsei.dz'", (h,))
print("FIXED_OK", cur.rowcount)
