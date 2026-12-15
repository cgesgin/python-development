
def IkiSayininToplami():
    sayi1 = int(input("Birinci sayiyi giriniz: "))
    sayi2 = int(input("Ikinci sayiyi giriniz: "))
    toplam = sayi1 + sayi2
    print("Iki sayinin toplami:", toplam)

IkiSayininToplami()

def TekMiCiftMi():
    sayi = int(input("Bir sayi giriniz: "))
    if sayi % 2 == 0:
        print(sayi, "cifttir.")
    else:
        print(sayi, "tektir.")

TekMiCiftMi()


def Merhabalar(isim):
    print("Merhaba", isim)

isim = input("Isminizi giriniz: ")
Merhabalar(isim)
