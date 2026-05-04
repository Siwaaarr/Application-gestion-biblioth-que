-- bibliotheque_db.sql – Script de creation et donnees de test
CREATE DATABASE IF NOT EXISTS bibliotheque_db CHARACTER SET utf8mb4;
USE bibliotheque_db;

CREATE TABLE IF NOT EXISTS auteurs (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nom         VARCHAR(100) NOT NULL,
    prenom      VARCHAR(100),
    nationalite VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS livres (
    id                INT AUTO_INCREMENT PRIMARY KEY,
    titre             VARCHAR(200) NOT NULL,
    auteur_id         INT,
    annee_publication INT,
    isbn              VARCHAR(50) UNIQUE,
    quantite          INT DEFAULT 1,
    FOREIGN KEY (auteur_id) REFERENCES auteurs(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS membres (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    nom              VARCHAR(100) NOT NULL,
    prenom           VARCHAR(100),
    email            VARCHAR(150) UNIQUE,
    telephone        VARCHAR(20),
    date_inscription DATE
);

CREATE TABLE IF NOT EXISTS emprunts (
    id                 INT AUTO_INCREMENT PRIMARY KEY,
    livre_id           INT,
    membre_id          INT,
    date_emprunt       DATE NOT NULL,
    date_retour_prevue DATE,
    date_retour_reelle DATE,
    FOREIGN KEY (livre_id)  REFERENCES livres(id)  ON DELETE CASCADE,
    FOREIGN KEY (membre_id) REFERENCES membres(id) ON DELETE CASCADE
);

INSERT INTO auteurs (nom, prenom, nationalite) VALUES
    ('Hugo',    'Victor',  'Francaise'),
    ('Camus',   'Albert',  'Francaise'),
    ('Rowling', 'J.K.',    'Britannique'),
    ('Mahfouz', 'Naguib',  'Egyptienne');

INSERT INTO livres (titre, auteur_id, annee_publication, isbn, quantite) VALUES
    ('Les Miserables',                       1, 1862, '978-2-07-040850-4', 3),
    ('L Etranger',                           2, 1942, '978-2-07-036024-8', 4),
    ('Harry Potter a l ecole des sorciers',  3, 1997, '978-2-07-054090-1', 5),
    ('La Trilogie du Caire',                 4, 1956, '978-2-07-071455-1', 2);

INSERT INTO membres (nom, prenom, email, telephone, date_inscription) VALUES
    ('Ben Ali',  'Sami',  'sami@email.com',  '0612345678', '2024-09-01'),
    ('Trabelsi', 'Rim',   'rim@email.com',   '0623456789', '2024-09-15'),
    ('Mansouri', 'Karim', 'karim@email.com', '0634567890', '2024-10-01');

INSERT INTO emprunts (livre_id, membre_id, date_emprunt, date_retour_prevue, date_retour_reelle) VALUES
    (1, 1, '2026-03-01', '2026-03-15', '2026-03-14'),
    (2, 2, '2026-03-10', '2026-03-24', NULL),
    (3, 3, '2026-02-20', '2026-03-06', NULL);

-- Table admins (pour la page de login)
CREATE TABLE IF NOT EXISTS admins (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    username    VARCHAR(100) NOT NULL UNIQUE,
    password    VARCHAR(255) NOT NULL,
    nom         VARCHAR(100),
    prenom      VARCHAR(100)
);

-- Admin par defaut : username=admin / password=admin123
INSERT INTO admins (username, password, nom, prenom)
VALUES ('admin', 'admin123', 'Administrateur', 'Principal');
