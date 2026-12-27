import os, hashlib, secrets, pymysql
conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    database="fsei_stock",
    autocommit=True,
)
cur = conn.cursor()
def make_hash(password: str) -> str:
    salt = secrets.token_hex(16)
    val = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), 600000).hex()
    return f"{salt}${val}"
accounts = [
    ("Magasinier", "FSEI", "magasinier@fsei.dz", "Magasinier1234!", "magasinier"),
    ("Consultation", "FSEI", "consultation@fsei.dz", "Consultation1234!", "consultation"),
]
for prenom, nom, email, pwd, role in accounts:
    h = make_hash(pwd)
    cur.execute("SELECT id FROM utilisateurs WHERE email=%s", (email,))
    row = cur.fetchone()
    if row:
        cur.execute(
            "UPDATE utilisateurs SET prenom=%s, nom=%s, mot_de_passe_hash=%s, role=%s, actif=1 WHERE email=%s",
            (prenom, nom, h, role, email),
        )
    else:
        cur.execute(
            "INSERT INTO utilisateurs (prenom, nom, email, mot_de_passe_hash, role, actif) VALUES (%s, %s, %s, %s, %s, 1)",
            (prenom, nom, email, h, role),
        )
    print(f"OK -> {email} | role={role} | pwd={pwd}")
