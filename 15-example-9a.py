
def IkiSayininToplami():
    sayi1 = int(input("Birinci sayıyı girin: "))
    sayi2 = int(input("İkinci sayıyı girin: "))
    toplam = sayi1 + sayi2
    print("Toplam:", toplam)

IkiSayininToplami()


def CiftTekMi():
    sayi = int(input("Bir sayıyı girin: "))
    if sayi % 2 == 0:
        print(sayi,"çift sayıdır.")
    else:
        print(sayi,"tek sayıdır.")

CiftTekMi()


def Merhabalar(isim):
    print("Merhaba",isim)

isim = input("İsminizi girin: ")
Merhabalar(isim)
