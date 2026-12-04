# Skriv ett program som frågar efter åldern och 
# skriver ut rätt biljett. Använd if, elif och else.

svar = int(input("Skriv ett tal för gångertabell : "))
for i in range(1,11):

    print( svar,"*",i, "=", svar*i)