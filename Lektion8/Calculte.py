while True:
    print("Välkommen till miniräknaren!")
    print("Välj ett av följande alternativ:")

    svarc = input("Välj A, S, M, D eller Q för att avsluta: ")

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