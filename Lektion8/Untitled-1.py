#högsta tal
"""def maxTal(tal1,tal2,tal3):
    return max(tal1, tal2, tal3)
print(maxTal(10,20,30))

#minsta tal
def minTal(tal1,tal2,tal3):
    return min(tal1, tal2, tal3)
print(minTal(10,5,7))"""

"""def lenord(ord,ord2):
    if len(ord) > len(ord2):
        return ord
    else:
        return ord2
print(lenord("hej", "hejsan")) """

#längsta ord
"""def langstaOrd(ord1, ord2):
    return max(ord1, ord2, key=len)

print(langstaOrd("bok", "linjal"))"""

def talLista(lista):
    summa = sum(lista) #läglistan
    return summa + 100 #+100
print(talLista([100, 300, 400, 3]))


#Loop versionen
def adderaHundra(lista):
    summa = 0
    for tal in lista:
        summa = summa + tal
    summa = summa + 100
    return summa

print(adderaHundra([100, 300, 400, 3]))
    

