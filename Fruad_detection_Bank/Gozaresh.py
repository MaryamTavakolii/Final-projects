






from Data_Hesab import *


def Gozaresh_Hesab():

    print("-----Gozareshe Hesab-----")

    print("Tedad bardasht ha:", len(Bardashtha))
    print("Tedad variz ha:", len(Varizha))

    tedad_adi = 0
    tedad_mashkook = 0

    for i in range(len(Vaziat_Bardasht)):

        if Vaziat_Bardasht[i] == "Adi":
            tedad_adi += 1
        else:
            tedad_mashkook += 1

    print("Bardasht haye adi:", tedad_adi)
    print("Bardasht haye mashkook:", tedad_mashkook)

    tedad_adi = 0
    tedad_mashkook = 0

    for i in range(len(Vaziat_Variz)):

        if Vaziat_Variz[i] == "Adi":
            tedad_adi += 1
        else:
            tedad_mashkook += 1

    print("Variz haye adi:", tedad_adi)
    print("Variz haye mashkook:", tedad_mashkook)

    print("--------------------------------")  