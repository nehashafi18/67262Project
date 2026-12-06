from common import *


us='''
* NEW Complex US10: Depth Pricing


   As a:  Beli User
 I want:  To view more in depth pricing information for each restaurant I look up showing avg prices for a restaurant.
So That:  I can be more informed when searching for restaurants that fit my budget.

'''


print(us)

# Show restaurant/rankings (helper to print out )
def show_restaurants_rankings():

    cols = 'restaurant_id name cuisine price_level neighborhood city'

    tmpl =  f'''
    SELECT {c(cols)}
      FROM Restaurant;
'''
    cmd = cur.mogrify(tmpl, ())
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

    # show rankings
    cols = 'r.ranking_id r.restaurant_id r.account_id r.visit_date r.amount_spent'
    
    tmpl =  f'''
    SELECT {c(cols)}
      FROM Rankings as r
     ORDER BY r.visit_date;
'''
    cmd = cur.mogrify(tmpl, ())
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# display reservation details for a restaurant 
def depth_pricing(name):

    show_restaurants_rankings()

    cols = 'name price_level avg_spent num_reports'
    tmpl = f'''

    SELECT rest.name, rest.price_level, ROUND(AVG(r.amount_spent), 2), COUNT(*)
      FROM Restaurant AS rest
      JOIN Rankings AS r ON r.restaurant_id = rest.restaurant_id
     WHERE rest.name = %s
     GROUP BY rest.restaurant_id, rest.name, rest.price_level;

'''

    cmd = cur.mogrify(tmpl, (name,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# Hard Coded Test depth pricing

depth_pricing('Noodlehead')

