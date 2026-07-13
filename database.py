from __future__ import annotations

import sqlite3 
from pathlib import Path 

class Database: 
    def __init__(self, path: str | Path = "products.db") -> None: 
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row 
        self.create_table()


    def create_table(self) -> None: 
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                name TEXT NOT NULL, 
                price REAL NOT NULL CHECK (price >= 0),
                quantity INTEGER NOT NULL CHECK (quantity >= 0)
            )
            """
        )
        self.connection.commit()


    def close(self) -> None:
        self.connection.close()