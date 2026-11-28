-- Ensure all 3 restaurants exist with authentic simple names
INSERT INTO restaurants (id, name, cuisine, address, phone, rating, image_url, is_open, owner_email, created_at)
VALUES 
(1, 'Bawarchi Biryani & Kebab Palace', 'Hyderabadi Biryani & North Indian', 'Plot 42, Main Road, Sector 5', '+91 98765 43210', 4.8, 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=800&auto=format&fit=crop&q=80', true, 'owner@cravedash.com', NOW())
ON CONFLICT (id) DO UPDATE SET 
  name = EXCLUDED.name,
  cuisine = EXCLUDED.cuisine,
  rating = EXCLUDED.rating,
  image_url = EXCLUDED.image_url,
  owner_email = 'owner@cravedash.com';

INSERT INTO restaurants (id, name, cuisine, address, phone, rating, image_url, is_open, owner_email, created_at)
VALUES 
(2, 'Sri Krishna Udupi Dosa & Tiffins', 'South Indian Tiffins & Breakfast', '12 Temple Street, Near Station', '+91 91234 56789', 4.7, 'https://images.unsplash.com/photo-1552611052-33e04de081de?w=800&auto=format&fit=crop&q=80', true, 'owner@cravedash.com', NOW())
ON CONFLICT (id) DO UPDATE SET 
  name = EXCLUDED.name,
  cuisine = EXCLUDED.cuisine,
  rating = EXCLUDED.rating,
  image_url = EXCLUDED.image_url,
  owner_email = 'owner@cravedash.com';

INSERT INTO restaurants (id, name, cuisine, address, phone, rating, image_url, is_open, owner_email, created_at)
VALUES 
(3, 'Punjabi Dhaba & Curry House', 'Authentic North Indian & Tandoor', '8 Highway Cross, Green Avenue', '+91 94567 12345', 4.9, 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=800&auto=format&fit=crop&q=80', true, 'owner@cravedash.com', NOW())
ON CONFLICT (id) DO UPDATE SET 
  name = EXCLUDED.name,
  cuisine = EXCLUDED.cuisine,
  rating = EXCLUDED.rating,
  image_url = EXCLUDED.image_url,
  owner_email = 'owner@cravedash.com';

SELECT setval('restaurants_id_seq', (SELECT MAX(id) FROM restaurants));

-- Clear existing menu items and insert simple accurate Indian dishes
DELETE FROM menu_items WHERE restaurant_id IN (1, 2, 3);

-- RESTAURANT 1: Bawarchi Biryani & Kebab Palace
INSERT INTO menu_items (restaurant_id, name, description, price, category, is_veg, is_available, image_url, created_at)
VALUES
(1, 'Hyderabadi Chicken Dum Biryani', 'Aromatic basmati rice cooked with tender spiced chicken pieces and saffron', 240.00, 'Biryani', false, true, 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500&auto=format&fit=crop&q=80', NOW()),
(1, 'Paneer Butter Masala', 'Soft cottage cheese cubes simmered in rich creamy butter tomato gravy', 180.00, 'Curries', true, true, 'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=500&auto=format&fit=crop&q=80', NOW()),
(1, 'Tandoori Chicken Tikka', 'Juicy chicken chunks marinated in spiced yogurt and grilled in tandoor', 220.00, 'Starters', false, true, 'https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?w=500&auto=format&fit=crop&q=80', NOW()),
(1, 'Garlic Butter Naan', 'Fresh tandoor-baked flatbread topped with minced garlic and melted butter', 40.00, 'Breads', true, true, 'https://images.unsplash.com/photo-1626074353765-517a681e40be?w=500&auto=format&fit=crop&q=80', NOW()),
(1, 'Gulab Jamun (2 Pcs)', 'Warm golden milk dumplings soaked in cardamom sugar syrup', 60.00, 'Desserts', true, true, 'https://images.unsplash.com/photo-1605197148560-eb05eec077c5?w=500&auto=format&fit=crop&q=80', NOW());

-- RESTAURANT 2: Sri Krishna Udupi Dosa & Tiffins
INSERT INTO menu_items (restaurant_id, name, description, price, category, is_veg, is_available, image_url, created_at)
VALUES
(2, 'Crispy Masala Dosa', 'Crispy golden fermented crepe filled with spiced potato masala and coconut chutney', 80.00, 'Tiffins', true, true, 'https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=500&auto=format&fit=crop&q=80', NOW()),
(2, 'Steamed Idli & Vada Combo', 'Fluffy steamed rice cakes and crispy lentil donuts served with piping hot sambar', 60.00, 'Tiffins', true, true, 'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=500&auto=format&fit=crop&q=80', NOW()),
(2, 'Crispy Punjabi Samosa (2 Pcs)', 'Golden flaky pastry stuffed with spiced potato, cumin and green peas', 30.00, 'Snacks', true, true, 'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=500&auto=format&fit=crop&q=80', NOW()),
(2, 'Poori Masala Bhaji', 'Puffed deep-fried bread served with rich spiced potato curry', 70.00, 'Tiffins', true, true, 'https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?w=500&auto=format&fit=crop&q=80', NOW()),
(2, 'South Indian Filter Coffee', 'Traditional strong aromatic chicory-blended frothed hot milk coffee', 35.00, 'Beverages', true, true, 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=500&auto=format&fit=crop&q=80', NOW());

-- RESTAURANT 3: Punjabi Dhaba & Curry House
INSERT INTO menu_items (restaurant_id, name, description, price, category, is_veg, is_available, image_url, created_at)
VALUES
(3, 'Authentic Butter Chicken', 'Tandoori chicken pieces tossed in velvet makhani gravy with fenugreek', 260.00, 'Curries', false, true, 'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=500&auto=format&fit=crop&q=80', NOW()),
(3, 'Dal Makhani', 'Slow-cooked black lentils and kidney beans simmered overnight with butter and fresh cream', 160.00, 'Curries', true, true, 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500&auto=format&fit=crop&q=80', NOW()),
(3, 'Kadai Paneer', 'Cottage cheese tossed with bell peppers, onions, and freshly ground kadai spices', 190.00, 'Curries', true, true, 'https://images.unsplash.com/photo-1546833998-877b37c2e5c6?w=500&auto=format&fit=crop&q=80', NOW()),
(3, 'Tandoori Roti (2 Pcs)', 'Whole wheat unleavened flatbread baked in traditional clay tandoor', 20.00, 'Breads', true, true, 'https://images.unsplash.com/photo-1601050690117-94f5f6fa8bd7?w=500&auto=format&fit=crop&q=80', NOW()),
(3, 'Sweet Punjabi Lassi', 'Thick, creamy chilled yogurt beverage topped with cardamom and malai', 50.00, 'Beverages', true, true, 'https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=500&auto=format&fit=crop&q=80', NOW());

SELECT setval('menu_items_id_seq', (SELECT MAX(id) FROM menu_items));
