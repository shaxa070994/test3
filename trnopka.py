

# import psycopg2

# db_info = {
#     'database' : 'shaxa',
#     'user' : 'postgres',
#     'password' : '123',
#     'host' : 'localhost',
#     'port' : 5432
# }

# conn = psycopg2.connect(**db_info)

# cur = conn.cursor()

##############    1    ###########

# post_list_query = ''' select * from post;'''

# get_post_query = ''' select * from post where id = 3; '''

# cur.execute(get_post_query)

# post_data = cur.fetchone()

# for post in post_data:
#     print(post)


##############    2    ###########


# insert_post_query = ''' 
#     insert into post (title, location, caption) 
#     values('dars', 'uy', 'GoAhead') returning *;
# '''
# cur.execute(insert_post_query)
# conn.commit()

# tablecha = '''select * from post;'''
# cur.execute(tablecha)

# table_malumot = cur.fetchall()
# print(table_malumot)

# cur.close()
# conn.close()


##############    3    ###########

# 1) 
# create_table_query = ''' 

# create table if not exists testing_create_table(
#     id serial primary key,
#     name varchar(122),
#     email text,
#     created_at timestamp default now()
# );

# '''
# create_table = cur.execute(create_table_query)
# conn.commit()

# print(create_table)

#2)
# create_table_info = '''select * from testing_create_table;'''
# info = cur.execute(create_table_info)
# print(cur.fetchall())

#3)

# create_info = '''
# insert into testing_create_table(name)
# values('shaxa'),
#         ('jama'),
#         ('java');
# '''
# kiritish = cur.execute(create_info)
# conn.commit()


# #4)
# test1 = '''select * from testing_create_table;'''

# test2 = cur.execute(test1)
# test3 = cur.fetchall()
# for i in test3:
#     print(i)



# cur.close()
# conn.close()


#----------------------------------------------------------

import psycopg2

db_info = {

    'database' : 'shaxa',
    'user' : 'postgres',
    'password' : '123',
    'host' : 'localhost',
    'port' : 5432
}

conn = psycopg2.connect(**db_info)
cur = conn.cursor()


name = input('Ismingiz : ')
email = (input('Yoshingiz'))

test3 = '''

    insert into testing_create_table(name, email)
    values(%s,%s);

'''
test3_db = (name, email)
test4 = cur.execute(test3, test3_db)
conn.commit()
print('Person added')

