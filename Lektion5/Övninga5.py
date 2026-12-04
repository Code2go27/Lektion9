#Låt användaren välja vilken gångertabell som ska skrivas ut.

tal = int(input("valja et gångertabell: \t"))

#gångertabell mellan 1, 11 välgar från 1 till 10
for i in range(1,11):
    print(tal, "*", i, "=", tal * i)
