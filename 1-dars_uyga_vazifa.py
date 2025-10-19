

# import psycopg2

# db_info = {
#     "database": "shaxa",
#     "user": "postgres",
#     "password": "123", 
#     "host": "localhost",
#     "port": 5432
# }

# class Person:
#     def __init__(self, name=None, age=None):
#         self.name = name
#         self.age = age

#     def save(self):
#         conn = psycopg2.connect(**db_info)
#         cur = conn.cursor() 
#         query = '''
#             INSERT INTO person (name, age)
#             VALUES (%s, %s);
#         '''
#         cur.execute(query, (self.name, self.age))
#         conn.commit()
#         cur.close()
#         conn.close()
#         print("Ma'lumot saqlandi.")

#     def get_all_person(self):
#         conn = psycopg2.connect(**db_info)
#         cur = conn.cursor()
#         query = 'SELECT * FROM person ORDER BY id;'
#         cur.execute(query)
#         results = cur.fetchall()
#         cur.close()
#         conn.close()
#         return results

#     def get_person(self, person_id):
#         conn = psycopg2.connect(**db_info)
#         cur = conn.cursor()
#         query = 'SELECT * FROM person WHERE id = %s;'
#         cur.execute(query, (person_id,))
#         result = cur.fetchone()
#         cur.close()
#         conn.close()
#         return result





# p = Person("Ali", 25)
# p.save()

# p2 = Person()
# all_people = p2.get_all_person()
# print("Barcha odamlar:", all_people)

# one_person = p2.get_person(1)
# print("ID 1 odam:", one_person)



# ###########################################################################################


# from decimal import Decimal, getcontext

# getcontext().prec = 10

# usd_to_uzs = Decimal("12600.50")

# def usd_to_uzs_convert(usd):
#     return Decimal(usd) * usd_to_uzs

# def uzs_to_usd_convert(uzs):
#     return Decimal(uzs) / usd_to_uzs

# print("100 USD =", usd_to_uzs_convert("100"), "UZS")
# print("2521000 UZS =", uzs_to_usd_convert("2521000"), "USD")



####################################################################################


import psycopg2

db = {
    'database' : 'shaxa',
    'user' : 'postgres',
    'password' : '123',
    'host' : 'localhost',
    'port' : 5432

}


class Person:
    def __init__(self, username = None, age = None):
        self.username = username,
        self.age = age


    def save(self):

        conn = psycopg2.connect(**db)
        cur = conn.cursor()

        save_person = '''
            insert into person(full_name, age)
            values (%s, %s);
            '''
        cur.execute(save_person, (self.username, self.age))
        conn.commit()
        cur.close()
        conn.close()
        print("Ma'lumot saqlandi")

    
    def get_all_person(self):
        conn = psycopg2.connect(**db)
        cur = conn.cursor()

        all_person = '''
            select * from person order by id;

        '''
        cur.execute(all_person)
        result = cur.fetchall()
        cur.fetchall()
        cur.close()
        conn.close()
        return result
    
    def get_person(self, person_id):
        self.person_id = person_id

        conn = psycopg2.connect(**db)
        cur = conn.cursor()
        
        query = '''

            select * from person where id = %s;
            
            '''
        cur.execute(query, (person_id))
        result = cur.fetchone()
        cur.close()
        conn.close()
        return result
    

# person = Person('test2', 23)
# person.save()

# person2 = Person()
# all_people = person2.get_all_person()
# print('Hamma odamlar : ', all_people)

person3 = Person()
result = person3.get_person("2")
print(result)