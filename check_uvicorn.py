import requests
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

print("=" * 60)
print("Uvicorn Terminal Kontrolu")
print("=" * 60)

print("\n1. Sunucu durumu kontrol ediliyor...")
try:
    r = requests.get('http://127.0.0.1:8002/health', timeout=2)
    if r.status_code == 200:
        data = r.json()
        print("   [OK] Uvicorn CALISIYOR!")
        print(f"   - Database: {data.get('db')}")
        print(f"   - Places count: {data.get('places_count')}")
        print("\n   Uvicorn terminal'i nerede bulabilirsiniz:")
        print("   - AciK terminal pencerelerini kontrol edin")
        print("   - Uvicorn'un calistigi terminalde su loglar gorunur:")
        print("     * INFO: Uvicorn running on http://127.0.0.1:8002")
        print("     * INFO: Started server process [XXXXX]")
        print("     * INFO: 127.0.0.1:... - GET /health...")
        print("     * Tile ...: +X eklendi (background tasks)")
    else:
        print(f"   [HATA] Sunucu yanit veriyor ama hata var: {r.status_code}")
except requests.exceptions.ConnectionError:
    print("   [HATA] Uvicorn CALISMIYOR!")
    print("\n   Uvicorn'u baslatmak icin yeni bir terminal acin ve:")
    print("   .venv/Scripts/python.exe -m uvicorn app.main:app --reload --port 8002")
    print("\n   Bu komutu calistirdiginiz terminal Uvicorn terminali olacak!")
except Exception as e:
    print(f"   [HATA] {e}")

print("\n" + "=" * 60)
