from common import *


us='''
* Complex US6: Display Reservations


   As a:  Beli Partner: Reservation Network
 I want:  To display the open reservation slots at a restaurant based off a users preference of restaurant and fit the preferred party size
So That:  Beli users can find and book a table that works for their group

'''


print(us)

#show reservations (helper to print out current reservations)
def show_reservations(restaurant_name):

    cols = 'r.reservation_id rest.name r.res_date r.res_time r.party_size is_booked'

    tmpl =  f'''
    SELECT {c(cols)}
    FROM Reservation as r
         JOIN Restaurant as rest ON rest.restaurant_id = r.restaurant_id
    WHERE rest.name = %s
    ORDER BY rest.name, r.res_date, r.res_time;
'''
    cmd = cur.mogrify(tmpl, (restaurant_name,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )


# display reservation details for a restaurant 
def display_reservations(restaurant_name, party_size):
    
    show_reservations(restaurant_name)

    cols = 'rest.name r.res_date r.res_time r.party_size'
    tmpl = f'''
    SELECT {c(cols)}
      FROM Reservation as r
           JOIN Restaurant as rest ON rest.restaurant_id = r.restaurant_id
     WHERE rest.name = %s
           AND party_size = %s 
           AND is_booked = FALSE
'''

    cmd = cur.mogrify(tmpl, (restaurant_name, party_size))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# User Input Test ** DO I NEED TO SHOW DATA BEFORE THIS POPS UP
restaurant_name = input("Enter a restaurant name: ").strip()
party_size = int(input("Enter your party size: "))

display_reservations(restaurant_name, party_size)

# Hard Coded Test Reservations

display_reservations("Noodlehead", 6)

