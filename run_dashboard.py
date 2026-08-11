import os
import sys
import subprocess
import time
import webbrowser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

def main():
    print("=" * 75)
    print("STARTING FLIPKART TRANSACTIONS ANALYTICS DASHBOARD & API BACKEND")
    print("=" * 75)

    # 1. Initialize SQLite Database
    db_script = os.path.join(BACKEND_DIR, "db_manager.py")
    print("[1/4] Ensuring SQLite database is built...")
    subprocess.run([sys.executable, db_script], check=True)

    # 2. Launch Flask Backend Server
    server_script = os.path.join(BACKEND_DIR, "server.py")
    print("[2/4] Starting Flask REST API server on http://127.0.0.1:5000...")
    backend_proc = subprocess.Popen([sys.executable, server_script], cwd=BACKEND_DIR)

    # 3. Launch Vite React Frontend
    print("[3/4] Starting Vite React Frontend server on http://localhost:5173...")
    frontend_cmd = "npm run dev -- --host 127.0.0.1 --port 5173"
    frontend_proc = subprocess.Popen(frontend_cmd, shell=True, cwd=FRONTEND_DIR)

    time.sleep(3)

    # 4. Open Browser
    dashboard_url = "http://127.0.0.1:5173"
    print(f"[4/4] Opening dashboard in browser: {dashboard_url}")
    webbrowser.open(dashboard_url)

    print("\n[SUCCESS] Dashboard is live! Press Ctrl+C to terminate servers.")

    try:
        backend_proc.wait()
        frontend_proc.wait()
    except KeyboardInterrupt:
        print("\n[STOPPING] Shutting down backend and frontend servers...")
        backend_proc.terminate()
        frontend_proc.terminate()
        sys.exit(0)

if __name__ == "__main__":
    main()
