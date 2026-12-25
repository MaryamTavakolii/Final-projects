





from Data_Hesab import *


def Sabt_Variz(mablaq_jadid):

    if len(Varizaye_Mamool) == 0:

        print("Avalin variz hesab ast.")
        print("Variz adi ast.")

        Varizha.append(mablaq_jadid)
        Vaziat_Variz.append("Adi")
        Varizaye_Mamool.append(mablaq_jadid)

    else:

        miangin = int(sum(Varizaye_Mamool) / len(Varizaye_Mamool))

        print("Miangine variz haye ghabli:", miangin)
        print("Hade hoshdar:", miangin * 3)

        if mablaq_jadid >= miangin * 3:

            print("\nALERT!")
            print("Varize mashkok!")
            print("Mablagh:", mablaq_jadid)

            Varizha.append(mablaq_jadid)
            Vaziat_Variz.append("Mashkook")

        else:

            print("Variz adi ast.")

            Varizha.append(mablaq_jadid)
            Vaziat_Variz.append("Adi")
            Varizaye_Mamool.append(mablaq_jadid)