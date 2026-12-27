import os
import pymysql
from datetime import date, datetime, timedelta
conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password=os.environ["MYSQL_PASSWORD"],
    database="fsei_stock",
    autocommit=False,
)
cur = conn.cursor()
try:
    cur.execute("SELECT id FROM utilisateurs ORDER BY id ASC LIMIT 1")
    u_row = cur.fetchone()
    actor_id = u_row[0] if u_row else 1
    cur.execute("SHOW TABLES")
    all_tables = {r[0] for r in cur.fetchall()}
    fournisseur_id = None
    if "fournisseurs" in all_tables:
        cur.execute("DESCRIBE `fournisseurs`")
        f_cols = [r[0] for r in cur.fetchall()]
        cur.execute("SET FOREIGN_KEY_CHECKS=0")
        cur.execute("DELETE FROM `fournisseurs`")
        cur.execute("ALTER TABLE `fournisseurs` AUTO_INCREMENT = 1")
        if "nom" in f_cols:
            if "actif" in f_cols:
                cur.execute(
                    "INSERT INTO `fournisseurs` (`nom`, `actif`) VALUES (%s, 1)",
                    ("SARL TechDz Fournitures",),
                )
            else:
                cur.execute(
                    "INSERT INTO `fournisseurs` (`nom`) VALUES (%s)",
                    ("SARL TechDz Fournitures",),
                )
            fournisseur_id = cur.lastrowid
    cur.execute("SET FOREIGN_KEY_CHECKS=0")
    tables_to_clear = [
        "mouvements",
        "reintegrations",
        "detail_decharges",
        "decharges",
        "detail_sorties",
        "sorties",
        "detail_entrees",
        "entrees",
        "stocks",
        "equipements",
        "articles",
        "categories",
        "magasins",
        "structures",
        "audit_log",
    ]
    for tbl in tables_to_clear:
        if tbl in all_tables:
            cur.execute(f"DELETE FROM `{tbl}`")
            cur.execute(f"ALTER TABLE `{tbl}` AUTO_INCREMENT = 1")
    # 1. Structures (Départements / Services FSEI)
    structures = [
        ("Département d'Informatique", 1),
        ("Département de Mathématiques", 1),
        ("Service Scolarité", 1),
        ("Laboratoire Réseaux & Systèmes", 1),
    ]
    cur.executemany(
        "INSERT INTO `structures` (`nom`, `actif`) VALUES (%s, %s)",
        structures,
    )
    cur.execute("SELECT id, nom FROM `structures`")
    struct_map = {nom: sid for sid, nom in cur.fetchall()}
    # 2. Catégories
    categories = [
        ("Informatique", 1),
        ("Bureautique", 1),
        ("Réseaux", 1),
    ]
    cur.executemany(
        "INSERT INTO `categories` (`libelle`, `actif`) VALUES (%s, %s)",
        categories,
    )
    cur.execute("SELECT id, libelle FROM `categories`")
    cat_map = {lib: cid for cid, lib in cur.fetchall()}
    # 3. Magasins
    magasins = [
        ("MAG-01", "Magasin Principal", "Bloc Administratif - Rez-de-chaussée", 1),
        ("MAG-02", "Magasin Informatique", "Département d'Informatique - Salle S02", 1),
    ]
    cur.executemany(
        "INSERT INTO `magasins` (`code`, `nom`, `localisation`, `actif`) VALUES (%s, %s, %s, %s)",
        magasins,
    )
    cur.execute("SELECT id, code FROM `magasins`")
    mag_map = {code: mid for mid, code in cur.fetchall()}
    mag1 = mag_map["MAG-01"]
    mag2 = mag_map["MAG-02"]
    # 4. Articles
    articles = [
        ("ART-PC-01", "PC Portable Dell", cat_map["Informatique"], "equipement", "unité", 1),
        ("ART-IMP-01", "Imprimante HP LaserJet", cat_map["Bureautique"], "equipement", "unité", 1),
        ("ART-ECR-01", "Écran Dell 24 pouces", cat_map["Informatique"], "equipement", "unité", 1),
        ("ART-PAP-01", "Ramette Papier A4 (500 feuilles)", cat_map["Bureautique"], "consommable", "ramette", 1),
        ("ART-TON-01", "Toner HP Noir", cat_map["Bureautique"], "consommable", "unité", 1),
        ("ART-SW-01", "Switch Cisco 24 Ports", cat_map["Réseaux"], "equipement", "unité", 1),
    ]
    cur.executemany(
        "INSERT INTO `articles` (`reference`, `designation`, `categorie_id`, `type`, `unite`, `actif`) VALUES (%s, %s, %s, %s, %s, %s)",
        articles,
    )
    cur.execute("SELECT id, reference FROM `articles`")
    art_map = {ref: aid for aid, ref in cur.fetchall()}
    # 5. Équipements inventoriés (incluant INV-PC-001 disponible)
    equipements = [
        ("INV-PC-001", "SN-DELL-001", art_map["ART-PC-01"], mag1, "bon", "disponible"),
        ("INV-IMP-001", "SN-HP-4021", art_map["ART-IMP-01"], mag1, "bon", "disponible"),
        ("INV-ECR-001", "SN-DELLECR-88", art_map["ART-ECR-01"], mag2, "bon", "disponible"),
        ("INV-SW-001", "SN-CSC-2401", art_map["ART-SW-01"], mag2, "bon", "disponible"),
    ]
    cur.executemany(
        "INSERT INTO `equipements` (`numero_inventaire`, `numero_serie`, `article_id`, `magasin_id`, `etat`, `statut`) VALUES (%s, %s, %s, %s, %s, %s)",
        equipements,
    )
    cur.execute("SELECT id, numero_inventaire FROM `equipements`")
    eq_map = {inv: eid for eid, inv in cur.fetchall()}
    # 6. Stocks (tous au-dessus du seuil d'alerte pour garder Alertes propre, modifiable facilement)
    stocks = [
        (mag1, art_map["ART-PC-01"], 4, 1),
        (mag1, art_map["ART-IMP-01"], 3, 1),
        (mag2, art_map["ART-ECR-01"], 6, 2),
        (mag1, art_map["ART-PAP-01"], 45, 10),
        (mag1, art_map["ART-TON-01"], 8, 3),
        (mag2, art_map["ART-SW-01"], 2, 1),
    ]
    cur.executemany(
        "INSERT INTO `stocks` (`magasin_id`, `article_id`, `quantite`, `seuil_alerte`) VALUES (%s, %s, %s, %s)",
        stocks,
    )
    # 7. Entrée validée
    d_ent = date.today() - timedelta(days=10)
    cur.execute(
        "INSERT INTO `entrees` (`numero`, `date_entree`, `fournisseur_id`, `magasin_id`, `reference_piece`, `statut`, `saisi_par`, `cle_unique`) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        ("ENT-2026-001", d_ent, fournisseur_id, mag1, "BL-FSEI-2026-104", "valide", actor_id, "CLE-ENT-2026-001"),
    )
    ent_id = cur.lastrowid
    cur.execute("DESCRIBE `detail_entrees`")
    de_cols = [r[0] for r in cur.fetchall()]
    if "quantite" in de_cols:
        cur.execute(
            "INSERT INTO `detail_entrees` (`entree_id`, `article_id`, `quantite`) VALUES (%s, %s, %s)",
            (ent_id, art_map["ART-PAP-01"], 50),
        )
    # 8. Sortie validée
    d_sor = date.today() - timedelta(days=7)
    cur.execute(
        "INSERT INTO `sorties` (`numero_bon`, `date_sortie`, `magasin_id`, `structure_id`, `beneficiaire`, `reference_autorisation`, `statut`, `saisi_par`, `cle_unique`) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
        ("BON-2026-001", d_sor, mag1, struct_map["Département d'Informatique"], "Dr. Bensaid Karim", "AUT-FSEI-2026-019", "valide", actor_id, "CLE-SOR-2026-001"),
    )
    sor_id = cur.lastrowid
    cur.execute("DESCRIBE `detail_sorties`")
    ds_cols = [r[0] for r in cur.fetchall()]
    if "quantite" in ds_cols:
        cur.execute(
            "INSERT INTO `detail_sorties` (`sortie_id`, `article_id`, `quantite`) VALUES (%s, %s, %s)",
            (sor_id, art_map["ART-PAP-01"], 5),
        )
    # 9. Décharge validée puis Réintégrée (pour cohérence historique avec INV-PC-001 disponible)
    d_dec = date.today() - timedelta(days=5)
    d_ret = date.today() - timedelta(days=1)
    cur.execute(
        "INSERT INTO `decharges` (`numero`, `date_affectation`, `beneficiaire`, `structure_id`, `lieu_utilisation`, `date_retour_prevue`, `statut`, `saisi_par`, `cle_unique`) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
        ("DEC-2026-001", d_dec, "M. Khelifi Yacine", struct_map["Laboratoire Réseaux & Systèmes"], "Salle TP Réseaux 02", d_ret, "valide", actor_id, "CLE-DEC-2026-001"),
    )
    dec_id = cur.lastrowid
    cur.execute("DESCRIBE `detail_decharges`")
    dd_cols = [r[0] for r in cur.fetchall()]
    dd_id = None
    if "equipement_id" in dd_cols:
        cur.execute(
            "INSERT INTO `detail_decharges` (`decharge_id`, `equipement_id`) VALUES (%s, %s)",
            (dec_id, eq_map["INV-PC-001"]),
        )
        dd_id = cur.lastrowid
    cur.execute(
        "INSERT INTO `reintegrations` (`numero`, `date_reintegration`, `detail_decharge_id`, `etat_retour`, `statut_equipement`, `observations`, `saisi_par`, `cle_unique`) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        ("REI-2026-001", d_ret, dd_id, "bon", "disponible", "Restitution complète après séance TP, matériel vérifié.", actor_id, "CLE-REI-2026-001"),
    )
    # 10. Mouvements (journal propre et chronologique)
    now = datetime.now()
    mouvements = [
        ("entree", "ENT-2026-001", art_map["ART-PAP-01"], mag1, None, 50, actor_id, now - timedelta(days=10)),
        ("sortie", "BON-2026-001", art_map["ART-PAP-01"], mag1, None, -5, actor_id, now - timedelta(days=7)),
        ("decharge", "DEC-2026-001", art_map["ART-PC-01"], mag1, eq_map["INV-PC-001"], -1, actor_id, now - timedelta(days=5)),
        ("reintegration", "REI-2026-001", art_map["ART-PC-01"], mag1, eq_map["INV-PC-001"], 1, actor_id, now - timedelta(days=1)),
    ]
    cur.executemany(
        "INSERT INTO `mouvements` (`type`, `reference`, `article_id`, `magasin_id`, `equipement_id`, `variation`, `utilisateur_id`, `date_mouvement`) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        mouvements,
    )
    cur.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print("SEED_PRO_SUCCESS")
except Exception as exc:
    conn.rollback()
    cur.execute("SET FOREIGN_KEY_CHECKS=1")
    print("SEED_PRO_ERROR:", exc)
    raise
finally:
    conn.close()
