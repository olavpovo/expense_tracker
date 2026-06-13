import psycopg
from datetime import datetime

def import_to_db(info):
    dbname="dbname=test"
    host="host=192.168.1.55"
    user="user=postgres"
    password="password=aaaaaa"

    with psycopg.connect(f"{host} {dbname} {user} {password}") as db_connection:
        with db_connection.cursor() as cur:
            # cur.execute(
            #     "SELECT * FROM test22")
            # for record in cur:
            #     print(record)

            cur.execute("INSERT INTO test22 (num, data) VALUES (%s, %s)",
                (info[0], info[1]))


        
day=datetime.strftime(datetime.today(), "%d.%m.%y")
time=datetime.strftime(datetime.today(), "%H:%M")
info=[]
info.append(day)
info.append(time)
print(day,time)
import_to_db(info)




## Function to import an entry into the db.





