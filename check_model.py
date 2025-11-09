import pickle
import pandas as pd

# Load model
print("="*60)
print("MEMERIKSA MODEL SVR-PSO GLOBAL")
print("="*60)

try:
    with open('model_SVR_PSO_GLOBAL.pkl', 'rb') as f:
        model_data = pickle.load(f)
    
    print(f"\n✅ Model berhasil dimuat!")
    print(f"\n📋 Tipe Data: {type(model_data)}")
    
    if isinstance(model_data, dict):
        print(f"\n📊 Jumlah Keys: {len(model_data)}")
        print(f"\n🔑 Sample Keys (10 pertama):")
        
        sample_keys = list(model_data.keys())[:10]
        for i, key in enumerate(sample_keys, 1):
            print(f"  {i}. {key} -> {type(model_data[key])}")
        
        # Cek apakah ini model per region
        if sample_keys:
            first_key = sample_keys[0]
            print(f"\n🔍 Detail Key Pertama: {first_key}")
            
            if isinstance(first_key, tuple):
                print("   ✅ Format: Model per (Kabupaten, Kecamatan)")
                
                # Lihat struktur value
                first_value = model_data[first_key]
                print(f"   📦 Tipe Value: {type(first_value)}")
                
                if isinstance(first_value, dict):
                    print(f"   🗂️ Keys dalam value: {list(first_value.keys())}")
                    
                    # Cek model dan scaler
                    if 'model' in first_value:
                        print(f"   🤖 Model: {type(first_value['model'])}")
                        if hasattr(first_value['model'], 'predict'):
                            print("      ✅ Model memiliki method predict()")
                    
                    if 'scaler' in first_value:
                        print(f"   📏 Scaler: {type(first_value['scaler'])}")
                        if first_value['scaler'] is not None:
                            print("      ✅ Scaler tersedia")
                        else:
                            print("      ⚠️ Scaler is None")
                
                # Test prediksi dengan data contoh
                print(f"\n🧪 TEST PREDIKSI")
                print(f"   Menggunakan region: {first_key}")
                
                # Data test (Bangkalan - Arosbaya 2024)
                test_data = pd.DataFrame({
                    'Luas_Tanam': [3313],
                    'Luas_Panen': [3169],
                    'Produktivitas': [3.91],
                    'luas_sawah': [2131],
                    'tahun_num': [2024]
                })
                
                print(f"   📋 Input Data:")
                print(test_data.to_string(index=False))
                
                region_model = model_data[first_key]
                if isinstance(region_model, dict) and 'model' in region_model:
                    model = region_model['model']
                    
                    if 'scaler' in region_model and region_model['scaler'] is not None:
                        scaler = region_model['scaler']
                        test_scaled = scaler.transform(test_data)
                        prediction = model.predict(test_scaled)
                        print(f"   ✅ Prediksi (dengan scaler): {prediction[0]:.2f} Ton")
                    else:
                        prediction = model.predict(test_data)
                        print(f"   ✅ Prediksi (tanpa scaler): {prediction[0]:.2f} Ton")
                
                # Tampilkan semua region yang tersedia
                print(f"\n📍 SEMUA REGION YANG TERSEDIA:")
                regions = [k for k in model_data.keys() if isinstance(k, tuple)]
                
                # Group by kabupaten
                from collections import defaultdict
                kabupaten_dict = defaultdict(list)
                for kab, kec in regions:
                    kabupaten_dict[kab].append(kec)
                
                for kab in sorted(kabupaten_dict.keys()):
                    print(f"\n   {kab}:")
                    for kec in sorted(kabupaten_dict[kab]):
                        print(f"      - {kec}")
            else:
                print(f"   ⚠️ Format key tidak standar: {type(first_key)}")
    else:
        print(f"\n⚠️ Model bukan dictionary!")
        print(f"   Tipe: {type(model_data)}")
        if hasattr(model_data, '__dict__'):
            print(f"   Attributes: {list(model_data.__dict__.keys())}")

except FileNotFoundError:
    print("\n❌ File model_SVR_PSO_GLOBAL.pkl tidak ditemukan!")
    print("   Pastikan file ada di folder yang sama dengan script ini.")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
