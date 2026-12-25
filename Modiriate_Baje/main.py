





from gozaresh_baje import Gozaresh_Bajeha
from shabih_saz import Shabih_Saz


while True:
    menu_bank=input("wellcome!\n1.moshahede shabih saz\n2.gozareshe baje ha\n3.exit\ngozine:")
    match menu_bank:

        case "1":
            Shabih_Saz()
           

        case "2":
            Gozaresh_Bajeha()

        case "3":
            print("be omide didar!")
            break

        case _:
            print("Gozine namotabar ast!")