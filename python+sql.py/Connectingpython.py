import sqlite3
a=sqlite3.connect('Database1.db')
b=a.cursor()
b.execute('create table AMAZON1(&prod_id,&prod_name char,&prod_cost)')
b.execute("insert into AMAZON1 values(1,'iphone11',1000)")
b.execute("insert into AMAZON1 values(2,'iphone12',2000)")
b.execute("insert into AMAZON1 values(3,'iphone13',3000)")
b.execute("insert into AMAZON1 values(4,'iphone14',4000)")
a.commit()

res=b.execute('select * from AMAZON1')
print(list(res))
