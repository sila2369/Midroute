import time
import requests
import json

print("İlk test - Şu anki durum:")
try:
    r = requests.get('http://127.0.0.1:8002/places/search', 
                     params={'lat': 41.0369, 'lon': 28.9850, 'radius_km': 2.0, 'limit': 20},
                     timeout=10)
    result = r.json()
    print(f"  Sonuç sayısı: {result.get('count', 0)}")
    print(f"  Warming up: {result.get('warming_up', False)}")
    print(f"  Tiles to fetch: {result.get('tiles_to_fetch', 0)}")
except Exception as e:
    print(f"  HATA: {e}")
    exit(1)

print("\n20 saniye bekleniyor (background task çalışıyor olmalı)...")
for i in range(20, 0, -1):
    print(f"  {i} saniye kaldı...", end='\r')
    time.sleep(1)
print("\n")

print("İkinci test - Veri gelmiş olmalı:")
try:
    r = requests.get('http://127.0.0.1:8002/places/search', 
                     params={'lat': 41.0369, 'lon': 28.9850, 'radius_km': 2.0, 'limit': 20},
                     timeout=10)
    result = r.json()
    print(f"  Sonuç sayısı: {result.get('count', 0)}")
    print(f"  Warming up: {result.get('warming_up', False)}")
    print(f"  Tiles to fetch: {result.get('tiles_to_fetch', 0)}")
    
    if result.get('count', 0) > 0:
        print(f"\n✅ BAŞARILI! {result.get('count')} sonuç bulundu!")
        print("\nİlk 3 sonuç:")
        for i, item in enumerate(result.get('items', [])[:3], 1):
            print(f"  {i}. {item.get('name', 'İsimsiz')} - {item.get('type', 'Tip yok')} ({item.get('distance_m', 0):.0f}m)")
    else:
        print("\n⚠️  Henüz veri yok. Background task hala çalışıyor olabilir.")
        print("   Uvicorn loglarını kontrol edin!")
        
except Exception as e:
    print(f"  HATA: {e}")
