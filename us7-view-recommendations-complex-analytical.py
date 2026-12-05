from common import *


us='''
* Complex US7: View Recommendations


   As a:  Manager
 I want:  To view recommended restaurants that are above an 8.0 Beli rating.
So That:  I can choose which restaurants to feature in recommendations to users.

'''


print(us)

#show reccomendations (helper to print out current rankings)
def show_recommendations(city):

    cols = 'rest.name rest.city r.ranking_id r.score r.account_id'

    tmpl =  f'''
    SELECT {c(cols)}
      FROM Rankings AS r
           JOIN Restaurant AS rest ON rest.restaurant_id = r.restaurant_id
     WHERE rest.city = %s
     ORDER BY rest.name, r.score DESC;
'''
    cmd = cur.mogrify(tmpl, (city,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# display reservation details for a restaurant 
def view_recommendations(city):
    
    show_recommendations(city)

    cols = 'name city cuisine avg_ranking num_ranking'
    tmpl = f'''
    SELECT rest.name, rest.city, rest.cuisine, ROUND(AVG(r.score), 2), COUNT(ranking_id)
      FROM Rankings as r
           JOIN Restaurant as rest ON rest.restaurant_id = r.restaurant_id
     WHERE rest.city = %s
     GROUP BY rest.restaurant_id, rest.name, rest.cuisine
    HAVING AVG(r.score) > 8.0
     ORDER BY AVG(r.score) DESC, COUNT(r.ranking_id) DESC;
'''

    cmd = cur.mogrify(tmpl, (city,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# User Input Test ** DO I NEED TO SHOW DATA BEFORE THIS POPS UP
city_name = input("Enter a city name: ").strip()

view_recommendations(city_name)

# Hard Coded Test Recommendations

view_recommendations("Pittsburgh")

