"""
YAQOUT PERFUMES - Order Management System
Automated Test Suite
"""

import sys
import os
import unittest
import json
import sqlite3

# Ensure utf-8 stdout
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Use a separate test database
TEST_DB = os.path.abspath(os.path.join(os.path.dirname(__file__), "test_yaqout.db"))
os.environ["YAQOUT_DB_PATH"] = TEST_DB

import database
import models
from app import app

class YaqoutOMSTestCase(unittest.TestCase):

    def setUp(self):
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)
        database.init_db()
        self.client = app.test_client()

        # Seed sample product
        conn = database.get_db_connection()
        with conn:
            conn.execute("""
                INSERT INTO products (product_name, price, category, stock)
                VALUES ('Yaqout Rose Perfume', 500.0, 'Floral', 50),
                       ('Imperial Oud Perfume', 1200.0, 'Woody', 20);
            """)
        conn.close()

    def tearDown(self):
        if os.path.exists(TEST_DB):
            try:
                os.remove(TEST_DB)
            except Exception:
                pass

    def test_order_id_generation(self):
        """Test that Order IDs are strictly 6 digits, start with '26', and are sequential."""
        id1 = database.generate_next_order_id()
        self.assertEqual(id1, "260001")
        self.assertEqual(len(id1), 6)
        self.assertTrue(id1.startswith("26"))

        # Create an order
        order1 = models.create_order({
            "customer_name": "Test Customer",
            "delivery_date": "2026-09-10",
            "deposit": 200.0,
            "payment_method": "Cash on Delivery",
            "items": [{"product_name_snapshot": "Yaqout Rose Perfume", "unit_price_snapshot": 500.0, "quantity": 1}]
        })
        self.assertEqual(order1["order_id"], "260001")

        # Next order ID must be 260002
        id2 = database.generate_next_order_id()
        self.assertEqual(id2, "260002")

        order2 = models.create_order({
            "customer_name": "Second Customer",
            "delivery_date": "2026-09-11",
            "deposit": 0.0,
            "payment_method": "Instapay",
            "items": [{"product_name_snapshot": "Imperial Oud Perfume", "unit_price_snapshot": 1200.0, "quantity": 1}]
        })
        self.assertEqual(order2["order_id"], "260002")

    def test_financial_calculations(self):
        """Test subtotal, total, and remaining calculation formula."""
        # Example from requirements:
        # Rose Perfume: 500 x 2 = 1000 EGP
        # Oud Perfume: 300 x 1 = 300 EGP
        # Total = 1300 EGP
        # Deposit = 500 EGP -> Remaining = 800 EGP
        items = [
            {"product_name_snapshot": "Rose Perfume", "unit_price_snapshot": 500.0, "quantity": 2},
            {"product_name_snapshot": "Oud Perfume", "unit_price_snapshot": 300.0, "quantity": 1}
        ]
        total, remaining, processed = models.calculate_order_financials(items, 500.0)
        self.assertEqual(total, 1300.0)
        self.assertEqual(remaining, 800.0)
        self.assertEqual(processed[0]["subtotal"], 1000.0)
        self.assertEqual(processed[1]["subtotal"], 300.0)

        # If Deposit = 0, Remaining = Total
        t0, r0, _ = models.calculate_order_financials(items, 0.0)
        self.assertEqual(r0, 1300.0)

        # If Deposit = Total, Remaining = 0
        tFull, rFull, _ = models.calculate_order_financials(items, 1300.0)
        self.assertEqual(rFull, 0.0)

    def test_deposit_and_field_validations(self):
        """Test strict validation rules."""
        items = [{"product_name_snapshot": "Rose Perfume", "unit_price_snapshot": 500.0, "quantity": 1}]
        
        # Negative deposit
        with self.assertRaises(models.ValidationError):
            models.calculate_order_financials(items, -50.0)

        # Deposit greater than Total
        with self.assertRaises(models.ValidationError):
            models.calculate_order_financials(items, 600.0)

        # Missing customer name
        with self.assertRaises(models.ValidationError):
            models.create_order({
                "customer_name": "",
                "delivery_date": "2026-09-10",
                "payment_method": "Cash on Delivery",
                "items": items
            })

        # Invalid payment method
        with self.assertRaises(models.ValidationError):
            models.create_order({
                "customer_name": "Omar",
                "delivery_date": "2026-09-10",
                "payment_method": "Credit Card",  # Not in allowed 3 methods
                "items": items
            })

    def test_snapshot_preservation(self):
        """Test that modifying a product's price in DB does not affect historical order items."""
        # 1. Fetch product
        products = models.get_products()
        rose = [p for p in products if "Rose" in p["product_name"]][0]
        prod_id = rose["id"]
        original_price = rose["price"]  # 500.0

        # 2. Create order with product
        order = models.create_order({
            "customer_name": "Snapshot Customer",
            "delivery_date": "2026-09-10",
            "deposit": 100.0,
            "payment_method": "Vodafone Cash",
            "items": [{
                "product_id": prod_id,
                "product_name_snapshot": rose["product_name"],
                "unit_price_snapshot": original_price,
                "quantity": 2
            }]
        })
        self.assertEqual(order["total"], 1000.0)
        self.assertEqual(order["items"][0]["unit_price_snapshot"], 500.0)

        # 3. Update product price in database to 999.0 EGP
        models.update_product(prod_id, {
            "product_name": "Yaqout Rose Perfume (Gold Edition)",
            "price": 999.0,
            "category": "Floral",
            "stock": 100
        })

        # 4. Fetch the order again and verify snapshot is preserved
        saved_order = models.get_order_by_id(order["order_id"])
        self.assertEqual(saved_order["total"], 1000.0)
        self.assertEqual(saved_order["remaining"], 900.0)
        self.assertEqual(saved_order["items"][0]["unit_price_snapshot"], 500.0)
        self.assertEqual(saved_order["items"][0]["product_name_snapshot"], "Yaqout Rose Perfume")

    def test_arabic_unicode_support(self):
        """Test Arabic names and Arabic product descriptions are preserved perfectly."""
        arabic_order = models.create_order({
            "customer_name": "أحمد عبد الرحمن محمد",
            "customer_phone": "01012345678",
            "delivery_address": "القاهرة الجديدة - التجمع الخامس",
            "delivery_date": "2026-09-15",
            "deposit": 500.0,
            "payment_method": "Instapay",
            "status": "Pending",
            "notes": "يرجى الاتصال قبل التوصيل بنصف ساعة",
            "items": [
                {
                    "product_name_snapshot": "عطر الياقوت الملكي الفاخر",
                    "unit_price_snapshot": 1500.0,
                    "quantity": 1
                }
            ]
        })
        self.assertEqual(arabic_order["customer_name"], "أحمد عبد الرحمن محمد")
        self.assertEqual(arabic_order["items"][0]["product_name_snapshot"], "عطر الياقوت الملكي الفاخر")
        self.assertEqual(arabic_order["total"], 1500.0)
        self.assertEqual(arabic_order["remaining"], 1000.0)

    def test_order_duplication_and_crud(self):
        """Test creating, updating, duplicating, and deleting orders."""
        order = models.create_order({
            "customer_name": "Original Order",
            "delivery_date": "2026-09-20",
            "deposit": 300.0,
            "payment_method": "Cash on Delivery",
            "items": [{"product_name_snapshot": "Yaqout Rose", "unit_price_snapshot": 500.0, "quantity": 1}]
        })
        self.assertEqual(order["order_id"], "260001")

        # Duplicate order
        dup = models.duplicate_order("260001")
        self.assertEqual(dup["order_id"], "260002")
        self.assertEqual(dup["total"], 500.0)
        self.assertEqual(dup["deposit"], 0.0)  # Fresh deposit
        self.assertEqual(dup["remaining"], 500.0)

        # Update order status
        updated = models.update_order_status("260001", "Delivered")
        self.assertEqual(updated["status"], "Delivered")

        # Delete order
        deleted = models.delete_order("260002")
        self.assertTrue(deleted)
        self.assertIsNone(models.get_order_by_id("260002"))

    def test_api_receipt_and_section10_format(self):
        """Test API receipt generation according to Section 10 format."""
        order = models.create_order({
            "customer_name": "Ahmed Mohamed",
            "delivery_date": "2026-09-10",
            "deposit": 500.0,
            "payment_method": "Cash on Delivery",
            "items": [
                {"product_name_snapshot": "Rose Perfume", "unit_price_snapshot": 500.0, "quantity": 2},
                {"product_name_snapshot": "Oud Perfume", "unit_price_snapshot": 500.0, "quantity": 1}
            ]
        })

        res = self.client.get(f"/api/orders/{order['order_id']}/receipt")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertTrue(data["success"])
        receipt_text = data["formatted_text"]
        self.assertIn("YAQOUT PERFUMES", receipt_text)
        self.assertIn(f"Order ID: {order['order_id']}", receipt_text)
        self.assertIn("Name:\nAhmed Mohamed", receipt_text)
        self.assertIn("Total:\n1,500 EGP", receipt_text)
        self.assertIn("Deposit:\n500 EGP", receipt_text)
        self.assertIn("Remaining:\n1,000 EGP", receipt_text)
        self.assertIn("Payment Method:\nCash on Delivery", receipt_text)

if __name__ == "__main__":
    unittest.main()
