import requests
import json
import sys

# Windows encoding fix
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

print("=" * 60)
print("MongoDB Fix Test - /places/search endpoint")
print("=" * 60)

url = "http://127.0.0.1:8002/places/search"
params = {
    "lat": 41.0369,
    "lon": 28.9850,
    "radius_km": 2.0,
    "limit": 5
}

print(f"\n1. Testing endpoint: {url}")
print(f"   Parameters: {params}")
print()

try:
    response = requests.get(url, params=params, timeout=10)
    
    if response.status_code == 200:
        result = response.json()
        print("[OK] SUCCESS! Endpoint responded correctly")
        print(f"\n   Results:")
        print(f"   - Count: {result.get('count', 0)}")
        print(f"   - Warming up: {result.get('warming_up', False)}")
        print(f"   - Tiles checked: {result.get('tiles_checked', 0)}")
        print(f"   - Tiles to fetch: {result.get('tiles_to_fetch', 0)}")
        
        items = result.get('items', [])
        if items:
            print(f"\n   First {min(3, len(items))} places found:")
            for i, item in enumerate(items[:3], 1):
                print(f"   {i}. {item.get('name', 'No name')} ({item.get('type', 'N/A')}) - {item.get('distance_m', 0):.0f}m")
        else:
            print("\n   [WARN] No places found yet (background tasks may still be running)")
            
        print("\n" + "=" * 60)
        print("[OK] MongoDB fix appears to be working!")
        print("   Check Uvicorn terminal for any 'created_at' conflict errors.")
        print("   If you see none, the fix is successful!")
        print("=" * 60)
    else:
        print(f"[ERROR] Status code {response.status_code}")
        print(f"   Response: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("[ERROR] Cannot connect to server")
    print("   Make sure Uvicorn is running:")
    print("   .venv/Scripts/python.exe -m uvicorn app.main:app --reload --port 8002")
except Exception as e:
    print(f"[ERROR] {e}")
