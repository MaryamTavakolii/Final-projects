





from Variz import *


def Variz_Jadid():

    mablaq = input("Mablaqe variz ra vared konid: ")

    if mablaq.isdigit() and int(mablaq) > 0:

        Sabt_Variz(int(mablaq))

    else:

        print("Error!")
        print("Mablaqe variz ra dorost vared konid!")