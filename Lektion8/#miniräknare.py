#miniräknare
while True:
    #Welcomes the user to the calculator and prompts them to choose an option
    print("Välkommen till miniräknaren!")
    print("Välj en av följande alternativ: ")
    
    #Select what you want to calculate
    svarc = str(input("Välj A (Addition), S (Subtraktion), M (Multiplikation), D (Division) eller Q för att avsluta: "))

    if svarc == "Q":
            print("Tack för att du använde miniräknaren!")
            break
    svar = int(input("Skriv in ett tal: "))
    svarb = int(input("Skriv in ett tal till: "))

    if svarc == "A":
           print(svar + svarb)
    elif svarc == "S":
           print(svar - svarb)
    elif svarc == "M":
           print(svar * svarb)
    elif svarc == "D":
           print(svar / svarb)



    
    

