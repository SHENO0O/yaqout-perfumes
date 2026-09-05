"""
YAQOUT PERFUMES - Order Management System
Business Logic & Models Layer
"""

import sqlite3
from datetime import datetime, date
from typing import Optional, List, Dict, Any, Tuple
from database import get_db_connection, generate_next_order_id

ALLOWED_PAYMENT_METHODS = ["Cash on Delivery", "Instapay", "Vodafone Cash"]
ALLOWED_ORDER_STATUSES = ["Pending", "Confirmed", "Out for Delivery", "Delivered", "Cancelled"]

class ValidationError(Exception):
    pass

def calculate_order_financials(items: List[Dict[str, Any]], deposit: float) -> Tuple[float, float, List[Dict[str, Any]]]:
    """
    Calculates subtotal for each item, Total for the order, and Remaining amount.
    Validates deposit range [0, total].
    Returns (total, remaining, processed_items).
    """
    if not items or len(items) == 0:
        raise ValidationError("At least one product item is required in the order.")

    total = 0.0
    processed_items = []

    for item in items:
        qty = int(item.get("quantity", 1))
        if qty <= 0:
            raise ValidationError("Item quantity must be greater than 0.")

        unit_price = float(item.get("unit_price_snapshot", item.get("price", 0.0)))
        if unit_price < 0:
            raise ValidationError("Unit price cannot be negative.")

        subtotal = round(unit_price * qty, 2)
        total += subtotal

        processed_items.append({
            "product_id": item.get("product_id"),
            "product_name_snapshot": str(item.get("product_name_snapshot") or item.get("product_name") or "Perfume Item").strip(),
            "unit_price_snapshot": unit_price,
            "quantity": qty,
            "subtotal": subtotal
        })

    total = round(total, 2)
    deposit = round(float(deposit or 0.0), 2)

    if deposit < 0:
        raise ValidationError("Deposit amount cannot be negative.")
    if deposit > total:
        raise ValidationError(f"Deposit ({deposit:,.2f} EGP) cannot exceed total order amount ({total:,.2f} EGP).")

    remaining = round(total - deposit, 2)
    return total, remaining, processed_items

# ==========================================
# ORDER OPERATIONS
# ==========================================

def create_order(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Creates a new order with auto-generated 26XXXX Order ID and item snapshots.
    """
    customer_name = str(data.get("customer_name") or "").strip()
    if not customer_name:
        raise ValidationError("Customer Name is required.")

    delivery_date = str(data.get("delivery_date") or "").strip()
    if not delivery_date:
        raise ValidationError("Delivery Date is required.")

    payment_method = str(data.get("payment_method") or "").strip()
    if payment_method not in ALLOWED_PAYMENT_METHODS:
        raise ValidationError(f"Invalid payment method. Allowed methods: {', '.join(ALLOWED_PAYMENT_METHODS)}")

    status = str(data.get("status") or "Pending").strip()
    if status not in ALLOWED_ORDER_STATUSES:
        status = "Pending"

    deposit = float(data.get("deposit") or 0.0)
    raw_items = data.get("items", [])

    total, remaining, processed_items = calculate_order_financials(raw_items, deposit)

    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            order_id = generate_next_order_id(cursor)

            cursor.execute("""
                INSERT INTO orders (
                    order_id, customer_name, customer_phone, delivery_address,
                    delivery_date, total, deposit, remaining,
                    payment_method, status, notes, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);
            """, (
                order_id,
                customer_name,
                data.get("customer_phone", "").strip(),
                data.get("delivery_address", "").strip(),
                delivery_date,
                total,
                deposit,
                remaining,
                payment_method,
                status,
                data.get("notes", "").strip()
            ))

            db_order_id = cursor.lastrowid

            for item in processed_items:
                cursor.execute("""
                    INSERT INTO order_items (
                        order_id, product_id, product_name_snapshot,
                        unit_price_snapshot, quantity, subtotal
                    ) VALUES (?, ?, ?, ?, ?, ?);
                """, (
                    db_order_id,
                    item["product_id"],
                    item["product_name_snapshot"],
                    item["unit_price_snapshot"],
                    item["quantity"],
                    item["subtotal"]
                ))

                # If product_id exists, optionally decrement stock
                if item["product_id"]:
                    cursor.execute("""
                        UPDATE products 
                        SET stock = CASE WHEN stock >= ? THEN stock - ? ELSE 0 END,
                            updated_at = CURRENT_TIMESTAMP
                        WHERE id = ?;
                    """, (item["quantity"], item["quantity"], item["product_id"]))

            return get_order_by_id(db_order_id, conn)
    finally:
        conn.close()

def update_order(order_identifier: Any, data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Updates an existing order and recalculates line items and totals.
    """
    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            # Fetch existing
            if isinstance(order_identifier, int) or (isinstance(order_identifier, str) and order_identifier.isdigit() and len(order_identifier) < 6):
                cursor.execute("SELECT id, order_id FROM orders WHERE id = ?;", (int(order_identifier),))
            else:
                cursor.execute("SELECT id, order_id FROM orders WHERE order_id = ?;", (str(order_identifier),))
            
            row = cursor.fetchone()
            if not row:
                raise ValidationError(f"Order not found: {order_identifier}")

            db_id = row["id"]
            existing_order_id = row["order_id"]

            customer_name = str(data.get("customer_name") or "").strip()
            if not customer_name:
                raise ValidationError("Customer Name is required.")

            delivery_date = str(data.get("delivery_date") or "").strip()
            if not delivery_date:
                raise ValidationError("Delivery Date is required.")

            payment_method = str(data.get("payment_method") or "").strip()
            if payment_method not in ALLOWED_PAYMENT_METHODS:
                raise ValidationError(f"Invalid payment method: {payment_method}")

            status = str(data.get("status") or "Pending").strip()
            if status not in ALLOWED_ORDER_STATUSES:
                raise ValidationError(f"Invalid status: {status}")

            deposit = float(data.get("deposit") or 0.0)
            raw_items = data.get("items", [])

            total, remaining, processed_items = calculate_order_financials(raw_items, deposit)

            cursor.execute("""
                UPDATE orders SET
                    customer_name = ?,
                    customer_phone = ?,
                    delivery_address = ?,
                    delivery_date = ?,
                    total = ?,
                    deposit = ?,
                    remaining = ?,
                    payment_method = ?,
                    status = ?,
                    notes = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ?;
            """, (
                customer_name,
                data.get("customer_phone", "").strip(),
                data.get("delivery_address", "").strip(),
                delivery_date,
                total,
                deposit,
                remaining,
                payment_method,
                status,
                data.get("notes", "").strip(),
                db_id
            ))

            # Delete old items and re-insert updated snapshots
            cursor.execute("DELETE FROM order_items WHERE order_id = ?;", (db_id,))
            for item in processed_items:
                cursor.execute("""
                    INSERT INTO order_items (
                        order_id, product_id, product_name_snapshot,
                        unit_price_snapshot, quantity, subtotal
                    ) VALUES (?, ?, ?, ?, ?, ?);
                """, (
                    db_id,
                    item["product_id"],
                    item["product_name_snapshot"],
                    item["unit_price_snapshot"],
                    item["quantity"],
                    item["subtotal"]
                ))

            return get_order_by_id(db_id, conn)
    finally:
        conn.close()

def update_order_status(order_identifier: Any, status: str) -> Dict[str, Any]:
    """Updates only the status of an order."""
    if status not in ALLOWED_ORDER_STATUSES:
        raise ValidationError(f"Invalid status: {status}. Allowed: {', '.join(ALLOWED_ORDER_STATUSES)}")

    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE orders 
                SET status = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ? OR order_id = ?;
            """, (status, order_identifier, order_identifier))
            if cursor.rowcount == 0:
                raise ValidationError(f"Order not found: {order_identifier}")
            return get_order_by_id(order_identifier, conn)
    finally:
        conn.close()

def delete_order(order_identifier: Any) -> bool:
    """Deletes an order by id or order_id."""
    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM orders WHERE id = ? OR order_id = ?;", (order_identifier, order_identifier))
            return cursor.rowcount > 0
    finally:
        conn.close()

def duplicate_order(order_identifier: Any) -> Dict[str, Any]:
    """
    Duplicates an existing order with a fresh 26XXXX Order ID and default 'Pending' status.
    """
    order = get_order_by_id(order_identifier)
    if not order:
        raise ValidationError("Source order not found for duplication.")

    new_order_data = {
        "customer_name": f"{order['customer_name']}",
        "customer_phone": order.get("customer_phone", ""),
        "delivery_address": order.get("delivery_address", ""),
        "delivery_date": order.get("delivery_date", date.today().isoformat()),
        "deposit": 0.0,  # Fresh deposit for new order
        "payment_method": order.get("payment_method", "Cash on Delivery"),
        "status": "Pending",
        "notes": f"Duplicated from order #{order['order_id']}. {order.get('notes', '')}".strip(),
        "items": [
            {
                "product_id": item["product_id"],
                "product_name_snapshot": item["product_name_snapshot"],
                "unit_price_snapshot": item["unit_price_snapshot"],
                "quantity": item["quantity"]
            }
            for item in order.get("items", [])
        ]
    }
    return create_order(new_order_data)

def get_order_by_id(order_identifier: Any, conn: Optional[sqlite3.Connection] = None) -> Optional[Dict[str, Any]]:
    """Retrieves single order with its items list."""
    should_close = False
    if conn is None:
        conn = get_db_connection()
        should_close = True

    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM orders 
            WHERE id = ? OR order_id = ? LIMIT 1;
        """, (order_identifier, order_identifier))
        row = cursor.fetchone()
        if not row:
            return None

        order_dict = dict(row)

        # Retrieve snapshot items
        cursor.execute("""
            SELECT oi.*, p.image, p.category 
            FROM order_items oi
            LEFT JOIN products p ON oi.product_id = p.id
            WHERE oi.order_id = ?
            ORDER BY oi.id ASC;
        """, (order_dict["id"],))
        
        items = [dict(item_row) for item_row in cursor.fetchall()]
        order_dict["items"] = items
        return order_dict
    finally:
        if should_close and conn:
            conn.close()

def get_orders(
    search: Optional[str] = None,
    status: Optional[str] = None,
    payment_method: Optional[str] = None,
    delivery_date: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    sort_by: str = "newest",
    limit: int = 200
) -> List[Dict[str, Any]]:
    """
    Retrieves orders with filtering, multi-field search (Order ID, Customer Name, Phone), and sorting.
    """
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        query = "SELECT * FROM orders WHERE 1=1"
        params: List[Any] = []

        if search:
            s = f"%{search.strip()}%"
            query += " AND (order_id LIKE ? OR customer_name LIKE ? OR customer_phone LIKE ?)"
            params.extend([s, s, s])

        if status and status != "All":
            query += " AND status = ?"
            params.append(status)

        if payment_method and payment_method != "All":
            query += " AND payment_method = ?"
            params.append(payment_method)

        if delivery_date:
            query += " AND delivery_date = ?"
            params.append(delivery_date)

        if date_from:
            query += " AND delivery_date >= ?"
            params.append(date_from)
        if date_to:
            query += " AND delivery_date <= ?"
            params.append(date_to)

        # Sorting
        if sort_by == "newest":
            query += " ORDER BY id DESC"
        elif sort_by == "oldest":
            query += " ORDER BY id ASC"
        elif sort_by == "delivery_date_asc":
            query += " ORDER BY delivery_date ASC, id DESC"
        elif sort_by == "delivery_date_desc":
            query += " ORDER BY delivery_date DESC, id DESC"
        elif sort_by == "total_desc":
            query += " ORDER BY total DESC"
        elif sort_by == "remaining_desc":
            query += " ORDER BY remaining DESC"
        else:
            query += " ORDER BY id DESC"

        query += " LIMIT ?"
        params.append(limit)

        cursor.execute(query, params)
        orders = [dict(r) for r in cursor.fetchall()]

        # Attach item count & summarized names for fast rendering
        if orders:
            order_ids = [o["id"] for o in orders]
            placeholders = ",".join("?" for _ in order_ids)
            cursor.execute(f"""
                SELECT order_id, product_name_snapshot, quantity, subtotal 
                FROM order_items 
                WHERE order_id IN ({placeholders})
                ORDER BY id ASC;
            """, order_ids)
            items_by_order: Dict[int, List[Dict[str, Any]]] = {}
            for item in cursor.fetchall():
                oid = item["order_id"]
                if oid not in items_by_order:
                    items_by_order[oid] = []
                items_by_order[oid].append(dict(item))

            for o in orders:
                o["items"] = items_by_order.get(o["id"], [])
                o["item_count"] = sum(i["quantity"] for i in o["items"])

        return orders
    finally:
        conn.close()

# ==========================================
# DASHBOARD STATS
# ==========================================

def get_dashboard_stats() -> Dict[str, Any]:
    """
    Calculates summary KPIs and analytics for executive dashboard.
    """
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        today_iso = date.today().isoformat()

        # Aggregate Metrics
        cursor.execute("""
            SELECT 
                COUNT(*) as total_orders,
                COALESCE(SUM(total), 0) as total_sales,
                COALESCE(SUM(deposit), 0) as total_deposits,
                COALESCE(SUM(remaining), 0) as total_remaining,
                COALESCE(SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END), 0) as pending_orders,
                COALESCE(SUM(CASE WHEN status = 'Confirmed' THEN 1 ELSE 0 END), 0) as confirmed_orders,
                COALESCE(SUM(CASE WHEN status = 'Out for Delivery' THEN 1 ELSE 0 END), 0) as out_for_delivery_orders,
                COALESCE(SUM(CASE WHEN status = 'Delivered' THEN 1 ELSE 0 END), 0) as delivered_orders,
                COALESCE(SUM(CASE WHEN status = 'Cancelled' THEN 1 ELSE 0 END), 0) as cancelled_orders,
                COALESCE(SUM(CASE WHEN date(created_at) = date('now', 'localtime') OR delivery_date = ? THEN 1 ELSE 0 END), 0) as today_orders
            FROM orders;
        """, (today_iso,))
        stats = dict(cursor.fetchone())

        # Payment Methods Breakdown
        cursor.execute("""
            SELECT payment_method, COUNT(*) as count, COALESCE(SUM(total), 0) as total_amount
            FROM orders
            GROUP BY payment_method;
        """)
        payment_breakdown = [dict(r) for r in cursor.fetchall()]

        # Top Selling Products (from snapshots)
        cursor.execute("""
            SELECT product_name_snapshot as product_name, SUM(quantity) as total_qty, SUM(subtotal) as total_revenue
            FROM order_items
            GROUP BY product_name_snapshot
            ORDER BY total_qty DESC
            LIMIT 5;
        """)
        top_products = [dict(r) for r in cursor.fetchall()]

        # Recent 6 Orders
        recent_orders = get_orders(limit=6)

        return {
            "metrics": stats,
            "payment_breakdown": payment_breakdown,
            "top_products": top_products,
            "recent_orders": recent_orders
        }
    finally:
        conn.close()

# ==========================================
# PRODUCT OPERATIONS
# ==========================================

def get_products(search: Optional[str] = None, category: Optional[str] = None) -> List[Dict[str, Any]]:
    """Retrieves all products from database with search and category filter."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        query = "SELECT * FROM products WHERE 1=1"
        params: List[Any] = []

        if search:
            s = f"%{search.strip()}%"
            query += " AND (product_name LIKE ? OR category LIKE ?)"
            params.extend([s, s])

        if category and category != "All":
            query += " AND category = ?"
            params.append(category)

        query += " ORDER BY product_name ASC"
        cursor.execute(query, params)
        return [dict(r) for r in cursor.fetchall()]
    finally:
        conn.close()

def get_product_by_id(product_id: int) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE id = ?;", (product_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def create_product(data: Dict[str, Any]) -> Dict[str, Any]:
    name = str(data.get("product_name") or "").strip()
    if not name:
        raise ValidationError("Product name is required.")

    try:
        price = float(data.get("price", 0.0))
        if price < 0:
            raise ValidationError("Price cannot be negative.")
    except (ValueError, TypeError):
        raise ValidationError("Invalid price value.")

    stock = int(data.get("stock", 0))
    category = str(data.get("category") or "Perfumes").strip()
    image = data.get("image", "")

    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO products (product_name, price, category, stock, image, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);
            """, (name, price, category, stock, image))
            return get_product_by_id(cursor.lastrowid)
    finally:
        conn.close()

def update_product(product_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
    name = str(data.get("product_name") or "").strip()
    if not name:
        raise ValidationError("Product name is required.")

    price = float(data.get("price", 0.0))
    if price < 0:
        raise ValidationError("Price cannot be negative.")

    stock = int(data.get("stock", 0))
    category = str(data.get("category") or "Perfumes").strip()
    image = data.get("image", "")

    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE products 
                SET product_name = ?, price = ?, category = ?, stock = ?, image = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?;
            """, (name, price, category, stock, image, product_id))
            if cursor.rowcount == 0:
                raise ValidationError("Product not found.")
            return get_product_by_id(product_id)
    finally:
        conn.close()

def delete_product(product_id: int) -> bool:
    conn = get_db_connection()
    try:
        with conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = ?;", (product_id,))
            return cursor.rowcount > 0
    finally:
        conn.close()
