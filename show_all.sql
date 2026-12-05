
\c project

\echo 'Restaurant -> every restaunt in Beli' 
\echo 'restuarant_id, name, address, cuisine, neighborhood, city, state, price_level'
SELECT * FROM Restaurant ORDER BY restaurant_id;

\echo 'Rankings -> user ranking for every restaurant visited' 
\echo 'ranking_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, restaurant_id, account_id'
SELECT * FROM Rankings ORDER BY ranking_id;

\echo 'Account -> every user account registered in beli' 
\echo 'account_id, account_creation_date, email, password, phone_num, username, firstname, lastname, default_city, account_privacy'
SELECT * FROM Account ORDER BY account_id;

\echo 'Creator -> accounts that are creators'
\echo 'stripe_id, referral_credits, account_id'
SELECT * FROM Creator ORDER BY account_id;

\echo 'Administrator -> accounts that are administrators'
\echo 'adminsitrator_position, account_id'
SELECT * FROM Administrator ORDER BY account_id;

\echo 'Bookmark -> restaurants a user saved to their want to try list'
\echo 'bookmark_id, date_saved, restaurant_id, account_id'
SELECT * FROM Bookmark ORDER BY bookmark_id;


\c project

\echo 'Restaurant -> every restaunt in Beli' 
\echo 'restuarant_id, name, address, cuisine, neighborhood, city, state, price_level'
SELECT * FROM Restaurant ORDER BY restaurant_id;

\echo 'Rankings -> user ranking for every restaurant visited' 
\echo 'ranking_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, restaurant_id, account_id'
SELECT * FROM Rankings ORDER BY ranking_id;

\echo 'Account -> every user account registered in beli' 
\echo 'account_id, account_creation_date, email, password, phone_num, username, firstname, lastname, default_city, account_privacy'
SELECT * FROM Account ORDER BY account_id;

\echo 'Creator -> accounts that are creators'
\echo 'stripe_id, referral_credits, account_id'
SELECT * FROM Creator ORDER BY account_id;

\echo 'Administrator -> accounts that are administrators'
\echo 'adminsitrator_position, account_id'
SELECT * FROM Administrator ORDER BY account_id;

\echo 'Reservation -> reservations available at each restaurant'
\echo 'reservation_id, res_date, res_time, party_size, restaurant_id'
SELECT * FROM Reservation ORDER BY reservation_id;

