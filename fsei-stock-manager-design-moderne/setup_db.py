import hashlib, secrets, pymysql
def hp(p):
s = secrets.token_hex(16)
h = hashlib.pbkdf2_hmac("sha256", p.encode(), s.encode(), 200000).hex()
return f"pbkdf2_sha256$200000${s}${h}"
conn = pymysql.connect(host="localhost", user="root", password="1234", database="fsei_stock", autocommit=True)
cur = conn.cursor()
tables = [
"CREATE TABLE IF NOT EXISTS utilisateurs (id INT AUTO_INCREMENT PRIMARY KEY, prenom VARCHAR(100), nom VARCHAR(100), email VARCHAR(190) UNIQUE NOT NULL, mot_de_passe_hash VARCHAR(255) NOT NULL, role VARCHAR(30) NOT NULL DEFAULT 'admin', actif TINYINT NOT NULL DEFAULT 1) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS structures (id INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(150) UNIQUE NOT NULL, actif TINYINT NOT NULL DEFAULT 1) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS categories (id INT AUTO_INCREMENT PRIMARY KEY, libelle VARCHAR(150) UNIQUE NOT NULL, actif TINYINT NOT NULL DEFAULT 1) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS magasins (id INT AUTO_INCREMENT PRIMARY KEY, code VARCHAR(20) UNIQUE NOT NULL, nom VARCHAR(150) NOT NULL, localisation VARCHAR(150), actif TINYINT NOT NULL DEFAULT 1) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS articles (id INT AUTO_INCREMENT PRIMARY KEY, reference VARCHAR(50) UNIQUE NOT NULL, designation VARCHAR(200) NOT NULL, categorie_id INT, type VARCHAR(30) NOT NULL DEFAULT 'consommable', unite VARCHAR(30) NOT NULL DEFAULT 'unite', actif TINYINT NOT NULL DEFAULT 1) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS equipements (id INT AUTO_INCREMENT PRIMARY KEY, numero_inventaire VARCHAR(50) UNIQUE NOT NULL, numero_serie VARCHAR(100), article_id INT NOT NULL, magasin_id INT NOT NULL, etat VARCHAR(30) NOT NULL DEFAULT 'bon', statut VARCHAR(30) NOT NULL DEFAULT 'disponible') ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS stocks (id INT AUTO_INCREMENT PRIMARY KEY, magasin_id INT NOT NULL, article_id INT NOT NULL, quantite INT NOT NULL DEFAULT 0, seuil_alerte INT NOT NULL DEFAULT 0, UNIQUE KEY uq_stock (magasin_id, article_id)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS entrees (id INT AUTO_INCREMENT PRIMARY KEY, numero VARCHAR(60), date_entree DATE, fournisseur_id INT, magasin_id INT NOT NULL, reference_piece VARCHAR(100), statut VARCHAR(30) DEFAULT 'valide', saisi_par INT, cle_unique VARCHAR(100) UNIQUE) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS detail_entrees (id INT AUTO_INCREMENT PRIMARY KEY, entree_id INT NOT NULL, article_id INT NOT NULL, quantite INT NOT NULL, prix_unitaire DECIMAL(12,2)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS sorties (id INT AUTO_INCREMENT PRIMARY KEY, numero_bon VARCHAR(60), date_sortie DATE, magasin_id INT NOT NULL, structure_id INT, beneficiaire VARCHAR(150), reference_autorisation VARCHAR(100), statut VARCHAR(30) DEFAULT 'valide', saisi_par INT, cle_unique VARCHAR(100) UNIQUE) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS detail_sorties (id INT AUTO_INCREMENT PRIMARY KEY, sortie_id INT NOT NULL, article_id INT NOT NULL, quantite INT NOT NULL) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS decharges (id INT AUTO_INCREMENT PRIMARY KEY, numero VARCHAR(60), date_affectation DATE, beneficiaire VARCHAR(150), structure_id INT, lieu_utilisation VARCHAR(150), date_retour_prevue DATE, statut VARCHAR(30) DEFAULT 'valide', saisi_par INT, cle_unique VARCHAR(100) UNIQUE) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS detail_decharges (id INT AUTO_INCREMENT PRIMARY KEY, decharge_id INT NOT NULL, equipement_id INT NOT NULL, etat_initial VARCHAR(30), actif TINYINT NOT NULL DEFAULT 1) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS reintegrations (id INT AUTO_INCREMENT PRIMARY KEY, numero VARCHAR(60), date_reintegration DATE, detail_decharge_id INT NOT NULL, etat_retour VARCHAR(30), statut_equipement VARCHAR(30), observations TEXT, saisi_par INT, cle_unique VARCHAR(100) UNIQUE) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS mouvements (id INT AUTO_INCREMENT PRIMARY KEY, type VARCHAR(30), reference VARCHAR(60), article_id INT, magasin_id INT, equipement_id INT, variation INT, utilisateur_id INT, date_mouvement DATETIME DEFAULT CURRENT_TIMESTAMP) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4",
"CREATE TABLE IF NOT EXISTS audit_log (id INT AUTO_INCREMENT PRIMARY KEY, utilisateur_id INT, action VARCHAR(50), entite VARCHAR(50), entite_id INT, details TEXT, date_action DATETIME DEFAULT CURRENT_TIMESTAMP) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4"
]
for q in tables:
cur.execute(q)
pwd_hash = hp("Admin123456!")
cur.execute("INSERT INTO utilisateurs (prenom, nom, email, mot_de_passe_hash, role, actif) VALUES ('Admin', 'FSEI', 'admin@fsei.dz', %s, 'admin', 1) ON DUPLICATE KEY UPDATE mot_de_passe_hash=VALUES(mot_de_passe_hash), actif=1", (pwd_hash,))
cur.execute("INSERT IGNORE INTO categories (libelle, actif) VALUES ('General', 1)")
cur.execute("INSERT IGNORE INTO structures (nom, actif) VALUES ('Departement Informatique', 1)")
cur.execute("INSERT IGNORE INTO magasins (code, nom, localisation, actif) VALUES ('MAG1', 'Magasin Principal', 'FSEI', 1)")
print("DB_READY_OK")
