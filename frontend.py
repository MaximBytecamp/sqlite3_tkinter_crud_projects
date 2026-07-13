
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

        




