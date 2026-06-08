import pygame

class Buton:
    def __init__(self, x, y, genislik, yukseklik, yazi, renk):
        self.kutu = pygame.Rect(x, y, genislik, yukseklik)
        self.yazi = yazi
        self.renk = renk
    
    def ciz(self, ekran_yuzeyi, font_nesnesi):
        fare_x, fare_y = pygame.mouse.get_pos()

        if self.kutu.collidepoint(fare_x, fare_y):
            guncel_renk = (min(self.renk[0] + 40, 255), min(self.renk[1] + 40, 255), min(self.renk[2] + 40, 255))
        else:
            guncel_renk = self.renk

        pygame.draw.rect(ekran_yuzeyi, guncel_renk, self.kutu)
        pygame.draw.rect(ekran_yuzeyi, (255, 255, 255), self.kutu, 2) 
        
        yazi_gorseli = font_nesnesi.render(self.yazi, True, (255, 255, 255))
        yazi_kutu = yazi_gorseli.get_rect(center=self.kutu.center)
        ekran_yuzeyi.blit(yazi_gorseli, yazi_kutu)

    def tiklandi_mi(self, fare_x, fare_y):
        if self.kutu.collidepoint(fare_x, fare_y):
            return True
        return False