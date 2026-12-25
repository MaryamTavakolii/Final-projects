





from os import system

from Etelaate_Karbar import*
from Bardasht import*
from Variz import*
from Sabte_Bardasht import*
from Sabte_Variz import*
from Tarikhche_bardashti import*
from Tarikhche_varizi import*
from Gozaresh import*
from Data_Hesab import*





        
while True:
    print("Wellcome!")
    menu_hesab_banki=input("1.Namayeshe etelaate haseb\n2.Sabte bardashte jadid\n3.Sabte varize jadid" \
          "\n4.Tarikhche bardasht\n5.Tarikhche variz\n6.Namayeshe gozaresh\n7.Exit\nGozine:")

    match menu_hesab_banki:
            case"1":
                 system("cls")
                 Namayeshe_hesab() 

            case"2":
                 system("cls")
                 Bardasht_jadid()
                 

            case"3":
                 system("cls")
                 Variz_Jadid()
                 

            case"4":
                 system("cls")
                 Tarikhche_Bardasht()

                 
            case"5":
                 system("cls")
                 Tarikhche_Variz()


            case"6":
                system("cls")
                Gozaresh_Hesab()


            case"7":
                system("cls")
                print("Be omide didar!")
                break

              
            case _:
                 system("cls")
                 print("gozine namotabar ast!")


    
