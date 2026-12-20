
from tkinter import *
from db_script import conn
from tkinter import messagebox


def product_entry():
    r = Tk()

    def sumbit_product():
        pid = product_id.get().strip()
        pname = L02.get().strip()
        pcategory = L03.get().strip()
        price = L04.get().strip()

        if len(pid)==0 or len(pname)==0 or len(pcategory)==0 or len(price)==0:
            messagebox.showwarning("ERROR","FILL THE ALL FILED ARE COMPURSARY")
            return
        else :
            cursor = conn.cursor()
            q = """
            INSERT INTO products (pid, pname, pcategory, price)
            VALUES (%s, %s, %s, %s)
            """
            pr = (pid, pname, pcategory, price)
            cursor.execute(q,pr)
            conn.commit()

            a = '''SELECT * from products '''
            cursor.execute(a)
            for i in cursor.fetchall():
                print(i)

            product_id.delete(0,END)  
            L02.delete(0,END)
            L03.delete(0,END)
            L04.delete(0,END)  

    L0 = Label(r,text="product Entry",font=("Poppins",30, "bold"))
    L0.grid(row=0, column=0, columnspan=2, pady=25)

    L1 = Label(r,text="Product ID :",font=("Poppins",20, "bold"))
    L1.grid(row=1,column=0, padx=15, pady=12, sticky="w")

    product_id = Entry(r,font=("Poppins", 14), width=25)
    product_id.grid(row=1,column=1, padx=15, pady=12)

    L2 = Label(r,text="Product Name :",font=("Poppins",20, "bold"))
    L2.grid(row=2,column=0, padx=15, pady=12, sticky="w")

    L02 = Entry(r,font=("Poppins", 14), width=25)
    L02.grid(row=2,column=1, padx=15, pady=12)

    L4 = Label(r,text="Price :",font=("Poppins",20, "bold"))
    L4.grid(row=4,column=0, padx=15, pady=12, sticky="w")

    L04 = Entry(r,font=("Poppins", 14), width=25)
    L04.grid(row=4,column=1, padx=15, pady=12)

    L3 = Label(r,text="Category :",font=("Poppins",20, "bold"))
    L3.grid(row=3,column=0, padx=15, pady=12, sticky="w")

    L03 = Entry(r,font=("Poppins", 14), width=25)
    L03.grid(row=3,column=1, padx=15, pady=12)



    b1 = Button(r,text="SUBMIT",font=("Poppins", 14, "bold"),command=sumbit_product)
    b1.grid(row=5, column=0, columnspan=2, pady=20)


