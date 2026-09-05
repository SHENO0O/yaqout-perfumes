"""
YAQOUT PERFUMES - Order Management System
Server Launcher
"""
import sys
import os
import webbrowser

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from app import app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    print("=" * 60)
    print("✨ YAQOUT PERFUMES - ORDER MANAGEMENT SYSTEM ✨")
    print(f"Local Access:   http://localhost:{port}")
    print(f"IP Access:      http://127.0.0.1:{port}")
    print("Press CTRL+C to stop.")
    print("=" * 60)
    app.run(host="0.0.0.0", port=port, debug=False)
