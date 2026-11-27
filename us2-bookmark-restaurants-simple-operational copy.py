from common import *


us='''
* Simple US2: Bookmark Restaurants

   As a:  User
 I want:  To save restaurants that I would like to try in the future to my “want to try” list 
So That:  I can remember to look at restaurants recommended through conversations or social media 

'''



print(us)

#show bookmarks (helper to print out current bookmarks)
def show_bookmarks(account_id):

    cols = 'b.bookmark_id b.date_saved b.restaurant_id b.account_id'

    tmpl =  f'''
SELECT {c(cols)}
  FROM Bookmark as b
       JOIN Restauarant as r ON b.restaurant_id = r.restaurant_id
 WHERE b.account_id = %s
 ORDER BY b.date_saved DESC;
'''
    cmd = cur.mogrify(tmpl, (account_id,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# bookmark a restaurant 
def bookmark_restaurant(account_id, restaurant_id):
    
    show_bookmarks(account_id)

    tmpl = '''
    SELECT bookmark_id
      FROM Bookmark
     WHERE account_id = %s
       AND restaurant_id = %s
'''
    cmd = cur.mogrify(tmpl, (account_id, restaurant_id))
    print_cmd(cmd)
    cur.execute(cmd)
    existing = cur.fetchone()

    # if restaurant already ranked by the user

   

    if existing:
        tmpl = '''
        DELETE FROM Bookmark
         WHERE account_id = %s AND restaurant_id = '%s';
'''
        cmd = cur.mogrify(tmpl, (account_id, restaurant_id))
        print_cmd(cmd)
        cur.execute(cmd)

    # if restaurant is not already ranked by the user
    else:
        tmpl = '''
        INSERT INTO Bookmark(bookmark_id, date_saved, restaurant_id, account_id)
        SELECT COALESCE(MAX(bookmark_id), 0) + 1, CURRENT_DATE, %s, %s
          FROM Bookmark;
        '''
        cmd = cur.mogrify(tmpl, (restaurant_id, account_id))
        print_cmd(cmd)
        cur.execute(cmd)

    show_bookmarks(account_id)

    conn.commit()
# Hard Coded Test Bookmarks

bookmark_restaurant(1, 3)
bookmark_restaurant(1, 3)
bookmark_restaurant(2, 1)