"""
MongoDB index'lerini düzelt - eski osm_id index'ini kaldır
"""
import os
import sys
from dotenv import load_dotenv
from pymongo import MongoClient

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "mindroute")
COLL_NAME = os.getenv("COLL_NAME", "places")

print("=" * 60)
print("MongoDB Index Fixer")
print("=" * 60)

try:
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    db = client[DB_NAME]
    coll = db[COLL_NAME]
    
    print(f"\n1. Mevcut index'ler listeleniyor...")
    indexes = list(coll.list_indexes())
    print(f"   Bulunan index sayisi: {len(indexes)}")
    
    for idx in indexes:
        name = idx.get('name', 'unknown')
        key = idx.get('key', {})
        unique = idx.get('unique', False)
        print(f"   - {name}: {key} (unique={unique})")
    
    print("\n2. Eski osm_id index'leri kaldiriliyor...")
    indexes_to_remove = ['osm_id_1', 'u_osm_id']
    
    for idx_name in indexes_to_remove:
        try:
            coll.drop_index(idx_name)
            print(f"   [OK] Index kaldirildi: {idx_name}")
        except Exception as e:
            if 'index not found' in str(e).lower() or 'ns not found' in str(e).lower():
                print(f"   [INFO] Index zaten yok: {idx_name}")
            else:
                print(f"   [WARN] Index kaldirilamadi {idx_name}: {e}")
    
    print("\n3. Dogru index'ler olusturuluyor...")
    
    # location 2dsphere index
    try:
        coll.create_index([("location", "2dsphere")], name="location_2dsphere")
        print("   [OK] location_2dsphere index olusturuldu")
    except Exception as e:
        if 'already exists' not in str(e).lower():
            print(f"   [WARN] location index: {e}")
        else:
            print("   [INFO] location_2dsphere zaten var")
    
    # sources.osm_id + sources.osm_type unique index
    try:
        coll.create_index(
            [("sources.osm_id", 1), ("sources.osm_type", 1)],
            unique=True,
            sparse=True,
            name="sources_osm_unique"
        )
        print("   [OK] sources_osm_unique index olusturuldu")
    except Exception as e:
        if 'already exists' not in str(e).lower():
            print(f"   [WARN] sources index: {e}")
        else:
            print("   [INFO] sources_osm_unique zaten var")
    
    # text search index
    try:
        coll.create_index([("name", "text"), ("tags", "text")], name="name_tags_text")
        print("   [OK] name_tags_text index olusturuldu")
    except Exception as e:
        if 'already exists' not in str(e).lower():
            print(f"   [WARN] text index: {e}")
        else:
            print("   [INFO] name_tags_text zaten var")
    
    print("\n4. Final index listesi:")
    final_indexes = list(coll.list_indexes())
    for idx in final_indexes:
        name = idx.get('name', 'unknown')
        key = idx.get('key', {})
        unique = idx.get('unique', False)
        print(f"   - {name}: {key} (unique={unique})")
    
    print("\n" + "=" * 60)
    print("[OK] Index'ler basariyla duzeltildi!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n[ERROR] Hata: {e}")
    import traceback
    traceback.print_exc()
finally:
    if 'client' in locals():
        client.close()

