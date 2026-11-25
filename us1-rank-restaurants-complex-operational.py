from common import *


us='''
* Complex US1: Rank Restaurant

   As a:  User
 I want:  To register a visit to a restaurant with my reaction and its relative ranking compared to other past rated restaurants
So That:  it generates a score and ranks it in my own custom list and maintains my weekly streak

'''



print(us)

#show rankings (helper to print out current rankings)
def show_rankings(account_id):

    cols = 'k.ranking_id k.Account_account_id k.Restaurant_restaurant_id r.name k.rank_order k.score k.visit_date k.labels k.notes'

    tmpl =  f'''
SELECT {c(cols)}
  FROM Rankings as k
       JOIN Restaurant as r ON k.Restaurant_restaurant_id = r.restaurant_id
 WHERE k.Account_account_id = %s
 ORDER BY k.rank_order;
'''
    cmd = cur.mogrify(tmpl, (account_id,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# ranking restaurants function: if restaurant already ranked... update, else insert
def rank_restaurant(account_id, restaurant_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, tagged_friends):
    
    show_rankings(account_id)

    tmpl = '''
    SELECT ranking_id, rank_order
      FROM Rankings
     WHERE Account_account_id = %s
       AND Restaurant_restaurant_id = %s
'''
    cmd = cur.mogrify(tmpl, (account_id, restaurant_id))
    print_cmd(cmd)
    cur.execute(cmd)
    existing = cur.fetchone()

    # if restaurant already ranked by the user

   

    if existing:
        ranking_id, old_order = existing
        tmpl = '''
        UPDATE Rankings
        SET rank_order = rank_order - 1
        WHERE Account_account_id = %s
              AND rank_order > %s
              AND ranking_id<> %s
'''
        cmd = cur.mogrify(tmpl, (account_id, old_order, ranking_id))
        print_cmd(cmd)
        cur.execute(cmd)

        tmpl = '''
        UPDATE Rankings
        SET rank_order = rank_order + 1
        WHERE Account_account_id = %s
        AND rank_order >= %s
        AND ranking_id <> %s
'''
        cmd = cur.mogrify(tmpl, (account_id, rank_order, ranking_id))
        print_cmd(cmd)
        cur.execute(cmd)

        tmpl = '''
        UPDATE Rankings
            SET score = %s, labels = %s, visit_date = %s, notes = %s, favorite_dishes = %s, photos = %s,rank_order = %s, tagged_friends = %s
        WHERE ranking_id = %s
        '''
        cmd = cur.mogrify(tmpl, (score, labels, visit_date, notes, favorite_dishes, photos, rank_order, tagged_friends, ranking_id))
        print_cmd(cmd)
        cur.execute(cmd)

    # if restaurant is not already ranked by the user
    else:
        tmpl = '''
        UPDATE Rankings
            SET rank_order = rank_order + 1
        WHERE Account_account_id = %s
            AND rank_order >= %s
'''
        cmd = cur.mogrify(tmpl, (account_id, rank_order))
        print_cmd(cmd)
        cur.execute(cmd)

        tmpl = '''
        INSERT INTO Rankings(ranking_id, Restaurant_restaurant_id, Account_account_id,
                            score, labels, visit_date, notes, favorite_dishes,
                            photos, rank_order, tagged_friends)
        SELECT COALESCE(MAX(ranking_id), 0) + 1,%s, %s, %s, %s, %s, %s, %s, %s, %s, %s 
        FROM Rankings
        '''
        cmd = cur.mogrify(tmpl, (restaurant_id, account_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, tagged_friends))
        print_cmd(cmd)
        cur.execute(cmd)

    show_rankings(account_id)

    conn.commit()
# Hard Coded Test Rankings

rank_restaurant(1, 4, 10, 'special occasion', '2026-11-20', 'incredible','ravioli', 'photo11.jpg', 1, '2')

rank_restaurant(1, 2, 9, 'casual', '2026-11-21', 'even better 2nd time','dosa', 'photo12.jpg', 1, '3')