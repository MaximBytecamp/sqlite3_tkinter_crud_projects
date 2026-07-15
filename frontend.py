
from __future__ import annotations 

import sqlite3 
import tkinter as tk 
from pathlib import Path 
from tkinter import messagebox, ttk 

from database import Database

class WarehouseApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Учет товаров")
        self.geometry("850x560")
        self.minsize(760, 500)

        self.db = Database()

        self._build_interface()
        self.refresh_products()


    def _build_interface(self) -> None: 
        root = ttk.Frame(self, padding=12)
        root.pack(fill="both", expand=True)

        ttk.Label(root, text="Учет товаров на складе", font=("TkDefaultFont", 18, "bold")).pack(anchor="w")
        ttk.Label(root, text="CRUD-операции и простые запросы к SQLite").pack(anchor="w", pady=(0, 10))

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True)

        products_tab = ttk.Frame(notebook, padding=10)
        categories_tab = ttk.Frame(notebook, padding=10)
        sql_tab = ttk.Frame(notebook, padding=10)

        notebook.add(products_tab, text="Товары")
        notebook.add(categories_tab, text="Категории")
        notebook.add(sql_tab, text="SQL-запросы")

        self._build_products_tab(products_tab)

    def _build_products_tab(self, parent: ttk.Frame) -> None:
        parent.columnconfigure(1, weight=1)
        parent.rowconfigure(1, weight=1)

        form = ttk.LabelFrame(parent, text="Карточка товара", padding=10)
        form.grid(row=0, column=0, rowspan=2, sticky="ns", padx=(0, 10))

        self.name_var = tk.StringVar()
        self.category_var = tk.StringVar()
        self.price_var = tk.StringVar()
        self.quantity_var = tk.StringVar()
        self.supplier_var = tk.StringVar()

        fields = [
            ("Название", self.name_var),
            ("Категория", self.category_var),
            ("Цена", self.price_var),
            ("Количество", self.quantity_var),
            ("Поставщик", self.supplier_var)
        ]

        for row, (title, variable) in enumerate(fields):
            ttk.Label(form, text=title).grid(row=row * 2, column=0, sticky="w")
            if title == "Категория":
                self.category_box = ttk.Combobox(
                    form, textvariable=variable, state="readonly", width=25
                )
                widget = self.category_box
            else:
                widget = ttk.Entry(form ,textvariable=variable, width=28)

            widget.grid(row=row*2+1, column=0, pady=(2,7))

        ttk.Button(form, text="Добавить", command=...).grid(
            row=10, column=0, sticky="ew", pady=5
        )
        ttk.Button(form, text="Изменить", command=...).grid(
                    row=11, column=0, sticky="ew", pady=5
        )
        ttk.Button(form, text="Удалить", command=...).grid(
                    row=12, column=0, sticky="ew", pady=5
        )
        ttk.Button(form, text="Очистить", command=...).grid(
                    row=13, column=0, sticky="ew", pady=5
        )

        toolbar = ttk.Frame(parent)
        toolbar.grid(row=0, column=1, sticky="ew", pady=(0,8))
        toolbar.columnconfigure(1, weight=1)

        ttk.Label(toolbar, text="Поиск:").grid(row=0, column=0, padx=(0,5))
        self.search_var = tk.StringVar()

        search_entry = ttk.Entry(toolbar, textvariable=self.search_var)
        search_entry.grid(row=0, column=1, sticky="ew", padx=(0,8))
        search_entry.bind("<KeyRelease>", lambda event: self.refresh_products())

        self.filter_var = tk.StringVar(value="Все категории")
        self.filter_box = ttk.Combobox(
            toolbar, textvariable=self.filter_var, state="readonly", width=22
        )
        self.filter_box.grid(row=0, column=2)
        self.filter_box.bind(
            "<<ComboboxSelected>>", lambda event: self.refresh_products()
        )



        table_frame = ttk.Frame(parent)
        table_frame.grid(row=1, column=1, sticky="nsew")
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)

        columns = (
            "id", "name", "category", "price", "quantity", "supplier", "date", "total"
        )

        self.product_tree = ttk.Treeview(
            table_frame, columns=columns, show="headings", selectmode="browse"
        )

        headings = [
            ("id", "ID", 45),
            ("name", "Название", 150),
            ("category", "Категория", 130),
            ("price", "Цена", 80),
            ("quantity", "Кол-во", 65),
            ("supplier", "Поставщик", 120),
            ("date", "Дата", 90),
            ("total", "Сумма", 100)
        ]

        for column, title, width in headings:
            self.product_tree.heading(column, text=title)
            self.product_tree.column(column, width=width)

        self.product_tree.grid(row=0, column=0, sticky="nsew")
        #bind!
        self.product_tree.tag_configure("low", background="#ffe6e6")

        scrollbar = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.product_tree.yview  
        )
        scrollbar.grid(row=0, column=1, sticky="ns") 
        self.product_tree.configure(yscrollcommand=scrollbar.set)

        self.stats_label = ttk.Label(parent)
        self.stats_label.grid(row=2, column=1, sticky="w", pady=(8, 0))



    def refresh_products(self) -> None:
        self.product_tree.delete(*self.product_tree.get_children())

        category_name = self.filter_var.get()
        category = None if not category_name or category_name == "Все категории" else category_name


        for product in self.db.get_products(self.search_var.get(), category):
            self.product_tree.insert(
                "",
                "end", 
                values=(
                    product["id"], 
                    product["name"],
                    product["category"],
                    f"{product['price']:.2f}", 
                    product["quantity"],
                    product["supplier"],
                    product["created_at"], 
                    f"{product['total']:.2f}"
                ),
                tags= ("low",) if product["quantity"] < 5 else ()
            )

        



        












        




