import json
import time

cikis_dosya_adi = "sonuc_output.json"
sure_sonuclari = "sureler.json"
try:
    with open("input.json",'r') as f:
        veri = json.load(f)
        kume_a= set(veri['kume_a'])
        kume_b= set(veri['kume_b'])

        print(f"Kumeler hazir:A={kume_a}, B={kume_b}")
except FileNotFoundError:
    print("Hata:Dosya Bulunumadı.")

baslangic = time.perf_counter()
Birlesim_sonuc = kume_a | kume_b
birlesim_sure = time.perf_counter()-baslangic
print(f"Birlesim Suresi: {birlesim_sure:.6f} saniye")
print(f"Birlesim Sonucu = {Birlesim_sonuc}")

baslangic = time.perf_counter()
kesisim_sonuc = kume_a & kume_b
kesisim_sure = time.perf_counter()-baslangic
print(f"kesisim icin gecen sure: {kesisim_sure:.6f} saniye")
print(f"kesisim sonucu: {kesisim_sonuc}")

baslangic = time.perf_counter()
fark_a_b_sonuc = kume_a - kume_b
fark_a_b_sure = time.perf_counter() - baslangic
print(f"A-B Fark icin gecen sure: {fark_a_b_sure:.6f} saniye")
print(f"A-B Fark sonucu: {fark_a_b_sonuc}")

baslangic = time.perf_counter()
fark_B_A_sonuc = kume_b - kume_a
fark_b_a_sure = time.perf_counter() - baslangic
print(f"B-A Fark icin gecen sure: {fark_b_a_sure:.6f} saniye")
print(f"B-A Fark sonucu: {fark_B_A_sonuc}")
sureler = {
    "birlesim":{"saniye":birlesim_sure},
    "kesisim":{"saniye": kesisim_sure},
    "fark_A_B":{"saniye": fark_a_b_sure},
    "fark_B_A":{"saniye": fark_b_a_sure}
    }
try:
        with open(sure_sonuclari,'w') as f_sure:
           json.dump(sureler,f_sure,indent=2)
           print(f"\n Islemler tamamlandi. sureler '{sure_sonuclari}' dosyasına yazildi")
except Exception as e:
            print(f"Hata: sureler yazilamadi.Sebep {e}")
sonuclar = {
    "birlesim": {"sonuc": list(Birlesim_sonuc)},
    "kesisim":  {"sonuc": list(kesisim_sonuc)},
    "fark_A_B": {"sonuc": list(fark_a_b_sonuc)},
    "fark_B_A": {"sonuc": list(fark_B_A_sonuc)},
    }

try:
    with open(cikis_dosya_adi,'w') as f:
        json.dump(sonuclar,f,indent=1)

    print(f"\nIslemler Tamamlandi.Sonuclar '{cikis_dosya_adi}' dosyasina yazildi.")

except Exception as e:
    print(f"Hata: Cikti dosyasina yazilamadi. Sebep: {e}")



