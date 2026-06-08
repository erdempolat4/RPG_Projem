import pygame
import random
import math

class Karakter:
    def __init__(self, isim, x, y, arayuz_x, arayuz_y, resim_adi):
        self.isim = isim
        self.max_can = 100
        self.mevcut_can = 100
        self.zirh_sinifi = 12
        self.iksir_sayisi = 3
        self.savunma = False
        self.odaklandi = False
        try:
            self.gorsel = pygame.image.load(resim_adi)
            self.gorsel = pygame.transform.scale(self.gorsel, (180, 180))
            self.kutu = self.gorsel.get_rect(topleft=(x, y))
        except pygame.error:
            self.gorsel = None
            self.kutu = pygame.Rect(x, y, 180, 180)

        self.arayuz_x = arayuz_x
        self.arayuz_y = arayuz_y

    def ciz(self, ekran_yuzeyi, font_nesnesi):
        zaman = pygame.time.get_ticks()
        hareket_y = math.sin(zaman / 300.0) * 5 
        gecici_kutu = self.kutu.copy()
        gecici_kutu.y += hareket_y

        if self.gorsel:
            ekran_yuzeyi.blit(self.gorsel, gecici_kutu) 
        else:
            pygame.draw.rect(ekran_yuzeyi, (200, 200, 200), gecici_kutu)

    def saldir(self, hedef):
        mesaj = ""
        vurus_zari = random.randint(1, 20)

        if self.odaklandi == True:
            vurus_zari += 6
            self.odaklandi = False

        if vurus_zari >= hedef.zirh_sinifi:
            hasar_zari = random.randint(1, 10) + 5
            if vurus_zari >= 20:
                hasar_zari *= 2
                mesaj = f"KRİTİK VURUŞ! {self.isim}, {hedef.isim}'e {hasar_zari} hasar verdi."
            else:
                mesaj = f"{self.isim} vurdu! {hedef.isim} {hasar_zari} hasar aldı."

            if hedef.savunma == True:
                hasar_zari = hasar_zari // 2 
                mesaj += f" (Savunuldu! yarı hasar: {hasar_zari})"
            hedef.mevcut_can -= hasar_zari

            if hedef.mevcut_can <= 0:
                hedef.mevcut_can = 0
                mesaj = f"{hedef.isim} öldü!"
        else:
            mesaj = f"ISKA! {self.isim}'in saldırısı boşa gitti."
        return mesaj
    
    def iksir_ic(self):
        if self.iksir_sayisi > 0:
            self.mevcut_can += 50
            if self.mevcut_can > self.max_can:
                self.mevcut_can = self.max_can
            self.iksir_sayisi -= 1
            return True, f"{self.isim} iksir içtin! (+50 Can)"
        else:
            return False, "İksirin kalmadı!"

    def savunma_yap(self):
        self.savunma = True
        return f"{self.isim} kalkanını kaldırdı! Hasar yarıya inecek."


class Buyucu(Karakter):
    def __init__(self, isim, x, y, arayuz_x, arayuz_y, resim_adi):
        super().__init__(isim, x, y, arayuz_x, arayuz_y, resim_adi)
        self.max_mana = 100
        self.mevcut_mana = 100

    def ates_topu(self, hedef):
        mesaj = ""
        if self.mevcut_mana >= 20:
           self.mevcut_mana -= 20
           vurus_zari = random.randint(1, 20)
           if vurus_zari >= hedef.zirh_sinifi:
               hasar = random.randint(1, 10) + random.randint(1, 10) + 10
               if vurus_zari >= 20:
                   hasar *= 2
                   mesaj = f"KRİTİK VURUŞ! {hedef.isim} {hasar} hasar aldı."
               else:
                   mesaj = f"Ateş Topu! {hedef.isim}'e {hasar} hasar verdin."
                
               hedef.mevcut_can -= hasar
               if hedef.mevcut_can <= 0:
                   hedef.mevcut_can = 0
                   mesaj = f"ZAFER! {hedef.isim} küle dönüştü."
           else:
               mesaj = f"ISKA! Ateş Topu hedefi vuramadı."
        else:
            mesaj = f"YETERSİZ MANA! Büyü yapılamadı."
        return mesaj

    def mana_topla(self):
        self.mevcut_mana += 40
        if self.mevcut_mana > self.max_mana:
            self.mevcut_mana = self.max_mana
        return f"{self.isim} odaklandı ve manasını yeniledi!"


class Savasci(Karakter):
    def __init__(self, isim, x, y, arayuz_x, arayuz_y, resim_adi):
        super().__init__(isim, x, y, arayuz_x, arayuz_y, resim_adi)
        self.max_can = 150
        self.mevcut_can = 150
        self.zirh_sinifi = 15
        self.saldiri_gucu = 25
        self.odaklandi = False

    def odaklan(self):
        self.odaklandi = True
        return f"{self.isim} duruşunu düzeltti! Sonraki saldırı +6 isabetli olacak."

    def agir_darbe(self, hedef):
        mesaj = ""
        vurus_zari = random.randint(1, 20) - 2 

        if self.odaklandi == True:
            vurus_zari += 6
            self.odaklandi = False

        if vurus_zari >= hedef.zirh_sinifi:
            hasar = random.randint(1, 12) + random.randint(1, 12) + 15
            mesaj = f"AĞIR DARBE! {self.isim}, {hedef.isim}'e {hasar} hasar vurdu!"
            hedef.mevcut_can -= hasar
            
            if hedef.mevcut_can <= 0:
                hedef.mevcut_can = 0
                mesaj = f"PARAMPARÇA! {hedef.isim} yok edildi."
        else:
            mesaj = f"ISKA! Ağır darbe savuşturuldu. (-2 İsabet cezası)"
        return mesaj