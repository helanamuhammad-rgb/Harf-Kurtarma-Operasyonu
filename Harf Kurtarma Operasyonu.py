import random
import json
import os

# Kelime kategorileri
KELIMELER = {
    "meyve": ["elma", "armut", "kiraz", "muz", "portakal", "üzüm", "karpuz"],
    "hayvan": ["aslan", "kaplan", "fil", "zürafа", "köpek", "kedi", "kuş"],
    "teknoloji": ["bilgisayar", "telefon", "tablet", "klavye", "mouse", "ekran"]
}

# Adam asmaca görselleri
ASMACA_GORSELLERI = [
    """
    +---+
    |   |
        |
        |
        |
        |
    =========""",
    """
    +---+
    |   |
    O   |
        |
        |
        |
    =========""",
    """
    +---+
    |   |
    O   |
    |   |
        |
        |
    =========""",
    """
    +---+
    |   |
    O   |
   /|   |
        |
        |
    =========""",
    """
    +---+
    |   |
    O   |
   /|\\  |
        |
        |
    =========""",
    """
    +---+
    |   |
    O   |
   /|\\  |
   /    |
        |
    =========""",
    """
    +---+
    |   |
    O   |
   /|\\  |
   / \\  |
        |
    ========="""
]


class CalcHangGame:
    """Calc & Hang oyunu ana sınıfı"""

    def __init__(self):
        """Oyun başlangıç ayarları"""
        self.max_hata = 6
        self.hata_sayisi = 0
        self.bonus_puan = 0
        self.toplam_puan = 0
        self.tahmin_edilen_harfler = []
        self.kullanilan_islemler = {
            "toplama": False,
            "cikarma": False,
            "carpma": False,
            "bolme": False
        }
        self.kategori, self.kelime = self.rastgele_kelime_sec()
        self.maskelenmis_kelime = ["_" for _ in self.kelime]
        self.ipucu_kullanildi = False

    def rastgele_kelime_sec(self):
        """Rastgele kategori ve kelime seçer"""
        kategori = random.choice(list(KELIMELER.keys()))
        kelime = random.choice(KELIMELER[kategori])
        return kategori, kelime.lower()

    def oyun_durumunu_goster(self):
        """Oyunun güncel durumunu ekrana yazdırır"""
        print("\n" + "=" * 50)
        print(ASMACA_GORSELLERI[self.hata_sayisi])
        print("=" * 50)
        print(f"\nKelime: {' '.join(self.maskelenmis_kelime)}")
        print(
            f"Tahmin edilen harfler: {', '.join(sorted(self.tahmin_edilen_harfler)) if self.tahmin_edilen_harfler else 'Henüz yok'}")
        print(f"Kalan hata hakkı: {self.max_hata - self.hata_sayisi}")
        print(f"Bonus puan: {self.bonus_puan}")
        print(f"Toplam puan: {self.toplam_puan}")
        print("=" * 50)

    def harf_tahmin_et(self, harf):
        """Harf tahmini işlemi"""
        harf = harf.lower()

        # Harf geçerlilik kontrolü
        if len(harf) != 1:
            print("⚠️ Lütfen sadece bir harf girin!")
            return False

        if not harf.isalpha():
            print("⚠️ Lütfen geçerli bir harf girin!")
            return False

        if harf in self.tahmin_edilen_harfler:
            print("⚠️ Bu harfi zaten tahmin ettiniz!")
            return False

        self.tahmin_edilen_harfler.append(harf)

        # Harf kelimede var mı?
        if harf in self.kelime:
            for i, karakter in enumerate(self.kelime):
                if karakter == harf:
                    self.maskelenmis_kelime[i] = harf
            self.toplam_puan += 10
            print(f"✅ Doğru! '{harf}' harfi kelimede var. (+10 puan)")
            return True
        else:
            self.hata_sayisi += 1
            self.toplam_puan -= 5
            print(f"❌ Yanlış! '{harf}' harfi kelimede yok. (-5 puan, +1 hata)")
            return False

    def hesap_makinesi(self):
        """Matematiksel işlem yapma fonksiyonu"""
        print("\n--- HESAP MAKİNESİ ---")

        # Kullanılabilir işlemleri göster
        kullanilabilir_islemler = [islem for islem, kullanildi in self.kullanilan_islemler.items() if not kullanildi]

        if not kullanilabilir_islemler:
            print("⚠️ Tüm işlemler kullanıldı!")
            return

        print("Kullanılabilir işlemler:", ", ".join(kullanilabilir_islemler))
        print("İşlem türleri: toplama, cikarma, carpma, bolme")

        islem_turu = input("İşlem türünü seçin (veya 'iptal' yazın): ").lower().strip()

        if islem_turu == "iptal":
            print("İşlem iptal edildi.")
            return

        if islem_turu not in ["toplama", "cikarma", "carpma", "bolme"]:
            print("⚠️ Geçersiz işlem türü!")
            return

        if self.kullanilan_islemler[islem_turu]:
            print(f"⚠️ {islem_turu.capitalize()} işlemi zaten kullanıldı!")
            return

        try:
            sayi1 = float(input("Birinci sayıyı girin: "))
            sayi2 = float(input("İkinci sayıyı girin: "))

            # Beklenen sonuç hesapla
            if islem_turu == "toplama":
                beklenen = sayi1 + sayi2
                islem_sembol = "+"
            elif islem_turu == "cikarma":
                beklenen = sayi1 - sayi2
                islem_sembol = "-"
            elif islem_turu == "carpma":
                beklenen = sayi1 * sayi2
                islem_sembol = "*"
            elif islem_turu == "bolme":
                if sayi2 == 0:
                    print("⚠️ Sıfıra bölme hatası! (+1 hata)")
                    self.hata_sayisi += 1
                    self.toplam_puan -= 10
                    self.kullanilan_islemler[islem_turu] = True
                    return
                beklenen = sayi1 / sayi2
                islem_sembol = "/"

            print(f"\nSoru: {sayi1} {islem_sembol} {sayi2} = ?")
            kullanici_cevap = float(input("Cevabınız: "))

            # Toleranslı karşılaştırma
            if abs(kullanici_cevap - beklenen) <= 1e-6:
                print(f"✅ Doğru! Cevap: {beklenen:.2f}")
                self.bonus_puan += 1
                self.toplam_puan += 15
                print("+1 bonus puan kazandınız! (+15 puan)")

                # Rastgele bir harf aç
                gizli_harfler = [i for i, h in enumerate(self.maskelenmis_kelime) if h == "_"]
                if gizli_harfler:
                    rastgele_index = random.choice(gizli_harfler)
                    acilan_harf = self.kelime[rastgele_index]
                    self.maskelenmis_kelime[rastgele_index] = acilan_harf
                    print(f"🎁 Rastgele '{acilan_harf}' harfi açıldı!")
            else:
                print(f"❌ Yanlış! Doğru cevap: {beklenen:.2f}")
                self.hata_sayisi += 1
                self.toplam_puan -= 10
                print("-10 puan, +1 hata")

            self.kullanilan_islemler[islem_turu] = True

        except ValueError:
            print("⚠️ Geçersiz sayı girdiniz!")
        except Exception as e:
            print(f"⚠️ Bir hata oluştu: {e}")

    def ipucu_al(self):
        """İpucu alma fonksiyonu"""
        if self.ipucu_kullanildi:
            print("⚠️ İpucunu zaten kullandınız!")
            return

        if self.bonus_puan < 1:
            print("⚠️ İpucu almak için en az 1 bonus puana ihtiyacınız var!")
            return

        self.bonus_puan -= 1
        self.ipucu_kullanildi = True
        print(f"\n💡 İpucu: Kelime '{self.kategori}' kategorisinden!")
        print("(-1 bonus puan)")

    def oyun_bitti_mi(self):
        """Oyunun bitip bitmediğini kontrol eder"""
        # Kazanma kontrolü
        if "_" not in self.maskelenmis_kelime:
            return True, "kazandi"

        # Kaybetme kontrolü
        if self.hata_sayisi >= self.max_hata:
            return True, "kaybetti"

        return False, None

    def skorlari_kaydet(self, kazandi):
        """Oyun skorlarını JSON dosyasına kaydeder"""
        try:
            # Mevcut skorları oku
            if os.path.exists("scores.json"):
                with open("scores.json", "r", encoding="utf-8") as f:
                    skorlar = json.load(f)
            else:
                skorlar = []

            # Yeni skoru ekle
            yeni_skor = {
                "kelime": self.kelime,
                "kategori": self.kategori,
                "puan": self.toplam_puan,
                "durum": "Kazandı" if kazandi else "Kaybetti"
            }
            skorlar.append(yeni_skor)

            # Skorları sırala ve en yüksek 5'i al
            skorlar = sorted(skorlar, key=lambda x: x["puan"], reverse=True)[:5]

            # Dosyaya kaydet
            with open("scores.json", "w", encoding="utf-8") as f:
                json.dump(skorlar, f, ensure_ascii=False, indent=2)

            print("\n📊 EN YÜKSEK 5 SKOR:")
            print("-" * 50)
            for i, skor in enumerate(skorlar, 1):
                print(f"{i}. {skor['puan']} puan - {skor['kelime']} ({skor['kategori']}) - {skor['durum']}")

        except Exception as e:
            print(f"⚠️ Skor kaydedilirken hata: {e}")

    def oyunu_baslat(self):
        """Ana oyun döngüsü"""
        print("\n" + "=" * 50)
        print("🎮 CALC & HANG - İŞLEM YAP, HARFİ KURTAR 🎮")
        print("=" * 50)
        print("\nOyun Kuralları:")
        print("1. Harf tahmin et (tek harf gir)")
        print("2. Matematiksel işlem çöz (bonus kazan)")
        print("3. İpucu al (1 bonus puan harca)")
        print("4. Çıkış için 'q' yaz")
        print("\n⚠️ Her işlem türü (toplama, çıkarma, çarpma, bölme) sadece 1 kez kullanılabilir!")

        while True:
            self.oyun_durumunu_goster()

            # Oyun bitti mi kontrol et
            bitti, durum = self.oyun_bitti_mi()
            if bitti:
                if durum == "kazandi":
                    self.toplam_puan += 50
                    print("\n" + "=" * 50)
                    print("🎉 TEBRİKLER! KAZANDINIZ! 🎉")
                    print(f"Kelime: {self.kelime.upper()}")
                    print(f"Final Puan: {self.toplam_puan} (+50 bonus)")
                    print("=" * 50)
                    self.skorlari_kaydet(True)
                else:
                    self.toplam_puan -= 20
                    print("\n" + "=" * 50)
                    print("💀 KAYBETTİNİZ! 💀")
                    print(f"Doğru kelime: {self.kelime.upper()}")
                    print(f"Final Puan: {self.toplam_puan} (-20 ceza)")
                    print("=" * 50)
                    self.skorlari_kaydet(False)
                break

            print("\nSeçenekler:")
            print("- Harf tahmin et (harf gir)")
            print("- Hesap yap (hesap yaz)")
            print("- İpucu al (ipucu yaz)")
            print("- Çıkış (q yaz)")

            secim = input("\nSeçiminiz: ").lower().strip()

            if secim == "q":
                print("\nOyundan çıkılıyor...")
                break
            elif secim == "hesap":
                self.hesap_makinesi()
            elif secim == "ipucu":
                self.ipucu_al()
            elif len(secim) == 1 and secim.isalpha():
                self.harf_tahmin_et(secim)
            else:
                print("⚠️ Geçersiz seçim! Lütfen tekrar deneyin.")


# Oyunu başlat
if __name__ == "__main__":
    oyun = CalcHangGame()
    oyun.oyunu_baslat()