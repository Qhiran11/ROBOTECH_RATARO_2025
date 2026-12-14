import time
import pygame
from drawing import draw_text
import sys
import os


pygame.init()
screen = pygame.display.set_mode((840, 420)) # Ukuran screen disesuaikan
pygame.display.set_caption("Rataro Games    |     Divi KRSTI Robotech Tadulako")



def resource_path(relative_path):
    """ Mendapatkan path absolut ke sumber daya, bekerja untuk dev dan untuk PyInstaller """
    try:
        # PyInstaller membuat folder temp dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


font_path = resource_path("consola.ttf")

LANDMARK_NAMES = ["00 HIDUNG", "01 MATA_KIRI_DALAM", "02 MATA_KIRI", "03 MATA_KIRI_LUAR", "04 MATA_KANAN_DALAM",
                  "05 MATA_KANAN", "06 MATA_KANAN_LUAR", "07 TELINGA_KIRI", "08 TELINGA_KANAN", "09 MULUT_KIRI",
                  "10 MULUT_KANAN", "11 BAHU_KIRI", "12 BAHU_KANAN", "13 SIKU_KIRI", "14 SIKU_KANAN",
                  "15 PERGELANGAN_TANGAN_KIRI", "16 PERGELANGAN_TANGAN_KANAN", "17 KELINGKING_KIRI",
                  "18 KELINGKING_KANAN", "19 TELUNJUK_KIRI", "20 TELUNJUK_KANAN", "21 JEMPOL_KIRI", "22 JEMPOL_KANAN",
                  "23 PINGGUL_KIRI", "24 PINGGUL_KANAN", "25 LUTUT_KIRI", "26 LUTUT_KANAN", "27 PERGELANGAN_KAKI_KIRI",
                  "28 PERGELANGAN_KAKI_KANAN", "29 TUMIT_KIRI", "30 TUMIT_KANAN", "31 JARI_TELUNJUK_KAKI_KIRI",
                  "32 JARI_TELUNJUK_KAKI_KANAN"]

pygame.init()
pygame.font.init()
FONT_BESAR = pygame.font.Font(font_path, 20)
FONT = pygame.font.Font(font_path, 10)

# --- LANGKAH 1: Muat Gambar Background ---
# Ganti 'nama_background.jpg' dengan nama file gambar Anda.
try:
    # .convert() mengoptimalkan gambar agar lebih cepat ditampilkan
    background_image = pygame.image.load('Picture1.png').convert()
    # Opsional: Sesuaikan ukuran gambar dengan ukuran layar
    background_image = pygame.transform.scale(background_image, (840, 420))
except pygame.error as e:
    # Jika gambar tidak ditemukan, gunakan background hitam saja
    background_image = False

warna = (135, 134, 51)

def welcome2():
    # if background_image:
    # screen.blit(background_image, (0, 0))
    # else:
        # Fallback jika gambar gagal dimuat
    screen.fill((0, 0, 0))  # Latar belakang hitam
    draw_text(screen, "    ██╗    ██╗ ███████╗ ██╗       ██████╗  ██████╗  ███╗   ███╗ ███████╗", FONT_BESAR,
              warna, 800 / 2, 60)
    time.sleep(0.3)
    pygame.display.flip()
    draw_text(screen, "    ██║    ██║ ██╔════╝ ██║      ██╔════╝ ██╔═══██╗ ████╗ ████║ ██╔════╝", FONT_BESAR,
              warna, 800 / 2, 85)
    time.sleep(0.3)
    pygame.display.flip()
    draw_text(screen, "    ██║ █╗ ██║ █████╗   ██║      ██║      ██║   ██║ ██╔████╔██║ █████╗  ", FONT_BESAR,
              warna, 800 / 2, 110)
    time.sleep(0.3)
    pygame.display.flip()
    draw_text(screen, "    ██║███╗██║ ██╔══╝   ██║      ██║      ██║   ██║ ██║╚██╔╝██║ ██╔══╝  ", FONT_BESAR,
              warna, 800 / 2, 135)
    time.sleep(0.3)
    pygame.display.flip()
    draw_text(screen, "    ╚███╔███╔╝ ███████╗ ███████╗ ╚██████╗ ╚██████╔╝ ██║ ╚═╝ ██║ ███████╗", FONT_BESAR,
              warna, 800 / 2, 160)
    time.sleep(0.3)
    pygame.display.flip()
    draw_text(screen, "     ╚══╝╚══╝  ╚══════╝ ╚══════╝  ╚═════╝  ╚═════╝  ╚═╝     ╚═╝ ╚══════╝", FONT_BESAR,
              warna, 800 / 2, 185)
    nama(screen)
    time.sleep(0.3)
    pygame.display.flip()
    screen.fill((0, 0, 0))
    nama(screen)
    time.sleep(1)
    draw_text(screen, "██████╗ ", FONT_BESAR, warna, 840 / 2, 60)
    draw_text(screen, "╚════██╗", FONT_BESAR, warna, 840 / 2, 85)
    draw_text(screen, " █████╔╝", FONT_BESAR, warna, 840 / 2, 110)
    draw_text(screen, " ╚═══██╗", FONT_BESAR, warna, 840 / 2, 135)
    draw_text(screen, "██████╔╝", FONT_BESAR, warna, 840 / 2, 160)
    draw_text(screen, "╚═════╝ ", FONT_BESAR, warna, 840 / 2, 185)
    pygame.display.flip()
    time.sleep(1)
    screen.fill((0, 0, 0))
    nama(screen)
    draw_text(screen, "██████╗ ", FONT_BESAR, warna, 840 / 2, 60)
    draw_text(screen, "╚════██╗", FONT_BESAR, warna, 840 / 2, 85)
    draw_text(screen, " █████╔╝", FONT_BESAR, warna, 840 / 2, 110)
    draw_text(screen, "██╔═══╝ ", FONT_BESAR, warna, 840 / 2, 135)
    draw_text(screen, "███████╗", FONT_BESAR, warna, 840 / 2, 160)
    draw_text(screen, "╚══════╝", FONT_BESAR, warna, 840 / 2, 185)

    pygame.display.flip()
    time.sleep(1)

    screen.fill((0, 0, 0))
    nama(screen)
    draw_text(screen, " ██╗", FONT_BESAR, warna, 840 / 2, 60)
    draw_text(screen, "███║", FONT_BESAR, warna, 840 / 2, 85)
    draw_text(screen, "╚██║", FONT_BESAR, warna, 840 / 2, 110)
    draw_text(screen, " ██║", FONT_BESAR, warna, 840 / 2, 135)
    draw_text(screen, " ██║", FONT_BESAR, warna, 840 / 2, 160)
    draw_text(screen, " ╚═╝", FONT_BESAR, warna, 840 / 2, 185)

    pygame.display.flip()
    time.sleep(1)

    screen.fill((0, 0, 0))
    nama(screen)
    draw_text(screen, " ██████╗  ██████╗ ", FONT_BESAR, warna, 840 / 2, 60)
    draw_text(screen, "██╔════╝ ██╔═══██╗", FONT_BESAR, warna, 840 / 2, 85)
    draw_text(screen, "██║  ███╗██║   ██║", FONT_BESAR, warna, 840 / 2, 110)
    draw_text(screen, "██║   ██║██║   ██║", FONT_BESAR, warna, 840 / 2, 135)
    draw_text(screen, "╚██████╔╝╚██████╔╝", FONT_BESAR, warna, 840 / 2, 160)
    draw_text(screen, " ╚═════╝  ╚═════╝ ", FONT_BESAR, warna, 840 / 2, 185)

    pygame.display.flip()
    time.sleep(1)

    screen.fill((0, 0, 0))
    time.sleep(1)
    pygame.quit()


def nama(screen):
    draw_text(screen,
              "=======================================================================================================================================",
              FONT, warna, 840 / 2, 185 + 48)
    draw_text(screen,
              "=======================================================================================================================================",
              FONT, warna, 840 / 2, 185 + 60)
    draw_text(screen,
              "██████╗  █████╗ ████████╗ █████╗ ██████╗  ██████╗      ██████╗  █████╗ ███╗   ███╗███████╗███████╗",
              FONT, warna, 840 / 2, 185 + 95)
    draw_text(screen,
              "██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗██╔══██╗██╔═══██╗    ██╔════╝ ██╔══██╗████╗ ████║██╔════╝██╔════╝",
              FONT, warna, 840 / 2, 185 + 95 + (12 * 1))
    draw_text(screen,
              "██████╔╝███████║   ██║   ███████║██████╔╝██║   ██║    ██║  ███╗███████║██╔████╔██║█████╗  ███████╗",
              FONT, warna, 840 / 2, 185 + 95 + (12 * 2))
    draw_text(screen,
              "██╔══██╗██╔══██║   ██║   ██╔══██║██╔══██╗██║   ██║    ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝  ╚════██║",
              FONT, warna, 840 / 2, 185 + 95 + (12 * 3))
    draw_text(screen,
              "██║  ██║██║  ██║   ██║   ██║  ██║██║  ██║╚██████╔╝    ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗███████║",
              FONT, warna, 840 / 2, 185 + 95 + (12 * 4))
    draw_text(screen,
              "╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝      ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝╚══════╝",
              FONT, warna, 840 / 2, 185 + 95 + (12 * 5))
"""
██████╗ 
╚════██╗
 █████╔╝
 ╚═══██╗
██████╔╝
╚═════╝ 

██████╗ 
╚════██╗
 █████╔╝
██╔═══╝ 
███████╗
╚══════╝

 ██╗    
███║    
╚██║    
 ██║    
 ██║    
 ╚═╝    
 ██████╗  ██████╗ 
██╔════╝ ██╔═══██╗
██║  ███╗██║   ██║
██║   ██║██║   ██║
╚██████╔╝╚██████╔╝
 ╚═════╝  ╚═════╝ 


██████╗  ██████╗ ██████╗  ██████╗ ████████╗    ████████╗ █████╗ ██████╗ ██╗     ██████╗  █████╗ ███╗   ███╗███████╗███████╗
██╔══██╗██╔═══██╗██╔══██╗██╔═══██╗╚══██╔══╝    ╚══██╔══╝██╔══██╗██╔══██╗██║    ██╔════╝ ██╔══██╗████╗ ████║██╔════╝██╔════╝
██████╔╝██║   ██║██████╔╝██║   ██║   ██║          ██║   ███████║██████╔╝██║    ██║  ███╗███████║██╔████╔██║█████╗  ███████╗
██╔══██╗██║   ██║██╔══██╗██║   ██║   ██║          ██║   ██╔══██║██╔══██╗██║    ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝  ╚════██║
██║  ██║╚██████╔╝██████╔╝╚██████╔╝   ██║          ██║   ██║  ██║██║  ██║██║    ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗███████║
╚═╝  ╚═╝ ╚═════╝ ╚═════╝  ╚═════╝    ╚═╝          ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝╚══════╝





██████╗  █████╗ ████████╗ █████╗ ██████╗  ██████╗      ██████╗  █████╗ ███╗   ███╗███████╗███████╗
██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗██╔══██╗██╔═══██╗    ██╔════╝ ██╔══██╗████╗ ████║██╔════╝██╔════╝
██████╔╝███████║   ██║   ███████║██████╔╝██║   ██║    ██║  ███╗███████║██╔████╔██║█████╗  ███████╗
██╔══██╗██╔══██║   ██║   ██╔══██║██╔══██╗██║   ██║    ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝  ╚════██║
██║  ██║██║  ██║   ██║   ██║  ██║██║  ██║╚██████╔╝    ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗███████║
╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝      ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝╚══════╝
                                                  
      
      
      
      
      
      

"""