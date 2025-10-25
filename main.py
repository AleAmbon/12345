# =========================================================
# 🎵  Lagu Terminal Warna - Versi Tempo Sedang 🎵
# =========================================================

import time
import os
import sys
from colorama import Fore, Style, init
from itertools import cycle

# Inisialisasi colorama
init(autoreset=True)

# Fungsi membersihkan layar
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Efek ketik huruf demi huruf
def ketik(teks, warna, delay=0.07):  # sebelumnya 0.10 → sekarang 0.07 (lebih cepat dikit)
    for huruf in teks:
        sys.stdout.write(warna + huruf + Style.RESET_ALL)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Fungsi membaca lirik dari file
def baca_lirik(file):
    with open(file, "r", encoding="utf-8") as f:
        return [baris.strip() for baris in f.readlines() if baris.strip()]

# Program utama
def main():
    clear()
    print(Fore.CYAN + "🎧✨ SELAMAT DATANG DI ✨🎧")
    print(Fore.MAGENTA + "╔════════════════════════════════╗")
    print(Fore.MAGENTA + "║     LAGU TERMINAL IKHI. 🎶     ║")
    print(Fore.MAGENTA + "╚════════════════════════════════╝\n" + Style.RESET_ALL)
    time.sleep(1.2)

    # Baca lirik dari file
    lirik = baca_lirik("lirik.txt")

    # Warna bergantian
    warna_cycle = cycle([
        Fore.YELLOW, Fore.GREEN, Fore.CYAN,
        Fore.MAGENTA, Fore.LIGHTRED_EX, Fore.LIGHTBLUE_EX
    ])

    # Tampilkan lirik
    for baris in lirik:
        warna = next(warna_cycle)
        ketik(baris, warna, delay=0.15)  # ketik sedikit lebih cepat
        time.sleep(0.5)                  # jeda antar baris dikurangi dari 0.12 → 0.11

    print(Fore.LIGHTBLUE_EX + "\n🎶 Lagu selesai. Terima kasih sudah mendengarkan  🎶")
    print(Fore.LIGHTBLACK_EX + "Program by: Terminal Musik Studio 💫")
    print(Style.RESET_ALL)

# Jalankan
if __name__ == "__main__":
    main()
