import math

while True:
    tal = int(input("Skrive ett tal(0 for att slutta)"))
    if tal == 0:
        break
    if tal > 20:
        print("Kvadratroten är:", math.sqrt(tal))
    else: 
        print("Kvadraten är", pow (tal,2))
    
tal = ((int),"skriva  ett heltal")
if tal <= 20:
            print()