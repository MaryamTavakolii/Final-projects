





from Data_Hesab import*


def Sabt_Bardasht(mablaq_jadid):
    miangin=int(sum(Mablaqhaye_Mamool)/len(Mablaqhaye_Mamool))
    print("Miangine bardasht haye ghabli:",miangin)
    print("Hade hoshdar:",miangin*3)

    if mablaq_jadid>=miangin*3:
        print("ALERT!\nTarakoneshe mashkok\nmablaqe bardasht:",mablaq_jadid)
        Bardashtha.append(mablaq_jadid)
        Vaziat_Bardasht.append("mashkook")
    else:
        print("Tarakoneshe adi!")
        Bardashtha.append(mablaq_jadid)
        Vaziat_Bardasht.append("Adi")
        Mablaqhaye_Mamool.append(mablaq_jadid)