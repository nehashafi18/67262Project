-- Created by Redgate Data Modeler (https://datamodeler.redgate-platform.com)
-- Last modification date: 2026-12-05 17:43:12.579

-- tables
-- Table: Account
CREATE TABLE Account (
    account_id int  NOT NULL,
    account_creation_date date  NOT NULL,
    email text  NOT NULL,
    password text  NOT NULL,
    phone_num text  NOT NULL,
    username text  NOT NULL,
    firstname text  NOT NULL,
    lastname text  NOT NULL,
    default_city text  NOT NULL,
    CONSTRAINT Account_pk PRIMARY KEY (account_id)
);

-- Table: Administrator
CREATE TABLE Administrator (
    administrator_position text  NOT NULL,
    account_id int  NOT NULL,
    CONSTRAINT Administrator_pk PRIMARY KEY (account_id)
);

-- Table: Bookmark
CREATE TABLE Bookmark (
    bookmark_id int  NOT NULL,
    date_saved date  NOT NULL,
    restaurant_id int  NOT NULL,
    account_id int  NOT NULL,
    CONSTRAINT Bookmark_pk PRIMARY KEY (bookmark_id)
);

-- Table: Creator
CREATE TABLE Creator (
    stripe_id text  NOT NULL,
    referral_credits int  NOT NULL,
    account_id int  NOT NULL,
    CONSTRAINT Creator_pk PRIMARY KEY (account_id)
);

-- Table: CreatorSubscription
CREATE TABLE CreatorSubscription (
    subscription_id int  NOT NULL,
    subscription_date date  NOT NULL,
    subscriber_account_id int  NOT NULL,
    creator_account_id int  NOT NULL,
    CONSTRAINT CreatorSubscription_pk PRIMARY KEY (subscription_id)
);

-- Table: Friendship
CREATE TABLE Friendship (
    account_id int  NOT NULL,
    friend_account_id int  NOT NULL,
    date_connected date  NOT NULL,
    CONSTRAINT Friendship_pk PRIMARY KEY (account_id,friend_account_id)
);

-- Table: Rankings
CREATE TABLE Rankings (
    ranking_id int  NOT NULL,
    score decimal(3,1)  NOT NULL,
    labels text  NOT NULL,
    visit_date date  NOT NULL,
    notes text  NOT NULL,
    favorite_dishes text  NOT NULL,
    photos text  NOT NULL,
    rank_order int  NOT NULL,
    restaurant_id int  NOT NULL,
    account_id int  NOT NULL,
    amount_spent decimal(6,2)  NOT NULL,
    CONSTRAINT Rankings_pk PRIMARY KEY (ranking_id)
);

-- Table: Reservation
CREATE TABLE Reservation (
    reservation_id int  NOT NULL,
    restaurant_id int  NOT NULL,
    res_date date  NOT NULL,
    res_time time  NOT NULL,
    party_size int  NOT NULL,
    is_booked boolean  NOT NULL,
    CONSTRAINT Reservation_pk PRIMARY KEY (reservation_id)
);

-- Table: Restaurant
CREATE TABLE Restaurant (
    restaurant_id int  NOT NULL,
    name text  NOT NULL,
    address text  NOT NULL,
    cuisine text  NOT NULL,
    price_level int  NOT NULL,
    neighborhood text  NOT NULL,
    city text  NOT NULL,
    state varchar(2)  NOT NULL,
    CONSTRAINT Restaurant_pk PRIMARY KEY (restaurant_id)
);

-- foreign keys
-- Reference: Administrator_Account (table: Administrator)
ALTER TABLE Administrator ADD CONSTRAINT Administrator_Account
    FOREIGN KEY (account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Bookmark_Account (table: Bookmark)
ALTER TABLE Bookmark ADD CONSTRAINT Bookmark_Account
    FOREIGN KEY (account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Bookmark_Restauarant (table: Bookmark)
ALTER TABLE Bookmark ADD CONSTRAINT Bookmark_Restauarant
    FOREIGN KEY (restaurant_id)
    REFERENCES Restaurant (restaurant_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: CreatorSubscription_Account (table: CreatorSubscription)
ALTER TABLE CreatorSubscription ADD CONSTRAINT CreatorSubscription_Account
    FOREIGN KEY (subscriber_account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: CreatorSubscription_Creator (table: CreatorSubscription)
ALTER TABLE CreatorSubscription ADD CONSTRAINT CreatorSubscription_Creator
    FOREIGN KEY (creator_account_id)
    REFERENCES Creator (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Creator_Account (table: Creator)
ALTER TABLE Creator ADD CONSTRAINT Creator_Account
    FOREIGN KEY (account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Friendship_Account (table: Friendship)
ALTER TABLE Friendship ADD CONSTRAINT Friendship_Account
    FOREIGN KEY (account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Friendship_Friend (table: Friendship)
ALTER TABLE Friendship ADD CONSTRAINT Friendship_Friend
    FOREIGN KEY (friend_account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Rankings_Account (table: Rankings)
ALTER TABLE Rankings ADD CONSTRAINT Rankings_Account
    FOREIGN KEY (account_id)
    REFERENCES Account (account_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Rankings_Restauarant (table: Rankings)
ALTER TABLE Rankings ADD CONSTRAINT Rankings_Restauarant
    FOREIGN KEY (restaurant_id)
    REFERENCES Restaurant (restaurant_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- Reference: Reservation_Restaurant (table: Reservation)
ALTER TABLE Reservation ADD CONSTRAINT Reservation_Restaurant
    FOREIGN KEY (restaurant_id)
    REFERENCES Restaurant (restaurant_id)  
    NOT DEFERRABLE 
    INITIALLY IMMEDIATE
;

-- End of file.

