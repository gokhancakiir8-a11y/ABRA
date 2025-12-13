import zmq
import json 
import time

PORT = "5555"
sunucu_url = f"tcp://localhost:{PORT}"
def sunucuya_gonder(komut_adi,parametreler = None):
    istek = {
        "komut": komut_adi,
        "parametreler":parametreler if parametreler is not None else {}
    }

    istek_json = json.dumps (istek, ensure_ascii=False)

    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect(sunucu_url)

    print("\nIstek Gonderiliyor:{istek_json}")

    socket.send_string(istek_json)

    cevap_mesaj = socket.recv()
    cevap_json = cevap_mesaj.decode('utf-8')

    print("-" * 30)
    print("Sunucudan Gelen Cevap:")

    try:
        cevap = json.loads(cevap_json)
        print(json.dumps(cevap,indent=4,ensure_ascii=False))
        print("-" * 30)
    except json.JSONDecodeError:
        print("Hata: Sunucudan Hatali Json cevabı geldi")
        print(cevap_json)

def menu_goster():
    print("ZeroMQ Kütüphane Yönetim Sistemi")
    print("\n")
    print("1.Kitap Ara (ARA <baslik_parcasi>)")
    print("2. Kitap Ekle (EKLE <başlık>,<yazar>,<stok>)")
    print("3. Kitap Ödünç Al (ODUNC <kitap_id>)")
    print("4. Çıkış (ÇIK)")
    print("\n")
    print("Örn: ARA Python")
    print("Örn: EKLE Yeni Kitap,Yeni Yazar,10")

def main():
    menu_goster()

    while True:
        try:
            komut_satiri = input("Komutunuzu Girin:").strip()

            if not komut_satiri:
                continue

            parcalar = komut_satiri.split(maxsplit=1)
            ana_komut = parcalar[0].upper()
            param_str = parcalar[1] if len(parcalar)>1 else ""
            if ana_komut in ["ÇIK"]:
                print("Uygulamadan Çıkılıyor..")
                break
            if ana_komut == "ARA":
                if param_str:
                    sunucuya_gonder("ara",{"baslik":param_str})
                else:
                    print("Arama için başlık belirmelisini")
            elif ana_komut == "EKLE":
                try:
                    baslik, yazar, stok_str = param_str.split(',')
                    stok = int(stok_str.strip())
                    sunucuya_gonder("ekle",{
                        "baslik": baslik.strip(),
                        "yazar": yazar.strip(),
                        "stok": stok

                    })
                except ValueError:
                    print("Hata:Eksik veya Hatalı EKLE formatı.")
            elif ana_komut == "ODUNC":
                try:
                    kitap_id = int(param_str)
                    sunucuya_gonder("odunc_al", {"id":kitap_id})
                except ValueError:
                    print("Hata: Ödünç alma için geçerli bir Kitap ID'si girmelisiniz.")
            else:
                print("Bilinmeyen Komut:{ana_komut}")
        except EOFError:
            print("\nUygulamadan Çıkılıyor...")
            break
        except Exception as e:
            print("beklenmedik bir hata oluştu")
if __name__ == "__main__":
    main()

