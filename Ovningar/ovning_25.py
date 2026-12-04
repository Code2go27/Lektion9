#Tänk dig att ett barn föds var 5:e sekund. Hur många barn föds på 3 år? Skriv ett
#program med variabler som räknar ut det.
sekunder_per_år = 365 * 24 * 60 * 60
barn_per_sekund = 1 / 5
barn_per_år = barn_per_sekund * sekunder_per_år
barn_på_3_år = barn_per_år * 3
print("Antal barn som föds på 3 år:", barn_på_3_år)
