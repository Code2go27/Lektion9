
"""def fun(x, y):
    tal = round(x / y)
    print(tal)
    return tal
fun(10, 3)
"""
import email


def svar():
    svar_email = str(input("Skriv in din e-postadress: "))
    svar_namn = str(input("Skriv in ditt namn: "))
    svar_alder = int(input("Skriv in din ålder: "))
    svar_phone = int(input("Skriv in ditt telefonnummer: "))


    print("Tack för att du registrerade dig! Vi har skickat ett mail till", svar_email, "med information om ditt konto.")
    return svar(svar_email, svar_namn, svar_alder, svar_phone)

svar()