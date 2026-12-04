#for loop - while loop lista funktion


#lektion-8/tva_listor
"""tal = [1, 2, 3, 4]
input("skriv ett tal")
if (1,4) in tal:
    print("tal finns i listan")
else:
    print("tal finns inte i listan")"""

"""anvandare = ["user1", "user2", "user3", "user4", "user5"]
for namn in anvandare:
    if namn == "user3":
        continue
    print(namn)"""

"""anvandare = ["u1", "u2", "u3", "u4", "u5"]
if "u3" in anvandare:
    anvandare.remove("u3")
print(anvandare)"""


"""anvandare = ["u1", "u2", "u3", "u4", "u5"]
if "u4" in anvandare:
    anvandare.remove("u4")
print(anvandare)
#print(* anvandare, sep = ",")"""

"""lista = [1,4,9,16,25,90]
print(lista[3:])
print(lista[:3])
print(lista[2:4])
print(* lista, sep = " ")

land = "Sverige"
print(land[:3])
print(land[3:6])
print(land[6:])

land = "Sverige"
print(land[:3])
print(land[3:6])
print(land[6:])"""



"""tal = [1, 2, 3, 4, 5, 6]
print(min(tal))
print(max(tal))
print(sum(tal))
print(pow(2, 4))

webplats = "bostadformedlingen"
print(webplats[:4])
print(webplats[4:9])
print(webplats[9:])


tal = [1,2,3,4,5,6]
print(min(tal))
print(max(tal))
print(sum(tal))
print(pow(2,4)) 

tal = [1,2,3,4,5]
jensen = tal[:]
jensen.append(99)
programmering = jensen.copy()
print(tal)
print(jensen)
print("det ärprogrammering", programmering) 

num = [1, 5, -29, 86, 7, -8]
print(min(num))
print(max(num))
print(sum(num))
kopia = num[:]
print("copy av num är", kopia)

num = [1, 5, -29, 86, 7, -8]
print(min(num))
print(max(num))
print(sum(num))
kopia = num[:]

if 5 in kopia:
    kopia.remove(5)
print("copy av num är", kopia, "utan 5")

num = [1,2,3,4,5,6]
x = num [:]

if 4 in x:
    x.remove(4)
    print(x)
    print(num) 

#Python har en inbyggd modul som heter math. Den har fler matematiska funktioner.
#Övningar: cirkelns area och kvadratrot
import math
#print(math.sqrt(64))
print(math.pi)

user = (input("skriv in radien:"))
area = math.pi * pow(int(user), 2)
print("cirkelns area är", area)
print(round(area), "kvadratrot") """


import math
while True:
    tal = int(input("Skriv ett tal (0 för att sluta): "))
    if tal == 0:
        break
    if tal > 20:
        print("Kvadratroten är:", math.sqrt(tal))
    else:
        print("Kvadraten är:", pow(tal, 2))

tal = ((int),"skriva ett heltal.")
if tal <= 20:
    print()








