from common import *


us='''
* Complex US1: Rank Restaurant

   As a:  User
 I want:  To register a visit to a restaurant with my reaction and its relative ranking compared to other past rated restaurants.
So That:  It is placed correctly in my personal ranked list of restaurants.
'''



print(us)

#show rankings (helper to print out current rankings)
def show_rankings(account_id):

    cols = 'k.ranking_id k.account_id k.restaurant_id r.name k.rank_order k.score k.visit_date k.labels k.notes k.amount_spent'

    tmpl =  f'''
    SELECT {c(cols)}
      FROM Rankings as k
           JOIN Restaurant as r ON k.restaurant_id = r.restaurant_id
     WHERE k.account_id = %s
     ORDER BY k.rank_order;
'''
    cmd = cur.mogrify(tmpl, (account_id,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# show bookmarks (to verify trigger removed a bookmark once restaurant is ranked)
def show_bookmarks(account_id):

    cols = 'b.bookmark_id b.account_id b.restaurant_id r.name b.date_saved'

    tmpl = f'''
    SELECT {c(cols)}
      FROM Bookmark AS b
           JOIN Restaurant AS r ON r.restaurant_id = b.restaurant_id
     WHERE b.account_id = %s
     ORDER BY b.bookmark_id;
'''
    cmd = cur.mogrify(tmpl, (account_id,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# ranking restaurants function: if restaurant already ranked... update, else insert
def rank_restaurant(account_id, restaurant_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, amount_spent):
    
    show_rankings(account_id)
    show_bookmarks(account_id)

    tmpl = '''
    SELECT ranking_id, rank_order
      FROM Rankings
     WHERE account_id = %s
       AND restaurant_id = %s
'''
    cmd = cur.mogrify(tmpl, (account_id, restaurant_id))
    print_cmd(cmd)
    cur.execute(cmd)
    existing = cur.fetchone()


    # if restaurant already ranked by the user
    if existing:
        ranking_id, old_order = existing

        if rank_order < old_order:
            tmpl = '''
                UPDATE Rankings
                   SET rank_order = rank_order + 1
                 WHERE account_id = %s
                       AND rank_order >= %s
                       AND rank_order < %s
                       AND ranking_id != %s

            '''

            cmd = cur.mogrify(tmpl, (account_id, rank_order, old_order, ranking_id))
            print_cmd(cmd)
            cur.execute(cmd)

        elif rank_order > old_order:
            tmpl = '''
            UPDATE Rankings
               SET rank_order = rank_order - 1
             WHERE account_id = %s
                   AND rank_order >= %s
                   AND rank_order <= %s
                   AND ranking_id != %s
'''
            cmd = cur.mogrify(tmpl, (account_id, old_order, rank_order, ranking_id))
            print_cmd(cmd)
            cur.execute(cmd)

        tmpl = '''
        UPDATE Rankings
           SET score = %s, labels = %s, visit_date = %s, notes = %s, favorite_dishes = %s, photos = %s, rank_order = %s, amount_spent = %s
         WHERE ranking_id = %s
        '''
        cmd = cur.mogrify(tmpl, (score, labels, visit_date, notes, favorite_dishes, photos, rank_order, amount_spent, ranking_id))
        print_cmd(cmd)
        cur.execute(cmd)

    # if restaurant is not already ranked by the user
    else:
        tmpl = '''
        UPDATE Rankings
            SET rank_order = rank_order + 1
        WHERE account_id = %s
            AND rank_order >= %s
'''
        cmd = cur.mogrify(tmpl, (account_id, rank_order))
        print_cmd(cmd)
        cur.execute(cmd)

        tmpl = '''
        INSERT INTO Rankings(ranking_id, restaurant_id, account_id,
                            score, labels, visit_date, notes, favorite_dishes,
                            photos, rank_order, amount_spent)
        SELECT COALESCE(MAX(ranking_id), 0) + 1,%s, %s, %s, %s, %s, %s, %s, %s, %s, %s
        FROM Rankings
        '''
        cmd = cur.mogrify(tmpl, (restaurant_id, account_id, score, labels, visit_date, notes, favorite_dishes, photos, rank_order, amount_spent))
        print_cmd(cmd)
        cur.execute(cmd)

    show_rankings(account_id)
    show_bookmarks(account_id)


    
# Hard Coded Test Rankings

rank_restaurant(1, 4, 10, 'special occasion', '2026-11-20', 'incredible','ravioli', 'photo11.jpg', 1, 185)
rank_restaurant(3, 2, 9, 'casual', '2026-11-21', 'even better 2nd time','dosa', 'photo12.jpg', 1, 25)
rank_restaurant(3, 4, 9, 'casual', '2026-12-06', 'good','everything', 'photo13.jpg', 4, 34)