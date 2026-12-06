from common import *


us='''
* Complex US3: Creator Subscriptions

   As a:  User
 I want:  To subscribe to a creator’s restaurant guides
So That:  I can view recommendations from food influencers, bloggers, and professional food reviewers

'''



print(us)

#show creators (helper to print out current creators)
def show_creators():

    cols = 'c.account_id a.username a.firstname a.lastname c.referral_credits'

    tmpl =  f'''
SELECT {c(cols)}
  FROM Creator as c
       JOIN Account as a ON c.account_id = a.account_id
 ORDER BY a.username DESC;
'''
    cmd = cur.mogrify(tmpl)
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

# show all creators that a user is subscribed to 
def show_subscriptions(account_id):
    cols = 'c.subscription_id c.subscription_date c.subscriber_account_id c.creator_account_id'
    tmpl = f'''
    SELECT {c(cols)}
      FROM CreatorSubscription as c
     WHERE c.subscriber_account_id = %s
    ORDER BY c.subscription_date DESC;
'''

    cmd = cur.mogrify(tmpl, (account_id,))
    print_cmd(cmd)
    cur.execute(cmd)
    rows = cur.fetchall()
    show_table( rows, cols )

def subscribe_unsubscribe_from_creator(account_id, creator_account_id):
    show_subscriptions(account_id)
    tmpl = '''
    SELECT subscription_id
      FROM CreatorSubscription 
     WHERE subscriber_account_id = %s AND creator_account_id = %s;
'''
    
    cmd = cur.mogrify(tmpl, (account_id, creator_account_id))
    print_cmd(cmd)
    cur.execute(cmd)
    existing = cur.fetchone()

    # if they are already subscribed, unsubscribe from creator

    if existing:
        tmpl = '''
        DELETE FROM CreatorSubscription
         WHERE subscriber_account_id = %s AND creator_account_id = %s;
        '''
        cmd = cur.mogrify(tmpl, (account_id, creator_account_id))
        print_cmd(cmd)
        cur.execute(cmd)

    # if user is not already subscribe to creator, subscribe to creator
    else:
        tmpl = '''
        INSERT INTO CreatorSubscription(subscription_id, subscription_date, subscriber_account_id, creator_account_id)
        SELECT COALESCE(MAX(subscription_id), 0) + 1, CURRENT_DATE, %s, %s
          FROM CreatorSubscription;
        '''
        cmd = cur.mogrify(tmpl, (account_id, creator_account_id))
        print_cmd(cmd)
        cur.execute(cmd)

    show_subscriptions(account_id)

    conn.commit()

# Hard Coded Test Subscriptions

subscribe_unsubscribe_from_creator(2, 1)
subscribe_unsubscribe_from_creator(4, 3)
subscribe_unsubscribe_from_creator(2, 1)