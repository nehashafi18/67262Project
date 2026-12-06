DROP database if EXISTS project;

-- create it afresh
CREATE database project;
\c project
\i create.SQL

-- load the data

\copy Account(account_id, account_creation_date, email, password, phone_num, username, firstname, lastname, default_city) FROM 'data/account.csv' csv header;
\copy Creator(stripe_id, referral_credits, account_id) FROM 'data/creator.csv' csv header;
\copy Administrator(administrator_position, account_id) FROM 'data/administrator.csv' csv header;
\copy Restaurant(restaurant_id, name, address, cuisine, price_level, neighborhood, city, state) FROM 'data/restaurant.csv' csv header;
\copy Bookmark(bookmark_id, date_saved, restaurant_id, account_id) FROM 'data/bookmark.csv' csv header;
\copy Rankings(ranking_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, restaurant_id, account_id, amount_spent) FROM 'data/rankings.csv' csv header;
\copy CreatorSubscription(subscription_id, subscription_date, subscriber_account_id, creator_account_id) FROM 'data/creatorsubscription.csv' csv header;
\copy Reservation(reservation_id, restaurant_id, res_date, res_time, party_size, is_booked) FROM 'data/reservation.csv' csv header;
\copy Friendship(account_id, friend_account_id, date_connected) FROM 'data/friendship.csv' csv header;

CREATE OR REPLACE FUNCTION fn_remove_bookmark()
RETURNS trigger
LANGUAGE plpgsql AS 
$$
BEGIN
    DELETE FROM Bookmark
     WHERE account_id = NEW.account_id AND restaurant_id = NEW.restaurant_id;
    RETURN NULL;
END;
$$;

CREATE TRIGGER tr_remove_bookmark
AFTER INSERT ON Rankings
FOR EACH ROW
EXECUTE FUNCTION fn_remove_bookmark();