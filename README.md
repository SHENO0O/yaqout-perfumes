# YAQOUT PERFUMES — Order Management System (OMS)

A modern, high-performance Order Management System tailored for **YAQOUT PERFUMES**, featuring luxury perfume aesthetics, automated sequential `26XXXX` Order ID generation, real-time financial calculations (EGP), customer management with full Arabic & English (Unicode) support, product database snapshotting, executive dashboard analytics, and luxury printable invoices.

---

## Brand Logo & Identity
The authentic **YAQOUT PERFUMES** brand logo is integrated in high resolution without any modification or distortion, featured prominently in the system navigation header, executive dashboard, and customer printable invoices.

---

## Key Features

1. **Automatic Sequential Order IDs (`26XXXX`)**:
   - Every new order receives an automatically generated unique 6-digit ID starting with `26` (e.g., `260001`, `260002`, `260003`...).
   - Uniqueness guaranteed via atomic database transactions with zero collisions.

2. **Connected Product Database with Snapshot Protection**:
   - Real-time product selection from catalog with instant price retrieval.
   - Saves `product_name_snapshot` and `unit_price_snapshot` in `order_items` so future catalog price updates never alter historical invoices.
   - Import/Export product database capability via JSON for seamless external database synchronization.

3. **Dynamic Financial Calculations**:
   - **Item Subtotal**: $\text{Unit Price} \times \text{Quantity}$
   - **Order Total**: $\sum (\text{Item Subtotals})$
   - **Remaining Balance**: $\text{Total} - \text{Deposit}$
   - Strict validation: $0 \le \text{Deposit} \le \text{Total}$.
   - Quick deposit shortcuts ($0\%$, $50\%$, $100\%$ Full Paid).

4. **Strict Payment Method Enforcement**:
   - Dropdown with the 3 allowed options:
     1. `Cash on Delivery`
     2. `Instapay`
     3. `Vodafone Cash`

5. **Customer Management & Arabic UTF-8 Support**:
   - Supports customer names and addresses in Arabic and English (e.g. `أحمد محمد`, `الأميرة فاطمة`).
   - Searchable across Order ID, English names, Arabic names, and phone numbers.

6. **Delivery Date Tracking**:
   - Professional date picker with quick date presets (*Today*, *Tomorrow*, *+3 Days*, *+1 Week*).
   - Formatted clearly in order details and invoices (e.g., `10 September 2026`).

7. **Status Workflow & Badges**:
   - `Pending`, `Confirmed`, `Out for Delivery`, `Delivered`, `Cancelled` with color-coded luxury badges and instant status updater.

8. **Printable Luxury Receipt / Invoice**:
   - Official YAQOUT PERFUMES logo header.
   - Itemized table snapshot, totals, deposit, remaining, delivery date, payment method, status.
   - Formatted WhatsApp/SMS direct message copy adhering strictly to Section 10 format.
   - Single-click Print / Save PDF using clean `@media print` rules.

---

## Directory Structure

```
yaqout_perfumes_oms/
├── app.py                     # Flask Web Server & REST API
├── run_server.py              # Server launcher
├── database.py                # SQLite WAL Database management & 26XXXX ID generator
├── models.py                  # Financial calculation engine, snapshotting, CRUD models
├── seed_data.py               # Pre-loaded luxury perfume catalog & sample orders
├── templates/
│   └── index.html             # Single-Page Dashboard, Order Builder, Orders Table, Printable Receipt
├── static/
│   ├── css/
│   │   └── custom.css         # Luxury brand theme, gold gradients, animations & print stylesheet
│   ├── js/
│   │   └── app.js             # Alpine.js reactive frontend state controller & calculations
│   └── img/
│       └── yaqout_logo.jpg    # Authentic YAQOUT PERFUMES brand logo
└── tests/
    ├── test_system.py         # Automated unit test suite (ID generation, calculations, snapshots)
    └── verify_web.py          # End-to-end web & API verification script
```

---

## Quick Start Guide

### 1. Launch the Server
```powershell
python run_server.py
```
Open your browser at **`http://127.0.0.1:5000`**.

### 2. Run Automated Tests
```powershell
python tests/test_system.py
python tests/verify_web.py
```
