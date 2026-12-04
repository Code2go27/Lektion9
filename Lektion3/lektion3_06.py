



dagar = 365
timmar = 24
minutter = 60
sekunder = 60


sekunder_dygn = timmar * minutter * sekunder
sekunder_ar = sekunder_dygn * dagar
fem_ar = sekunder_ar * 5

print ("sekunder på fem år:", fem_ar)

barn = fem_ar // 7

print(" Ett barn föds var 7:e sekund föds")