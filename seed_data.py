"""
YAQOUT PERFUMES - Order Management System
Database Seeder with Luxury Perfumes & Sample Orders
"""

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from database import init_db, get_db_connection
from models import create_order

def seed_database():
    init_db()
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        
        # Check if products already exist
        cursor.execute("SELECT COUNT(*) as count FROM products;")
        if cursor.fetchone()["count"] == 0:
            print("Seeding luxury perfume collection...")
            products = [
                ("Yaqout Rose Perfume | عطر ياقوت روز", 500.0, "Floral", 45, "🌹"),
                ("Yaqout Imperial Oud | عود ياقوت إمبريال", 1200.0, "Oriental & Woody", 30, "🪵"),
                ("Royal Amber Extrait | عنبر ملكي فاخر", 850.0, "Amber & Warm", 25, "✨"),
                ("Damascena Rose & Musk | ورد جوري ومسك", 650.0, "Floral Musk", 50, "🌸"),
                ("Velvet Black Orchid | أوركيد أسود مخملي", 950.0, "Luxury Floral", 20, "🖤"),
                ("Sapphire Jasmine | ياسمين سافاير", 700.0, "Fresh Floral", 35, "💎"),
                ("Oriental Leather & Saffron | جلد شرقي وزعفران", 1100.0, "Leathery Warm", 18, "👑"),
                ("Musk Al Yaqout | مسك الياقوت الخالص", 550.0, "Pure Musk", 60, "🤍"),
                ("Golden Santal | خشب الصندل الذهبي", 800.0, "Woody", 28, "🏺"),
                ("Smoked Vanilla & Tonka | فانيليا مدخنة وتونكا", 600.0, "Gourmand", 40, "🍂")
            ]

            cursor.executemany("""
                INSERT INTO products (product_name, price, category, stock, image, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);
            """, products)
            conn.commit()
            print(f"Seeded {len(products)} products.")

    finally:
        conn.close()

if __name__ == "__main__":
    seed_database()
    print("Seeding complete.")
