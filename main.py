import pygame
import sys

from ayarlar import GENISLIK, YUKSEKLIK, FPS, font, buyuk_font
from veritabani import veritabani_olustur, skor_kaydet, skorlari_getir
from arayuz import Buton
from karakterler import Karakter, Savasci, Buyucu

veritabani_olustur()

ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
pygame.display.set_caption("Sıra Tabanlı RPG Projesi")
saat = pygame.time.Clock()

savas_mesaji = "Savaş Başladı! Hamleni yap."

try:
    arkaplan_gorsel = pygame.image.load("assets/orman.png")
    arkaplan_gorsel = pygame.transform.scale(arkaplan_gorsel, (GENISLIK, YUKSEKLIK))
except pygame.error:
    arkaplan_gorsel = None

dusman = Karakter("Goblin", 850, 280, 1000, 50, "assets/goblin.png") 
dusman.zirh_sinifi = 10

sira_bizde = True
hamle_yapildi = False

oyun_durumu = "ISIM_GIRME"
oyuncu_ismi = ""
oyuncu_cinsiyet = ""
kahraman = None
skor = 0
en_iyi_skorlar = [] 

savasci_sec_butonu = Buton(350, 300, 200, 50, "Savaşçı Ol", (120, 30, 30))
buyucu_sec_butonu = Buton(700, 300, 200, 50, "Büyücü Ol", (30, 30, 120))

erkek_butonu = Buton(400, 300, 200, 50, "ERKEK", (30, 30, 150))
kadin_butonu = Buton(650, 300, 200, 50, "KADIN", (150, 30, 150))

ates_butonu = Buton(50, 510, 220, 50, "Ateş Topu (20M)", (120, 10, 10))
asa_butonu = Buton(50, 570, 220, 50, "Asa ile Vur", (50, 50, 50)) 

odaklan_butonu = Buton(50, 630, 220, 50, "Odaklan", (50, 100, 150))
savunma_butonu = Buton(300, 510, 120, 50, "Savunma", (50, 50, 100))
iksir_butonu = Buton(300, 570, 120, 50, "İksir", (20, 120, 20))

kilic_butonu = Buton(50, 510, 220, 50, "Kılıç Savur", (150, 50, 50))
agir_darbe_butonu = Buton(50, 570, 220, 50, "Ağır Darbe", (100, 100, 100))

turu_bitir_butonu = Buton(1000, 600, 180, 60, "TURU BİTİR", (180, 140, 0))
liderlik_butonu = Buton(440, 400, 400, 50, "LİDERLİK TABLOSU", (150, 100, 0))
geri_butonu = Buton(540, 600, 200, 50, "ANA MENÜ", (150, 50, 50))

oyun_acik = True
while oyun_acik:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
           pygame.quit()
           sys.exit()

        if event.type == pygame.KEYDOWN:
            if oyun_durumu == "ISIM_GIRME":
                if event.key == pygame.K_RETURN:
                    if len(oyuncu_ismi) > 0:
                        oyun_durumu = "CINSIYET_SEC" 
                elif event.key == pygame.K_BACKSPACE:
                    oyuncu_ismi = oyuncu_ismi[:-1]
                else:
                    oyuncu_ismi += event.unicode

        if event.type == pygame.MOUSEBUTTONDOWN:
            fare_x, fare_y = pygame.mouse.get_pos()
            
            if oyun_durumu == "CINSIYET_SEC":
                if erkek_butonu.tiklandi_mi(fare_x, fare_y):
                    oyuncu_cinsiyet = "erkek"
                    oyun_durumu = "MENU"
                elif kadin_butonu.tiklandi_mi(fare_x, fare_y):
                    oyuncu_cinsiyet = "kadin"
                    oyun_durumu = "MENU"

            elif oyun_durumu == "MENU":
                if savasci_sec_butonu.tiklandi_mi(fare_x, fare_y):
                    resim_adi = f"assets/savasci_{oyuncu_cinsiyet}.png"
                    kahraman = Savasci(oyuncu_ismi, 200, 280, 800, 550, resim_adi)
                    oyun_durumu = "SAVAS"
                    
                elif buyucu_sec_butonu.tiklandi_mi(fare_x, fare_y):
                    resim_adi = f"assets/buyucu_{oyuncu_cinsiyet}.png"
                    kahraman = Buyucu(oyuncu_ismi, 200, 280, 800, 550, resim_adi)
                    oyun_durumu = "SAVAS"
                
                elif liderlik_butonu.tiklandi_mi(fare_x, fare_y):
                    en_iyi_skorlar = skorlari_getir()
                    oyun_durumu = "LIDERLIK_TABLOSU"

            elif oyun_durumu == "LIDERLIK_TABLOSU":
                if geri_butonu.tiklandi_mi(fare_x, fare_y):
                    oyun_durumu = "MENU"

            elif oyun_durumu == "SAVAS":
                if kahraman and dusman and sira_bizde == True and kahraman.mevcut_can > 0 and dusman.mevcut_can > 0:
                    
                    if hamle_yapildi == False:
                        if isinstance(kahraman, Buyucu):
                            if ates_butonu.tiklandi_mi(fare_x, fare_y):
                                savas_mesaji = kahraman.ates_topu(dusman)
                                hamle_yapildi = True
                            elif asa_butonu.tiklandi_mi(fare_x, fare_y):
                                savas_mesaji = kahraman.saldir(dusman)
                                hamle_yapildi = True
                            elif odaklan_butonu.tiklandi_mi(fare_x, fare_y):
                                savas_mesaji = kahraman.mana_topla()
                                hamle_yapildi = True

                        elif isinstance(kahraman, Savasci):
                            if kilic_butonu.tiklandi_mi(fare_x, fare_y):
                                savas_mesaji = kahraman.saldir(dusman)
                                hamle_yapildi = True
                            elif agir_darbe_butonu.tiklandi_mi(fare_x, fare_y):
                                savas_mesaji = kahraman.agir_darbe(dusman)
                                hamle_yapildi = True
                            elif odaklan_butonu.tiklandi_mi(fare_x, fare_y):
                                savas_mesaji = kahraman.odaklan()
                                hamle_yapildi = True

                        if savunma_butonu.tiklandi_mi(fare_x, fare_y):
                            savas_mesaji = kahraman.savunma_yap()
                            hamle_yapildi = True
                            
                        elif iksir_butonu.tiklandi_mi(fare_x, fare_y):
                            basarili, mesaj = kahraman.iksir_ic()
                            savas_mesaji = mesaj
                            if basarili == True:
                                hamle_yapildi = True        

                    if turu_bitir_butonu.tiklandi_mi(fare_x, fare_y):
                        if hamle_yapildi == True:
                            sira_bizde = False
                            hamle_yapildi = False
                            if dusman.mevcut_can > 0:
                                savas_mesaji = dusman.saldir(kahraman)
                            
                            kahraman.savunma = False
                            sira_bizde = True
                        else:
                            savas_mesaji = "Önce bir hamle seçmelisin!"

    if oyun_durumu == "SAVAS":
        if kahraman.mevcut_can <= 0:
            skor_kaydet(oyuncu_ismi, skor)
            oyun_durumu = "OYUN_BITTI"
            
        elif dusman.mevcut_can <= 0:
            skor += 1
            savas_mesaji = f"TEBRİKLER! Daha güçlü bir Goblin yaklaşıyor... (Skor: {skor})"
            yeni_max_can = 100 + (skor * 10) 
            
            dusman = Karakter("Goblin", 850, 280, 1000, 50, "assets/goblin.png")
            dusman.max_can = yeni_max_can
            dusman.mevcut_can = yeni_max_can
            dusman.zirh_sinifi = 10

            if kahraman.iksir_sayisi < 3:
                kahraman.iksir_sayisi += 1
                savas_mesaji += " (+1 İksir buldun!)"

            hamle_yapildi = False
            sira_bizde = True

    # --- ÇİZİM VE EKRAN ---
    ekran.fill((0, 0, 0))
    
    if oyun_durumu == "ISIM_GIRME":
        soru_baslik = buyuk_font.render("KAHRAMANININ ADI NEDİR?", True, (255, 255, 255))
        ekran.blit(soru_baslik, (450, 200))
        su_anki_zaman = pygame.time.get_ticks()
        if su_anki_zaman % 1000 < 500:
            ekrandaki_isim = oyuncu_ismi + "_" 
        else:
            ekrandaki_isim = oyuncu_ismi + " "

        isim_gorseli = buyuk_font.render(ekrandaki_isim, True, (0, 255, 0))
        ekran.blit(isim_gorseli, (550, 300))
        
        uyari_yazisi = font.render("(İsmini yaz ve ENTER tuşuna bas)", True, (150, 150, 150))
        ekran.blit(uyari_yazisi, (480, 400))

    elif oyun_durumu == "CINSIYET_SEC":
        baslik = buyuk_font.render("CİNSİYETİNİ SEÇ", True, (255, 255, 255))
        ekran.blit(baslik, (500, 150))
        erkek_butonu.ciz(ekran, font)
        kadin_butonu.ciz(ekran, font)

    elif oyun_durumu == "MENU":
        baslik = buyuk_font.render("KAHRAMANINI SEÇ", True, (255, 255, 255))
        ekran.blit(baslik, (500, 150))
        savasci_sec_butonu.ciz(ekran, font)
        buyucu_sec_butonu.ciz(ekran, font)
        liderlik_butonu.ciz(ekran, font)

    elif oyun_durumu == "LIDERLIK_TABLOSU":
        if arkaplan_gorsel:
            ekran.blit(arkaplan_gorsel, (0, 0))
        
        panel = pygame.Surface((600, 500))
        panel.set_alpha(200)
        panel.fill((0, 0, 0))
        ekran.blit(panel, (340, 50))

        baslik = buyuk_font.render("--- EN İYİ KAHRAMANLAR ---", True, (255, 215, 0))
        ekran.blit(baslik, (420, 80))

        y_koordinati = 180

        for i, veri in enumerate(en_iyi_skorlar):
            isim = veri[0]
            skoru = veri[1]
            skor_metni = f"{i+1}. {isim} - {skoru} Goblin"
            yazi_gorseli = buyuk_font.render(skor_metni, True, (255, 255, 255))
            ekran.blit(yazi_gorseli, (480, y_koordinati))
            y_koordinati += 60

        if len(en_iyi_skorlar) == 0:
            bos_metin = font.render("Henüz kimse oynamadı...", True, (150, 150, 150))
            ekran.blit(bos_metin, (520, 200))

        geri_butonu.ciz(ekran, font)

    elif oyun_durumu == "SAVAS":
        if arkaplan_gorsel:
            ekran.blit(arkaplan_gorsel, (0, 0))
                
        panel_kutusu = pygame.Rect(30, 500, 1220, 200)
        pygame.draw.rect(ekran, (0, 0, 120), panel_kutusu)
        pygame.draw.rect(ekran, (255, 255, 255), panel_kutusu, 3)
        
        if kahraman: kahraman.ciz(ekran, font)
        if dusman: dusman.ciz(ekran, font)

        mesaj_gorseli = buyuk_font.render(savas_mesaji, True, (255, 215, 0))
        mesaj_kutusu = mesaj_gorseli.get_rect(center=(GENISLIK // 2, 100))
        ekran.blit(mesaj_gorseli, mesaj_kutusu)

        isim_yazisi = font.render(kahraman.isim, True, (255, 255, 0))
        ekran.blit(isim_yazisi, (450, 520))
        
        can_yazisi = buyuk_font.render(f"Can: {kahraman.mevcut_can}/{kahraman.max_can}", True, (255,255,255))
        ekran.blit(can_yazisi, (450, 560))
        
        if isinstance(kahraman, Buyucu):
            mana_yazisi = buyuk_font.render(f"Mana: {kahraman.mevcut_mana}/{kahraman.max_mana}", True, (0, 180, 255))
            ekran.blit(mana_yazisi, (450, 610))
            
            ates_butonu.ciz(ekran, font)
            asa_butonu.ciz(ekran, font)
            odaklan_butonu.ciz(ekran, font)

        elif isinstance(kahraman, Savasci):
            kilic_butonu.ciz(ekran, font)
            agir_darbe_butonu.ciz(ekran, font)
            odaklan_butonu.ciz(ekran, font)
 
        savunma_butonu.ciz(ekran, font)
        iksir_butonu.yazi = f"İksir ({kahraman.iksir_sayisi})"
        iksir_butonu.ciz(ekran, font)
 
        dusman_isim_yazisi = font.render(dusman.isim, True, (255, 50, 50))
        ekran.blit(dusman_isim_yazisi, (800, 520))
        
        dusman_can_yazisi = buyuk_font.render(f"Can: {dusman.mevcut_can}/{dusman.max_can}", True, (255, 255, 255))
        ekran.blit(dusman_can_yazisi, (800, 560))

        turu_bitir_butonu.ciz(ekran, font)

    elif oyun_durumu == "OYUN_BITTI":
        bitis_baslik = buyuk_font.render("ÖLDÜN!", True, (255, 0, 0))
        ekran.blit(bitis_baslik, (580, 300))
        
        skor_yazisi = font.render(f"Kahraman {oyuncu_ismi}, toplam {skor} Goblin yendi.", True, (255, 255, 255))
        ekran.blit(skor_yazisi, (450, 380))
        
        uyari = font.render("(Oyundan çıkmak için pencereyi kapatabilirsiniz)", True, (150, 150, 150))
        ekran.blit(uyari, (420, 450))

    pygame.display.update()
    saat.tick(FPS)

