from common import *


us='''
* Complex US5: Check Activity

   As a:  User
 I want:  To check my monthly recap of my top cuisines, restaurants visited, time spent at restaurants, top ranked restaurants, favorite dishes, and top cities
So That:  I can track my activity and exploration of new cuisines, while also checking how much on average I am enjoying the restaurants

'''



print(us)

#show activity per month
def show_monthly_recap(account_id, month, year):
    print("MONTHLY RECAP: " + str(month) + "/" + str(year))
    cols = 'all_restaurants minutes'
    print("Activity:\n")
    tmpl =  '''
    SELECT COUNT(ranking_id) AS all_restaurants, COUNT(ranking_id) * 105 AS minutes
    FROM Rankings 
    WHERE account_id = %s AND EXTRACT(MONTH FROM visit_date) = %s AND EXTRACT(YEAR FROM visit_date) = %s
'''
    cmd = cur.mogrify(tmpl, (account_id, month, year))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

    print("Average Rating:\n")
    cols = 'avg_rating'
    tmpl = '''
    SELECT ROUND(AVG(score), 2) AS avg_rating
    FROM Rankings
    WHERE account_id = %s AND EXTRACT(MONTH FROM visit_date) = %s AND EXTRACT(YEAR FROM visit_date) = %s
'''
    cmd = cur.mogrify(tmpl, (account_id, month, year))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

    print("Rankings")
    cols = 'name cuisine score visit_date'

    tmpl =  '''
    SELECT r1.name, r1.cuisine, r2.score, r2.visit_date
    FROM Restaurant AS r1
        JOIN Rankings AS r2 ON r1.restaurant_id = r2.restaurant_id
    WHERE r2.account_id = %s AND EXTRACT(MONTH FROM r2.visit_date) = %s AND EXTRACT(YEAR FROM r2.visit_date) = %s
    ORDER BY r2.score DESC, r2.visit_date DESC
    LIMIT 5
'''

    cmd = cur.mogrify(tmpl, (account_id, month, year))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

    print("Favorite Dishes:\n")
    cols = 'name favorite_dishes'
    tmpl =  '''
    SELECT r1.name, r2.favorite_dishes
    FROM Restaurant AS r1
        JOIN Rankings AS r2 ON r1.restaurant_id = r2.restaurant_id
    WHERE r2.account_id = %s AND EXTRACT(MONTH FROM r2.visit_date) = %s AND EXTRACT(YEAR FROM r2.visit_date) = %s
    ORDER BY r2.score DESC, r2.visit_date DESC
    LIMIT 5
'''
    cmd = cur.mogrify(tmpl, (account_id, month, year))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

    print("Top Cuisines")
    cols = 'cuisine num_visits'
    tmpl =  '''
    SELECT r1.cuisine, COUNT(r2.ranking_id) AS num_visits
    FROM Restaurant AS r1
        JOIN Rankings AS r2 ON r1.restaurant_id = r2.restaurant_id
    WHERE r2.account_id = %s AND EXTRACT(MONTH FROM r2.visit_date) = %s AND EXTRACT(YEAR FROM r2.visit_date) = %s
    GROUP BY r1.cuisine
    ORDER BY num_visits DESC, r1.cuisine ASC
    LIMIT 5;
'''

    cmd = cur.mogrify(tmpl, (account_id, month, year))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

    print("Top Locations")
    cols = 'neighborhood city visits'
    tmpl =  '''
    SELECT r1.neighborhood, r1.city, COUNT(r2.ranking_id) AS num_visits
    FROM Restaurant AS r1
        JOIN Rankings AS r2 ON r1.restaurant_id = r2.restaurant_id
    WHERE r2.account_id = %s AND EXTRACT(MONTH FROM r2.visit_date) = %s AND EXTRACT(YEAR FROM r2.visit_date) = %s
    GROUP BY r1.neighborhood, r1.city
    ORDER BY num_visits DESC, r1.city ASC, r1.neighborhood ASC
    LIMIT 5;
'''

    cmd = cur.mogrify(tmpl, (account_id, month, year))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# Hard Coded Test Recap

show_monthly_recap(1, 10, 2026)