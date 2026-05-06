import random
import os
import time

def ekran_temizle():
    os.system('cls' if os.name == 'nt' else 'clear')

def oyunu_baslat():
    kelime_havuzu = {
        "Ofsayt": "Burak yılmaz",
        "VAR": "yardım",
        "Penaltı": "ceza",
        "Korner": "orta",
        "Röveşata": "akrobatik",
        "Hatrick": "skorlar",
        "Panenka": "aşırtma"
    }

    print("FUTBOL IMPOSTER OYUNUNA HOŞ GELDİNİZ")
    try:
        oyuncu_sayisi = int(input("Oyuncu sayısı kaç olacak? (Örn: 4): "))
    except ValueError:
        print("Lütfen bir sayı girin!")
        return

    oyuncular = [f"Oyuncu {i+1}" for i in range(oyuncu_sayisi)]


    asil_kelime, yardimci_kelime = random.choice(list(kelime_havuzu.items()))
    

    imposter = random.choice(oyuncular)

    for oyuncu in oyuncular:
        ekran_temizle()
        input(f"{oyuncu}, gizli rolünü görmek için ENTER'a bas (Diğerleri bakmasın!).")
        
        if oyuncu == imposter:
            print(f"\n SEN IMPOSTERSIN! Çaktırma.")
            print(f"Senin ipucu kelimen: {yardimci_kelime}")
            print("(Diğerleri asıl kelimeyi görüyor, sen sadece bu ipucunu biliyorsun.)")
        else:
            print(f"\n SEN BİR FUTBOLCUSUN.")
            print(f"Gruptaki herkesin gördüğü kelime: {asil_kelime}")

        
        input("\nRolünü anladıysan ekranı silmek için ENTER'a bas ve cihazı diğerine ver.")
    
    ekran_temizle()
    print("HERKES ROLÜNÜ ÖĞRENDİ")
    print("Oyun Başlıyor!")
    
    for tur in range(1, 3):
        print(f"\n {tur}. TUR ")
        print("Herkes sırayla kelimeyle ilgili bir ipucu söylesin/yazsın.")
        input("Tur bittiğinde devam etmek için ENTER'a basın.")
    
    print("\n OYLAMA ZAMANI! ")
    print("Herkes Imposter'ın kim olduğunu düşündüğünü söylesin.")
    input("Sonucu görmek için ENTER'a basın...")
    
    print(f"\nGERÇEK: Asıl kelime '{asil_kelime}'.")
    print(f"IMPOSTER: {imposter}!")

if __name__ == "__main__":
    oyunu_baslat()