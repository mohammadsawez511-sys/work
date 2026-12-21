
import tkinter as tk
import customtkinter as ctk
import math
import random

import supplier_int
import customer_int
import purchase_int
import product_int
import sales_int


# ================= SETTINGS =================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("FAIZAN MOBILE SHOP")
root.geometry("1100x720")
root.resizable(False, False)
root.configure(fg_color="#070D19")

root.update_idletasks()
x = (root.winfo_screenwidth() - 1100) // 2
y = (root.winfo_screenheight() - 720) // 2
root.geometry(f"1100x720+{x}+{y}")


# ================= INTRO SCREEN =================

intro = tk.Canvas(
    root,
    width=1100,
    height=720,
    bg="#070D19",
    highlightthickness=0
)
intro.pack(fill="both", expand=True)


# Background
intro.create_oval(
    250, 30, 850, 650,
    fill="#0B1D3A",
    outline=""
)

intro.create_oval(
    350, 100, 750, 520,
    fill="#102B50",
    outline=""
)


# Background particles
particles = []

for i in range(80):
    px = random.randint(0, 1100)
    py = random.randint(0, 720)
    speed = random.uniform(0.5, 1.8)

    p = intro.create_oval(
        px, py, px+3, py+3,
        fill="#258BFF",
        outline=""
    )

    particles.append([p, px, py, speed])


def animate_particles():

    if not intro.winfo_exists():
        return

    for p in particles:
        p[2] -= p[3]

        if p[2] < 0:
            p[2] = 720

        intro.coords(
            p[0],
            p[1], p[2],
            p[1]+3, p[2]+3
        )

    root.after(35, animate_particles)


# ================= 3D LOGO =================

angle = 0


def draw_logo():

    global angle

    if not intro.winfo_exists():
        return

    intro.delete("logo")

    depth = 28 + 10 * math.sin(math.radians(angle))

    # Shadow
    intro.create_oval(
        385, 345, 715, 395,
        fill="#020611",
        outline="",
        tags="logo"
    )

    # 3D Side
    intro.create_polygon(
        410, 125,
        640, 125,
        640+depth, 155,
        640+depth, 310,
        410+depth, 310,
        410, 280,
        fill="#06418D",
        outline="#278BFF",
        width=3,
        tags="logo"
    )

    # Front
    intro.create_rectangle(
        410, 125, 640, 280,
        fill="#1265D8",
        outline="#63C8FF",
        width=3,
        tags="logo"
    )

    # Top
    intro.create_polygon(
        410, 125,
        445, 95,
        675, 95,
        640, 125,
        fill="#47B8FF",
        outline="#A1E1FF",
        width=2,
        tags="logo"
    )

    # Logo Text
    intro.create_text(
        525, 190,
        text="FMS",
        font=("Segoe UI", 64, "bold"),
        fill="white",
        tags="logo"
    )

    intro.create_text(
        525, 245,
        text="MOBILE SHOP",
        font=("Segoe UI", 12, "bold"),
        fill="#BDEBFF",
        tags="logo"
    )

    angle += 4

    root.after(60, draw_logo)


# ================= BRANDING =================

intro.create_text(
    550, 420,
    text="FAIZAN MOBILE SHOP",
    font=("Segoe UI", 32, "bold"),
    fill="white"
)

intro.create_text(
    550, 465,
    text="NEXT GENERATION BUSINESS MANAGEMENT",
    font=("Segoe UI", 12, "bold"),
    fill="#42B8FF"
)

intro.create_text(
    550, 495,
    text="SMART  •  FAST  •  PROFESSIONAL",
    font=("Segoe UI", 11),
    fill="#94A3B8"
)


# ================= LOADING BAR =================

intro.create_rectangle(
    350, 545, 750, 557,
    fill="#1C2D49",
    outline=""
)

loading_bar = intro.create_rectangle(
    350, 545, 350, 557,
    fill="#38BDF8",
    outline=""
)

loading_text = intro.create_text(
    550, 580,
    text="INITIALIZING SYSTEM...",
    font=("Segoe UI", 11, "bold"),
    fill="#55C4FF"
)


# ================= MODULE FUNCTIONS =================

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


# ================= DASHBOARD =================

def open_dashboard():

    intro.destroy()

    root.configure(fg_color="#080F1E")

    # Header
    header = ctk.CTkFrame(
        root,
        fg_color="#111D32",
        corner_radius=0,
        height=125
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    ctk.CTkLabel(
        header,
        text="FAIZAN MOBILE SHOP",
        font=("Segoe UI", 29, "bold"),
        text_color="white"
    ).pack(pady=(20, 2))

    ctk.CTkLabel(
        header,
        text="SMART BUSINESS MANAGEMENT SYSTEM",
        font=("Segoe UI", 11, "bold"),
        text_color="#45B8FF"
    ).pack()

    # Heading
    ctk.CTkLabel(
        root,
        text="MAIN DASHBOARD",
        font=("Segoe UI", 23, "bold"),
        text_color="white"
    ).pack(pady=(25, 3))

    ctk.CTkLabel(
        root,
        text="Select your management module",
        font=("Segoe UI", 12),
        text_color="#94A3B8"
    ).pack(pady=(0, 15))

    # Main Frame
    main_frame = ctk.CTkFrame(
        root,
        fg_color="transparent"
    )
    main_frame.pack(
        fill="both",
        expand=True,
        padx=45,
        pady=5
    )

    for i in range(3):
        main_frame.grid_columnconfigure(i, weight=1)

    for i in range(4):
        main_frame.grid_rowconfigure(i, weight=1)

    # Button Data
    buttons = [
        ("SUPPLIER ENTRY", suppliers_entry, "♙"),
        ("SUPPLIER LIST", None, "☷"),
        ("PRODUCT ENTRY", products_entry, "▣"),

        ("PRODUCT LIST", None, "☷"),
        ("PURCHASE ENTRY", purchases_entry, "▣"),
        ("PURCHASE LIST", None, "☷"),

        ("CUSTOMER ENTRY", customers_entry, "♙"),
        ("CUSTOMER LIST", None, "☷"),
        ("SALES ENTRY", sales_entry, "◆"),

        ("SALES ORDER", None, "▤"),
        ("STOCK LIST", None, "▣"),
        ("EXIT", root.destroy, "✕")
    ]

    for i, (text, command, icon) in enumerate(buttons):

        row = i // 3
        col = i % 3

        color = "#8B1E2D" if text == "EXIT" else "#172B49"

        card = ctk.CTkButton(
            main_frame,
            text=icon + "\n\n" + text,
            font=("Segoe UI", 15, "bold"),
            text_color="white",
            fg_color=color,
            hover_color="#1766B5",
            corner_radius=18,
            border_width=2,
            border_color="#315C8A",
            height=105,
            command=command
        )

        card.grid(
            row=row,
            column=col,
            padx=12,
            pady=10,
            sticky="nsew"
        )

    # Footer
    ctk.CTkLabel(
        root,
        text="© 2026 FAIZAN MOBILE SHOP  |  VERSION 2.0",
        font=("Segoe UI", 10, "bold"),
        text_color="#64748B"
    ).pack(pady=12)


# ================= ENTER BUTTON =================

def show_enter_button():

    intro.create_window(
        550, 635,
        window=ctk.CTkButton(
            root,
            text="ENTER SHOP  ➜",
            font=("Segoe UI", 15, "bold"),
            width=230,
            height=45,
            corner_radius=14,
            fg_color="#1265D8",
            hover_color="#38A5FF",
            text_color="white",
            command=open_dashboard
        )
    )


# ================= LOADING ANIMATION =================

value = 0


def loading():

    global value

    if value <= 100:

        intro.coords(
            loading_bar,
            350, 545,
            350 + (400 * value / 100), 557
        )

        if value < 30:
            msg = "INITIALIZING SYSTEM..."
        elif value < 60:
            msg = "LOADING SHOP MODULES..."
        elif value < 90:
            msg = "PREPARING DASHBOARD..."
        else:
            msg = "SYSTEM READY!"

        intro.itemconfig(
            loading_text,
            text=msg
        )

        value += 1
        root.after(35, loading)

    else:
        show_enter_button()


# ================= START =================

animate_particles()
draw_logo()
loading()

root.mainloop()
