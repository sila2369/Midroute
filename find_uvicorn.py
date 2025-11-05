import requests
import psutil
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

print("=" * 60)
print("Uvicorn Process Checker")
print("=" * 60)

# 1. Check if server is responding
print("\n1. Checking if server responds...")
try:
    r = requests.get('http://127.0.0.1:8002/health', timeout=2)
    if r.status_code == 200:
        print("   [OK] Server is running and responding!")
        print(f"   Response: {r.json()}")
    else:
        print(f"   [WARN] Server responded with status {r.status_code}")
except requests.exceptions.ConnectionError:
    print("   [ERROR] Server is NOT running!")
    print("   Start it with:")
    print("   .venv/Scripts/python.exe -m uvicorn app.main:app --reload --port 8002")
    sys.exit(1)
except Exception as e:
    print(f"   [ERROR] {e}")
    sys.exit(1)

# 2. Find Python processes
print("\n2. Finding Python processes...")
python_processes = []
for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'create_time']):
    try:
        if 'python' in proc.info['name'].lower():
            cmdline = ' '.join(proc.info['cmdline']) if proc.info['cmdline'] else ''
            if 'uvicorn' in cmdline or 'app.main' in cmdline:
                python_processes.append({
                    'pid': proc.info['pid'],
                    'cmdline': cmdline,
                    'create_time': proc.info['create_time']
                })
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

if python_processes:
    print(f"   Found {len(python_processes)} Uvicorn process(es):")
    for i, proc in enumerate(python_processes, 1):
        print(f"\n   Process #{i}:")
        print(f"   - PID: {proc['pid']}")
        print(f"   - Command: {proc['cmdline'][:100]}...")
else:
    print("   [INFO] No Uvicorn process found (might be running in another way)")

print("\n" + "=" * 60)
print("TIP: Uvicorn terminal'i logları gösterir:")
print("   - INFO: Started server process...")
print("   - INFO: 127.0.0.1:... - GET /health...")
print("   - Tile ...: +X eklendi... (background tasks)")
print("=" * 60)
