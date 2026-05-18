INSERT INTO campagne (nom, maitre_du_jeu) VALUES
('Les Ombres d\'Eldoria', 'Arnaud'),
('Chroniques du Néant', 'Sophie'),
('L\'Aube des Dragons', 'Lucas');

INSERT INTO personnage (nom, classe, niveau, pv, id_campagne) VALUES
('Elandor', 'mage', 5, 120, 1),
('Brak', 'guerrier', 7, 200, 1),
('Silva', 'assassin', 6, 140, 1),

('Lyra', 'barde', 4, 100, 2),
('Thoros', 'pretre', 8, 180, 2),

('Kael', 'guerrier', 10, 250, 3),
('Mira', 'mage', 9, 160, 3);

INSERT INTO quete (titre, description, status, id_campagne) VALUES
('Le Tombeau Maudit', 'Explorer un ancien tombeau oublié', 'en_cours', 1),
('La Lame Perdue', 'Retrouver une épée légendaire', 'terminee', 1),

('Les Portes du Néant', 'Fermer un portail démoniaque', 'en_cours', 2),

('Le Réveil du Dragon', 'Empêcher un dragon ancien de se réveiller', 'en_cours', 3),
('Chasse Royale', 'Traquer une bête mythique', 'echouee', 3);

INSERT INTO participation (id_personnage, id_quete) VALUES
(1, 1),
(2, 1),
(3, 1),
(1, 2),
(2, 2),

(4, 3),
(5, 3),

(6, 4),
(7, 4),
(6, 5);