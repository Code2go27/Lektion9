"""frukter = ["äpple", "banan", "körsbär"]
for x in frukter:
    print(x)
    if x == "banan":
        break"""

frukter = ["äpple", "banan", "körsbär"]
for x in frukter:
    if x == "banan":
        continue
    print(x)
