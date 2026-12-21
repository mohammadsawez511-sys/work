
from tkinter import *
from tkinter import messagebox
from db_script import conn


def supplier_entry():
    r = Tk()
    def supplier_sumbit():
        sid = L01.get().strip()
        sname = L02.get().strip()
        pno = L03.get().strip()
        product_name = L04.get().strip()
        qty = L05.get().strip()


        if len(sid)==0 or len(sname)==0 or len(pno)==0 or len(product_name)==0 or len(qty)==0:
            messagebox.showwarning("ERROR","FILL THE ALL FILED ARE COMPURSARY")
            return
        else :
                            cursor = conn.cursor()
                            q = """
                            INSERT INTO supplier(sid,sname,pno,product_name,qty)
                            VALUES (%s, %s, %s, %s,%s)
                            """
                            pr = (sid,sname,pno,product_name,qty)
                            cursor.execute(q,pr)
                            conn.commit()
        
                            a = '''SELECT * from supplier '''
                            cursor.execute(a)
                            for i in cursor.fetchall():
                                print(i)
                            
        L01.delete(0,END)  
        L02.delete(0,END)
        L03.delete(0,END)
        L04.delete(0,END)
        L05.delete(0,END)  
        

    L0 = Label(r,text="Supplier Entry",font=("Poppins",30, "bold"))
    L0.grid(row=0, column=0, columnspan=2, pady=25)

    L1 = Label(r,text="Supplier ID :",font=("Poppins",20, "bold"))
    L1.grid(row=1,column=0, padx=15, pady=12, sticky="w")

    L01 = Entry(r,font=("Poppins", 14), width=25)
    L01.grid(row=1,column=1, padx=15, pady=12)

    L2 = Label(r,text="Supplier Name :",font=("Poppins",20, "bold"))
    L2.grid(row=2,column=0, padx=15, pady=12, sticky="w")

    L02 = Entry(r,font=("Poppins", 14), width=25)
    L02.grid(row=2,column=1, padx=15, pady=12)

    L3 = Label(r,text="Supplier No :",font=("Poppins",20, "bold"))
    L3.grid(row=3,column=0, padx=15, pady=12, sticky="w")

    L03 = Entry(r,font=("Poppins", 14), width=25)
    L03.grid(row=3,column=1, padx=15, pady=12)

    L4 = Label(r,text="Product Name :",font=("Poppins",20, "bold"))
    L4.grid(row=4,column=0, padx=15, pady=12, sticky="w")

    L04 = Entry(r,font=("Poppins", 14), width=25)
    L04.grid(row=4,column=1, padx=15, pady=12)

    L5 = Label(r,text="Product QTY :",font=("Poppins",20, "bold"))
    L5.grid(row=5,column=0, padx=15, pady=12, sticky="w")

    L05 = Entry(r,font=("Poppins", 14), width=25)
    L05.grid(row=5,column=1, padx=15, pady=12)

    b1 = Button(r,text="SUBMIT",font=("Poppins", 14, "bold"),command=supplier_sumbit)
    b1.grid(row=6, column=0, columnspan=2, pady=20)


