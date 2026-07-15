from __future__ import annotations

import sqlite3 
from pathlib import Path 

class Database: 
    def __init__(self, path: str | Path = "products.db") -> None: 
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row 
        self.connection.create_function("casefold", 1, lambda value: value.casefold())
        self.create_table()


    def create_table(self) -> None: 
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                name TEXT NOT NULL, 
                price REAL NOT NULL CHECK (price >= 0),
                quantity INTEGER NOT NULL CHECK (quantity >= 0),
                supplier TEXT NOT NULL, 
                created_at TEXT NOT NULL DEFAULT (date('now')),
                category TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

    def get_products(self, search: str = "", category: str | None = None ) -> list[sqlite3.Row]:
        sql = """
            SELECT id, name, category, price, quantity, supplier, created_at, price * quantity AS total
            FROM products 
            WHERE instr(casefold(name), casefold(?)) > 0
        """

        parameters = [search.strip()]
        if category is not None: 
            sql += " AND category = ?"
            parameters.append(category)

        sql += " ORDER BY id DESC"
        return list(self.connection.execute(sql, parameters))


    def close(self) -> None:
        self.connection.close()
