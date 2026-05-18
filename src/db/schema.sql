CREATE DATABASE IF NOT EXISTS jdr CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE jdr;

CREATE TABLE IF NOT EXISTS campagne (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(48) NOT NULL,
    maitre_du_jeu VARCHAR(32) NOT NULL,
    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS personnage (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(32) NOT NULL,
    classe ENUM('mage', 'guerrier', 'assassin', 'barde', 'pretre'),
    niveau INTEGER DEFAULT 1,
    pv INTEGER DEFAULT 10,
    id_campagne INTEGER NOT NULL,

    CONSTRAINT fk_personnage_campagne 
    FOREIGN KEY (id_campagne) REFERENCES campagne(id)
    ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS quete (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    titre VARCHAR(48) NOT NULL,
    description TINYTEXT NOT NULL,
    status ENUM('en_cours', 'terminee', 'echouee'),
    id_campagne INTEGER NOT NULL,

    CONSTRAINT fk_quete_campagne 
    FOREIGN KEY (id_campagne) REFERENCES campagne(id)
    ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS participation (
    id_personnage INTEGER NOT NULL,
    id_quete INTEGER NOT NULL,
    PRIMARY KEY (id_personnage, id_quete),

    CONSTRAINT fk_participation_personnage
    FOREIGN KEY (id_personnage) REFERENCES personnage(id)
    ON DELETE CASCADE,

    CONSTRAINT fk_participation_quete
    FOREIGN KEY (id_quete) REFERENCES quete(id)
    ON DELETE CASCADE
);