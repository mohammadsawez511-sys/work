import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="khan_computers"
)

cursor=conn.cursor()

#===============Product table================

q1='''
CREATE TABLE products
(
pid INT PRIMARY KEY,
pname VARCHAR(50) NOT NULL,
pcategory VARCHAR (50) NOT NULL,
price DECIMAL(10,2)NOT NULL
)
'''
'''
cursor.execute(q1)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''
#===========supplier table===========
supp='''
    CREATE TABLE suppliers(
    s_id INT PRIMARY KEY,
    sname VARCHAR(50) NOT NULL,
    products VARCHAR(50)NOT NULL,
    ph_no VARCHAR(20) NOT NULL
    )
'''
'''cursor.execute(supp)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''
#=========Customer table============

cust='''
    CREATE TABLE Customer(
    c_id INT PRIMARY KEY,
    c_name VARCHAR(50) NOT NULL,
    ph_no VARCHAR (50) NOT NULL,
    city VARCHAR (25) NOT NULL
    )
'''
'''
cursor.execute(cust)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
    '''

#==========STOCK TABLE============

st='''
    CREATE TABLE stock (
    p_id INT PRIMARY KEY,
    qyt SMALLINT NOT NULL,
    date TIME_STAMP NOT NULL
    )
'''
'''
cursor.execute(st)
cursor.execute("SHOW TABLES")
for x in cursor:
    print(x)
'''

#==========SUPPLIER INSERT=========

supp_ins='''
INSERT INTO suppliers(s_id,sname,ph_no,product)
VALUES(%s,%s,%s,%s)
'''
S1=(1001,"zohan",5543545485,"moniter")
S2=(1002,"sawez",2015364985,"mouse")
S3=(1003,"noman",8446665307,"graphic card")
S4=(1004,"nawaz",9766372350,"keyboard")

cursor.execute(supp_ins,S1,S2,S3,S4)
conn.commit()


