"""
YAQOUT PERFUMES - Order Management System
Database Layer (SQLite)
"""

import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict, Any

DB_PATH = os.environ.get(
    "YAQOUT_DB_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "yaqout_perfumes.db")
)

def get_db_connection() -> sqlite3.Connection:
    """Creates a thread-safe connection to the SQLite database with row factory."""
    conn = sqlite3.connect(DB_PATH, timeout=30.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    return conn

def init_db():
    """Initializes the database schema with necessary tables, constraints, and indexes."""
    conn = get_db_connection()
    try:
        with conn:
            # 1. Products Table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_name TEXT NOT NULL,
                    price REAL NOT NULL CHECK (price >= 0),
                    category TEXT DEFAULT 'Perfumes',
                    stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
                    image TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            # 2. Orders Table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id TEXT UNIQUE NOT NULL,
                    customer_name TEXT NOT NULL,
                    customer_phone TEXT,
                    delivery_address TEXT,
                    delivery_date TEXT NOT NULL,
                    total REAL NOT NULL DEFAULT 0.0 CHECK (total >= 0),
                    deposit REAL NOT NULL DEFAULT 0.0 CHECK (deposit >= 0),
                    remaining REAL NOT NULL DEFAULT 0.0 CHECK (remaining >= 0),
                    payment_method TEXT NOT NULL CHECK (payment_method IN ('Cash on Delivery', 'Instapay', 'Vodafone Cash')),
                    status TEXT NOT NULL DEFAULT 'Pending' CHECK (status IN ('Pending', 'Confirmed', 'Out for Delivery', 'Delivered', 'Cancelled')),
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            # 3. Order Items Table with Snapshots
            conn.execute("""
                CREATE TABLE IF NOT EXISTS order_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
                    product_id INTEGER REFERENCES products(id) ON DELETE SET NULL,
                    product_name_snapshot TEXT NOT NULL,
                    unit_price_snapshot REAL NOT NULL CHECK (unit_price_snapshot >= 0),
                    quantity INTEGER NOT NULL CHECK (quantity > 0),
                    subtotal REAL NOT NULL CHECK (subtotal >= 0)
                );
            """)

            # Indexes for high performance
            conn.execute("CREATE INDEX IF NOT EXISTS idx_orders_order_id ON orders(order_id);")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_orders_customer_name ON orders(customer_name);")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_orders_delivery_date ON orders(delivery_date);")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status);")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id);")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_products_name ON products(product_name);")
    finally:
        conn.close()

def generate_next_order_id(cursor: Optional[sqlite3.Cursor] = None) -> str:
    """
    Generates the next unique 6-digit Order ID starting with '26' (format: 26XXXX).
    Example: 260001, 260002, 260003...
    Guarantees uniqueness and 6-digit length.
    """
    should_close = False
    if cursor is None:
        conn = get_db_connection()
        cursor = conn.cursor()
        should_close = True

    try:
        # Find the highest numeric sequence starting with 26
        cursor.execute("""
            SELECT order_id FROM orders 
            WHERE order_id LIKE '26%' AND length(order_id) = 6 
            ORDER BY order_id DESC LIMIT 1;
        """)
        row = cursor.fetchone()
        
        if row and row['order_id']:
            last_id_str = row['order_id']
            try:
                # Extract suffix after '26'
                suffix = int(last_id_str[2:])
                next_suffix = suffix + 1
            except ValueError:
                next_suffix = 1
        else:
            next_suffix = 1

        next_order_id = f"26{next_suffix:04d}"

        # Double check uniqueness (safeguard)
        while True:
            cursor.execute("SELECT 1 FROM orders WHERE order_id = ?", (next_order_id,))
            if not cursor.fetchone():
                break
            next_suffix += 1
            next_order_id = f"26{next_suffix:04d}"

        return next_order_id
    finally:
        if should_close and cursor:
            cursor.connection.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at:", DB_PATH)
    next_id = generate_next_order_id()
    print(f"Sample next Order ID: {next_id}")
