import random
import time

# Ayarlar
NEM_ESIK = 30  # Yüzde cinsinden nem eşiği
KONTROL_ARALIGI = 5  # saniye

def nem_oku():
    """Sensörden okunan nem verisini simüle eder (0-100 arası)."""
    return random.randint(10, 60)

def uyar(nem):
    print(f"UYARI! Toprak nemi çok düşük: %{nem}")

def main():
    print("Toprak nem takip sistemi başlatıldı.")
    while True:
        nem = nem_oku()
        print(f"Toprak nemi: %{nem}")
        if nem < NEM_ESIK:
            uyar(nem)
        time.sleep(KONTROL_ARALIGI)

if __name__ == "__main__":
    main()