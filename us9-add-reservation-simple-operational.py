
from common import *


us='''
* Simple US9: Add Reservation

   As a:  Beli Partner: Reservation Network
 I want:  To add a new reservation slot into a restaurant’s reservations.
So That:  Beli users always are updated and can view restaurant’s latest available tables.

'''


print(us)

#show friends (helper to print out current friendships)
def show_reservations():

    cols = 'reservation_id restaurant_id res_date res_time party_size is_booked'

    tmpl =  f'''
    SELECT {c(cols)}
      FROM Reservation AS r
     ORDER BY reservation_id desc;
'''
    cmd = cur.mogrify(tmpl, ())
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# NEED TO MAKE RESERVIONS_ID POPULATE AUTOMATICALLY
# display reservation details for a restaurant 
def add_reservations(restaurant_id, res_date, res_time, party_size):

    show_reservations()
 
    # check if reservation already exists
    tmpl = f'''
    SELECT reservation_id
      FROM Reservation
     WHERE restaurant_id = %s
           AND res_date = %s
           AND res_time = %s;
'''

    cmd = cur.mogrify(tmpl, (restaurant_id, res_date, res_time))
    print_cmd(cmd)
    cur.execute(cmd)
    existing = cur.fetchone()

    # If reservation already exists
    if existing:
        print(f'Reservation already exists')

    # If reservation does not already exist
    else:
        # Show raw data 
        tmpl = '''

        INSERT INTO Reservation (reservation_id, restaurant_id, res_date, res_time, party_size, is_booked)
        SELECT COALESCE(MAX(reservation_id), 0) + 1, %s, %s, %s, %s, FALSE
          FROM Reservation;

'''
        cmd = cur.mogrify(tmpl, (restaurant_id, res_date, res_time, party_size))
        print_cmd(cmd)
        cur.execute(cmd)
        conn.commit()


    show_reservations()


# Hard Coded Test Friendships

add_reservations(3, '2026-12-18', '18:00', 5)

