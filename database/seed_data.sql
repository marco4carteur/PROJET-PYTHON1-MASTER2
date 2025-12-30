USE gestion_commerciale;

-- =========================================
-- UTILISATEURS
-- Mot de passe : admin123 (hash bcrypt)
-- =========================================
INSERT INTO users (username, password_hash, role, email, is_active)
VALUES
('admin', '$2b$12$KIXQw4VZqZ6vZ6N9w8WnRe0X8F0QpYzJr8b6l9XJXHkJ9Q0YF0Z6K', 'admin', 'admin@gestion.com', TRUE),
('vendeur1', '$2b$12$KIXQw4VZqZ6vZ6N9w8WnRe0X8F0QpYzJr8b6l9XJXHkJ9Q0YF0Z6K', 'vendeur', 'vendeur1@gestion.com', TRUE);

-- =========================================
-- CLIENTS
-- =========================================
INSERT INTO clients (nom, prenom, telephone, email, adresse, ville, code_postal)
VALUES
('Kouame', 'Jean', '0700374206', 'jean.kouame@gmail.com', 'Cocody Angré', 'Abidjan', '00225'),
('Traore', 'Aminata', '0101264752', 'aminata.traore@gmail.com', 'Yopougon', 'Abidjan', '00225');

-- =========================================
-- CATEGORIES
-- =========================================
INSERT INTO categories (nom, description)
VALUES
('Informatique', 'Matériel et accessoires informatiques'),
('Téléphonie', 'Téléphones et accessoires'),
('Bureautique', 'Matériel de bureau');

-- =========================================
-- PRODUITS
-- =========================================
INSERT INTO produits
(category_id, nom, description, prix_achat, prix_vente, stock_min, stock_actuel)
VALUES
(1, 'Ordinateur Portable HP', 'HP Core i5, 8Go RAM, SSD 512Go', 350000, 450000, 5, 20),
(1, 'Clé USB 32Go', 'Clé USB Kingston 32Go', 3000, 5000, 10, 100),
(2, 'Samsung Galaxy A15', 'Smartphone Android Samsung', 90000, 120000, 5, 30),
(3, 'Imprimante HP LaserJet', 'Imprimante Laser Noir & Blanc', 120000, 180000, 3, 10);

-- =========================================
-- PARAMETRES SYSTEME
-- =========================================
INSERT INTO parametres (cle, valeur, description)
VALUES
('nom_entreprise', 'AfrikEduTech', 'Nom de l’entreprise'),
('devise', 'FCFA', 'Devise utilisée'),
('taux_tva', '18', 'Taux de TVA (%)'),
('seuil_alerte_stock', '5', 'Seuil minimal de stock');
