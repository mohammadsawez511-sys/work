#pyton

from tkinter import *
from db_script import conn
from tkinter import messagebox


def customer_entry():
    r = Tk()
    def customer_submit():
        c_id = L01.get().strip()
        c_name = L02.get().strip()
        c_no = L03.get().strip()
        c_city = L04.get().strip()

        if len(c_id)==0 or len(c_name)==0 or len(c_no)==0 or len(c_city)==0:
            messagebox.showwarning("ERROR","FILL THE ALL FILED ARE COMPURSARY")
            return
        else :
                    cursor = conn.cursor()
                    q = """
                    INSERT INTO customer(c_id, c_name, c_no,c_city)
                    VALUES (%s, %s, %s, %s)
                    """
                    pr = (c_id,c_name,c_no,c_city)
                    cursor.execute(q,pr)
                    conn.commit()

                    a = '''SELECT * from customer '''
                    cursor.execute(a)
                    for i in cursor.fetchall():
                        print(i)
                    
                    L01.delete(0,END)  
                    L02.delete(0,END)
                    L03.delete(0,END)
                    L04.delete(0,END)  
    L0 = Label(r,text="Customer Entry",font=("Poppins",30, "bold"))
    L0.grid(row=0, column=0, columnspan=2, pady=25)

    L1 = Label(r,text="Customer ID :",font=("Poppins",20, "bold"))
    L1.grid(row=1,column=0, padx=15, pady=12, sticky="w")

    L01 = Entry(r,font=("Poppins", 14), width=25)
    L01.grid(row=1,column=1, padx=15, pady=12)

    L2 = Label(r,text="Customer Name :",font=("Poppins",20, "bold"))
    L2.grid(row=2,column=0, padx=15, pady=12, sticky="w")

    L02 = Entry(r,font=("Poppins", 14), width=25)
    L02.grid(row=2,column=1, padx=15, pady=12)

    L3 = Label(r,text="Customer No :",font=("Poppins",20, "bold"))
    L3.grid(row=3,column=0, padx=15, pady=12, sticky="w")

    L03 = Entry(r,font=("Poppins", 14), width=25)
    L03.grid(row=3,column=1, padx=15, pady=12)

    L4 = Label(r,text="Customer City :",font=("Poppins",20, "bold"))
    L4.grid(row=4,column=0, padx=15, pady=12, sticky="w")

    L04 = Entry(r,font=("Poppins", 14), width=25)
    L04.grid(row=4,column=1, padx=15, pady=12)

    # L5 = Label(r,text="Buy product name  :",font=("Poppins",20, "bold"))
    # L5.grid(row=5,column=0, padx=15, pady=12, sticky="w")

    # L05 = Entry(r,font=("Poppins", 14), width=25)
    # L05.grid(row=5,column=1, padx=15, pady=12)

    b1 = Button(r,text="SUBMIT",font=("Poppins", 14, "bold"),command=customer_submit)
    b1.grid(row=6, column=0, columnspan=2, pady=20)


