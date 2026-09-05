"""
YAQOUT PERFUMES - Order Management System
Flask Backend Server & REST API
"""

import sys
import os
import json
import csv
import io
from datetime import datetime, date
from flask import Flask, render_template, request, jsonify, Response, send_from_directory

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from database import init_db, generate_next_order_id, get_db_connection
import models
from seed_data import seed_database

app = Flask(__name__, static_folder="static", template_folder="templates")
app.config["JSON_AS_ASCII"] = False  # Full Arabic UTF-8 JSON support

# Initialize and seed database if necessary
init_db()
seed_database()

# ==========================================
# WEB VIEWS
# ==========================================

@app.route("/")
def index():
    """Renders the main YAQOUT PERFUMES Order Management System dashboard."""
    return render_template("index.html")

# ==========================================
# API: DASHBOARD & STATS
# ==========================================

@app.route("/api/stats", methods=["GET"])
def api_get_stats():
    """Returns dashboard analytics, revenue counters, and recent order activity."""
    try:
        stats = models.get_dashboard_stats()
        return jsonify({"success": True, "data": stats})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/next-order-id", methods=["GET"])
def api_next_order_id():
    """Returns the preview of the next automatically generated 26XXXX Order ID."""
    try:
        next_id = generate_next_order_id()
        return jsonify({"success": True, "next_order_id": next_id})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# API: ORDERS
# ==========================================

@app.route("/api/orders", methods=["GET"])
def api_get_orders():
    """Retrieves orders with search, filtering, and sorting."""
    try:
        search = request.args.get("search", "").strip() or None
        status = request.args.get("status", "").strip() or None
        payment_method = request.args.get("payment_method", "").strip() or None
        delivery_date = request.args.get("delivery_date", "").strip() or None
        date_from = request.args.get("date_from", "").strip() or None
        date_to = request.args.get("date_to", "").strip() or None
        sort_by = request.args.get("sort_by", "newest").strip()
        limit = int(request.args.get("limit", 200))

        orders = models.get_orders(
            search=search,
            status=status,
            payment_method=payment_method,
            delivery_date=delivery_date,
            date_from=date_from,
            date_to=date_to,
            sort_by=sort_by,
            limit=limit
        )
        return jsonify({"success": True, "count": len(orders), "data": orders})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders", methods=["POST"])
def api_create_order():
    """Creates a new order with auto 26XXXX ID and item snapshots."""
    try:
        data = request.get_json() or {}
        order = models.create_order(data)
        return jsonify({
            "success": True,
            "message": f"Order #{order['order_id']} created successfully.",
            "data": order
        }), 201
    except models.ValidationError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders/<order_identifier>", methods=["GET"])
def api_get_order(order_identifier):
    """Retrieves full details for a single order."""
    try:
        order = models.get_order_by_id(order_identifier)
        if not order:
            return jsonify({"success": False, "error": "Order not found"}), 404
        return jsonify({"success": True, "data": order})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders/<order_identifier>", methods=["PUT"])
def api_update_order(order_identifier):
    """Updates an existing order."""
    try:
        data = request.get_json() or {}
        updated = models.update_order(order_identifier, data)
        return jsonify({
            "success": True,
            "message": f"Order #{updated['order_id']} updated successfully.",
            "data": updated
        })
    except models.ValidationError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders/<order_identifier>/status", methods=["PATCH"])
def api_update_order_status(order_identifier):
    """Updates only the status of an order."""
    try:
        data = request.get_json() or {}
        new_status = data.get("status")
        if not new_status:
            return jsonify({"success": False, "error": "Status is required"}), 400

        updated = models.update_order_status(order_identifier, new_status)
        return jsonify({
            "success": True,
            "message": f"Order #{updated['order_id']} status updated to {new_status}.",
            "data": updated
        })
    except models.ValidationError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders/<order_identifier>/duplicate", methods=["POST"])
def api_duplicate_order(order_identifier):
    """Duplicates an existing order with a fresh 26XXXX ID."""
    try:
        duplicated = models.duplicate_order(order_identifier)
        return jsonify({
            "success": True,
            "message": f"Order duplicated as new Order #{duplicated['order_id']}.",
            "data": duplicated
        }), 201
    except models.ValidationError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders/<order_identifier>", methods=["DELETE"])
def api_delete_order(order_identifier):
    """Deletes an order."""
    try:
        success = models.delete_order(order_identifier)
        if not success:
            return jsonify({"success": False, "error": "Order not found"}), 404
        return jsonify({"success": True, "message": f"Order #{order_identifier} deleted successfully."})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/orders/<order_identifier>/receipt", methods=["GET"])
def api_get_order_receipt(order_identifier):
    """
    Returns structured data and formatted text according to Section 10 of specification:
    YAQOUT PERFUMES
    Order ID: 260001
    Name: Ahmed Mohamed
    Items:
    - Rose Perfume × 2 — 1,000 EGP
    ...
    """
    try:
        order = models.get_order_by_id(order_identifier)
        if not order:
            return jsonify({"success": False, "error": "Order not found"}), 404

        # Format delivery date nicely (e.g. 10 September 2026)
        try:
            d_obj = datetime.strptime(order["delivery_date"], "%Y-%m-%d")
            formatted_date = d_obj.strftime("%d %B %Y")
        except Exception:
            formatted_date = order["delivery_date"]

        # Build Section 10 text representation
        items_lines = []
        for item in order["items"]:
            items_lines.append(f"- {item['product_name_snapshot']} × {item['quantity']} — {item['subtotal']:,.0f} EGP")
        items_text = "\n".join(items_lines)

        formatted_receipt_text = f"""YAQOUT PERFUMES

Order ID: {order['order_id']}

Name:
{order['customer_name']}

Items:
{items_text}

Total:
{order['total']:,.0f} EGP

Deposit:
{order['deposit']:,.0f} EGP

Remaining:
{order['remaining']:,.0f} EGP

Delivered:
{formatted_date}

Payment Method:
{order['payment_method']}"""

        return jsonify({
            "success": True,
            "order": order,
            "formatted_date": formatted_date,
            "formatted_text": formatted_receipt_text
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==========================================
# API: PRODUCTS / DATABASE LINKING
# ==========================================

@app.route("/api/products", methods=["GET"])
def api_get_products():
    """Retrieves all products in the database."""
    try:
        search = request.args.get("search", "").strip() or None
        category = request.args.get("category", "").strip() or None
        products = models.get_products(search=search, category=category)
        return jsonify({"success": True, "count": len(products), "data": products})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/products", methods=["POST"])
def api_create_product():
    """Creates a new product in the database."""
    try:
        data = request.get_json() or {}
        prod = models.create_product(data)
        return jsonify({"success": True, "message": "Product created successfully.", "data": prod}), 201
    except models.ValidationError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/products/<int:product_id>", methods=["PUT"])
def api_update_product(product_id):
    """Updates an existing product."""
    try:
        data = request.get_json() or {}
        prod = models.update_product(product_id, data)
        return jsonify({"success": True, "message": "Product updated successfully.", "data": prod})
    except models.ValidationError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/products/<int:product_id>", methods=["DELETE"])
def api_delete_product(product_id):
    """Deletes a product from the database."""
    try:
        success = models.delete_product(product_id)
        if not success:
            return jsonify({"success": False, "error": "Product not found"}), 404
        return jsonify({"success": True, "message": "Product deleted successfully."})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/products/export", methods=["GET"])
def api_export_products():
    """Exports product database as JSON for external linking or backup."""
    try:
        products = models.get_products()
        return Response(
            json.dumps(products, indent=2, ensure_ascii=False),
            mimetype="application/json",
            headers={"Content-Disposition": "attachment;filename=yaqout_products_catalog.json"}
        )
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/products/import", methods=["POST"])
def api_import_products():
    """Imports or connects external product catalog via JSON."""
    try:
        data = request.get_json() or []
        if not isinstance(data, list):
            return jsonify({"success": False, "error": "Invalid format. Expected list of products."}), 400

        added_count = 0
        for item in data:
            if isinstance(item, dict) and item.get("product_name") and "price" in item:
                models.create_product(item)
                added_count += 1

        return jsonify({
            "success": True,
            "message": f"Successfully imported {added_count} products into YAQOUT database."
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
