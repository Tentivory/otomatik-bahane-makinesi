#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Otomatik Bahane Makinesi v1.0
Her duruma uygun, tamamen saçma ama ciddi görünen bahaneler üretir.
"""

import random
import time

bahaneler = [
    "Kuantum dolaşıklığı yüzünden alarmım öteki boyutta çaldı.",
    "Kedim felsefi bir kriz geçirdi, onunla konuşmak zorunda kaldım.",
    "Yerçekimi bugün biraz fazla çalıştı, yataktan çıkamadım.",
    "Bilgisayarım kendi kendini güncellemeye karar verdi ve 3 saat sürdü.",
    "Komşunun papağanı sürekli 'geç kaldın' diye bağırıyordu, sinir oldum.",
    "Einstein'in görelilik teorisi yüzünden zaman benim için yavaş aktı.",
    "Kahve makinem sendikaya üye oldu, grevde.",
    "Ayın yerçekimi bugün çok güçlüydü, ayağım yerden kalkmadı.",
    "Rüyamda önemli bir toplantı vardı, onu bitirmek zorundaydım.",
    "WiFi şifresini unuttum, şifre '123456' idi ama yinede unuttum."
]

def bahane_uret():
    print("Bahane üretiliyor... Lütfen bekleyin, bu ciddi bir işlem.")
    time.sleep(random.uniform(1.5, 3.5))
    secilen = random.choice(bahaneler)
    print(f"\n🎯 Resmi Bahane: {secilen}")
    print("Bu bahane %100 bilimsel olarak kanıtlanmıştır (kanıtlanmamıştır).")

if __name__ == "__main__":
    print("=== OTOMATİK BAHANE MAKİNESİ ===")
    print("Geç kaldınız mı? İş yapmadınız mı? Endişelenmeyin.")
    while True:
        input("\nYeni bahane için ENTER'a basın (veya Ctrl+C ile çıkın)... ")
        bahane_uret()
