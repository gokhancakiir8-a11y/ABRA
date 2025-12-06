import time
import os
import copy 


Kullanici_dosyasi = input("Dosyanin adini giriniz: ")

original_list = []
try:
    with open(Kullanici_dosyasi, 'r') as f:
        content = f.read()
        if content:
            original_list = [int(item) for item in content.split()]
            print(f"Dosya başarıyla okundu. Toplam {len(original_list)} sayı alindi.")
        else:
            print("HATA: Dosya içeriği boş.")
            
except FileNotFoundError:
    print(f"HATA: '{Kullanici_dosyasi}' adında bir dosya bulunamadı.")
   



def Bubble_sort(liste):
    liste_kopya = copy.copy(liste) 
    liste_boyutu = len(liste_kopya)
    
    Bubble_sort_baslangic_zamani = time.perf_counter() 
    Bubble_sort_adim_sayisi = 0
    
    for i in range(liste_boyutu):
        swapped = False
        for j in range(liste_boyutu - i - 1):
           
            Bubble_sort_adim_sayisi += 1 
            
            if liste_kopya[j] > liste_kopya[j+1]:
                liste_kopya[j], liste_kopya[j+1] = liste_kopya[j+1], liste_kopya[j]
                Bubble_sort_adim_sayisi += 1 
                swapped = True
        
        if not swapped:
            break
            
    Bubble_sort_bitis_zamani = time.perf_counter()
    Bubble_sort_gecen_sure = (Bubble_sort_bitis_zamani - Bubble_sort_baslangic_zamani) * 1000 
    
    return Bubble_sort_adim_sayisi, Bubble_sort_gecen_sure, liste_kopya

def Selecetion_sort(liste):
    liste_copy = copy.copy(liste) 
    liste_boyutu = len(liste_copy)
    
    Selection_sort_baslangic_Zamani = time.perf_counter()
    Selecetion_sort_adim_sayisi = 0
    
    for i in range(liste_boyutu):
        min_index = i
        
        for j in range(i + 1, liste_boyutu):
            Selecetion_sort_adim_sayisi += 1
            
            if liste_copy[j] < liste_copy[min_index]:
                min_index = j
        
        
        if min_index != i:
            liste_copy[i], liste_copy[min_index] = liste_copy[min_index], liste_copy[i]
            Selecetion_sort_adim_sayisi += 1
            
    Selection_sort_bitis_Zamani = time.perf_counter()
    Selecetion_sort_gecen_sure = (Selection_sort_bitis_Zamani - Selection_sort_baslangic_Zamani) * 1000
    
    return Selecetion_sort_adim_sayisi, Selecetion_sort_gecen_sure, liste_copy


bubble_adim, bubble_sure, bubble_sirali_liste = Bubble_sort(original_list)
selection_adim, selection_sure, selection_sirali_liste = Selecetion_sort(original_list)


print("\n--- SONUÇLAR ---")
print(f"Bubble Sort: Adım={bubble_adim}, Süre={bubble_sure:.6f} ms")
print(f"Selection Sort: Adım={selection_adim}, Süre={selection_sure:.6f} ms")


rapor_dosya_adi = f"SIRALAMA_RAPORU_{os.path.basename(Kullanici_dosyasi).split('.')[0]}.txt"
sure_karsilastirma = "Bubble Sort daha hızlıydı." if bubble_sure < selection_sure else "Selection Sort daha hızlıydı."
adim_karsilastirma = "Bubble Sort daha az adım kullandı." if bubble_adim < selection_adim else "Selection Sort daha az adım kullandı."

rapor_metni = f"""
RAPOR:

Giriş Dosyası: {Kullanici_dosyasi}
Liste Boyutu: {len(original_list)}

BUBBLE SORT SONUÇLARI:
Toplam Adım Sayısı (Karşılaştırma + Takas): {bubble_adim}
İşlem Süresi: {bubble_sure:.6f} milisaniye

SELECTION SORT SONUÇLARI:
Toplam Adım Sayısı (Karşılaştırma + Takas): {selection_adim}
İşlem Süresi: {selection_sure:.6f} milisaniye

KARŞILAŞTIRMALI ANALIZ:

IŞLEM SURESI:
Bubble Sort: {bubble_sure:.6f} ms
Selection Sort: {selection_sure:.6f} ms
Sonuc: {sure_karsilastirma}

ADIM SAYISI:
Bubble Sort: {bubble_adim} adim
Selection Sort: {selection_adim} adim
Sonuc: {adim_karsilastirma}
"""

try:
    with open(rapor_dosya_adi, 'w', encoding='utf-8') as f:
        f.write(rapor_metni)
    print(f"\nRapor başarıyla '{rapor_dosya_adi}' dosyasına kaydedildi.")
except Exception as e:
    print(f"HATA: Rapor oluşturulamadı: {e}")