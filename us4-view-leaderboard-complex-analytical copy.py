from common import *


us='''
* Complex US4: View Leaderboard

   As a:  User
 I want:  To see local (city) and global leaderboards and my own position 
So That:  I can engage in friendly competition with fellow food enthusiasts and be motivated to try new places and items

'''



print(us)

#show overall leaderboard (helper to print out overall leaderboard)
def show_overall_leaderboard():

    cols = 'rank_position account_id username default_city total_rankings'

    tmpl =  f'''
    WITH overall_leaderboard AS (
        SELECT a.account_id, a.username, a.default_city, COUNT(r.ranking_id) AS total_rankings
        FROM Account AS a
        LEFT JOIN Rankings AS r ON a.account_id = r.account_id
        GROUP BY a.account_id, a.username, a.default_city
    )

    SELECT RANK() OVER w AS rank_position, account_id, username, default_city, total_rankings
    FROM overall_leaderboard 
    WINDOW w AS (ORDER BY total_rankings DESC)
    ORDER BY rank_position, username;

'''
    cmd = cur.mogrify(tmpl)
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# show city leaderboard 
def show_city_leaderboard(city):
    cols = 'rank_position account_id username default_city total_rankings'
    tmpl = '''
    WITH city_leaderboard AS (
        SELECT a.account_id, a.username, a.default_city, COUNT(r.ranking_id) AS total_rankings
        FROM Account AS a
        LEFT JOIN Rankings AS r ON a.account_id = r.account_id
        WHERE a.default_city = %s
        GROUP BY a.account_id, a.username, a.default_city
    )

    SELECT RANK() OVER w AS rank_position, account_id, username, default_city, total_rankings
    FROM city_leaderboard 
    WINDOW w AS (ORDER BY total_rankings DESC)
    ORDER BY rank_position, username;
'''

    cmd = cur.mogrify(tmpl, (city, ))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table(rows, cols)

# Hard Coded Test Leaderboards

show_overall_leaderboard()
show_city_leaderboard('Pittsburgh')