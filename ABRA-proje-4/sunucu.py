import json
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# JSON dosyasını yükle
def load_data():
    try:
        # 1. Bu kod dosyasının (sunucu.py) tam adresini bul
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # 2. logs.json dosyasının tam yolunu oluştur
        json_path = os.path.join(base_dir, 'logs.json')
        
        print(f"Python şu adreste dosya arıyor: {json_path}")  # Ekrana tam yolu yazdıralım

        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        print("BAŞARILI: logs.json bulundu ve yüklendi!")
        return data
        
    except FileNotFoundError:
        print("!!! HATA !!!")
        print(f"Dosya bulunamadı. Python'un aradığı yer: {json_path}")
        print("Lütfen klasördeki dosya adının 'logs.json.txt' olmadığından emin ol.")
        return []

data_store = load_data()

@app.route('/get_flight_data', methods=['POST'])
def get_flight_data():
    req_data = request.get_json()
    
    # Kullanıcıdan gelen ID (Takım Numarası)
    requested_id = req_data.get('flight_id')
    
    if requested_id is None:
        return jsonify({'error': 'ID belirtilmedi'}), 400

    found_points = []

    # JSON yapısı: [ { "konumBilgileri": [ ... ] }, ... ]
    # Verilen ID'ye ait tüm noktaları topluyoruz.
    for log_entry in data_store:
        konum_listesi = log_entry.get('konumBilgileri', [])
        for nokta in konum_listesi:
            # Gelen veri string veya int olabilir, garantiye almak için
            if str(nokta.get('takim_numarasi')) == str(requested_id):
                found_points.append({
                    "enlem": nokta.get("iha_enlem"),
                    "boylam": nokta.get("iha_boylam"),
                    "irtifa": nokta.get("iha_irtifa")
                })

    if not found_points:
        return jsonify({'status': 'not_found', 'message': 'Uçuş ID bulunamadı'}), 404

    response = {
        'status': 'success',
        'point_count': len(found_points),
        'start_point': found_points[0],
        'end_point': found_points[-1],
        'path': found_points # Tüm rota verisi
    }
    
    return jsonify(response)

if __name__ == '__main__':
    print("Flask sunucusu çalışıyor...")
    app.run(debug=True, port=5000)