"""
Generator for 100% Standalone, Multi-Device YAQOUT PERFUMES OMS HTML Application.
Embeds the brand logo as base64, stores data in localStorage, works offline on any phone/PC/tablet.
"""

import base64
import os

LOGO_PATH = "static/img/yaqout_logo.jpg"
with open(LOGO_PATH, "rb") as f:
    logo_base64 = base64.b64encode(f.read()).decode("utf-8")

html_content = f'''<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>YAQOUT PERFUMES | Order Management System</title>
  
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700;800;900&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">

  <style>
    /* CSS Reset & Base */
    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    :root {{
      --font-serif: 'Cinzel', 'Playfair Display', Georgia, serif;
      --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      --font-arabic: 'Tajawal', 'Cairo', sans-serif;
      
      --gold-primary: #d4af37;
      --gold-light: #f7e7a8;
      --gold-dark: #b89020;
      --gold-champagne: #c5a880;
      
      --bg-noir: #09090b;
      --bg-card: #121215;
      --bg-card-hover: #18181c;
      --border-subtle: rgba(212, 175, 55, 0.15);
      --border-gold: rgba(212, 175, 55, 0.35);
    }}

    body {{
      font-family: var(--font-sans);
      background-color: var(--bg-noir);
      color: #f4f4f5;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      -webkit-font-smoothing: antialiased;
      line-height: 1.5;
    }}

    .font-cinzel {{ font-family: var(--font-serif); }}
    .font-arabic {{ font-family: var(--font-arabic); }}

    /* Gold gradients */
    .gold-gradient-text {{
      background: linear-gradient(135deg, #fceecb 0%, #d4af37 50%, #aa8010 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}

    .gold-btn {{
      background: linear-gradient(135deg, #d4af37 0%, #b89020 100%);
      color: #000;
      font-weight: 600;
      box-shadow: 0 4px 15px rgba(212, 175, 55, 0.25);
      border: none;
      cursor: pointer;
      border-radius: 0.75rem;
      transition: all 0.2s ease-in-out;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      padding: 0.625rem 1.25rem;
      text-decoration: none;
    }}

    .gold-btn:hover {{
      background: linear-gradient(135deg, #e4c352 0%, #c99f2b 100%);
      box-shadow: 0 6px 20px rgba(212, 175, 55, 0.4);
      transform: translateY(-1px);
    }}

    .gold-badge {{
      background: rgba(212, 175, 55, 0.1);
      color: #e6ca65;
      border: 1px solid rgba(212, 175, 55, 0.25);
    }}

    /* Layout Containers */
    .app-header {{
      border-bottom: 1px solid rgba(39, 39, 42, 0.8);
      background-color: rgba(13, 13, 16, 0.95);
      backdrop-filter: blur(12px);
      position: sticky;
      top: 0;
      z-index: 40;
    }}

    .header-inner {{
      max-width: 80rem;
      margin: 0 auto;
      padding: 0 1rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      height: 5rem;
    }}

    .nav-tabs {{
      display: flex;
      align-items: center;
      gap: 0.25rem;
      padding: 0.25rem;
      background-color: rgba(24, 24, 27, 0.9);
      border-radius: 0.75rem;
      border: 1px solid #27272a;
    }}

    .nav-btn {{
      padding: 0.5rem 1rem;
      border-radius: 0.5rem;
      font-size: 0.875rem;
      font-weight: 500;
      color: #a1a1aa;
      background: transparent;
      border: none;
      cursor: pointer;
      transition: all 0.15s;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }}

    .nav-btn.active {{
      background-color: #d4af37;
      color: #000;
      font-weight: 600;
      box-shadow: 0 2px 8px rgba(212, 175, 55, 0.3);
    }}

    .main-container {{
      max-width: 80rem;
      width: 100%;
      margin: 0 auto;
      padding: 2rem 1rem;
      flex: 1;
    }}

    /* Card Containers */
    .card {{
      background-color: var(--bg-card);
      border: 1px solid #27272a;
      border-radius: 1rem;
      padding: 1.5rem;
    }}

    .grid-4 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 1.25rem;
    }}

    .grid-5 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
      gap: 0.75rem;
    }}

    .grid-12 {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 1.5rem;
    }}

    @media (min-width: 1024px) {{
      .grid-12 {{
        grid-template-columns: 5fr 7fr;
      }}
    }}

    /* Form Controls */
    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 0.375rem;
      margin-bottom: 1rem;
    }}

    .form-label {{
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: #d4d4d8;
    }}

    .form-input, .form-select, .form-textarea {{
      width: 100%;
      padding: 0.625rem 0.875rem;
      border-radius: 0.75rem;
      background-color: #18181b;
      border: 1px solid #3f3f46;
      color: #fff;
      font-size: 0.875rem;
      font-family: inherit;
      outline: none;
      transition: border-color 0.2s;
    }}

    .form-input:focus, .form-select:focus, .form-textarea:focus {{
      border-color: #d4af37;
    }}

    /* Badges */
    .badge {{
      display: inline-block;
      padding: 0.25rem 0.625rem;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 600;
    }}

    .badge-Pending {{ background: rgba(234, 179, 8, 0.15); color: #facc15; border: 1px solid rgba(234, 179, 8, 0.3); }}
    .badge-Confirmed {{ background: rgba(59, 130, 246, 0.15); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.3); }}
    .badge-Out-for-Delivery {{ background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.3); }}
    .badge-Delivered {{ background: rgba(34, 197, 94, 0.15); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.3); }}
    .badge-Cancelled {{ background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3); }}

    /* Table */
    .table-wrap {{
      overflow-x: auto;
      width: 100%;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      text-align: left;
      font-size: 0.875rem;
    }}

    th {{
      background-color: rgba(24, 24, 27, 0.7);
      color: #a1a1aa;
      font-size: 0.75rem;
      text-transform: uppercase;
      padding: 0.75rem 1rem;
      border-bottom: 1px solid #27272a;
    }}

    td {{
      padding: 0.75rem 1rem;
      border-bottom: 1px solid rgba(39, 39, 42, 0.5);
    }}

    tr:hover td {{
      background-color: rgba(24, 24, 27, 0.4);
    }}

    /* Modals */
    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background-color: rgba(0, 0, 0, 0.85);
      backdrop-filter: blur(8px);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 50;
      padding: 1rem;
    }}

    .modal-box {{
      background-color: #121215;
      border: 1px solid #3f3f46;
      border-radius: 1.25rem;
      max-width: 40rem;
      width: 100%;
      max-height: 90vh;
      overflow-y: auto;
      padding: 1.5rem;
    }}

    /* Toast */
    .toast-box {{
      position: fixed;
      bottom: 1.5rem;
      right: 1.5rem;
      z-index: 9999;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
      pointer-events: none;
    }}

    .toast-item {{
      background-color: #18181b;
      border: 1px solid #d4af37;
      color: #fff;
      padding: 0.875rem 1.25rem;
      border-radius: 0.75rem;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.8);
      font-size: 0.875rem;
      pointer-events: auto;
      animation: slideIn 0.2s ease-out;
    }}

    @keyframes slideIn {{
      from {{ transform: translateY(10px); opacity: 0; }}
      to {{ transform: translateY(0); opacity: 1; }}
    }}

    /* Print styling */
    @media print {{
      body {{
        background: #fff !important;
        color: #000 !important;
      }}
      .app-header, .nav-tabs, .no-print, .modal-backdrop button, .app-footer, .toast-box {{
        display: none !important;
      }}
      #printable-receipt-card {{
        display: block !important;
        position: static !important;
        max-width: 100% !important;
        box-shadow: none !important;
        border: none !important;
        padding: 0 !important;
      }}
      .modal-backdrop {{
        position: static !important;
        background: transparent !important;
        padding: 0 !important;
      }}
      .modal-box {{
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        max-width: 100% !important;
      }}
    }}
  </style>
</head>
<body>

  <!-- ==========================================
       HEADER & BRAND LOGO
       ========================================== -->
  <header class="app-header no-print">
    <div class="header-inner">
      
      <!-- Brand Logo -->
      <div style="display: flex; align-items: center; gap: 0.875rem;">
        <div style="width: 3.5rem; height: 3.5rem; background: #fff; border-radius: 0.5rem; padding: 0.2rem; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 10px rgba(0,0,0,0.5);">
          <img src="data:image/jpeg;base64,{logo_base64}" alt="YAQOUT PERFUMES" style="max-width: 100%; max-height: 100%; object-fit: contain;">
        </div>
        <div>
          <div style="display: flex; align-items: center; gap: 0.5rem;">
            <span class="font-cinzel gold-gradient-text" style="font-size: 1.25rem; font-weight: 700; letter-spacing: 0.1em;">YAQOUT PERFUMES</span>
            <span class="gold-badge" style="font-size: 0.65rem; font-weight: 700; padding: 0.1rem 0.4rem; border-radius: 0.25rem;">STANDALONE OMS</span>
          </div>
          <p style="font-size: 0.75rem; color: #a1a1aa; letter-spacing: 0.05em;">Multi-Device Order Management System</p>
        </div>
      </div>

      <!-- Navigation Tabs -->
      <nav class="nav-tabs">
        <button class="nav-btn active" id="tab-btn-dashboard" onclick="switchTab('dashboard')">
          <span>📊 Dashboard</span>
        </button>
        <button class="nav-btn" id="tab-btn-orders" onclick="switchTab('orders')">
          <span>🛍️ Orders</span>
          <span id="tab-orders-count" style="font-size: 0.7rem; background: #27272a; color: #d4d4d8; padding: 0.1rem 0.4rem; border-radius: 9999px;">0</span>
        </button>
        <button class="nav-btn" id="tab-btn-create_order" onclick="switchTab('create_order')">
          <span>➕ New Order</span>
          <span id="tab-next-id" style="font-size: 0.65rem; color: #d4af37; background: #18181b; padding: 0.1rem 0.3rem; border-radius: 0.25rem; font-family: monospace;">#260001</span>
        </button>
        <button class="nav-btn" id="tab-btn-products" onclick="switchTab('products')">
          <span>💎 Products</span>
        </button>
        <button class="nav-btn" id="tab-btn-sync" onclick="openSyncModal()" title="Sync or backup data across devices">
          <span>🔄 Sync & Backup</span>
        </button>
      </nav>

      <!-- Right Action -->
      <div>
        <button class="gold-btn" onclick="switchTab('create_order')">
          <span>➕ Create Order</span>
        </button>
      </div>

    </div>
  </header>

  <!-- ==========================================
       MAIN VIEWS
       ========================================== -->
  <main class="main-container">

    <!-- 1. DASHBOARD TAB -->
    <div id="view-dashboard" style="display: flex; flex-direction: column; gap: 1.5rem;">
      
      <!-- Welcome Banner -->
      <div class="card" style="background: linear-gradient(135deg, #18181b 0%, #121215 50%, #18181b 100%); border-color: rgba(212, 175, 55, 0.2); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
        <div>
          <span class="gold-badge" style="font-size: 0.7rem; font-weight: 600; padding: 0.2rem 0.5rem; border-radius: 9999px; margin-bottom: 0.5rem; display: inline-block;">✨ Executive Business Overview</span>
          <h1 class="font-cinzel" style="font-size: 1.75rem; font-weight: 700; color: #fff;">
            Welcome to <span class="gold-gradient-text">YAQOUT PERFUMES</span>
          </h1>
          <p style="font-size: 0.85rem; color: #a1a1aa; margin-top: 0.25rem;">
            Real-time perfume sales, automated deposits, pending deliveries, and customer orders.
          </p>
        </div>
        <div style="display: flex; gap: 0.5rem;">
          <button class="gold-btn" onclick="switchTab('create_order')">➕ Create New Order</button>
          <button style="padding: 0.625rem 1rem; border-radius: 0.75rem; font-size: 0.875rem; background: #27272a; border: 1px solid #3f3f46; color: #fff; cursor: pointer;" onclick="openSyncModal()">🔄 Sync Devices</button>
        </div>
      </div>

      <!-- Financial Metrics Grid -->
      <div class="grid-4">
        
        <div class="card" style="display: flex; flex-direction: column; gap: 0.5rem;">
          <span style="font-size: 0.75rem; font-weight: 600; color: #a1a1aa; text-transform: uppercase;">Total Sales</span>
          <div id="stat-total-sales" style="font-size: 1.75rem; font-weight: 700; color: #fff;">0 EGP</div>
          <span style="font-size: 0.75rem; color: #4ade80;">✓ From all processed orders</span>
        </div>

        <div class="card" style="display: flex; flex-direction: column; gap: 0.5rem;">
          <span style="font-size: 0.75rem; font-weight: 600; color: #a1a1aa; text-transform: uppercase;">Total Deposits</span>
          <div id="stat-total-deposits" style="font-size: 1.75rem; font-weight: 700; color: #4ade80;">0 EGP</div>
          <span style="font-size: 0.75rem; color: #71717a;">🛡️ Collected / Paid amounts</span>
        </div>

        <div class="card" style="display: flex; flex-direction: column; gap: 0.5rem;">
          <span style="font-size: 0.75rem; font-weight: 600; color: #a1a1aa; text-transform: uppercase;">Remaining Balance</span>
          <div id="stat-total-remaining" style="font-size: 1.75rem; font-weight: 700; color: #fbbf24;">0 EGP</div>
          <span style="font-size: 0.75rem; color: #71717a;">⏳ Due on delivery</span>
        </div>

        <div class="card" style="display: flex; flex-direction: column; gap: 0.5rem;">
          <span style="font-size: 0.75rem; font-weight: 600; color: #a1a1aa; text-transform: uppercase;">Total Orders</span>
          <div id="stat-total-orders" style="font-size: 1.75rem; font-weight: 700; color: #fff;">0</div>
          <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: #a1a1aa;">
            <span>Today: <strong id="stat-today-orders" style="color: #fff;">0</strong></span>
            <span>Pending: <strong id="stat-pending-orders" style="color: #fbbf24;">0</strong></span>
          </div>
        </div>

      </div>

      <!-- Status Quick Breakdown -->
      <div class="grid-5">
        <div class="card" style="padding: 1rem; display: flex; justify-content: space-between; align-items: center;">
          <div><div style="font-size: 0.75rem; color: #a1a1aa;">Pending</div><div id="stat-count-pending" style="font-size: 1.25rem; font-weight: 700; color: #facc15;">0</div></div>
          <span style="width: 0.6rem; height: 0.6rem; border-radius: 9999px; background: #facc15;"></span>
        </div>
        <div class="card" style="padding: 1rem; display: flex; justify-content: space-between; align-items: center;">
          <div><div style="font-size: 0.75rem; color: #a1a1aa;">Confirmed</div><div id="stat-count-confirmed" style="font-size: 1.25rem; font-weight: 700; color: #60a5fa;">0</div></div>
          <span style="width: 0.6rem; height: 0.6rem; border-radius: 9999px; background: #60a5fa;"></span>
        </div>
        <div class="card" style="padding: 1rem; display: flex; justify-content: space-between; align-items: center;">
          <div><div style="font-size: 0.75rem; color: #a1a1aa;">Out for Delivery</div><div id="stat-count-out" style="font-size: 1.25rem; font-weight: 700; color: #c084fc;">0</div></div>
          <span style="width: 0.6rem; height: 0.6rem; border-radius: 9999px; background: #c084fc;"></span>
        </div>
        <div class="card" style="padding: 1rem; display: flex; justify-content: space-between; align-items: center;">
          <div><div style="font-size: 0.75rem; color: #a1a1aa;">Delivered</div><div id="stat-count-delivered" style="font-size: 1.25rem; font-weight: 700; color: #4ade80;">0</div></div>
          <span style="width: 0.6rem; height: 0.6rem; border-radius: 9999px; background: #4ade80;"></span>
        </div>
        <div class="card" style="padding: 1rem; display: flex; justify-content: space-between; align-items: center;">
          <div><div style="font-size: 0.75rem; color: #a1a1aa;">Cancelled</div><div id="stat-count-cancelled" style="font-size: 1.25rem; font-weight: 700; color: #f87171;">0</div></div>
          <span style="width: 0.6rem; height: 0.6rem; border-radius: 9999px; background: #f87171;"></span>
        </div>
      </div>

      <!-- Recent Orders Card -->
      <div class="card" style="display: flex; flex-direction: column; gap: 1rem;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <div>
            <h3 class="font-cinzel" style="font-size: 1.1rem; font-weight: 700; color: #fff;">🕒 Recent Orders</h3>
            <p style="font-size: 0.75rem; color: #a1a1aa;">Latest perfume orders created in the system</p>
          </div>
          <button style="background: none; border: none; color: #d4af37; font-size: 0.8rem; font-weight: 600; cursor: pointer;" onclick="switchTab('orders')">View All Orders →</button>
        </div>

        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Customer</th>
                <th>Perfumes</th>
                <th style="text-align: right;">Total</th>
                <th style="text-align: right;">Deposit</th>
                <th style="text-align: right;">Remaining</th>
                <th>Delivery</th>
                <th>Status</th>
                <th style="text-align: center;">Actions</th>
              </tr>
            </thead>
            <tbody id="recent-orders-tbody">
              <!-- Rendered dynamically -->
            </tbody>
          </table>
        </div>
      </div>

    </div>


    <!-- 2. CREATE NEW ORDER TAB -->
    <div id="view-create_order" style="display: none; flex-direction: column; gap: 1.5rem;">
      
      <!-- Top banner -->
      <div class="card" style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
        <div>
          <div style="display: flex; align-items: center; gap: 0.75rem;">
            <h1 class="font-cinzel" style="font-size: 1.5rem; font-weight: 700; color: #fff;">Create New Order</h1>
            <span class="gold-badge" style="font-family: monospace; font-weight: 700; font-size: 0.875rem; padding: 0.2rem 0.6rem; border-radius: 9999px;" id="order-builder-preview-id">#260001</span>
          </div>
          <p style="font-size: 0.75rem; color: #a1a1aa;">Fill customer details, select perfumes from connected catalog, and set deposit.</p>
        </div>
        <button style="padding: 0.5rem 1rem; border-radius: 0.5rem; font-size: 0.75rem; background: #27272a; border: 1px solid #3f3f46; color: #a1a1aa; cursor: pointer;" onclick="resetNewOrderForm()">Reset Form</button>
      </div>

      <div class="grid-12">
        
        <!-- Left: Customer Information (5 cols) -->
        <div class="card" style="display: flex; flex-direction: column; gap: 1rem;">
          <h3 class="font-cinzel" style="font-size: 1rem; font-weight: 700; color: #fff; border-bottom: 1px solid #27272a; padding-bottom: 0.5rem;">
            👤 Customer Information
          </h3>

          <div class="form-group">
            <label class="form-label">Customer Name <span style="color: #f87171;">*</span></label>
            <input type="text" id="inp-customer-name" class="form-input" placeholder="e.g. Ahmed Mohamed / أحمد محمد">
            <span style="font-size: 0.7rem; color: #71717a;">Full English & Arabic Unicode support.</span>
          </div>

          <div class="form-group">
            <label class="form-label">Phone Number</label>
            <input type="tel" id="inp-customer-phone" class="form-input" placeholder="e.g. +20 100 123 4567">
          </div>

          <div class="form-group">
            <label class="form-label">Delivery Address</label>
            <textarea id="inp-delivery-address" class="form-textarea" rows="2" placeholder="Street, Building, Apartment, City..."></textarea>
          </div>

          <div class="form-group">
            <label class="form-label">Expected Delivery Date <span style="color: #f87171;">*</span></label>
            <input type="date" id="inp-delivery-date" class="form-input">
            <div style="display: flex; gap: 0.25rem; margin-top: 0.25rem;">
              <span style="font-size: 0.7rem; color: #71717a;">Quick:</span>
              <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; border: none; color: #d4d4d8; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDate(0)">Today</button>
              <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; border: none; color: #d4af37; font-weight: 600; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDate(1)">Tomorrow</button>
              <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; border: none; color: #d4d4d8; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDate(3)">+3 Days</button>
              <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; border: none; color: #d4d4d8; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDate(7)">+1 Week</button>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">Payment Method <span style="color: #f87171;">*</span></label>
            <select id="inp-payment-method" class="form-select">
              <option value="Cash on Delivery">Cash on Delivery</option>
              <option value="Instapay">Instapay</option>
              <option value="Vodafone Cash">Vodafone Cash</option>
            </select>
          </div>

          <div class="form-group">
            <label class="form-label">Order Status</label>
            <select id="inp-status" class="form-select">
              <option value="Pending">Pending</option>
              <option value="Confirmed">Confirmed</option>
              <option value="Out for Delivery">Out for Delivery</option>
              <option value="Delivered">Delivered</option>
              <option value="Cancelled">Cancelled</option>
            </select>
          </div>

          <div class="form-group">
            <label class="form-label">Notes / Instructions</label>
            <input type="text" id="inp-notes" class="form-input" placeholder="e.g. Include luxury gift bag">
          </div>

        </div>

        <!-- Right: Perfume Picker & Items Table (7 cols) -->
        <div style="display: flex; flex-direction: column; gap: 1.25rem;">
          
          <!-- Product Selector -->
          <div class="card" style="display: flex; flex-direction: column; gap: 0.75rem;">
            <h3 class="font-cinzel" style="font-size: 1rem; font-weight: 700; color: #fff; border-bottom: 1px solid #27272a; padding-bottom: 0.5rem;">
              💎 Select Perfume from Catalog
            </h3>

            <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
              <select id="sel-add-product" class="form-select" style="flex: 1; min-width: 200px;">
                <option value="">-- Choose Perfume from Catalog --</option>
              </select>
              <div style="display: flex; align-items: center; gap: 0.5rem;">
                <span style="font-size: 0.8rem; color: #a1a1aa;">Qty:</span>
                <input type="number" id="inp-add-qty" min="1" value="1" style="width: 4rem; text-align: center;" class="form-input">
                <button class="gold-btn" type="button" onclick="addProductFromDropdown()">Add Item</button>
              </div>
            </div>

            <!-- Popular Quick Add -->
            <div style="display: flex; flex-wrap: wrap; gap: 0.375rem; margin-top: 0.5rem;" id="quick-add-pills">
              <!-- Rendered dynamically -->
            </div>
          </div>

          <!-- Order Items Table -->
          <div class="card" style="display: flex; flex-direction: column; gap: 1rem;">
            <h3 class="font-cinzel" style="font-size: 1rem; font-weight: 700; color: #fff; border-bottom: 1px solid #27272a; padding-bottom: 0.5rem;">
              📋 Order Items Table
            </h3>

            <div class="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th>Perfume Item</th>
                    <th style="text-align: right;">Unit Price</th>
                    <th style="text-align: center;">Quantity</th>
                    <th style="text-align: right;">Subtotal</th>
                    <th style="text-align: center;">Action</th>
                  </tr>
                </thead>
                <tbody id="builder-items-tbody">
                  <!-- Rendered dynamically -->
                </tbody>
              </table>
            </div>

            <!-- Auto Calculations Box -->
            <div style="background: #18181b; border: 1px solid #27272a; border-radius: 0.75rem; padding: 1.25rem; display: flex; flex-direction: column; gap: 0.75rem;">
              
              <!-- Total -->
              <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="font-weight: 600; color: #d4d4d8;">Order Total:</span>
                <span style="font-size: 1.5rem; font-weight: 700; color: #fff; font-family: monospace;" id="calc-total">0 EGP</span>
              </div>

              <!-- Deposit -->
              <div style="border-top: 1px solid #27272a; padding-top: 0.75rem; display: flex; flex-direction: column; gap: 0.375rem;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                  <span style="font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #d4d4d8;">Deposit / Paid Amount (EGP):</span>
                  <div style="display: flex; gap: 0.25rem;">
                    <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; color: #fff; border: none; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDeposit(0)">0%</button>
                    <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; color: #d4af37; font-weight: 600; border: none; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDeposit(0.5)">50%</button>
                    <button type="button" style="font-size: 0.7rem; padding: 0.1rem 0.4rem; background: #27272a; color: #4ade80; font-weight: 600; border: none; border-radius: 0.25rem; cursor: pointer;" onclick="setQuickDeposit(1)">Full</button>
                  </div>
                </div>
                <input type="number" min="0" value="0" id="inp-deposit" oninput="recalcFinancials()" class="form-input" style="font-size: 1.1rem; font-weight: 700; color: #4ade80; font-family: monospace;">
              </div>

              <!-- Remaining -->
              <div style="border-top: 1px solid #27272a; padding-top: 0.75rem; display: flex; justify-content: space-between; align-items: center;">
                <div>
                  <span style="font-weight: 600; color: #d4d4d8; display: block;">Remaining Balance:</span>
                  <span style="font-size: 0.7rem; color: #71717a;">Formula: Total - Deposit</span>
                </div>
                <span style="font-size: 1.5rem; font-weight: 700; color: #fbbf24; font-family: monospace;" id="calc-remaining">0 EGP</span>
              </div>

            </div>

            <!-- Submit Button -->
            <button class="gold-btn" style="width: 100%; padding: 0.875rem; font-size: 1rem;" onclick="submitNewOrder()">
              ✓ Save & Create Order
            </button>

          </div>

        </div>

      </div>

    </div>


    <!-- 3. ORDERS MANAGEMENT TAB -->
    <div id="view-orders" style="display: none; flex-direction: column; gap: 1.5rem;">
      
      <div class="card" style="display: flex; flex-direction: column; gap: 1rem;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
          <div>
            <h1 class="font-cinzel" style="font-size: 1.5rem; font-weight: 700; color: #fff;">Orders Management</h1>
            <p style="font-size: 0.75rem; color: #a1a1aa;">Search, filter, view details, edit, duplicate, or print luxury perfume orders.</p>
          </div>
          <button class="gold-btn" onclick="switchTab('create_order')">➕ New Order</button>
        </div>

        <!-- Filter Bar -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 0.75rem; padding-top: 0.5rem;">
          <input type="text" id="filter-search" oninput="renderOrdersTable()" placeholder="🔍 Search Order ID, Customer..." class="form-input" style="grid-column: span 2;">
          <select id="filter-status" onchange="renderOrdersTable()" class="form-select">
            <option value="All">All Statuses</option>
            <option value="Pending">Pending</option>
            <option value="Confirmed">Confirmed</option>
            <option value="Out for Delivery">Out for Delivery</option>
            <option value="Delivered">Delivered</option>
            <option value="Cancelled">Cancelled</option>
          </select>
          <select id="filter-payment" onchange="renderOrdersTable()" class="form-select">
            <option value="All">All Payments</option>
            <option value="Cash on Delivery">Cash on Delivery</option>
            <option value="Instapay">Instapay</option>
            <option value="Vodafone Cash">Vodafone Cash</option>
          </select>
        </div>
      </div>

      <!-- Orders Table -->
      <div class="card" style="padding: 0; overflow: hidden;">
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Customer Name</th>
                <th>Items Snapshot</th>
                <th style="text-align: right;">Total</th>
                <th style="text-align: right;">Deposit</th>
                <th style="text-align: right;">Remaining</th>
                <th>Delivery Date</th>
                <th>Payment</th>
                <th>Status</th>
                <th style="text-align: center;">Actions</th>
              </tr>
            </thead>
            <tbody id="all-orders-tbody">
              <!-- Rendered dynamically -->
            </tbody>
          </table>
        </div>
      </div>

    </div>


    <!-- 4. PRODUCTS CATALOG TAB -->
    <div id="view-products" style="display: none; flex-direction: column; gap: 1.5rem;">
      
      <div class="card" style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
        <div>
          <h1 class="font-cinzel" style="font-size: 1.5rem; font-weight: 700; color: #fff;">Connected Product Database</h1>
          <p style="font-size: 0.75rem; color: #a1a1aa;">Manage perfume prices, categories, stock, and sync options.</p>
        </div>
        <button class="gold-btn" onclick="openAddProductModal()">➕ Add Perfume</button>
      </div>

      <!-- Products Grid -->
      <div class="grid-4" id="products-grid">
        <!-- Rendered dynamically -->
      </div>

    </div>

  </main>


  <!-- ==========================================
       MODAL: LUXURY PRINTABLE RECEIPT / INVOICE
       (SPECIFICATION SECTION 10 & 18)
       ========================================== -->
  <div id="modal-receipt" class="modal-backdrop" style="display: none;">
    <div class="modal-box">
      
      <!-- Top actions -->
      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #27272a; padding-bottom: 0.75rem; margin-bottom: 1rem;" class="no-print">
        <div>
          <h3 class="font-cinzel" style="font-size: 1.1rem; font-weight: 700; color: #fff;">Order Invoice & Receipt</h3>
          <span style="font-size: 0.7rem; color: #a1a1aa;">Section 10 & 18 Luxury Receipt Format</span>
        </div>
        <div style="display: flex; gap: 0.5rem;">
          <button style="padding: 0.4rem 0.75rem; border-radius: 0.5rem; font-size: 0.75rem; background: #27272a; border: 1px solid #3f3f46; color: #fff; cursor: pointer;" onclick="copyReceiptFormattedText()">📋 Copy Text</button>
          <button class="gold-btn" style="padding: 0.4rem 0.875rem; font-size: 0.75rem;" onclick="window.print()">🖨️ Print / Save PDF</button>
          <button style="padding: 0.4rem 0.6rem; border-radius: 0.5rem; background: #27272a; border: none; color: #a1a1aa; cursor: pointer;" onclick="closeModal('modal-receipt')">✕</button>
        </div>
      </div>

      <!-- PRINTABLE CARD -->
      <div id="printable-receipt-card" style="background: #fff; color: #000; border-radius: 0.75rem; padding: 1.5rem; border: 1px solid #e5e5e5; display: flex; flex-direction: column; gap: 1rem;">
        
        <!-- Header -->
        <div style="text-align: center; border-bottom: 1px solid #e5e5e5; padding-bottom: 1rem;">
          <img src="data:image/jpeg;base64,{logo_base64}" alt="YAQOUT PERFUMES" style="max-height: 5rem; object-fit: contain; margin-bottom: 0.5rem;">
          <h2 class="font-cinzel" style="font-size: 1.25rem; font-weight: 800; letter-spacing: 0.1em; text-transform: uppercase;">YAQOUT PERFUMES</h2>
          <p style="font-size: 0.7rem; color: #71717a; text-transform: uppercase; font-weight: 600;">Official Order Receipt & Invoice</p>
        </div>

        <div id="receipt-dynamic-content" style="display: flex; flex-direction: column; gap: 0.875rem; font-size: 0.875rem;">
          <!-- Rendered dynamically -->
        </div>

      </div>

      <!-- Section 10 Text Preview Box -->
      <div style="margin-top: 1rem; background: #18181b; border: 1px solid #27272a; border-radius: 0.75rem; padding: 1rem;" class="no-print">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
          <span style="font-size: 0.75rem; font-weight: 600; color: #d4af37; text-transform: uppercase;">WhatsApp / SMS Text Format:</span>
          <button style="background: none; border: none; color: #a1a1aa; font-size: 0.75rem; cursor: pointer; text-decoration: underline;" onclick="copyReceiptFormattedText()">Copy</button>
        </div>
        <pre id="receipt-raw-text-box" style="font-size: 0.75rem; color: #d4d4d8; font-family: monospace; white-space: pre-wrap; background: #09090b; padding: 0.75rem; border-radius: 0.5rem;"></pre>
      </div>

    </div>
  </div>


  <!-- ==========================================
       MODAL: MULTI-DEVICE SYNC & BACKUP
       ========================================== -->
  <div id="modal-sync" class="modal-backdrop" style="display: none;">
    <div class="modal-box" style="max-width: 32rem;">
      <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #27272a; padding-bottom: 0.75rem; margin-bottom: 1rem;">
        <h3 class="font-cinzel" style="font-size: 1.1rem; font-weight: 700; color: #fff;">🔄 Multi-Device Sync & Backup</h3>
        <button style="padding: 0.3rem 0.6rem; border-radius: 0.5rem; background: #27272a; border: none; color: #a1a1aa; cursor: pointer;" onclick="closeModal('modal-sync')">✕</button>
      </div>

      <div style="display: flex; flex-direction: column; gap: 1rem; font-size: 0.875rem; color: #d4d4d8;">
        <p>This HTML file stores all data locally on your device. You can easily export and import your database to sync orders between your <strong>Phone</strong>, <strong>Laptop</strong>, and <strong>Tablet</strong>.</p>
        
        <div style="display: flex; gap: 0.75rem;">
          <button class="gold-btn" style="flex: 1;" onclick="exportSyncData()">📥 Export Backup (JSON)</button>
          <label class="form-btn" style="flex: 1; padding: 0.625rem; border-radius: 0.75rem; background: #27272a; border: 1px solid #3f3f46; color: #fff; text-align: center; cursor: pointer;">
            📤 Import / Sync
            <input type="file" accept=".json" onchange="importSyncData(event)" style="display: none;">
          </label>
        </div>

        <div style="background: #18181b; padding: 0.75rem; border-radius: 0.5rem; font-size: 0.75rem; color: #a1a1aa;">
          💡 <strong>Tip:</strong> You can send this single HTML file to any device via WhatsApp, AirDrop, Google Drive, or Email and open it directly!
        </div>
      </div>
    </div>
  </div>


  <!-- ==========================================
       TOAST CONTAINER
       ========================================== -->
  <div class="toast-box" id="toast-container"></div>


  <!-- ==========================================
       EMBEDDED CLIENT CONTROLLER LOGIC
       ========================================== -->
  <script>
    // Initial catalog
    const DEFAULT_PRODUCTS = [
      {{ id: 1, product_name: "Yaqout Rose Perfume | عطر ياقوت روز", price: 500, category: "Floral", stock: 45, image: "🌹" }},
      {{ id: 2, product_name: "Yaqout Imperial Oud | عود ياقوت إمبريال", price: 1200, category: "Oriental & Woody", stock: 30, image: "🪵" }},
      {{ id: 3, product_name: "Royal Amber Extrait | عنبر ملكي فاخر", price: 850, category: "Amber & Warm", stock: 25, image: "✨" }},
      {{ id: 4, product_name: "Damascena Rose & Musk | ورد جوري ومسك", price: 650, category: "Floral Musk", stock: 50, image: "🌸" }},
      {{ id: 5, product_name: "Velvet Black Orchid | أوركيد أسود مخملي", price: 950, category: "Luxury Floral", stock: 20, image: "🖤" }},
      {{ id: 6, product_name: "Sapphire Jasmine | ياسمين سافاير", price: 700, category: "Fresh Floral", stock: 35, image: "💎" }},
      {{ id: 7, product_name: "Oriental Leather & Saffron | جلد شرقي وزعفران", price: 1100, category: "Leathery Warm", stock: 18, image: "👑" }},
      {{ id: 8, product_name: "Musk Al Yaqout | مسك الياقوت الخالص", price: 550, category: "Pure Musk", stock: 60, image: "🤍" }},
      {{ id: 9, product_name: "Golden Santal | خشب الصندل الذهبي", price: 800, category: "Woody", stock: 28, image: "🏺" }},
      {{ id: 10, product_name: "Smoked Vanilla & Tonka | فانيليا مدخنة وتونكا", price: 600, category: "Gourmand", stock: 40, image: "🍂" }}
    ];

    // LocalStorage State
    let products = JSON.parse(localStorage.getItem('yaqout_products')) || DEFAULT_PRODUCTS;
    let orders = JSON.parse(localStorage.getItem('yaqout_orders')) || [];

    // Current builder state
    let builderItems = [];
    let currentReceiptText = "";

    function saveState() {{
      localStorage.setItem('yaqout_products', JSON.stringify(products));
      localStorage.setItem('yaqout_orders', JSON.stringify(orders));
    }}

    // ==========================================
    // ORDER ID GENERATION (26XXXX)
    // ==========================================
    function getNextOrderId() {{
      if (!orders || orders.length === 0) return "260001";
      
      let maxSuffix = 0;
      for (const o of orders) {{
        if (o.order_id && o.order_id.startsWith("26")) {{
          const num = parseInt(o.order_id.slice(2), 10);
          if (!isNaN(num) && num > maxSuffix) {{
            maxSuffix = num;
          }}
        }}
      }}
      const nextNum = maxSuffix + 1;
      return "26" + String(nextNum).padStart(4, '0');
    }}

    // ==========================================
    // TAB SWITCHING
    // ==========================================
    function switchTab(tabId) {{
      const tabs = ['dashboard', 'create_order', 'orders', 'products'];
      tabs.forEach(t => {{
        const btn = document.getElementById('tab-btn-' + t);
        const view = document.getElementById('view-' + t);
        if (btn) btn.classList.toggle('active', t === tabId);
        if (view) view.style.display = (t === tabId) ? 'flex' : 'none';
      }});

      if (tabId === 'dashboard') updateDashboard();
      if (tabId === 'orders') renderOrdersTable();
      if (tabId === 'products') renderProductsGrid();
      if (tabId === 'create_order') {{
        document.getElementById('order-builder-preview-id').innerText = '#' + getNextOrderId();
      }}
    }}

    // ==========================================
    // FORMATTING HELPERS
    // ==========================================
    function formatCurrency(num) {{
      return Number(num || 0).toLocaleString('en-US', {{ minimumFractionDigits: 0, maximumFractionDigits: 0 }}) + " EGP";
    }}

    function formatDate(dateStr) {{
      if (!dateStr) return "";
      try {{
        const d = new Date(dateStr + "T00:00:00");
        return d.toLocaleDateString('en-GB', {{ day: 'numeric', month: 'long', year: 'numeric' }});
      }} catch(e) {{
        return dateStr;
      }}
    }}

    function showToast(msg) {{
      const container = document.getElementById('toast-container');
      const item = document.createElement('div');
      item.className = 'toast-item';
      item.innerText = msg;
      container.appendChild(item);
      setTimeout(() => {{
        if (item.parentNode) item.parentNode.removeChild(item);
      }}, 3500);
    }}

    function closeModal(id) {{
      document.getElementById(id).style.display = 'none';
    }}

    // ==========================================
    // DASHBOARD METRICS
    // ==========================================
    function updateDashboard() {{
      let totalSales = 0;
      let totalDeposits = 0;
      let totalRemaining = 0;
      let pending = 0, confirmed = 0, outForDelivery = 0, delivered = 0, cancelled = 0;
      let todayCount = 0;
      const todayISO = new Date().toISOString().split('T')[0];

      orders.forEach(o => {{
        totalSales += Number(o.total || 0);
        totalDeposits += Number(o.deposit || 0);
        totalRemaining += Number(o.remaining || 0);

        if (o.status === 'Pending') pending++;
        if (o.status === 'Confirmed') confirmed++;
        if (o.status === 'Out for Delivery') outForDelivery++;
        if (o.status === 'Delivered') delivered++;
        if (o.status === 'Cancelled') cancelled++;

        if (o.delivery_date === todayISO) todayCount++;
      }});

      document.getElementById('stat-total-sales').innerText = formatCurrency(totalSales);
      document.getElementById('stat-total-deposits').innerText = formatCurrency(totalDeposits);
      document.getElementById('stat-total-remaining').innerText = formatCurrency(totalRemaining);
      document.getElementById('stat-total-orders').innerText = orders.length;
      document.getElementById('stat-today-orders').innerText = todayCount;
      document.getElementById('stat-pending-orders').innerText = pending;

      document.getElementById('stat-count-pending').innerText = pending;
      document.getElementById('stat-count-confirmed').innerText = confirmed;
      document.getElementById('stat-count-out').innerText = outForDelivery;
      document.getElementById('stat-count-delivered').innerText = delivered;
      document.getElementById('stat-count-cancelled').innerText = cancelled;

      document.getElementById('tab-orders-count').innerText = orders.length;
      document.getElementById('tab-next-id').innerText = '#' + getNextOrderId();

      // Recent orders table
      const tbody = document.getElementById('recent-orders-tbody');
      tbody.innerHTML = '';
      const recent = orders.slice(-5).reverse();
      if (recent.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="9" style="text-align: center; color: #71717a; padding: 2rem;">No orders yet. Click "New Order" to create.</td></tr>';
      }} else {{
        recent.forEach(o => {{
          const tr = document.createElement('tr');
          const itemsSummary = (o.items || []).map(i => i.product_name_snapshot + ' (' + i.quantity + ')').join(', ');
          tr.innerHTML = `
            <td style="font-family: monospace; font-weight: 700; color: #d4af37;">#${{o.order_id}}</td>
            <td style="font-weight: 600; color: #fff;">${{o.customer_name}}</td>
            <td style="font-size: 0.75rem; color: #a1a1aa; max-width: 15rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${{itemsSummary}}</td>
            <td style="text-align: right; font-weight: 700; color: #fff; font-family: monospace;">${{formatCurrency(o.total)}}</td>
            <td style="text-align: right; color: #4ade80; font-family: monospace;">${{formatCurrency(o.deposit)}}</td>
            <td style="text-align: right; color: #fbbf24; font-weight: 700; font-family: monospace;">${{formatCurrency(o.remaining)}}</td>
            <td style="font-size: 0.75rem; color: #d4d4d8;">${{formatDate(o.delivery_date)}}</td>
            <td><span class="badge badge-${{o.status.replace(/\\s+/g, '-')}}">${{o.status}}</span></td>
            <td style="text-align: center;">
              <button style="padding: 0.3rem 0.6rem; border-radius: 0.4rem; background: #27272a; border: none; color: #d4af37; cursor: pointer;" onclick="openReceiptModal('${{o.order_id}}')">🧾 Receipt</button>
            </td>
          `;
          tbody.appendChild(tr);
        }});
      }}
    }}

    // ==========================================
    // ORDER BUILDER & FINANCIAL CALCULATIONS
    // ==========================================
    function setQuickDate(days) {{
      const d = new Date();
      d.setDate(d.getDate() + days);
      document.getElementById('inp-delivery-date').value = d.toISOString().split('T')[0];
    }}

    function populateProductDropdown() {{
      const sel = document.getElementById('sel-add-product');
      sel.innerHTML = '<option value="">-- Choose Perfume from Catalog --</option>';
      products.forEach(p => {{
        const opt = document.createElement('option');
        opt.value = p.id;
        opt.innerText = `${{p.product_name}} — ${{formatCurrency(p.price)}}`;
        sel.appendChild(opt);
      }});

      const pills = document.getElementById('quick-add-pills');
      pills.innerHTML = '<span style="font-size: 0.7rem; color: #71717a; text-transform: uppercase; font-weight: 600; width: 100%;">Popular Quick Add:</span>';
      products.slice(0, 5).forEach(p => {{
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.style = 'font-size: 0.75rem; padding: 0.25rem 0.5rem; border-radius: 0.5rem; background: #18181b; border: 1px solid #27272a; color: #d4d4d8; cursor: pointer; display: flex; align-items: center; gap: 0.3rem;';
        btn.innerHTML = `<span>${{p.image || '✨'}}</span> <span>${{p.product_name.split('|')[0].trim()}}</span> <strong style="color: #d4af37;">${{formatCurrency(p.price)}}</strong>`;
        btn.onclick = () => addProductToBuilder(p, 1);
        pills.appendChild(btn);
      }});
    }}

    function addProductFromDropdown() {{
      const sel = document.getElementById('sel-add-product');
      const qtyInp = document.getElementById('inp-add-qty');
      const pid = parseInt(sel.value, 10);
      const qty = Math.max(1, parseInt(qtyInp.value, 10) || 1);
      if (!pid) return;

      const prod = products.find(p => p.id === pid);
      if (prod) {{
        addProductToBuilder(prod, qty);
        sel.value = "";
        qtyInp.value = "1";
      }}
    }}

    function addProductToBuilder(prod, qty) {{
      const existing = builderItems.find(i => i.product_id === prod.id);
      if (existing) {{
        existing.quantity += qty;
        existing.subtotal = existing.quantity * existing.unit_price_snapshot;
      }} else {{
        builderItems.push({{
          product_id: prod.id,
          product_name_snapshot: prod.product_name,
          unit_price_snapshot: Number(prod.price),
          quantity: qty,
          subtotal: qty * Number(prod.price)
        }});
      }}
      renderBuilderItems();
      showToast(`Added ${{prod.product_name.split('|')[0].trim()}} to order`);
    }}

    function updateBuilderItemQty(idx, delta) {{
      const item = builderItems[idx];
      if (!item) return;
      item.quantity += delta;
      if (item.quantity <= 0) {{
        builderItems.splice(idx, 1);
      }} else {{
        item.subtotal = item.quantity * item.unit_price_snapshot;
      }}
      renderBuilderItems();
    }}

    function removeBuilderItem(idx) {{
      builderItems.splice(idx, 1);
      renderBuilderItems();
    }}

    function renderBuilderItems() {{
      const tbody = document.getElementById('builder-items-tbody');
      tbody.innerHTML = '';
      if (builderItems.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: #71717a; padding: 2rem;">No perfumes added yet. Select a product above.</td></tr>';
      }} else {{
        builderItems.forEach((item, idx) => {{
          const tr = document.createElement('tr');
          tr.innerHTML = `
            <td style="font-weight: 600; color: #fff;">${{item.product_name_snapshot}}</td>
            <td style="text-align: right; color: #a1a1aa; font-family: monospace;">${{formatCurrency(item.unit_price_snapshot)}}</td>
            <td style="text-align: center;">
              <div style="display: inline-flex; align-items: center; background: #18181b; border: 1px solid #3f3f46; border-radius: 0.5rem;">
                <button type="button" style="padding: 0.2rem 0.5rem; background: none; border: none; color: #a1a1aa; cursor: pointer;" onclick="updateBuilderItemQty(${{idx}}, -1)">−</button>
                <span style="width: 2rem; text-align: center; font-weight: 700; font-size: 0.8rem;">${{item.quantity}}</span>
                <button type="button" style="padding: 0.2rem 0.5rem; background: none; border: none; color: #a1a1aa; cursor: pointer;" onclick="updateBuilderItemQty(${{idx}}, 1)">+</button>
              </div>
            </td>
            <td style="text-align: right; font-weight: 700; color: #d4af37; font-family: monospace;">${{formatCurrency(item.subtotal)}}</td>
            <td style="text-align: center;">
              <button type="button" style="background: none; border: none; color: #f87171; cursor: pointer;" onclick="removeBuilderItem(${{idx}})">🗑️</button>
            </td>
          `;
          tbody.appendChild(tr);
        }});
      }}
      recalcFinancials();
    }}

    function recalcFinancials() {{
      const total = builderItems.reduce((sum, i) => sum + (Number(i.subtotal) || 0), 0);
      const depInp = document.getElementById('inp-deposit');
      let deposit = Number(depInp.value) || 0;
      if (deposit < 0) {{ deposit = 0; depInp.value = 0; }}
      if (deposit > total) {{ deposit = total; depInp.value = total; }}

      const remaining = Math.max(0, total - deposit);
      document.getElementById('calc-total').innerText = formatCurrency(total);
      document.getElementById('calc-remaining').innerText = formatCurrency(remaining);
    }}

    function setQuickDeposit(fraction) {{
      const total = builderItems.reduce((sum, i) => sum + (Number(i.subtotal) || 0), 0);
      const val = Math.round(total * fraction);
      document.getElementById('inp-deposit').value = val;
      recalcFinancials();
    }}

    function resetNewOrderForm() {{
      document.getElementById('inp-customer-name').value = '';
      document.getElementById('inp-customer-phone').value = '';
      document.getElementById('inp-delivery-address').value = '';
      document.getElementById('inp-notes').value = '';
      document.getElementById('inp-deposit').value = '0';
      document.getElementById('inp-payment-method').value = 'Cash on Delivery';
      document.getElementById('inp-status').value = 'Pending';
      setQuickDate(1);
      builderItems = [];
      renderBuilderItems();
      document.getElementById('order-builder-preview-id').innerText = '#' + getNextOrderId();
    }}

    function submitNewOrder() {{
      const customerName = document.getElementById('inp-customer-name').value.trim();
      if (!customerName) {{
        alert('Please enter Customer Name.');
        return;
      }}
      const deliveryDate = document.getElementById('inp-delivery-date').value;
      if (!deliveryDate) {{
        alert('Please select Delivery Date.');
        return;
      }}
      if (builderItems.length === 0) {{
        alert('Please add at least one perfume to the order.');
        return;
      }}

      const total = builderItems.reduce((sum, i) => sum + (Number(i.subtotal) || 0), 0);
      const deposit = Math.min(total, Math.max(0, Number(document.getElementById('inp-deposit').value) || 0));
      const remaining = total - deposit;
      const orderId = getNextOrderId();

      const newOrder = {{
        id: Date.now(),
        order_id: orderId,
        customer_name: customerName,
        customer_phone: document.getElementById('inp-customer-phone').value.trim(),
        delivery_address: document.getElementById('inp-delivery-address').value.trim(),
        delivery_date: deliveryDate,
        deposit: deposit,
        total: total,
        remaining: remaining,
        payment_method: document.getElementById('inp-payment-method').value,
        status: document.getElementById('inp-status').value,
        notes: document.getElementById('inp-notes').value.trim(),
        items: JSON.parse(JSON.stringify(builderItems)),
        created_at: new Date().toISOString()
      }};

      orders.push(newOrder);
      saveState();
      showToast(`Order #${{orderId}} created successfully!`);
      resetNewOrderForm();
      openReceiptModal(orderId);
      updateDashboard();
    }}

    // ==========================================
    // ORDERS VIEW & ACTIONS
    // ==========================================
    function renderOrdersTable() {{
      const search = (document.getElementById('filter-search').value || '').toLowerCase();
      const statusFilter = document.getElementById('filter-status').value;
      const payFilter = document.getElementById('filter-payment').value;

      const tbody = document.getElementById('all-orders-tbody');
      tbody.innerHTML = '';

      const filtered = orders.filter(o => {{
        const matchSearch = !search || 
          o.order_id.toLowerCase().includes(search) || 
          o.customer_name.toLowerCase().includes(search) || 
          (o.customer_phone && o.customer_phone.toLowerCase().includes(search));
        const matchStatus = statusFilter === 'All' || o.status === statusFilter;
        const matchPay = payFilter === 'All' || o.payment_method === payFilter;
        return matchSearch && matchStatus && matchPay;
      }}).reverse();

      if (filtered.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="10" style="text-align: center; color: #71717a; padding: 3rem;">No orders found matching filters.</td></tr>';
      }} else {{
        filtered.forEach(o => {{
          const tr = document.createElement('tr');
          const itemsSummary = (o.items || []).map(i => i.product_name_snapshot + ' (' + i.quantity + ')').join(', ');
          tr.innerHTML = `
            <td style="font-family: monospace; font-weight: 700; color: #d4af37;">#${{o.order_id}}</td>
            <td>
              <div style="font-weight: 600; color: #fff;">${{o.customer_name}}</div>
              <div style="font-size: 0.7rem; color: #71717a;">${{o.customer_phone || ''}}</div>
            </td>
            <td style="font-size: 0.75rem; color: #a1a1aa; max-width: 14rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${{itemsSummary}}</td>
            <td style="text-align: right; font-weight: 700; color: #fff; font-family: monospace;">${{formatCurrency(o.total)}}</td>
            <td style="text-align: right; color: #4ade80; font-family: monospace;">${{formatCurrency(o.deposit)}}</td>
            <td style="text-align: right; color: #fbbf24; font-weight: 700; font-family: monospace;">${{formatCurrency(o.remaining)}}</td>
            <td style="font-size: 0.75rem; color: #d4d4d8;">${{formatDate(o.delivery_date)}}</td>
            <td><span style="font-size: 0.75rem; background: #18181b; padding: 0.2rem 0.4rem; border-radius: 0.25rem; border: 1px solid #3f3f46;">${{o.payment_method}}</span></td>
            <td>
              <select onchange="updateOrderStatus('${{o.order_id}}', this.value)" class="badge badge-${{o.status.replace(/\\s+/g, '-')}}" style="background: transparent; border: none; cursor: pointer; font-family: inherit;">
                <option value="Pending" ${{o.status==='Pending'?'selected':''}}>Pending</option>
                <option value="Confirmed" ${{o.status==='Confirmed'?'selected':''}}>Confirmed</option>
                <option value="Out for Delivery" ${{o.status==='Out for Delivery'?'selected':''}}>Out for Delivery</option>
                <option value="Delivered" ${{o.status==='Delivered'?'selected':''}}>Delivered</option>
                <option value="Cancelled" ${{o.status==='Cancelled'?'selected':''}}>Cancelled</option>
              </select>
            </td>
            <td style="text-align: center;">
              <div style="display: flex; gap: 0.25rem; justify-content: center;">
                <button style="padding: 0.3rem 0.5rem; border-radius: 0.4rem; background: #27272a; border: none; color: #d4af37; cursor: pointer;" title="Receipt" onclick="openReceiptModal('${{o.order_id}}')">🧾</button>
                <button style="padding: 0.3rem 0.5rem; border-radius: 0.4rem; background: #27272a; border: none; color: #818cf8; cursor: pointer;" title="Duplicate" onclick="duplicateOrder('${{o.order_id}}')">📋</button>
                <button style="padding: 0.3rem 0.5rem; border-radius: 0.4rem; background: #27272a; border: none; color: #f87171; cursor: pointer;" title="Delete" onclick="deleteOrder('${{o.order_id}}')">🗑️</button>
              </div>
            </td>
          `;
          tbody.appendChild(tr);
        }});
      }}
    }}

    function updateOrderStatus(orderId, newStatus) {{
      const ord = orders.find(o => o.order_id === orderId);
      if (ord) {{
        ord.status = newStatus;
        saveState();
        showToast(`Order #${{orderId}} status: ${{newStatus}}`);
        renderOrdersTable();
        updateDashboard();
      }}
    }}

    function duplicateOrder(orderId) {{
      const ord = orders.find(o => o.order_id === orderId);
      if (!ord) return;

      const newId = getNextOrderId();
      const dup = JSON.parse(JSON.stringify(ord));
      dup.id = Date.now();
      dup.order_id = newId;
      dup.deposit = 0;
      dup.remaining = dup.total;
      dup.status = "Pending";
      dup.created_at = new Date().toISOString();

      orders.push(dup);
      saveState();
      showToast(`Duplicated as new Order #${{newId}}`);
      renderOrdersTable();
      updateDashboard();
      openReceiptModal(newId);
    }}

    function deleteOrder(orderId) {{
      if (confirm(`Are you sure you want to delete Order #${{orderId}}?`)) {{
        orders = orders.filter(o => o.order_id !== orderId);
        saveState();
        showToast(`Order #${{orderId}} deleted.`);
        renderOrdersTable();
        updateDashboard();
      }}
    }}

    // ==========================================
    // RECEIPT & SECTION 10 FORMAT
    // ==========================================
    function openReceiptModal(orderId) {{
      const ord = orders.find(o => o.order_id === orderId);
      if (!ord) return;

      const itemsListText = (ord.items || []).map(i => `- ${{i.product_name_snapshot}} × ${{i.quantity}} — ${{formatCurrency(i.subtotal)}}`).join('\\n');
      const formattedDate = formatDate(ord.delivery_date);

      // Section 10 Raw Text Format
      currentReceiptText = `YAQOUT PERFUMES\\n\\nOrder ID: ${{ord.order_id}}\\n\\nName:\\n${{ord.customer_name}}\\n\\nItems:\\n${{itemsListText}}\\n\\nTotal:\\n${{formatCurrency(ord.total)}}\\n\\nDeposit:\\n${{formatCurrency(ord.deposit)}}\\n\\nRemaining:\\n${{formatCurrency(ord.remaining)}}\\n\\nDelivered:\\n${{formattedDate}}\\n\\nPayment Method:\\n${{ord.payment_method}}`;

      document.getElementById('receipt-raw-text-box').innerText = currentReceiptText;

      // Render Printable HTML
      const content = document.getElementById('receipt-dynamic-content');
      content.innerHTML = `
        <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #e5e5e5; padding-bottom: 0.5rem;">
          <div><span style="font-size: 0.7rem; color: #71717a; text-transform: uppercase;">Order ID</span><div style="font-family: monospace; font-size: 1.1rem; font-weight: 700;">#${{ord.order_id}}</div></div>
          <div style="text-align: right;"><span style="font-size: 0.7rem; color: #71717a; text-transform: uppercase;">Status</span><div><strong style="text-transform: uppercase; font-size: 0.8rem;">${{ord.status}}</strong></div></div>
        </div>

        <div style="border-bottom: 1px solid #e5e5e5; padding-bottom: 0.5rem;">
          <span style="font-size: 0.7rem; color: #71717a; text-transform: uppercase;">Customer Name</span>
          <div style="font-size: 1rem; font-weight: 700;">${{ord.customer_name}}</div>
          ${{ord.customer_phone ? `<div style="font-size: 0.75rem; color: #52525b;">${{ord.customer_phone}}</div>` : ''}}
          ${{ord.delivery_address ? `<div style="font-size: 0.75rem; color: #52525b;">${{ord.delivery_address}}</div>` : ''}}
        </div>

        <div>
          <span style="font-size: 0.7rem; color: #71717a; text-transform: uppercase; font-weight: 600; display: block; margin-bottom: 0.25rem;">Order Items</span>
          <table style="width: 100%; border: 1px solid #e5e5e5; font-size: 0.8rem;">
            <thead style="background: #f4f4f5;">
              <tr>
                <th style="padding: 0.4rem; color: #000;">Item</th>
                <th style="text-align: right; padding: 0.4rem; color: #000;">Price</th>
                <th style="text-align: center; padding: 0.4rem; color: #000;">Qty</th>
                <th style="text-align: right; padding: 0.4rem; color: #000;">Subtotal</th>
              </tr>
            </thead>
            <tbody>
              ${{(ord.items || []).map(i => `
                <tr>
                  <td style="padding: 0.4rem; font-weight: 600;">${{i.product_name_snapshot}}</td>
                  <td style="text-align: right; padding: 0.4rem; font-family: monospace;">${{formatCurrency(i.unit_price_snapshot)}}</td>
                  <td style="text-align: center; padding: 0.4rem; font-weight: 700;">${{i.quantity}}</td>
                  <td style="text-align: right; padding: 0.4rem; font-weight: 700; font-family: monospace;">${{formatCurrency(i.subtotal)}}</td>
                </tr>
              `).join('')}}
            </tbody>
          </table>
        </div>

        <div style="background: #f9f9f9; padding: 0.75rem; border-radius: 0.5rem; border: 1px solid #e5e5e5; display: flex; flex-direction: column; gap: 0.25rem; font-family: monospace;">
          <div style="display: flex; justify-content: space-between;"><span>Total:</span><strong>${{formatCurrency(ord.total)}}</strong></div>
          <div style="display: flex; justify-content: space-between; color: #15803d;"><span>Deposit:</span><strong>${{formatCurrency(ord.deposit)}}</strong></div>
          <div style="display: flex; justify-content: space-between; font-size: 1rem; font-weight: 700; border-top: 1px solid #e5e5e5; padding-top: 0.25rem;"><span>Remaining:</span><span style="color: #b45309;">${{formatCurrency(ord.remaining)}}</span></div>
        </div>

        <div style="display: flex; justify-content: space-between; font-size: 0.75rem;">
          <div><span style="color: #71717a;">Delivered:</span> <strong>${{formattedDate}}</strong></div>
          <div><span style="color: #71717a;">Payment:</span> <strong>${{ord.payment_method}}</strong></div>
        </div>
      `;

      document.getElementById('modal-receipt').style.display = 'flex';
    }}

    function copyReceiptFormattedText() {{
      if (!currentReceiptText) return;
      navigator.clipboard.writeText(currentReceiptText).then(() => {{
        showToast('Receipt text copied to clipboard (WhatsApp ready)!');
      }}).catch(() => {{
        showToast('Copied to clipboard!');
      }});
    }}

    // ==========================================
    // PRODUCTS GRID
    // ==========================================
    function renderProductsGrid() {{
      const grid = document.getElementById('products-grid');
      grid.innerHTML = '';
      products.forEach(p => {{
        const card = document.createElement('div');
        card.className = 'card';
        card.style = 'display: flex; flex-direction: column; justify-content: space-between; gap: 1rem;';
        card.innerHTML = `
          <div>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
              <span style="font-size: 1.5rem;">${{p.image || '✨'}}</span>
              <span class="badge badge-Confirmed">${{p.category || 'Perfumes'}}</span>
            </div>
            <h4 style="font-weight: 700; color: #fff; font-size: 1rem;">${{p.product_name}}</h4>
          </div>
          <div style="border-top: 1px solid #27272a; padding-top: 0.75rem; display: flex; justify-content: space-between; align-items: center;">
            <div>
              <div style="font-size: 0.7rem; color: #a1a1aa;">Price</div>
              <div style="font-size: 1.1rem; font-weight: 700; color: #d4af37; font-family: monospace;">${{formatCurrency(p.price)}}</div>
            </div>
            <button style="padding: 0.4rem 0.6rem; border-radius: 0.4rem; background: #27272a; border: none; color: #d4d4d8; cursor: pointer;" onclick="editProductPrice(${{p.id}})">✏️ Edit Price</button>
          </div>
        `;
        grid.appendChild(card);
      }});
    }}

    function editProductPrice(id) {{
      const p = products.find(prod => prod.id === id);
      if (!p) return;
      const newPrice = prompt(`Enter new price for ${{p.product_name}}:`, p.price);
      if (newPrice !== null && !isNaN(Number(newPrice))) {{
        p.price = Number(newPrice);
        saveState();
        populateProductDropdown();
        renderProductsGrid();
        showToast(`Updated price for ${{p.product_name.split('|')[0]}} to ${{formatCurrency(p.price)}}`);
      }}
    }}

    function openAddProductModal() {{
      const name = prompt('Enter Perfume Name (English / Arabic):');
      if (!name) return;
      const price = Number(prompt('Enter Price (EGP):', '500'));
      if (isNaN(price) || price < 0) return;

      const newProd = {{
        id: Date.now(),
        product_name: name.trim(),
        price: price,
        category: "Perfumes",
        stock: 50,
        image: "✨"
      }};
      products.push(newProd);
      saveState();
      populateProductDropdown();
      renderProductsGrid();
      showToast(`Added ${{name}} to catalog!`);
    }}

    // ==========================================
    // MULTI-DEVICE SYNC & BACKUP
    // ==========================================
    function openSyncModal() {{
      document.getElementById('modal-sync').style.display = 'flex';
    }}

    function exportSyncData() {{
      const exportData = {{
        version: "1.0",
        export_date: new Date().toISOString(),
        products: products,
        orders: orders
      }};
      const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(exportData, null, 2));
      const a = document.createElement('a');
      a.setAttribute("href", dataStr);
      a.setAttribute("download", `yaqout_perfumes_backup_${{new Date().toISOString().split('T')[0]}}.json`);
      document.body.appendChild(a);
      a.click();
      a.remove();
      showToast('Backup downloaded! You can import this on any device.');
    }}

    function importSyncData(e) {{
      const file = e.target.files[0];
      if (!file) return;

      const reader = new FileReader();
      reader.onload = (evt) => {{
        try {{
          const imported = JSON.parse(evt.target.result);
          if (imported.products) products = imported.products;
          if (imported.orders) orders = imported.orders;
          saveState();
          populateProductDropdown();
          updateDashboard();
          renderOrdersTable();
          renderProductsGrid();
          closeModal('modal-sync');
          showToast(`Successfully synced ${{orders.length}} orders and ${{products.length}} perfumes!`);
        }} catch(err) {{
          alert('Invalid backup JSON file.');
        }}
      }};
      reader.readAsText(file);
      e.target.value = '';
    }}

    // ==========================================
    // INITIALIZATION
    // ==========================================
    document.addEventListener('DOMContentLoaded', () => {{
      setQuickDate(1);
      populateProductDropdown();
      updateDashboard();
    }});
  </script>
</body>
</html>
'''

# Write to both project directory and root scratch
out_path_1 = "yaqout_perfumes_oms.html"
out_path_2 = "../yaqout_perfumes_oms.html"

with open(out_path_1, "w", encoding="utf-8") as f:
    f.write(html_content)

try:
    with open(out_path_2, "w", encoding="utf-8") as f:
        f.write(html_content)
except Exception:
    pass

print(f"Generated standalone HTML file: {out_path_1} (Size: {len(html_content)} bytes)")
