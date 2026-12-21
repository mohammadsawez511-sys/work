import mysql.connector

conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="bismillah",
        database="MOBILE_SHOP"
        
        
)

mycursor=conn.cursor()
# mycursor.execute("CREATE DATABASE MOBILE_SHOP")
# mycursor.execute("SHOW DATABASES")
# for i in mycursor:
#         print(i)


# q1='''
# CREATE TABLE products
# (
# pid INT PRIMARY KEY,
# pname VARCHAR(50) NOT NULL,
# pcategory VARCHAR (50) NOT NULL,
# price DECIMAL(10,2)NOT NULL
# )

# '''
# mycursor.execute(q1)
# mycursor.execute("SHOW TABLES")
# for x in mycursor:
#     print(x)        


# q2='''
# CREATE TABLE Supplier
# (
# sid INT PRIMARY KEY,
# sname VARCHAR(50) NOT NULL,
# pno VARCHAR (20) NOT NULL,
# product_name VARCHAR(40) NOT NULL,
# QTY INT NOT NULL
# )

# '''
# mycursor.execute(q2)
# mycursor.execute("SHOW TABLES")
# for x in mycursor:
#     print(x)        




# q3='''
# CREATE TABLE customer
# (
# c_id INT PRIMARY KEY,
# c_name VARCHAR(50) NOT NULL,
# c_no VARCHAR (20) NOT NULL,
# c_city VARCHAR(40) NOT NULL

# )

# '''
# mycursor.execute(q3)
# mycursor.execute("SHOW TABLES")
# for x in mycursor:
#     print(x)    





''''           delete tbale q   '''
# mycursor.execute("DROP TABLE products")
# conn.commit()

# print("Table deleted successfully")