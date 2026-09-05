import sys
import os

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app

def verify():
    client = app.test_client()
    
    # 1. Test Home page
    r = client.get("/")
    assert r.status_code == 200, f"Home page failed: {r.status_code}"
    assert "YAQOUT PERFUMES" in r.get_data(as_text=True)
    print("✓ Home page successfully rendered.")

    # 2. Test Logo static asset
    r_logo = client.get("/static/img/yaqout_logo.jpg")
    assert r_logo.status_code == 200, f"Logo image asset failed: {r_logo.status_code}"
    assert len(r_logo.data) > 1000, "Logo image file is empty or corrupted"
    print(f"✓ Logo asset verified ({len(r_logo.data)} bytes).")

    # 3. Test Dashboard stats endpoint
    r_stats = client.get("/api/stats")
    assert r_stats.status_code == 200
    stats_data = r_stats.get_json()["data"]
    print(f"✓ Dashboard stats: Total orders={stats_data['metrics']['total_orders']}, Total sales={stats_data['metrics']['total_sales']} EGP, Total deposits={stats_data['metrics']['total_deposits']} EGP, Remaining={stats_data['metrics']['total_remaining']} EGP")

    # 4. Test Next Order ID generator
    r_next = client.get("/api/next-order-id")
    assert r_next.status_code == 200
    next_id = r_next.get_json()["next_order_id"]
    print(f"✓ Next auto Order ID: {next_id} (Length: {len(next_id)}, starts with '26')")
    assert next_id.startswith("26") and len(next_id) == 6

    # 5. Test Creating a new order via API with Arabic customer & multiple perfumes
    new_order_payload = {
        "customer_name": "الأميرة فاطمة الزهراء (Princess Fatima)",
        "customer_phone": "+20 102 334 8899",
        "delivery_address": "قصر المعادي، شارع دمشق، القاهرة",
        "delivery_date": "2026-09-18",
        "deposit": 1000.0,
        "payment_method": "Instapay",
        "status": "Confirmed",
        "notes": "Packaging in Gold Deluxe Velvet Box with custom card",
        "items": [
            {
                "product_name_snapshot": "Yaqout Imperial Oud | عود ياقوت إمبريال",
                "unit_price_snapshot": 1200.0,
                "quantity": 2
            },
            {
                "product_name_snapshot": "Royal Amber Extrait | عنبر ملكي فاخر",
                "unit_price_snapshot": 850.0,
                "quantity": 1
            }
        ]
    }
    # Expected: (1200 * 2) + 850 = 2400 + 850 = 3250 Total
    # Deposit: 1000 -> Remaining: 2250
    r_create = client.post("/api/orders", json=new_order_payload)
    assert r_create.status_code == 201, f"Order creation failed: {r_create.data}"
    created_order = r_create.get_json()["data"]
    print(f"✓ Order created: ID={created_order['order_id']}, Total={created_order['total']} EGP, Deposit={created_order['deposit']} EGP, Remaining={created_order['remaining']} EGP")
    assert created_order["total"] == 3250.0
    assert created_order["deposit"] == 1000.0
    assert created_order["remaining"] == 2250.0

    # 6. Test Receipt generation (Section 10 format)
    r_receipt = client.get(f"/api/orders/{created_order['order_id']}/receipt")
    assert r_receipt.status_code == 200
    receipt_data = r_receipt.get_json()
    print("✓ Order Receipt format generated:")
    print("--------------------------------------------------")
    print(receipt_data["formatted_text"])
    print("--------------------------------------------------")

    # 7. Test Duplicating the order
    r_dup = client.post(f"/api/orders/{created_order['order_id']}/duplicate")
    assert r_dup.status_code == 201
    dup_order = r_dup.get_json()["data"]
    print(f"✓ Duplicated order: New ID={dup_order['order_id']}, Total={dup_order['total']} EGP, Deposit={dup_order['deposit']} EGP, Remaining={dup_order['remaining']} EGP")
    assert dup_order["order_id"] != created_order["order_id"]
    assert dup_order["total"] == 3250.0
    assert dup_order["deposit"] == 0.0  # Fresh deposit on duplicate
    assert dup_order["remaining"] == 3250.0

    # 8. Test Search and Filtering
    r_search = client.get(f"/api/orders?search={created_order['order_id']}")
    assert r_search.status_code == 200
    search_results = r_search.get_json()["data"]
    assert len(search_results) == 1
    assert search_results[0]["order_id"] == created_order["order_id"]
    print("✓ Order search by ID verified.")

    # Search by Arabic Name
    r_search_ar = client.get("/api/orders?search=فاطمة")
    assert r_search_ar.status_code == 200
    search_ar_results = r_search_ar.get_json()["data"]
    assert len(search_ar_results) >= 1
    print("✓ Arabic customer search verified.")

    print("\nALL VERIFICATION CHECKS PASSED PERFECTLY!")

if __name__ == "__main__":
    verify()
