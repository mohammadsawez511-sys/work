import pymysql
import pymysql

con = pymysql.connect(
        host="localhost",
        user="root",
        password ="bismillah",
        database= "MOBILE_SHOP"
)

mycursor=con.cursor()
# mycursor.execute("CREATE DATABASE MOBILE_SHOP")
mycursor.execute("SHOW DATABASES")
for i in mycursor:
        print(i)
