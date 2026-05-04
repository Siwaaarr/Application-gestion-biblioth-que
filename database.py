
import mysql.connector
from config import HOST, USER, PASSWORD, DATABASE

def get_connexion():
    mydb = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )
    return mydb

def get_auteurs():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("SELECT id, nom, prenom, nationalite FROM auteurs ORDER BY nom")
    result = mycursor.fetchall()
    mydb.close()
    return result

def chercher_auteurs(terme):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    like = "%" + terme + "%"
    mycursor.execute(
        "SELECT id, nom, prenom, nationalite FROM auteurs WHERE nom LIKE %s OR prenom LIKE %s",
        (like, like)
    )
    result = mycursor.fetchall()
    mydb.close()
    return result

def ajouter_auteur(nom, prenom, nationalite):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "INSERT INTO auteurs (nom, prenom, nationalite) VALUES (%s, %s, %s)"
    val = (nom, prenom, nationalite)
    mycursor.execute(sql, val)
    mydb.commit()
    mydb.close()

def modifier_auteur(id_auteur, nom, prenom, nationalite):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "UPDATE auteurs SET nom=%s, prenom=%s, nationalite=%s WHERE id=%s"
    val = (nom, prenom, nationalite, id_auteur)
    mycursor.execute(sql, val)
    mydb.commit()
    mydb.close()

def supprimer_auteur(id_auteur):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("DELETE FROM auteurs WHERE id=%s", (id_auteur,))
    mydb.commit()
    mydb.close()

def get_liste_auteurs():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("SELECT id, CONCAT(prenom,' ',nom) FROM auteurs ORDER BY nom")
    result = mycursor.fetchall()
    mydb.close()
    return result

def get_livres():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("""
        SELECT l.id, l.titre, CONCAT(a.prenom,' ',a.nom), l.annee_publication, l.isbn, l.quantite
        FROM livres l LEFT JOIN auteurs a ON l.auteur_id = a.id
        ORDER BY l.titre
    """)
    result = mycursor.fetchall()
    mydb.close()
    return result

def chercher_livres(terme):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    like = "%" + terme + "%"
    mycursor.execute("""
        SELECT l.id, l.titre, CONCAT(a.prenom,' ',a.nom), l.annee_publication, l.isbn, l.quantite
        FROM livres l LEFT JOIN auteurs a ON l.auteur_id = a.id
        WHERE l.titre LIKE %s OR l.isbn LIKE %s
    """, (like, like))
    result = mycursor.fetchall()
    mydb.close()
    return result

def ajouter_livre(titre, auteur_id, annee, isbn, quantite):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "INSERT INTO livres (titre, auteur_id, annee_publication, isbn, quantite) VALUES (%s,%s,%s,%s,%s)"
    mycursor.execute(sql, (titre, auteur_id, annee, isbn, quantite))
    mydb.commit()
    mydb.close()

def modifier_livre(id_livre, titre, auteur_id, annee, isbn, quantite):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "UPDATE livres SET titre=%s, auteur_id=%s, annee_publication=%s, isbn=%s, quantite=%s WHERE id=%s"
    mycursor.execute(sql, (titre, auteur_id, annee, isbn, quantite, id_livre))
    mydb.commit()
    mydb.close()

def supprimer_livre(id_livre):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("DELETE FROM livres WHERE id=%s", (id_livre,))
    mydb.commit()
    mydb.close()

def get_membres():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("SELECT id, nom, prenom, email, telephone, date_inscription FROM membres ORDER BY nom")
    result = mycursor.fetchall()
    mydb.close()
    return result

def chercher_membres(terme):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    like = "%" + terme + "%"
    mycursor.execute(
        "SELECT id, nom, prenom, email, telephone, date_inscription FROM membres WHERE nom LIKE %s OR email LIKE %s",
        (like, like)
    )
    result = mycursor.fetchall()
    mydb.close()
    return result

def ajouter_membre(nom, prenom, email, telephone, date_inscription):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "INSERT INTO membres (nom, prenom, email, telephone, date_inscription) VALUES (%s,%s,%s,%s,%s)"
    mycursor.execute(sql, (nom, prenom, email, telephone, date_inscription))
    mydb.commit()
    mydb.close()

def modifier_membre(id_m, nom, prenom, email, telephone, date_inscription):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "UPDATE membres SET nom=%s, prenom=%s, email=%s, telephone=%s, date_inscription=%s WHERE id=%s"
    mycursor.execute(sql, (nom, prenom, email, telephone, date_inscription, id_m))
    mydb.commit()
    mydb.close()

def supprimer_membre(id_m):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("DELETE FROM membres WHERE id=%s", (id_m,))
    mydb.commit()
    mydb.close()

def get_liste_membres():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("SELECT id, CONCAT(prenom,' ',nom) FROM membres ORDER BY nom")
    result = mycursor.fetchall()
    mydb.close()
    return result

def get_emprunts():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("""
        SELECT e.id, l.titre, CONCAT(m.prenom,' ',m.nom),
               e.date_emprunt, e.date_retour_prevue,
               IFNULL(e.date_retour_reelle, 'En cours')
        FROM emprunts e
        JOIN livres l  ON e.livre_id  = l.id
        JOIN membres m ON e.membre_id = m.id
        ORDER BY e.date_emprunt DESC
    """)
    result = mycursor.fetchall()
    mydb.close()
    return result

def get_liste_livres():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("SELECT id, titre FROM livres ORDER BY titre")
    result = mycursor.fetchall()
    mydb.close()
    return result

def ajouter_emprunt(livre_id, membre_id, date_emprunt, date_retour_prevue):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "INSERT INTO emprunts (livre_id, membre_id, date_emprunt, date_retour_prevue) VALUES (%s,%s,%s,%s)"
    mycursor.execute(sql, (livre_id, membre_id, date_emprunt, date_retour_prevue))
    mydb.commit()
    mydb.close()

def retourner_livre(id_emprunt, date_retour):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("UPDATE emprunts SET date_retour_reelle=%s WHERE id=%s", (date_retour, id_emprunt))
    mydb.commit()
    mydb.close()

def supprimer_emprunt(id_emprunt):
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("DELETE FROM emprunts WHERE id=%s", (id_emprunt,))
    mydb.commit()
    mydb.close()

def get_stats():
    mydb = get_connexion()
    mycursor = mydb.cursor()
    mycursor.execute("SELECT COUNT(*) FROM livres");  nb_l = mycursor.fetchone()[0]
    mycursor.execute("SELECT COUNT(*) FROM auteurs"); nb_a = mycursor.fetchone()[0]
    mycursor.execute("SELECT COUNT(*) FROM membres"); nb_m = mycursor.fetchone()[0]
    mycursor.execute("SELECT COUNT(*) FROM emprunts WHERE date_retour_reelle IS NULL"); nb_e = mycursor.fetchone()[0]
    mycursor.execute("SELECT SUM(quantite) FROM livres"); total_q = mycursor.fetchone()[0] or 0
    mydb.close()
    return nb_l, nb_a, nb_m, nb_e, total_q

def export_csv(nom_fichier, entetes, lignes):
    import csv
    with open(nom_fichier, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(entetes)
        writer.writerows(lignes)

def verifier_admin(username, password):
    """Verifie les identifiants admin. Retourne le tuple admin ou None."""
    mydb = get_connexion()
    mycursor = mydb.cursor()
    sql = "SELECT id, username, nom, prenom FROM admins WHERE username=%s AND password=%s"
    mycursor.execute(sql, (username.strip(), password.strip()))
    result = mycursor.fetchone()
    mydb.close()
    return result