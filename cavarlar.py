import random

print("Canavarlar oyununa hoş geldin!!!!!!!!!")
print("Oyun amacı: ekranda çıkan canavarlarla ya savaş ya kaç ama her türlü canın gitme ihtimali var ve doğru karar ver!")
print("Canavarlar: ejderya = 10 saldırı gücü ")
print("buz kapan = 80 saldırı gücü ")
print("kurt adam = 20 saldırı gücü ")

can = 100  # oyuncunun canı (oyun boyunca aynı kalır)

while True:
    canavarlar = ("kurt adam", "buz kapan", "ejderya")
    secilen_canavar = random.choice(canavarlar)
    print(f"\nŞimdiki canavarın: {secilen_canavar}")

    oyuncu = input("Kaçacak mısın? Savaşacak mısın?(savaş yada kaç yaz): ").lower()

    # canavar bilgileri
    if secilen_canavar == "kurt adam":
        saldiri_gucu = 20
    elif secilen_canavar == "ejderya":
        saldiri_gucu = 10
    elif secilen_canavar == "buz kapan":
        saldiri_gucu = 80

    # KAÇMA DURUMU
    if oyuncu == "kaç":
        sans = random.randint(1, 100)
        if sans <= 60:
            print(f"Tebrikler! Kaçmayı başardın. Canın: {can}")
        else:
            can -= saldiri_gucu
            print(f"Kaçamadın! {secilen_canavar} sana vurdu. Canın: {can}")

    # SAVAŞ DURUMU
    elif oyuncu == "savaş":
        sans = random.randint(1, 100)
        if sans <= 70:
            can += 10   # 🔥 burası eklendi!
            print(f"Canavarı yendin! ({secilen_canavar}) yok edildi 💪")
            print(f"Savaştan galip çıktın, canın 10 arttı! Yeni canın: {can}")
        else:
            can -= saldiri_gucu
            print(f"Kaybettin! {secilen_canavar} sana vurdu. Canın: {can}")

    else:
        print("Geçersiz seçim yaptın. Sadece 'kaç' veya 'savaş' yaz.")

    # CAN BİTİNCE
    if can <= 0:
        print("Canın bitti 😵 Oyun sona erdi.")
        break

    # DEVAM ETME SEÇENEĞİ
    devam = input("Devam etmek istiyor musun? (evet/hayır): ").lower()
    if devam == "hayır":
        print("Oyun bitti. Görüşürüz kanka 👋")
        break