import requests

try:
    r = requests.get('http://127.0.0.1:8002/health', timeout=2)
    if r.status_code == 200:
        print("✅ Uvicorn çalışıyor!")
        print(f"   Response: {r.json()}")
    else:
        print(f"⚠️  Uvicorn yanıt veriyor ama hata var: {r.status_code}")
except requests.exceptions.ConnectionError:
    print("❌ Uvicorn çalışmıyor! Bağlantı kurulamadı.")
    print("   Uvicorn'u başlatmak için:")
    print("   Git Bash: .venv/Scripts/python.exe -m uvicorn app.main:app --reload --port 8002")
except Exception as e:
    print(f"❌ Hata: {e}")
