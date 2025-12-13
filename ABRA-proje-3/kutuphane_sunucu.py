import zmq
import json
import time

PORT = "5555"
json_dosyasi = "ornek.json"

def verileri_yukle():
    try:
        with open(json_dosyasi,'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Hata: Dosya Bulunamadi")
        return[]
    
def verileri_kaydet(veriler):
    with open(json_dosyasi,'w') as f:
        json.dump(veriler,f,indent=4,ensure_ascii=False)
    
def kitap_ara(veriler,baslik):
    Sonuclar = [kitap for kitap in veriler if baslik.lower() in kitap['baslik'].lower()]
    if Sonuclar:
        return{"durum":"basarili","sonuclar":Sonuclar}
    else:
        return{"durum":"hata","mesaj":f"'{baslik}' adina sahip bir kitap bulunamadi"}
    
def kitap_ekle(veriler,kitap_bilgisi):

    yeni_id = max([kitap['id'] for kitap in veriler]) + 1 if veriler else 1

    if not all(k in kitap_bilgisi for k in ['baslik', 'yazar', 'stok']):
        return{"durum":"Hata","mesaj":"eksik kitap bilgisi"}
    
    yeni_kitap = {
        "id":yeni_id,
        "baslik":kitap_bilgisi['baslik'],
        "yazar":kitap_bilgisi['yazar'],
        "stok":kitap_bilgisi['stok']
    }

    veriler.append(yeni_kitap)
    verileri_kaydet(veriler)
    return {"durum":"basarili","mesaj": "kitap basarili bir sekilde eklendi"}

def kitap_odunc_al(veriler,kitap_id):
    for kitap in veriler:
        if kitap['id'] == kitap_id:
            if kitap['stok'] > 0:
                kitap['stok'] -=1
                verileri_kaydet(veriler)
                return {"durum":"basarili","mesaj":f"Kitap '{kitap['baslik']}' (ID: {kitap_id}) başarıyla ödünç alındı. Kalan stok: {kitap['stok']}"}
            else:
                return {"durum": "hata", "mesaj": f"Kitap '{kitap['baslik']}' (ID: {kitap_id}) için stok kalmadı."}
    return {"durum":"hata","mesaj":"ID {kitap_id} olan kitap bulunamadi"}

def istegi_islemle(istek_json):

    try:
        istek = json.loads(istek_json)
    except json.JSONDecodeError:
        return json.dumps({"durum":"hata","mesaj":"Hatali JSON formati"})
    
    veriler = verileri_yukle()
    komut = istek.get("komut")
    parametreler = istek.get("parametreler",{})

    if komut == "ara":
        cevap = kitap_ara(veriler,parametreler.get("baslik"))
    elif komut == "ekle":
        cevap = kitap_ekle(veriler,parametreler)
    elif komut == "oduncal":
        cevap = kitap_odunc_al(veriler,parametreler.get("id"))
    else:
        cevap = {"durum":"hata","mesaj":"hata: yanlıs komut"}
    return json.dumps(cevap,ensure_ascii=False)

def main():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind(f"tcp://*:{PORT}")

    print(f"kutuphane sunucusu baslatildi.Port:{PORT}")
    print("istek bekleniyor...")

    while True:
        mesaj = socket.recv()
        istek_json = mesaj.decode('utf-8')

        print("-" * 30)
        print(f"[{time.strftime('%H:%M:%S')}] Yeni İstek:")
        print(f"Gelen JSON: {istek_json}")

        cevap_json = istegi_islemle(istek_json)

        socket.send_string(cevap_json)

        print(f"Gonderilen Cevap: {cevap_json}")

if __name__ == "__main__":
    main()