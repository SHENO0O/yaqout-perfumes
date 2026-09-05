/**
 * YAQOUT PERFUMES - Order Management System
 * Core Frontend Application Controller (Alpine.js / Reactive)
 */

function initYaqoutApp() {
  if (!window.Alpine) return;
  
  window.Alpine.data('yaqoutApp', () => ({
    // Navigation
    currentTab: 'dashboard', // 'dashboard' | 'orders' | 'create_order' | 'products'
    
    // Data stores
    stats: {
      metrics: {
        total_orders: 0,
        today_orders: 0,
        pending_orders: 0,
        confirmed_orders: 0,
        out_for_delivery_orders: 0,
        delivered_orders: 0,
        cancelled_orders: 0,
        total_sales: 0,
        total_deposits: 0,
        total_remaining: 0
      },
      payment_breakdown: [],
      top_products: [],
      recent_orders: []
    },
    orders: [],
    products: [],
    loading: false,
    nextOrderIdPreview: '260004',

    // Filters for Orders View
    orderFilters: {
      search: '',
      status: 'All',
      payment_method: 'All',
      delivery_date: '',
      sort_by: 'newest'
    },

    // Filters for Products View
    productFilters: {
      search: '',
      category: 'All'
    },

    // Order Builder State (Create New Order)
    newOrder: {
      customer_name: '',
      customer_phone: '',
      delivery_address: '',
      delivery_date: '',
      deposit: 0,
      payment_method: 'Cash on Delivery',
      status: 'Pending',
      notes: '',
      items: []
    },

    // Selected product for dropdown adder
    selectedProductId: '',
    selectedProductQty: 1,

    // Modals
    isReceiptModalOpen: false,
    receiptData: null,
    receiptRawText: '',

    isEditModalOpen: false,
    editOrder: {
      id: null,
      order_id: '',
      customer_name: '',
      customer_phone: '',
      delivery_address: '',
      delivery_date: '',
      deposit: 0,
      payment_method: 'Cash on Delivery',
      status: 'Pending',
      notes: '',
      items: []
    },

    isDeleteModalOpen: false,
    orderToDelete: null,

    isProductModalOpen: false,
    productForm: {
      id: null,
      product_name: '',
      price: 0,
      category: 'Floral',
      stock: 50,
      image: '✨'
    },

    // Toast Notifications
    toasts: [],

    // Init lifecycle
    init() {
      this.setDefaultDeliveryDate();
      this.loadStats();
      this.loadProducts();
      this.loadOrders();
      this.fetchNextOrderId();

      // Safe icon refresh on tab change
      this.$watch('currentTab', () => {
        setTimeout(() => { if (window.lucide) lucide.createIcons(); }, 50);
      });

      // Refresh stats periodically (every 45s)
      setInterval(() => {
        if (this.currentTab === 'dashboard') {
          this.loadStats();
        }
      }, 45000);
    },

    // Helper: format default delivery date (Tomorrow)
    setDefaultDeliveryDate() {
      const tomorrow = new Date();
      tomorrow.setDate(tomorrow.getDate() + 1);
      this.newOrder.delivery_date = tomorrow.toISOString().split('T')[0];
    },

    setQuickDeliveryDate(daysFromNow, targetForm = 'newOrder') {
      const d = new Date();
      d.setDate(d.getDate() + daysFromNow);
      const iso = d.toISOString().split('T')[0];
      if (targetForm === 'newOrder') {
        this.newOrder.delivery_date = iso;
      } else {
        this.editOrder.delivery_date = iso;
      }
    },

    // API: Load Next Order ID Preview
    async fetchNextOrderId() {
      try {
        const res = await fetch('/api/next-order-id');
        const data = await res.json();
        if (data.success) {
          this.nextOrderIdPreview = data.next_order_id;
        }
      } catch (e) {
        console.error('Failed to fetch next order ID:', e);
      }
    },

    // API: Load Dashboard Stats
    async loadStats() {
      try {
        const res = await fetch('/api/stats');
        const data = await res.json();
        if (data.success) {
          this.stats = data.data;
        }
      } catch (e) {
        console.error('Failed to load stats:', e);
      }
    },

    // API: Load Products Catalog
    async loadProducts() {
      try {
        const params = new URLSearchParams();
        if (this.productFilters.search) params.append('search', this.productFilters.search);
        if (this.productFilters.category && this.productFilters.category !== 'All') {
          params.append('category', this.productFilters.category);
        }

        const res = await fetch(`/api/products?${params.toString()}`);
        const data = await res.json();
        if (data.success) {
          this.products = data.data;
        }
      } catch (e) {
        console.error('Failed to load products:', e);
      }
    },

    // API: Load Orders
    async loadOrders() {
      this.loading = true;
      try {
        const params = new URLSearchParams();
        if (this.orderFilters.search) params.append('search', this.orderFilters.search);
        if (this.orderFilters.status && this.orderFilters.status !== 'All') params.append('status', this.orderFilters.status);
        if (this.orderFilters.payment_method && this.orderFilters.payment_method !== 'All') params.append('payment_method', this.orderFilters.payment_method);
        if (this.orderFilters.delivery_date) params.append('delivery_date', this.orderFilters.delivery_date);
        if (this.orderFilters.sort_by) params.append('sort_by', this.orderFilters.sort_by);

        const res = await fetch(`/api/orders?${params.toString()}`);
        const data = await res.json();
        if (data.success) {
          this.orders = data.data;
        }
      } catch (e) {
        this.showToast('Failed to load orders', 'error');
      } finally {
        this.loading = false;
      }
    },

    // ==========================================
    // ORDER ITEMS & FINANCIAL CALCULATIONS
    // ==========================================

    // Calculate Total for new order
    get newOrderTotal() {
      return this.newOrder.items.reduce((sum, item) => sum + (Number(item.subtotal) || 0), 0);
    },

    // Calculate Remaining for new order
    get newOrderRemaining() {
      const total = this.newOrderTotal;
      const deposit = Number(this.newOrder.deposit) || 0;
      return Math.max(0, total - deposit);
    },

    // Add selected product to new order
    addProductToNewOrder() {
      if (!this.selectedProductId) return;
      const prod = this.products.find(p => p.id === Number(this.selectedProductId));
      if (!prod) return;

      const qty = Math.max(1, Number(this.selectedProductQty) || 1);

      // Check if product already added
      const existing = this.newOrder.items.find(i => i.product_id === prod.id);
      if (existing) {
        existing.quantity += qty;
        existing.subtotal = existing.quantity * existing.unit_price_snapshot;
      } else {
        this.newOrder.items.push({
          product_id: prod.id,
          product_name_snapshot: prod.product_name,
          unit_price_snapshot: Number(prod.price),
          quantity: qty,
          subtotal: qty * Number(prod.price)
        });
      }

      // Reset selection
      this.selectedProductId = '';
      this.selectedProductQty = 1;

      // Auto-adjust deposit if it exceeded new total
      this.validateDeposit('newOrder');
    },

    // Quick add product by object directly
    quickAddProduct(prod) {
      const existing = this.newOrder.items.find(i => i.product_id === prod.id);
      if (existing) {
        existing.quantity += 1;
        existing.subtotal = existing.quantity * existing.unit_price_snapshot;
      } else {
        this.newOrder.items.push({
          product_id: prod.id,
          product_name_snapshot: prod.product_name,
          unit_price_snapshot: Number(prod.price),
          quantity: 1,
          subtotal: Number(prod.price)
        });
      }
      this.validateDeposit('newOrder');
      this.showToast(`Added ${prod.product_name.split('|')[0].trim()} to order`, 'success');
    },

    // Update quantity in new order item
    updateItemQty(index, delta) {
      const item = this.newOrder.items[index];
      if (!item) return;
      const newQty = item.quantity + delta;
      if (newQty <= 0) {
        this.removeItem(index);
      } else {
        item.quantity = newQty;
        item.subtotal = item.quantity * item.unit_price_snapshot;
        this.validateDeposit('newOrder');
      }
    },

    // Direct quantity input change
    onItemQtyInput(index) {
      const item = this.newOrder.items[index];
      if (!item) return;
      if (item.quantity < 1) item.quantity = 1;
      item.subtotal = item.quantity * item.unit_price_snapshot;
      this.validateDeposit('newOrder');
    },

    // Remove item from new order
    removeItem(index) {
      this.newOrder.items.splice(index, 1);
      this.validateDeposit('newOrder');
    },

    // Set deposit shortcuts (0%, 50%, 100%)
    setQuickDeposit(type, targetForm = 'newOrder') {
      const total = targetForm === 'newOrder' ? this.newOrderTotal : this.editOrderTotal;
      let depositVal = 0;
      if (type === '0%') depositVal = 0;
      if (type === '50%') depositVal = Math.round(total * 0.5);
      if (type === '100%') depositVal = total;

      if (targetForm === 'newOrder') {
        this.newOrder.deposit = depositVal;
      } else {
        this.editOrder.deposit = depositVal;
      }
    },

    validateDeposit(targetForm = 'newOrder') {
      const target = targetForm === 'newOrder' ? this.newOrder : this.editOrder;
      const total = targetForm === 'newOrder' ? this.newOrderTotal : this.editOrderTotal;
      if (target.deposit < 0) target.deposit = 0;
      if (target.deposit > total) target.deposit = total;
    },

    // ==========================================
    // CREATE ORDER SUBMISSION
    // ==========================================

    async submitOrder() {
      // Validate customer name
      if (!this.newOrder.customer_name.trim()) {
        this.showToast('Please enter customer name.', 'error');
        return;
      }

      // Validate delivery date
      if (!this.newOrder.delivery_date) {
        this.showToast('Please select delivery date.', 'error');
        return;
      }

      // Validate items
      if (this.newOrder.items.length === 0) {
        this.showToast('Please add at least one perfume to the order.', 'error');
        return;
      }

      this.loading = true;
      try {
        const payload = {
          customer_name: this.newOrder.customer_name.trim(),
          customer_phone: this.newOrder.customer_phone.trim(),
          delivery_address: this.newOrder.delivery_address.trim(),
          delivery_date: this.newOrder.delivery_date,
          deposit: Number(this.newOrder.deposit) || 0,
          payment_method: this.newOrder.payment_method,
          status: this.newOrder.status || 'Pending',
          notes: this.newOrder.notes.trim(),
          items: this.newOrder.items
        };

        const res = await fetch('/api/orders', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });

        const data = await res.json();
        if (data.success) {
          this.showToast(`Order #${data.data.order_id} created successfully!`, 'success');
          
          // Reset form
          this.resetNewOrderForm();
          this.fetchNextOrderId();
          this.loadStats();
          this.loadOrders();

          // Open receipt for the newly created order
          this.viewReceipt(data.data.order_id);
        } else {
          this.showToast(data.error || 'Failed to create order', 'error');
        }
      } catch (e) {
        this.showToast('Network error while creating order', 'error');
      } finally {
        this.loading = false;
      }
    },

    resetNewOrderForm() {
      this.newOrder = {
        customer_name: '',
        customer_phone: '',
        delivery_address: '',
        delivery_date: '',
        deposit: 0,
        payment_method: 'Cash on Delivery',
        status: 'Pending',
        notes: '',
        items: []
      };
      this.setDefaultDeliveryDate();
    },

    // ==========================================
    // EDIT ORDER
    // ==========================================

    get editOrderTotal() {
      return (this.editOrder.items || []).reduce((sum, item) => sum + (Number(item.subtotal) || 0), 0);
    },

    get editOrderRemaining() {
      const total = this.editOrderTotal;
      const deposit = Number(this.editOrder.deposit) || 0;
      return Math.max(0, total - deposit);
    },

    async openEditOrderModal(orderId) {
      try {
        const res = await fetch(`/api/orders/${orderId}`);
        const data = await res.json();
        if (data.success) {
          const ord = data.data;
          this.editOrder = {
            id: ord.id,
            order_id: ord.order_id,
            customer_name: ord.customer_name,
            customer_phone: ord.customer_phone || '',
            delivery_address: ord.delivery_address || '',
            delivery_date: ord.delivery_date,
            deposit: Number(ord.deposit),
            payment_method: ord.payment_method,
            status: ord.status,
            notes: ord.notes || '',
            items: ord.items.map(i => ({
              product_id: i.product_id,
              product_name_snapshot: i.product_name_snapshot,
              unit_price_snapshot: Number(i.unit_price_snapshot),
              quantity: Number(i.quantity),
              subtotal: Number(i.subtotal)
            }))
          };
          this.isEditModalOpen = true;
        } else {
          this.showToast(data.error || 'Failed to load order', 'error');
        }
      } catch (e) {
        this.showToast('Failed to fetch order details', 'error');
      }
    },

    updateEditItemQty(index, delta) {
      const item = this.editOrder.items[index];
      if (!item) return;
      const newQty = item.quantity + delta;
      if (newQty <= 0) {
        this.editOrder.items.splice(index, 1);
      } else {
        item.quantity = newQty;
        item.subtotal = item.quantity * item.unit_price_snapshot;
      }
      this.validateDeposit('editOrder');
    },

    removeEditItem(index) {
      this.editOrder.items.splice(index, 1);
      this.validateDeposit('editOrder');
    },

    addEditProduct(prod) {
      const existing = this.editOrder.items.find(i => i.product_id === prod.id);
      if (existing) {
        existing.quantity += 1;
        existing.subtotal = existing.quantity * existing.unit_price_snapshot;
      } else {
        this.editOrder.items.push({
          product_id: prod.id,
          product_name_snapshot: prod.product_name,
          unit_price_snapshot: Number(prod.price),
          quantity: 1,
          subtotal: Number(prod.price)
        });
      }
      this.validateDeposit('editOrder');
    },

    async submitEditOrder() {
      if (!this.editOrder.customer_name.trim()) {
        this.showToast('Customer name cannot be empty', 'error');
        return;
      }
      if (this.editOrder.items.length === 0) {
        this.showToast('Order must have at least 1 item', 'error');
        return;
      }

      this.loading = true;
      try {
        const payload = {
          customer_name: this.editOrder.customer_name.trim(),
          customer_phone: this.editOrder.customer_phone.trim(),
          delivery_address: this.editOrder.delivery_address.trim(),
          delivery_date: this.editOrder.delivery_date,
          deposit: Number(this.editOrder.deposit) || 0,
          payment_method: this.editOrder.payment_method,
          status: this.editOrder.status,
          notes: this.editOrder.notes.trim(),
          items: this.editOrder.items
        };

        const res = await fetch(`/api/orders/${this.editOrder.order_id}`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });

        const data = await res.json();
        if (data.success) {
          this.showToast(`Order #${this.editOrder.order_id} updated successfully!`, 'success');
          this.isEditModalOpen = false;
          this.loadOrders();
          this.loadStats();
        } else {
          this.showToast(data.error || 'Failed to update order', 'error');
        }
      } catch (e) {
        this.showToast('Error updating order', 'error');
      } finally {
        this.loading = false;
      }
    },

    // ==========================================
    // STATUS QUICK UPDATE & DUPLICATION
    // ==========================================

    async quickUpdateStatus(orderId, newStatus) {
      try {
        const res = await fetch(`/api/orders/${orderId}/status`, {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ status: newStatus })
        });
        const data = await res.json();
        if (data.success) {
          this.showToast(`Order #${orderId} status set to ${newStatus}`, 'success');
          this.loadOrders();
          this.loadStats();
        } else {
          this.showToast(data.error || 'Failed to update status', 'error');
        }
      } catch (e) {
        this.showToast('Error updating status', 'error');
      }
    },

    async duplicateOrder(orderId) {
      if (!confirm(`Duplicate Order #${orderId}? A new unique order will be created.`)) return;

      try {
        const res = await fetch(`/api/orders/${orderId}/duplicate`, { method: 'POST' });
        const data = await res.json();
        if (data.success) {
          this.showToast(`Order duplicated as #${data.data.order_id}`, 'success');
          this.loadOrders();
          this.loadStats();
          this.fetchNextOrderId();
          this.viewReceipt(data.data.order_id);
        } else {
          this.showToast(data.error || 'Failed to duplicate order', 'error');
        }
      } catch (e) {
        this.showToast('Error duplicating order', 'error');
      }
    },

    // ==========================================
    // DELETE ORDER MODAL
    // ==========================================

    promptDeleteOrder(order) {
      this.orderToDelete = order;
      this.isDeleteModalOpen = true;
    },

    async executeDeleteOrder() {
      if (!this.orderToDelete) return;

      try {
        const res = await fetch(`/api/orders/${this.orderToDelete.order_id}`, { method: 'DELETE' });
        const data = await res.json();
        if (data.success) {
          this.showToast(`Order #${this.orderToDelete.order_id} deleted`, 'success');
          this.isDeleteModalOpen = false;
          this.orderToDelete = null;
          this.loadOrders();
          this.loadStats();
          this.fetchNextOrderId();
        } else {
          this.showToast(data.error || 'Failed to delete order', 'error');
        }
      } catch (e) {
        this.showToast('Error deleting order', 'error');
      }
    },

    // ==========================================
    // RECEIPT & PRINTING (SECTION 10 & 18)
    // ==========================================

    async viewReceipt(orderId) {
      try {
        const res = await fetch(`/api/orders/${orderId}/receipt`);
        const data = await res.json();
        if (data.success) {
          this.receiptData = data;
          this.receiptRawText = data.formatted_text;
          this.isReceiptModalOpen = true;
        } else {
          this.showToast(data.error || 'Failed to load receipt', 'error');
        }
      } catch (e) {
        this.showToast('Error loading receipt', 'error');
      }
    },

    printReceipt() {
      window.print();
    },

    async copyReceiptText() {
      if (!this.receiptRawText) return;
      try {
        await navigator.clipboard.writeText(this.receiptRawText);
        this.showToast('Order details copied to clipboard (WhatsApp/SMS ready)!', 'success');
      } catch (e) {
        // Fallback for older clipboard API
        const textarea = document.createElement('textarea');
        textarea.value = this.receiptRawText;
        document.body.appendChild(textarea);
        textarea.select();
        document.execCommand('copy');
        document.body.removeChild(textarea);
        this.showToast('Order details copied to clipboard!', 'success');
      }
    },

    // ==========================================
    // PRODUCTS MANAGEMENT
    // ==========================================

    openAddProductModal() {
      this.productForm = {
        id: null,
        product_name: '',
        price: 500,
        category: 'Floral',
        stock: 50,
        image: '✨'
      };
      this.isProductModalOpen = true;
    },

    openEditProductModal(prod) {
      this.productForm = {
        id: prod.id,
        product_name: prod.product_name,
        price: prod.price,
        category: prod.category || 'Perfumes',
        stock: prod.stock || 0,
        image: prod.image || '✨'
      };
      this.isProductModalOpen = true;
    },

    async saveProduct() {
      if (!this.productForm.product_name.trim()) {
        this.showToast('Product name is required', 'error');
        return;
      }
      if (this.productForm.price < 0) {
        this.showToast('Price cannot be negative', 'error');
        return;
      }

      try {
        let res;
        if (this.productForm.id) {
          res = await fetch(`/api/products/${this.productForm.id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(this.productForm)
          });
        } else {
          res = await fetch('/api/products', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(this.productForm)
          });
        }

        const data = await res.json();
        if (data.success) {
          this.showToast(data.message, 'success');
          this.isProductModalOpen = false;
          this.loadProducts();
        } else {
          this.showToast(data.error || 'Failed to save product', 'error');
        }
      } catch (e) {
        this.showToast('Error saving product', 'error');
      }
    },

    async deleteProduct(prod) {
      if (!confirm(`Are you sure you want to delete "${prod.product_name}" from the product database?`)) return;

      try {
        const res = await fetch(`/api/products/${prod.id}`, { method: 'DELETE' });
        const data = await res.json();
        if (data.success) {
          this.showToast(data.message, 'success');
          this.loadProducts();
        } else {
          this.showToast(data.error || 'Failed to delete product', 'error');
        }
      } catch (e) {
        this.showToast('Error deleting product', 'error');
      }
    },

    exportProductCatalog() {
      window.open('/api/products/export', '_blank');
      this.showToast('Exporting product database...', 'success');
    },

    importProductCatalog(e) {
      const file = e.target.files[0];
      if (!file) return;

      const reader = new FileReader();
      reader.onload = async (evt) => {
        try {
          const json = JSON.parse(evt.target.result);
          const res = await fetch('/api/products/import', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(json)
          });
          const data = await res.json();
          if (data.success) {
            this.showToast(data.message, 'success');
            this.loadProducts();
          } else {
            this.showToast(data.error || 'Import failed', 'error');
          }
        } catch (err) {
          this.showToast('Invalid JSON catalog file', 'error');
        }
      };
      reader.readAsText(file);
      e.target.value = ''; // Reset input
    },

    // ==========================================
    // UTILITIES & FORMATTING
    // ==========================================

    formatCurrency(val) {
      return Number(val || 0).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 0 }) + ' EGP';
    },

    formatDisplayDate(dateStr) {
      if (!dateStr) return '';
      try {
        const d = new Date(dateStr + 'T00:00:00');
        return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      } catch (e) {
        return dateStr;
      }
    },

    getStatusBadgeClass(status) {
      switch (status) {
        case 'Pending': return 'badge-pending';
        case 'Confirmed': return 'badge-confirmed';
        case 'Out for Delivery': return 'badge-out-for-delivery';
        case 'Delivered': return 'badge-delivered';
        case 'Cancelled': return 'badge-cancelled';
        default: return 'bg-zinc-800 text-zinc-300';
      }
    },

    showToast(message, type = 'success') {
      const id = Date.now();
      this.toasts.push({ id, message, type });
      setTimeout(() => {
        this.toasts = this.toasts.filter(t => t.id !== id);
      }, 4000);
    },

    removeToast(id) {
      this.toasts = this.toasts.filter(t => t.id !== id);
    }
  }));
}

document.addEventListener('alpine:init', initYaqoutApp);
if (window.Alpine) {
  initYaqoutApp();
}

