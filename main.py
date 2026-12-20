
from tkinter import *
import supplier_int
import customer_int
import purchase_int
import product_int
import sales_int


def suppliers_entry():
    supplier_int.supplier_entry()

def customers_entry():
    customer_int.customer_entry()

def purchases_entry():   
    purchase_int.purchase_entry() 

def products_entry():
    product_int.product_entry()    

def sales_entry():
    sales_int.sale_entry()
r = Tk()
r.title("FAIZAN MOBILE SHOP")

L1 = Label(r,text="FAIZAN MOBILE SHOP",font=("Poppins",30, "bold"), bg="#EEF2F6",fg="#1E293B")
L1.grid(row=0, column=0, columnspan=3, pady=20)

r.grid_columnconfigure(0, weight=1)
r.grid_columnconfigure(1, weight=1)
r.grid_columnconfigure(2, weight=1)

        
Button1 = Button(r,text="Supplier Entry",font=("Poppins", 14, "bold"), width=18,command=suppliers_entry)
Button1.grid(row=1, column=0, padx=15, pady=15)

Button2 = Button(r,text="Supplier List",font=("Poppins", 14, "bold"), width=18)
Button2.grid(row=1, column=1, padx=15, pady=15)

Button3 = Button(r,text="Product Entry",font=("Poppins", 14, "bold"), width=18,command=products_entry)
Button3.grid(row=1, column=2, padx=15, pady=15)

Button4 = Button(r,text="Product List",font=("Poppins", 14, "bold"), width=18)
Button4.grid(row=2, column=0, padx=15, pady=15)

Button5 = Button(r,text="Purchase Entry",font=("Poppins", 14, "bold"), width=18,command=purchases_entry)
Button5.grid(row=2, column=1, padx=15, pady=15)

Button6 = Button(r,text="Purchase List",font=("Poppins", 14, "bold"), width=18)
Button6.grid(row=2, column=2, padx=15, pady=15)

Button7 = Button(r,text="Customer Entry",font=("Poppins", 14, "bold"), width=18,command=customers_entry)
Button7.grid(row=3, column=0, padx=15, pady=15)

Button8 = Button(r,text="Customer List",font=("Poppins", 14, "bold"), width=18)
Button8.grid(row=3, column=1, padx=15, pady=15)

Button9 = Button(r,text="Sales Entry",font=("Poppins", 14, "bold"), width=18,command=sales_entry)
Button9.grid(row=3, column=2, padx=15, pady=15)

Button10 = Button(r,text="Sales Order",font=("Poppins", 14, "bold"), width=18)
Button10.grid(row=4, column=0, padx=15, pady=15)

Button11 = Button(r,text="Stock List",font=("Poppins", 14, "bold"), width=18)
Button11.grid(row=4, column=1, padx=15, pady=15)

Button12 = Button(r,text="EXIT",font=("Poppins", 14, "bold"), width=18)
Button12.grid(row=4, column=2, padx=15, pady=15)

r.mainloop()
