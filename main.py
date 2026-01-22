import os
import time
from datetime import datetime


#  CLASS: ,mahsulot
class Mahsulot:
    """Mahsulot klassi - har bir texnika uchun"""
    
    def __init__(self, id, nom, kategoriya, narx, soni):
        self.id = id
        self.nom = nom
        self.kategoriya = kategoriya
        self.narx = narx
        self.soni = soni
        self.holat = "mavjud" if soni > 0 else "tugagan"
    
    def narxni_formatlash(self):
        """Narxni formatlangan ko'rinishda qaytarish"""
        return f"{self.narx:,} so'm"
    
    def mavjudligini_tekshirish(self):
        """Mahsulot sotish mumkinligini tekshirish"""
        return self.holat == "mavjud" and self.soni > 0
    
    def sonini_kamaytirish(self, miqdor):
        """Sotilganda ombordagi sonini kamaytirish"""
        if self.soni >= miqdor:
            self.soni -= miqdor
            if self.soni == 0:
                self.holat = "tugagan"
            return True
        return False
    
    def malumotlarini_korish(self):
        """Mahsulot tafsilotlarini chiqarish"""
        print(f"ID: {self.id}")
        print(f"Nomi: {self.nom}")
        print(f"Kategoriya: {self.kategoriya.capitalize()}")
        print(f"Narxi: {self.narxni_formatlash()}")
        print(f"Holati: {self.holat}")
        print(f"Omborda: {self.soni} dona")
    
    def __str__(self):
        """String ko'rinishi"""
        return f"{self.id:<5} {self.nom:<30} {self.kategoriya:<15} {self.narxni_formatlash():<12} {self.holat:<10}"


#  CLASS: azolik paketi 
class AzolikPaketi:
    """A'zolik paketi klassi"""
    
    def __init__(self, nom, chegirma, ball, yetkazish_narx):
        self.nom = nom
        self.chegirma = chegirma  # foizda
        self.ball = ball  # ball koeffitsienti
        self.yetkazish_narx = yetkazish_narx
    
    def chegirma_hisoblash(self, summa):
        """Chegirma miqdorini hisoblash"""
        return summa * self.chegirma / 100
    
    def malumotlarini_korish(self):
        """Paket tafsilotlarini ko'rsatish"""
        print(f"\n{self.nom.upper()}")
        print(f"  • Chegirma: {self.chegirma}%")
        print(f"  • Ball koeffitsienti: {self.ball}x")
        yetkazish = "BEPUL" if self.yetkazish_narx == 0 else f"{self.yetkazish_narx:,} so'm"
        print(f"  • Yetkazish: {yetkazish}")


#  CLASS: SAVAT ELEMENTI 
class SavatElementi:
    """Savatdagi bitta mahsulot elementi"""
    
    def __init__(self, mahsulot, soni):
        self.mahsulot = mahsulot
        self.soni = soni
    
    def jami_narxni_hisoblash(self):
        """Jami narxni hisoblash"""
        return self.mahsulot.narx * self.soni
    
    def __str__(self):
        """String ko'rinishi"""
        jami = self.jami_narxni_hisoblash()
        return f"{self.mahsulot.nom:<30} {self.mahsulot.narx:,} so'm  {self.soni:<8} {jami:,} so'm"


#  CLASS: SAVAT 
class Savat:
    """Xarid savati klassi"""
    
    def __init__(self):
        self.elementlar = []
    
    def bosh_emasligini_tekshirish(self):
        """Savat bo'sh emasligini tekshirish"""
        return len(self.elementlar) > 0
    
    def qoshish(self, mahsulot, soni):
        """Mahsulotni savatga qo'shish"""
        #  savatda bor-yo'qligini tekshirish
        for element in self.elementlar:
            if element.mahsulot.id == mahsulot.id:
                element.soni += soni
                return True
        
        # Yangi mahsulot qo'shish
        yangi_element = SavatElementi(mahsulot, soni)
        self.elementlar.append(yangi_element)
        return True
    
    def ochirish(self, indeks):
        """Elementni o'chirish"""
        if 0 <= indeks < len(self.elementlar):
            self.elementlar.pop(indeks)
            return True
        return False
    
    def umumiy_summani_hisoblash(self):
        """Savatdagi barcha mahsulotlar umumiy summasi"""
        return sum(element.jami_narxni_hisoblash() for element in self.elementlar)
    
    def tozalash(self):
        """Savatni tozalash"""
        self.elementlar.clear()
    
    def korish(self):
        """Savatni ko'rsatish"""
        if not self.bosh_emasligini_tekshirish():
            return False
        
        print(f"{'№':<5} {'Nomi':<30} {'Narxi':<12} {'Soni':<8} {'Jami':<12}")
        print("-"*70)
        
        for idx, element in enumerate(self.elementlar, 1):
            print(f"{idx:<5} {element}")
        
        print("-"*70)
        print(f"{'JAMI:':<58} {self.umumiy_summani_hisoblash():,} so'm")
        return True


#  CLASS: MIJOZ 
class Mijoz:
    """Mijoz klassi"""
    
    def __init__(self, ism, telefon, azolik_paketi):
        self.ism = ism
        self.telefon = telefon
        self.azolik_paketi = azolik_paketi
        self.manzil = ""
        self.xarid_tarixi = []
    
    def manzil_qoshish(self, manzil):
        """Manzil qo'shish"""
        self.manzil = manzil
    
    def xarid_qilish(self, buyurtma):
        """Xarid tarixiga qo'shish"""
        self.xarid_tarixi.append(buyurtma)


#  CLASS: BUYURTMA 
class Buyurtma:
    """Buyurtma klassi"""
    
    buyurtma_soni = 0  
    
    def __init__(self, mijoz, savat, yetkazish_turi):
        Buyurtma.buyurtma_soni += 1
        self.id = Buyurtma.buyurtma_soni
        self.mijoz = mijoz
        self.mahsulotlar = savat.elementlar.copy()
        self.yetkazish_turi = yetkazish_turi  # 'yetkazish' yoki 'olib_ketish'
        self.sana = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        # Hisob-kitoblar
        self.mahsulotlar_summa = savat.umumiy_summani_hisoblash()
        self.chegirma = mijoz.azolik_paketi.chegirma_hisoblash(self.mahsulotlar_summa)
        
        if yetkazish_turi == 'yetkazish':
            self.yetkazish_narx = mijoz.azolik_paketi.yetkazish_narx
        else:
            self.yetkazish_narx = 0
        
        self.yakuniy_summa = self.mahsulotlar_summa - self.chegirma + self.yetkazish_narx
    
    def tasdiqlash(self):
        """Buyurtmani tasdiqlash va ombordagi mahsulotlarni kamaytirish"""
        for element in self.mahsulotlar:
            element.mahsulot.sonini_kamaytirish(element.soni)
        return True
    
    def tafsilotlarini_korish(self):
        """Buyurtma tafsilotlarini ko'rsatish"""
        print(f"\n{'='*60}")
        print(f"BUYURTMA #{self.id}".center(60))
        print(f"{'='*60}")
        
        print(f"\nMijoz: {self.mijoz.ism}")
        print(f"Telefon: {self.mijoz.telefon}")
        print(f"A'zolik: {self.mijoz.azolik_paketi.nom}")
        
        if self.yetkazish_turi == 'yetkazish':
            print(f"Yetkazish: {self.mijoz.manzil}")
        else:
            print("Olib ketish: Do'kondan")
        
        print("\nBuyurtma tarkibi:")
        for element in self.mahsulotlar:
            print(f"  • {element.mahsulot.nom} x{element.soni} = {element.jami_narxni_hisoblash():,} so'm")
        
        print(f"\nMahsulotlar: {self.mahsulotlar_summa:,} so'm")
        print(f"Chegirma ({self.mijoz.azolik_paketi.chegirma}%): -{self.chegirma:,} so'm")
        print(f"Yetkazish: {self.yetkazish_narx:,} so'm")
        print(f"\n{'='*60}")
        print(f"JAMI TO'LOV: {self.yakuniy_summa:,} so'm".center(60))
        print(f"{'='*60}")


# CLASS: AKSIYA 
class Aksiya:
    """Aksiya klassi"""
    
    def __init__(self, nom, chegirma, kategoriya):
        self.nom = nom
        self.chegirma = chegirma
        self.kategoriya = kategoriya
    
    def korish(self):
        """Aksiya tafsilotlarini ko'rsatish"""
        print(f"{self.nom}")
        print(f"   Kategoriya: {self.kategoriya.capitalize()}")
        print(f"   Chegirma: {self.chegirma}%\n")


#= CLASS: DOKON (asosiy ko'rinish) 
class Dokon:
    """Asosiy do'kon ko'rinish  klassi - barcha boshqaruv shu yerda"""
    
    def __init__(self, nom):
        self.nom = nom
        self.mahsulotlar = []
        self.azolik_paketlari = {}
        self.aksiyalar = []
        self.buyurtmalar = []
        self.savat = Savat()
        self.joriy_mijoz = None
        
        # Boshlang'ich ma'lumotlarni yuklash
        self.malumotlarni_yuklash()
    
    def malumotlarni_yuklash(self):
        """Boshlang'ich mahsulotlar va paketlarni yuklash"""
        # Mahsulotlarni qo'shish
        self.mahsulotlar.append(Mahsulot(1, "Samsung Mikser MX-500", "oshxona", 450000, 15))
        self.mahsulotlar.append(Mahsulot(2, "LG Elektr Pech EP-300", "oshxona", 1200000, 8))
        self.mahsulotlar.append(Mahsulot(3, "Philips Blender BL-400", "oshxona", 350000, 20))
        self.mahsulotlar.append(Mahsulot(4, "Bosch Changyutgich VC-2000", "tozalash", 800000, 12))
        self.mahsulotlar.append(Mahsulot(5, "Dyson Robot Changyutgich", "tozalash", 3500000, 5))
        self.mahsulotlar.append(Mahsulot(6, "Samsung Konditsioner AC-18", "sovitish", 2500000, 10))
        self.mahsulotlar.append(Mahsulot(7, "Electrolux Konvektor Isitgich", "isitish", 650000, 18))
        self.mahsulotlar.append(Mahsulot(8, "Braun Soch Kesish Mashinasi", "shaxsiy", 280000, 25))
        self.mahsulotlar.append(Mahsulot(9, "Xiaomi Aqlli Lampochka", "aqlli_uy", 85000, 50))
        self.mahsulotlar.append(Mahsulot(10, "Google Nest Hub Smart Display", "aqlli_uy", 1800000, 7))
        
        # A'zolik paketlarini qo'shish
        self.azolik_paketlari['bronze'] = AzolikPaketi("Bronze", 5, 1, 30000)
        self.azolik_paketlari['silver'] = AzolikPaketi("Silver", 10, 2, 15000)
        self.azolik_paketlari['gold'] = AzolikPaketi("Gold", 15, 3, 0)
        self.azolik_paketlari['biznes'] = AzolikPaketi("Biznes", 20, 5, 0)
        
        # Aksiyalarni qo'shish
        self.aksiyalar.append(Aksiya("Yangi yil aksiyasi", 20, "oshxona"))
        self.aksiyalar.append(Aksiya("Tozalash texnikasiga chegirma", 15, "tozalash"))
        self.aksiyalar.append(Aksiya("Aqlli uy to'plami", 25, "aqlli_uy"))
    
    def mahsulot_topish(self, mahsulot_id):
        """ID bo'yicha mahsulotni topish"""
        for mahsulot in self.mahsulotlar:
            if mahsulot.id == mahsulot_id:
                return mahsulot
        return None
    
    def mahsulotlarni_korish(self):
        """Barcha mahsulotlarni ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("BARCHA MAHSULOTLAR")
        
        if not self.mahsulotlar:
            print("Hozircha mahsulotlar mavjud emas.")
            return
        
        print(f"{'ID':<5} {'Nomi':<30} {'Kategoriya':<15} {'Narxi':<12} {'Holati':<10}")
        print("-"*80)
        
        for mahsulot in self.mahsulotlar:
            print(mahsulot)
        
        print("\n" + "-"*80)
        
        tanlov = input("\nMahsulot tafsilotini ko'rish uchun ID kiriting (0 - ortga): ")
        if tanlov != '0' and tanlov.isdigit():
            self.mahsulot_tafsiloti(int(tanlov))
    
    def kategoriya_boyicha_qidirish(self):
        """Kategoriya bo'yicha mahsulotlarni filtrlash"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("KATEGORIYA BO'YICHA QIDIRISH")
        
        kategoriyalar = list(set([m.kategoriya for m in self.mahsulotlar]))
        print("Mavjud kategoriyalar:")
        for idx, kat in enumerate(kategoriyalar, 1):
            print(f"{idx}. {kat.capitalize()}")
        
        print("0. Ortga")
        
        tanlov = input("\nKategoriya raqamini kiriting: ")
        if tanlov == '0':
            return
        
        if tanlov.isdigit() and 1 <= int(tanlov) <= len(kategoriyalar):
            tanlangan_kat = kategoriyalar[int(tanlov)-1]
            
            self.ekranni_tozalash()
            self.sarlavha_chiqarish(f"{tanlangan_kat.upper()} KATEGORIYASI")
            
            print(f"{'ID':<5} {'Nomi':<30} {'Narxi':<12} {'Holati':<10}")
            print("-"*60)
            
            for mahsulot in self.mahsulotlar:
                if mahsulot.kategoriya == tanlangan_kat:
                    print(f"{mahsulot.id:<5} {mahsulot.nom:<30} {mahsulot.narxni_formatlash():<12} {mahsulot.holat:<10}")
            
            print("\n" + "-"*60)
            input("\nDavom etish uchun Enter bosing...")
    
    def mahsulot_qidirish(self):
        """Mahsulot nomini qidirish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("MAHSULOT QIDIRISH")
        
        qidiruv = input("Mahsulot nomini kiriting: ").lower()
        
        natijalar = [m for m in self.mahsulotlar if qidiruv in m.nom.lower()]
        
        if not natijalar:
            print("\nHech narsa topilmadi!")
        else:
            print(f"\n{len(natijalar)} ta mahsulot topildi:\n")
            print(f"{'ID':<5} {'Nomi':<30} {'Narxi':<12} {'Holati':<10}")
            print("-"*60)
            
            for mahsulot in natijalar:
                print(f"{mahsulot.id:<5} {mahsulot.nom:<30} {mahsulot.narxni_formatlash():<12} {mahsulot.holat:<10}")
        
        input("\nDavom etish uchun Enter bosing...")
    
    def mahsulot_tafsiloti(self, mahsulot_id):
        """Mahsulot tafsilotini ko'rsatish"""
        mahsulot = self.mahsulot_topish(mahsulot_id)
        
        if not mahsulot:
            print("Mahsulot topilmadi!")
            input("\nDavom etish uchun Enter bosing...")
            return
        
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("MAHSULOT TAFSILOTLARI")
        
        mahsulot.malumotlarini_korish()
        
        print("\n" + "-"*60)
        print("\n1. Savatga qo'shish")
        print("0. Ortga")
        
        tanlov = input("\nTanlovingiz: ")
        if tanlov == '1':
            self.savatga_qoshish(mahsulot_id)
    
    def savatga_qoshish(self, mahsulot_id):
        """Mahsulotni savatga qo'shish"""
        mahsulot = self.mahsulot_topish(mahsulot_id)
        
        if not mahsulot:
            print("Mahsulot topilmadi!")
            return
        
        if not mahsulot.mavjudligini_tekshirish():
            print("\nAfsuski, bu mahsulot hozirda mavjud emas!")
            input("Davom etish uchun Enter bosing...")
            return
        
        soni = input("\nNechta dona (1-10): ")
        if not soni.isdigit() or int(soni) < 1 or int(soni) > 10:
            print("Noto'g'ri miqdor!")
            input("Davom etish uchun Enter bosing...")
            return
        
        soni = int(soni)
        if soni > mahsulot.soni:
            print(f"\nOmborda faqat {mahsulot.soni} dona mavjud!")
            input("Davom etish uchun Enter bosing...")
            return
        
        self.savat.qoshish(mahsulot, soni)
        
        print(f"\n✓ {mahsulot.nom} savatga qo'shildi!")
        input("Davom etish uchun Enter bosing...")
    
    def aksiyalarni_korish(self):
        """Aksiyalarni ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("JORIY AKSIYALAR")
        
        for idx, aksiya in enumerate(self.aksiyalar, 1):
            print(f"{idx}. ", end="")
            aksiya.korish()
        
        input("Davom etish uchun Enter bosing...")
    
    def azolik_paketlarini_korish(self):
        """A'zolik paketlarini ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("A'ZOLIK PAKETLARI")
        
        for paket in self.azolik_paketlari.values():
            paket.malumotlarini_korish()
        
        input("\nDavom etish uchun Enter bosing...")
    
    def savatni_korish(self):
        """Savatni ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("SAVAT")
        
        if not self.savat.korish():
            print("Savat bo'sh!")
            input("\nDavom etish uchun Enter bosing...")
            return
        
        print("\n1. Buyurtma berish")
        print("2. Mahsulotni o'chirish")
        print("0. Ortga")
        
        tanlov = input("\nTanlovingiz: ")
        if tanlov == '1':
            self.buyurtma_berish()
        elif tanlov == '2':
            idx = input("O'chiriladigan mahsulot raqamini kiriting: ")
            if idx.isdigit() and self.savat.ochirish(int(idx)-1):
                print("Mahsulot o'chirildi!")
                time.sleep(1)
    
    def buyurtma_berish(self):
        """Buyurtma berish jarayoni"""
        if not self.savat.bosh_emasligini_tekshirish():
            print("Savat bo'sh!")
            input("Davom etish uchun Enter bosing...")
            return
        
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("BUYURTMA BERISH")
        
        # Mijoz ma'lumotlari
        print("Mijoz ma'lumotlari:\n")
        ism = input("Ismingiz: ")
        telefon = input("Telefon raqamingiz: ")
        
        # A'zolik paketini tanlash
        print("\nA'zolik paketini tanlang:")
        paket_list = list(self.azolik_paketlari.items())
        for idx, (kalit, paket) in enumerate(paket_list, 1):
            print(f"{idx}. {paket.nom} (chegirma: {paket.chegirma}%)")
        
        azolik_tanlov = input("\nTanlov (1-4): ")
        if azolik_tanlov.isdigit() and 1 <= int(azolik_tanlov) <= 4:
            azolik_kalit = paket_list[int(azolik_tanlov)-1][0]
            azolik_paket = self.azolik_paketlari[azolik_kalit]
        else:
            azolik_paket = self.azolik_paketlari['bronze']
        
        # Mijoz obyektini yaratish
        mijoz = Mijoz(ism, telefon, azolik_paket)
        
        # Yetkazib berish turini tanlash
        print("\nYetkazib berish turini tanlang:")
        print("1. Yetkazib berish (manzil ko'rsating)")
        print("2. Do'kondan olib ketish")
        
        yetkazish_turi = input("\nTanlov: ")
        if yetkazish_turi == '1':
            manzil = input("Manzilingiz: ")
            mijoz.manzil_qoshish(manzil)
            yetkazish = 'yetkazish'
        else:
            yetkazish = 'olib_ketish'
        
        # Buyurtma obyektini yaratish
        buyurtma = Buyurtma(mijoz, self.savat, yetkazish)
        
        # Tasdiqlash
        self.ekranni_tozalash()
        buyurtma.tafsilotlarini_korish()
        
        tasdiqlash = input("\nBuyurtmani tasdiqlaysizmi? (ha/yo'q): ")
        if tasdiqlash.lower() in ['ha', 'yes', 'y']:
            buyurtma.tasdiqlash()
            mijoz.xarid_qilish(buyurtma)
            self.buyurtmalar.append(buyurtma)
            self.savat.tozalash()
            
            print("\n✓ Buyurtma muvaffaqiyatli qabul qilindi!")
            print("Tez orada operatorlarimiz siz bilan bog'lanishadi.")
            input("\nDavom etish uchun Enter bosing...")
    
    def xarid_tarixini_korish(self):
        """Xarid tarixini ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("XARID TARIXI")
        
        if not self.buyurtmalar:
            print("Hali xaridlar amalga oshirilmagan.")
            input("\nDavom etish uchun Enter bosing...")
            return
        
        for buyurtma in self.buyurtmalar:
            print(f"\nBuyurtma #{buyurtma.id}")
            print(f"Sana: {buyurtma.sana}")
            print(f"Mijoz: {buyurtma.mijoz.ism}")
            print(f"Mahsulotlar:")
            for element in buyurtma.mahsulotlar:
                print(f"  • {element.mahsulot.nom} x{element.soni}")
            print(f"Summa: {buyurtma.yakuniy_summa:,} so'm")
            print(f"Yetkazish: {buyurtma.yetkazish_turi}")
            print("-" * 60)
        
        input("\nDavom etish uchun Enter bosing...")
    
    def kontaktlar(self):
        """Kontakt ma'lumotlarini ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish("BOG'LANISH UCHUN")
        
        print(f"{self.nom}")
        print("\n📍 Manzil: Toshkent sh., Amir Temur ko'chasi, 123-uy")
        print("📞 Telefon: +998 71 123-45-67")
        print("📱 Mobil: +998 90 123-45-67")
        print("📧 Email: info@techhouse.uz")
        print("🌐 Website: www.techhouse.uz")
        print("\n⏰ Ish vaqti: Dushanba-Yakshanba, 09:00 - 21:00")
        
        input("\nDavom etish uchun Enter bosing...")
    
    # Yordamchi metodlar
    def ekranni_tozalash(self):
        """Ekranni tozalash"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def sarlavha_chiqarish(self, matn):
        """Sarlavha chiqarish"""
        print("\n" + "="*60)
        print(matn.center(60))
        print("="*60 + "\n")
    
    def bosh_menyu(self):
        """Bosh menyu ko'rsatish"""
        self.ekranni_tozalash()
        self.sarlavha_chiqarish(f"{self.nom.upper()}")
        print("1. Mahsulotlarni ko'rish")
        print("2. Kategoriya bo'yicha qidirish")
        print("3. Mahsulot qidirish")
        print("4. Aksiyalarni ko'rish")
        print("5. A'zolik paketlarini ko'rish")
        print("6. Savatni ko'rish")
        print("7. Buyurtma berish")
        print("8. Xarid tarixini ko'rish")
        print("9. Bog'lanish uchun kontaktlar")
        print("0. Chiqish")
        print("\n" + "-"*60)
    
    def ishga_tushirish(self):
        """Dasturni ishga tushirish"""
        while True:
            self.bosh_menyu()
            tanlov = input("Tanlovingizni kiriting: ")
            
            if tanlov == '1':
                self.mahsulotlarni_korish()
            elif tanlov == '2':
                self.kategoriya_boyicha_qidirish()
            elif tanlov == '3':
                self.mahsulot_qidirish()
            elif tanlov == '4':
                self.aksiyalarni_korish()
            elif tanlov == '5':
                self.azolik_paketlarini_korish()
            elif tanlov == '6':
                self.savatni_korish()
            elif tanlov == '7':
                self.buyurtma_berish()
            elif tanlov == '8':
                self.xarid_tarixini_korish()
            elif tanlov == '9':
                self.kontaktlar()
            elif tanlov == '0':
                self.ekranni_tozalash()
                print("\n" + "="*60)
                print(f"{self.nom} xizmatidan foydalanganingiz uchun rahmat!".center(60))
                print("="*60 + "\n")
                break
            else:
                print("\nNoto'g'ri tanlov! Qaytadan urinib ko'ring.")
                time.sleep(1)


# DO'KON  ISHGA TUSHIRISH 
if __name__ == "__main__":
    # Do'kon obyektini yaratish
    tech_house = Dokon("Tech House - Maishiy Texnika Do'koni")
    
    # Dasturni ishga tushirish
    tech_house.ishga_tushirish()