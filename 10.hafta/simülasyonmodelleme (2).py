import random
import time

SIMULE_SAYISI = 1_000_000

def kumarhane(oyuncu1_oran, oyuncu2_oran, beraberlik_oran):
    oyuncu1 = 100
    oyuncu2 = 100
    kasa = 0
    bahis_miktarı = 10
    komisyon = 0.10

    while oyuncu1 > 3 and oyuncu2 > 3:
        ihtimal = random.random()

        if ihtimal < oyuncu1_oran:
            kazanç = bahis_miktarı
            komisyon1 = kazanç * komisyon
            oyuncu1 += (kazanç - komisyon1)
            oyuncu2 -= kazanç
            kasa += komisyon1

        elif ihtimal < (oyuncu1_oran + oyuncu2_oran):
            kazanç = bahis_miktarı
            komisyon1 = kazanç * komisyon
            oyuncu2 += (kazanç - komisyon1)
            oyuncu1 -= kazanç
            kasa += komisyon1

        else:
            pass

    return kasa

def kumarhaneninoalayı(olayın_adı, o1_oran, o2_oran, b_oran):
    kasa_toplamı = 0

    baslangıçzamanı = time.time()

    print(f"--- {olayın_adı} BAŞLIYOR ---")

    for i in range(1, SIMULE_SAYISI + 1):
        if i % 100_000 == 0:
            print(f"  {i} oyun simüle edildi.")

        kasa_toplamı += kumarhane(o1_oran, o2_oran, b_oran)

    ortalama_kazanç = kasa_toplamı / SIMULE_SAYISI

    print(f"SONUÇ: Kasanın Ortalama Kârı -> {ortalama_kazanç:.2f} TL")
    print("-" * 40)

if __name__ == "__main__":

    kumarhaneninoalayı("SENARYO 1 ", 0.2, 0.7, 0.1)

    kumarhaneninoalayı("SENARYO 2 ", 0.4, 0.4, 0.2)



