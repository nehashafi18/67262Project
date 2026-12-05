from common import *


us='''
* Complex US8: Tracking Friends


   As a:  Manager
 I want:  To track number of new friends a user has connected with within various times of joining Beli.
So That:  Understand the type of network effects and strength of friend recommendation incentives that Beli currently has.

'''


print(us)

#show friends (helper to print out current friendships)
def show_friends():

    cols = 'f.account_id f.friend_account_id f.date_connected a.account_creation_date'

    tmpl =  f'''
    SELECT {c(cols)}
      FROM Friendship AS f
           JOIN Account AS a ON a.account_id = f.account_id
     ORDER BY f.account_id, f.friend_account_id;
'''
    cmd = cur.mogrify(tmpl, ())
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# display reservation details for a restaurant 
def track_friends(days):
    
    cols = 'users_added_friends_in_window total_users percent_of_users'
    tmpl = f'''

    WITH total AS (
        SELECT COUNT(*) AS n
          FROM Account
    )
    SELECT COUNT(DISTINCT a.account_id), total.n, ROUND((100.0 * COUNT(DISTINCT a.account_id)/total.n), 2)
      FROM Account AS a
           JOIN Friendship AS f ON a.account_id = f.account_id
                                OR a.account_id = f.friend_account_id
           CROSS JOIN total
     WHERE f.date_connected - a.account_creation_date <= %s
     GROUP BY total.n;

'''

    cmd = cur.mogrify(tmpl, (days,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# Show raw data 
show_friends()

# User Input Test 
days = int(input("Enter a number of days: "))

track_friends(days)

# Hard Coded Test Friendships

track_friends(7)

