import sqlite3
conn = sqlite3.connect('database.db')
# sql = """
#  CREATE TABLE emp1(
#     id INTEGER PRIMARY KEY autoincrement,
#     name VARCHAR(100),
#     MOB VARCHAR(50),
#     city VARCHAR(50)
#     )
#     """

# sql = """
# insert into emp1(name, MOB, city)
#     values("abc","12345678","jpr"),
#     ("tanvi","12342678","ajmer"),
#     ("tanu","125678","kota")
# """

# sql="select * from emp1"
# res= conn.execute(sql)
# for row in res:
#     print(row)
    
# sql= "delete from emp1 where id=1"

sql= "select * from emp1 order by name desc"
res= conn.execute(sql)
for row in res:
     print(row)

# sql="update emp1 set city= 'pune', name='manu' where id=3"
conn.execute(sql)
conn.commit()
conn.close()

#not executed yet:

# import sqlite3
# # create database
# conn=sqlite3.connect("db1.db")
# sql= 'select* from emp order by name DESC'
# data=conn.execute(sql)
# for m in data:
#     print(m)
# id=input("id to delete:")
# conn.execute("delete from emp where id=" + id)
# conn.commit()
# conn.close()
    
