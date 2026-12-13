import pymysql

con = pymysql.connect(
        host="localhost",
        user="root",
        password ="bismillah",
        database="ecomerse"
)
mycursor=con.cursor()
# mycursor.execute("CREATE DATABASE IF NOT EXISTS ecomerse")
# mycursor.execute("SHOW DATABASES")
# for i in mycursor:
#         print(i)



'''            CREATE TABLE supplier         '''
# supplier = '''
#      CREATE TABLE supplier(
#          sid INT PRIMARY KEY AUTO_INCREMENT,
#          supplier_name VARCHAR(50),
#          phone_number INT 
#          )
#      '''


'''             CREATE TABLE products     '''
#     p = '''
#          CREATE TABLE products(
#              pid INT PRIMARY KEY AUTO_INCREMENT,
#              pname VARCHAR(50),
#              price INT 
#              )
# '''  

'''               CREATE TABLE purchase    '''
pur_table = '''
        CREATE TABLE IF NOT EXISTS purchase(
        purID INT PRIMARY KEY AUTO_INCREMENT,
        sid INT,
        pid INT,
        pur_qty INT NOT NULL,
        pur_time timestamp default current_timestamp,

        FOREIGN KEY (sid) REFERENCES supplier(sid),
        FOREIGN KEY (pid) REFERENCES products(pid)
        )
    
    '''

'''             CREATE TABLE customer      '''
cust = '''
    CREATE TABLE IF NOT EXISTS customer(
    )

'''



# '''          SHOW TABLES                      '''
# mycursor.execute(p)
# mycursor.execute("show tables")
# for i in mycursor:
#      print(i)




